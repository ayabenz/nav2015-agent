# NAV Business Process: Codeunit 90

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 90`
- Maximum call depth: `2`
- Procedures discovered: `148`
- CALL edges: `187`
- Procedures with condition analysis: `132`
- Table metadata loaded: `236`
- Traversal truncated: `True`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 148 |
| Call edges | 187 |
| Tables referenced | 224 |
| Unresolved call targets | 1 |
| Table usage READ | 1956 |
| Table usage REF | 392 |
| Table usage RELATION | 216 |
| Table usage SOURCE | 2 |
| Table usage VAR | 1225 |
| Table usage WRITE | 234 |
| Source effect commit | 1 |
| Source effect error | 28 |
| Source effect exit | 73 |
| Source effect message | 2 |
| Source effect record_calculation | 7 |
| Source effect record_filter | 140 |
| Source effect record_lookup | 56 |
| Source effect record_validation | 44 |
| Source effect record_write | 69 |

## 3. Procedure call paths

### Codeunit 90.AdjustFinalInvWith100PctPrepmt

- Depth: 0
- Call path: Codeunit 90.AdjustFinalInvWith100PctPrepmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (DiffToLineDiscAmt <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779680` — `TempPurchLine.GET("Document Type","Document No.","Line No.");`
- **record_write** — IF (DiffToLineDiscAmt <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779682` — `TempPurchLine.MODIFY;`

---

### Codeunit 90.AdjustInvLineWith100PctPrepmt

- Depth: 0
- Call path: Codeunit 90.AdjustInvLineWith100PctPrepmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PurchInvoiceLine."Prepayment %" = 100) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779890` — `PurchOrderLine.FIND;`
- **record_write** — IF (PurchInvoiceLine."Prepayment %" = 100) THEN → IF (TempTotalPurchLine."Qty. to Invoice" = PurchOrderLine.Quantity - PurchOrderLine."Quantity Invoiced") THEN → IF (DiffAmtToDeduct <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779898` — `PurchInvoiceLine.MODIFY;`

---

### Codeunit 90.AdjustPrepmtAmountLCY

- Depth: 0
- Call path: Codeunit 90.AdjustPrepmtAmountLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PrepmtPurchLine."Prepayment Line") THEN → IF (FINDSET(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779491` — `PurchLine.FIND;`

---

### Codeunit 90.ArchiveUnpostedOrder

- Depth: 0
- Call path: Codeunit 90.ArchiveUnpostedOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (NOT PurchSetup."Archive Quotes and Orders") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779910` — `EXIT;`
- **exit** — IF (NOT (PurchHeader."Document Type" IN [PurchHeader."Document Type"::Order,PurchHeader."Document Type"::"Return Order"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779912` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779913` — `PurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779914` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779915` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779916` — `PurchLine.SETFILTER(Quantity,'<>0');`
- **record_filter** — IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779918` — `PurchLine.SETFILTER("Qty. to Receive",'<>0')`
- **record_filter** — IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779920` — `PurchLine.SETFILTER("Return Qty. to Ship",'<>0');`
- **commit** — IF (NOT PurchLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779923` — `COMMIT;`

---

### Codeunit 90.CalcBaseQty

- Depth: 0
- Call path: Codeunit 90.CalcBaseQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779071` — `Item.GET(ItemNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779072` — `EXIT(ROUND(Qty * UOMMgt.GetQtyPerUnitOfMeasure(Item,UOMCode),0.00001));`

---

### Codeunit 90.CalcPrepmtAmtToDeduct

- Depth: 0
- Call path: Codeunit 90.CalcPrepmtAmtToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779534` — `EXIT("Prepmt Amt to Deduct");`

---

### Codeunit 90.CalcPrepmtRoundingAmounts

- Depth: 0
- Call path: Codeunit 90.CalcPrepmtRoundingAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.CalcQtyToInvoice

- Depth: 0
- Call path: Codeunit 90.CalcQtyToInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ABS(QtyToHandle) > ABS(QtyToInvoice)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778686` — `EXIT(QtyToHandle);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778688` — `EXIT(QtyToInvoice);`

---

### Codeunit 90.CalcRoundedAmount

- Depth: 0
- Call path: Codeunit 90.CalcRoundedAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779644` — `EXIT(AmountRnded);`

---

### Codeunit 90.CheckCertificateOfSupplyStatus

- Depth: 0
- Call path: Codeunit 90.CheckCertificateOfSupplyStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 325 | READ | 1 |

---

### Codeunit 90.CheckDim

- Depth: 0
- Call path: Codeunit 90.CheckDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778214` — `PurchLine2.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778215` — `PurchLine2.SETRANGE("Document No.",PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778216` — `PurchLine2.SETFILTER(Type,'<>%1',PurchLine2.Type::" ");`

---

### Codeunit 90.CheckDimComb

- Depth: 0
- Call path: Codeunit 90.CheckDimComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (PurchLine."Line No." = 0) THEN → IF (NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778233-2778235` — `ERROR(
            Text032,
            PurchHeader."Document Type",PurchHeader."No.",DimMgt.GetDimCombErr);`
- **error** — IF (PurchLine."Line No." <> 0) THEN → IF (NOT DimMgt.CheckDimIDComb(PurchLine."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778239-2778241` — `ERROR(
            Text033,
            PurchHeader."Document Type",PurchHeader."No.",PurchLine."Line No.",DimMgt.GetDimCombErr);`

---

### Codeunit 90.CheckDimValuePosting

- Depth: 0
- Call path: Codeunit 90.CheckDimValuePosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | REF | 1 |
| Table 167 | REF | 1 |
| Table 23 | REF | 1 |
| Table 5071 | REF | 1 |
| Table 5714 | REF | 1 |
| Table 99000754 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (PurchLine2."Line No." = 0) THEN → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchHeader."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778259-2778261` — `ERROR(
            Text034,
            PurchHeader."Document Type",PurchHeader."No.",DimMgt.GetDimValuePostingErr);`
- **error** — IF (PurchLine2."Line No." = 0) ELSE → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchLine2."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778270-2778272` — `ERROR(
            Text035,
            PurchHeader."Document Type",PurchHeader."No.",PurchLine2."Line No.",DimMgt.GetDimValuePostingErr);`

---

### Codeunit 90.CheckGudangWMS

- Depth: 0
- Call path: Codeunit 90.CheckGudangWMS
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780387-2780388` — `WITH CekPurchHeader DO BEGIN
        CekPurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780389` — `CekPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780390` — `CekPurchLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780391` — `CekPurchLine.SETFILTER(Quantity,'<>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780392` — `CekPurchLine.SETFILTER("Location Code",'<>PLG&<>CKG&<>STR&<>DSBYW&<>DJGJW&<>DMKSW&<>GNP');`
- **record_filter** — IF ("Document Type" = "Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780394` — `CekPurchLine.SETFILTER("Qty. to Receive",'<>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780395` — `CekPurchLine.SETRANGE("Receipt No.",'');`
- **message** — IF ((UPPERCASE(USERID) = 'DATASCRIP\ARI_FERDIAN')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780398` — `MESSAGE('%1',CekPurchLine.GETFILTERS);`
- **message** — IF ((UPPERCASE(USERID) = 'DATASCRIP\ARI_FERDIAN')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780399` — `MESSAGE('%1',CekPurchLine.COUNT);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780402` — `EXIT(CekPurchLine.FINDFIRST);`

---

### Codeunit 90.CheckItemCharge

- Depth: 0
- Call path: Codeunit 90.CheckItemCharge
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 2 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780099-2780111` — `WITH ItemChargeAssignmentPurch DO
        CASE "Applies-to Doc. Type" OF
          "Applies-to Doc. Type"::Order,
          "Applies-to Doc. Type"::Invoice:
            IF PurchLineForCharge.GET(
                 "Applies-to Doc. Type",
                 "Applies-to Doc. No.",
                 "Applies-to Doc. Line No.")
            THEN
              IF (PurchLineForCharge."Quantity (Base)" = PurchLineForCharge."Qty. Received (Base)") AND
                 (PurchLineForCharge."Qty. Rcd. Not Invoiced (Base)" = 0)
              THEN
                ERROR(Text062Err);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780099-2780111` — `WITH ItemChargeAssignmentPurch DO
        CASE "Applies-to Doc. Type" OF
          "Applies-to Doc. Type"::Order,
          "Applies-to Doc. Type"::Invoice:
            IF PurchLineForCharge.GET(
                 "Applies-to Doc. Type",
                 "Applies-to Doc. No.",
                 "Applies-to Doc. Line No.")
            THEN
              IF (PurchLineForCharge."Quantity (Base)" = PurchLineForCharge."Qty. Received (Base)") AND
                 (PurchLineForCharge."Qty. Rcd. Not Invoiced (Base)" = 0)
              THEN
                ERROR(Text062Err);`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780112-2780122` — `"Applies-to Doc. Type"::"Return Order",
          "Applies-to Doc. Type"::"Credit Memo":
            IF PurchLineForCharge.GET(
                 "Applies-to Doc. Type",
                 "Applies-to Doc. No.",
                 "Applies-to Doc. Line No.")
            THEN
              IF (PurchLineForCharge."Quantity (Base)" = PurchLineForCharge."Return Qty. Shipped (Base)") AND
                 (PurchLineForCharge."Ret. Qty. Shpd Not Invd.(Base)" = 0)
              THEN
                ERROR(Text062Err);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780112-2780122` — `"Applies-to Doc. Type"::"Return Order",
          "Applies-to Doc. Type"::"Credit Memo":
            IF PurchLineForCharge.GET(
                 "Applies-to Doc. Type",
                 "Applies-to Doc. No.",
                 "Applies-to Doc. Line No.")
            THEN
              IF (PurchLineForCharge."Quantity (Base)" = PurchLineForCharge."Return Qty. Shipped (Base)") AND
                 (PurchLineForCharge."Ret. Qty. Shpd Not Invd.(Base)" = 0)
              THEN
                ERROR(Text062Err);`

---

### Codeunit 90.CheckItemReservDisruption

- Depth: 0
- Call path: Codeunit 90.CheckItemReservDisruption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 4 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780219-2780224` — `WITH PurchLine DO BEGIN
        IF NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) OR
           (Type <> Type::Item) OR
           NOT ("Return Qty. to Ship (Base)" > 0)
        THEN
          EXIT;`
- **exit** — IF (Nonstock OR
           "Special Order" OR
           "Drop Shipment" OR
           IsServiceItem OR
           TempSKU.GET("Location Code","No.","Variant Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780232` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780234` — `Item.GET("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780235` — `Item.SETFILTER("Location Filter","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780236` — `Item.SETFILTER("Variant Filter","Variant Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780237` — `Item.CALCFIELDS("Reserved Qty. on Inventory","Net Change");`
- **error** — IF ((Item."Reserved Qty. on Inventory" > 0) AND
           (AvailableQty < "Return Qty. to Ship (Base)") AND
           (Item."Reserved Qty. on Inventory" > ABS("Reserved Qty. (Base)"))) THEN → IF (NOT CONFIRM(
               Text061Qst,FALSE,FIELDCAPTION("No."),Item."No.",FIELDCAPTION("Location Code"),
               "Location Code",FIELDCAPTION("Variant Code"),"Variant Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780250` — `ERROR('');`

---

### Codeunit 90.CheckSalesCertificateOfSupplyStatus

- Depth: 0
- Call path: Codeunit 90.CheckSalesCertificateOfSupplyStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 325 | READ | 1 |

---

### Codeunit 90.CheckTrackingSpecification

- Depth: 0
- Call path: Codeunit 90.CheckTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 39 | READ | 5 |
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (PurchHeader."Document Type" IN
         [PurchHeader."Document Type"::Order,PurchHeader."Document Type"::"Return Order"] = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778915` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778920` — `PurchLineToCheck.SETRANGE(Type,PurchLineToCheck.Type::Item);`
- **record_filter** — IF (PurchHeader.Receive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778922` — `PurchLineToCheck.SETFILTER("Quantity Received",'<>%1',0);`
- **record_filter** — IF (PurchHeader.Receive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778925` — `PurchLineToCheck.SETFILTER("Return Qty. Shipped",'<>%1',0);`
- **record_lookup** — IF (PurchLineToCheck.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778933-2778935` — `REPEAT
          // Only Item where no SerialNo or LotNo is required
          Item.GET(PurchLineToCheck."No.");`
- **error** — IF (PurchLineToCheck.FINDSET) THEN → IF (CheckPurchLine) THEN → IF (TrackingQtyToHandle <> PurchLineQtyToHandle) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778962` — `ERROR(STRSUBSTNO(Text046,ErrorFieldCaption));`

---

### Codeunit 90.CheckWarehouse

- Depth: 0
- Call path: Codeunit 90.CheckWarehouse
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 4 |
| Table 39 | REF | 2 |

**Source-level effects by branch**

- **exit** — IF (PurchLine2."Prod. Order No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778706` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778707` — `PurchLine2.SETRANGE(Type,PurchLine2.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778708` — `PurchLine2.SETRANGE("Drop Shipment",FALSE);`
- **record_validation** — CASE (PurchLine2."Document Type") = PurchLine2."Document Type"::Invoice,PurchLine2."Document Type"::"Credit Memo" → IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778753` — `Location.TESTFIELD("Adjustment Bin Code");`
- **error** — IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778756-2778763` — `ERROR(
              Text026,
              PurchLine2.FIELDCAPTION("Document Type"),
              PurchLine2."Document Type",
              PurchLine2.FIELDCAPTION("Document No."),
              PurchLine2."Document No.",
              PurchLine2.FIELDCAPTION("Line No."),
              PurchLine2."Line No.");`

---

### Codeunit 90.ClearItemChargeAssgntFilter

- Depth: 0
- Call path: Codeunit 90.ClearItemChargeAssgntFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778613` — `TempItemChargeAssgntPurch.SETRANGE("Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778614` — `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778615` — `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778616` — `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Line No.");`

---

### Codeunit 90.CopyAndCheckItemCharge

- Depth: 0
- Call path: Codeunit 90.CopyAndCheckItemCharge
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 31

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 14 |
| Table 5805 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778467` — `TempItemChargeAssgntPurch.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778468` — `TempItemChargeAssgntPurch.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778471` — `PurchLine2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778472` — `PurchLine2.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778473` — `PurchLine2.SETRANGE("Document No.",PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778474` — `PurchLine2.SETRANGE(Type,PurchLine2.Type::"Charge (Item)");`
- **exit** — IF (PurchLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778476` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778478` — `PurchLine2.FINDSET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778479-2778480` — `REPEAT
        ItemChargeAssgntPurch.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778481` — `ItemChargeAssgntPurch.SETRANGE("Document Type",PurchLine2."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778482` — `ItemChargeAssgntPurch.SETRANGE("Document No.",PurchLine2."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778483` — `ItemChargeAssgntPurch.SETRANGE("Document Line No.",PurchLine2."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778484` — `ItemChargeAssgntPurch.SETFILTER("Qty. to Assign",'<>0');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778489` — `TempItemChargeAssgntPurch.INSERT;`
- **record_validation** — IF (PurchLine2."Qty. to Invoice" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778493` — `PurchLine2.TESTFIELD("Job No.",'');`
- **record_validation** — IF (PurchLine2."Qty. to Invoice" <> 0) THEN → IF (PurchHeader.Invoice AND
             (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Ship" <> 0) AND
             ((PurchHeader.Ship OR PurchHeader.Receive) OR
              (ABS(PurchLine2."Qty. to Invoice") >
               ABS(PurchLine2."Qty. Rcd. Not Invoiced" + PurchLine2."Qty. to Receive") +
               ABS(PurchLine2."Ret. Qty. Shpd Not Invd.(Base)" + PurchLine2."Return Qty. to Ship")))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778501` — `PurchLine2.TESTFIELD("Line Amount");`
- **record_calculation** — IF (PurchLine2."Qty. to Invoice" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778517` — `PurchLine2.CALCFIELDS("Qty. to Assign","Qty. Assigned");`
- **error** — IF (PurchLine2."Qty. to Invoice" <> 0) THEN → IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >
             ABS(PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778521-2778526` — `ERROR(Text036,
              PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced" -
              PurchLine2."Qty. Assigned",PurchLine2.FIELDCAPTION("Document Type"),
              PurchLine2."Document Type",PurchLine2.FIELDCAPTION("Document No."),
              PurchLine2."Document No.",PurchLine2.FIELDCAPTION("Line No."),
              PurchLine2."Line No.");`
- **record_filter** — IF (PurchLine2."Qty. to Invoice" <> 0) THEN → IF (PurchLine2.Quantity =
             PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") THEN → IF (PurchLine2."Qty. to Assign" <> 0) THEN → IF (PurchLine2.Quantity = PurchLine2."Quantity Invoiced") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778532` — `TempItemChargeAssgntPurch.SETRANGE("Document Line No.",PurchLine2."Line No.");`
- **record_filter** — IF (PurchLine2."Qty. to Invoice" <> 0) THEN → IF (PurchLine2.Quantity =
             PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") THEN → IF (PurchLine2."Qty. to Assign" <> 0) THEN → IF (PurchLine2.Quantity = PurchLine2."Quantity Invoiced") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778533` — `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Type",PurchLine2."Document Type");`
- **record_lookup** — IF (PurchLine2."Qty. to Invoice" <> 0) THEN → IF (PurchLine2.Quantity =
             PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") THEN → IF (PurchLine2."Qty. to Assign" <> 0) THEN → IF (PurchLine2.Quantity = PurchLine2."Quantity Invoiced") THEN → IF (TempItemChargeAssgntPurch.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778535-2778539` — `REPEAT
                    PurchLine3.GET(
                      TempItemChargeAssgntPurch."Applies-to Doc. Type",
                      TempItemChargeAssgntPurch."Applies-to Doc. No.",
                      TempItemChargeAssgntPurch."Applies-to Doc. Line No.");`
- **error** — IF (PurchLine2."Qty. to Invoice" <> 0) THEN → IF (PurchLine2.Quantity =
             PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") THEN → IF (PurchLine2."Qty. to Assign" <> 0) THEN → IF (PurchLine2.Quantity = PurchLine2."Quantity Invoiced") THEN → IF (PurchLine3.Quantity = PurchLine3."Quantity Invoiced") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778541-2778544` — `ERROR(Text038,PurchLine3.TABLECAPTION,
                        PurchLine3.FIELDCAPTION("Document Type"),PurchLine3."Document Type",
                        PurchLine3.FIELDCAPTION("Document No."),PurchLine3."Document No.",
                        PurchLine3.FIELDCAPTION("Line No."),PurchLine3."Line No.");`
- **error** — IF (PurchLine2."Qty. to Invoice" <> 0) THEN → IF ((PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") <
             (PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778557` — `ERROR(Text059,PurchLine2."No.");`
- **record_filter** — IF (PurchLine2."Qty. to Invoice" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778561` — `TempItemChargeAssgntPurch.SETRANGE("Document Line No.",PurchLine2."Line No.");`
- **record_lookup** — IF (PurchLine2."Qty. to Invoice" <> 0) THEN → IF (TempItemChargeAssgntPurch.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778569-2778572` — `PurchLine3.GET(
                  TempItemChargeAssgntPurch."Applies-to Doc. Type",
                  TempItemChargeAssgntPurch."Applies-to Doc. No.",
                  TempItemChargeAssgntPurch."Applies-to Doc. Line No.");`
- **error** — IF (PurchLine2."Qty. to Invoice" <> 0) THEN → IF (QtyNeeded > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778579` — `ERROR(Text060,PurchLine2."No.");`
- **record_filter** — IF (AssignError) THEN → IF (PurchHeader."Document Type" IN
           [PurchHeader."Document Type"::Invoice,PurchHeader."Document Type"::"Credit Memo"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778590` — `PurchLine2.RESET;`
- **record_filter** — IF (AssignError) THEN → IF (PurchHeader."Document Type" IN
           [PurchHeader."Document Type"::Invoice,PurchHeader."Document Type"::"Credit Memo"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778591` — `PurchLine2.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — IF (AssignError) THEN → IF (PurchHeader."Document Type" IN
           [PurchHeader."Document Type"::Invoice,PurchHeader."Document Type"::"Credit Memo"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778592` — `PurchLine2.SETRANGE("Document No.",PurchHeader."No.");`
- **record_filter** — IF (AssignError) THEN → IF (PurchHeader."Document Type" IN
           [PurchHeader."Document Type"::Invoice,PurchHeader."Document Type"::"Credit Memo"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778593` — `PurchLine2.SETFILTER(Type,'%1|%2',PurchLine2.Type::Item,PurchLine2.Type::"Charge (Item)");`
- **error** — IF (InvoiceEverything AND AssignError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778608` — `ERROR(Text037);`

---

### Codeunit 90.CopyAprvlToTempApprvl

- Depth: 0
- Call path: Codeunit 90.CopyAprvlToTempApprvl
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 454 | READ | 5 |
| Table 38 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778278` — `TempApprovalEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778279` — `TempApprovalEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778280` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778281` — `ApprovalEntry.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778282` — `ApprovalEntry.SETRANGE("Document No.",PurchHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778287` — `TempApprovalEntry.INSERT;`

---

### Codeunit 90.CopyCommentLines

- Depth: 0
- Call path: Codeunit 90.CopyCommentLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 43 | READ | 4 |
| Table 43 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778190` — `PurchCommentLine.SETRANGE("Document Type",FromDocumentType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778191` — `PurchCommentLine.SETRANGE("No.",FromNumber);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778197` — `PurchCommentLine2.INSERT;`

---

### Codeunit 90.CopySalesCommentLines

- Depth: 0
- Call path: Codeunit 90.CopySalesCommentLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 44 | READ | 4 |
| Table 44 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779230` — `SalesCommentLine.SETRANGE("Document Type",FromDocumentType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779231` — `SalesCommentLine.SETRANGE("No.",FromNumber);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779237` — `SalesCommentLine2.INSERT;`

---

### Codeunit 90.CreateJobPurchLine

- Depth: 0
- Call path: Codeunit 90.CreateJobPurchLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.CreatePositiveEntry

- Depth: 0
- Call path: Codeunit 90.CreatePositiveEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.CreatePrepmtLines

- Depth: 0
- Call path: Codeunit 90.CreatePrepmtLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 252 | READ | 1 |
| Table 39 | READ | 4 |
| Table 123 | REF | 1 |
| Table 39 | WRITE | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779273` — `EXIT;`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779322` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779323` — `GenPostingSetup.TESTFIELD("Purch. Prepayments Account");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779325` — `GLAcc.GET(GenPostingSetup."Purch. Prepayments Account");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779328` — `TempPrepmtPurchLine.SETRANGE("No.",GLAcc."No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779329` — `TempPrepmtPurchLine.SETRANGE("Job No.","Job No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779330` — `TempPrepmtPurchLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779331` — `TempLineFound := TempPrepmtPurchLine.FINDFIRST;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779338-2779339` — `TempPrepmtPurchLine.VALIDATE(
                  "Direct Unit Cost",TempPrepmtPurchLine."Direct Unit Cost" + "Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779340` — `TempPrepmtPurchLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779344` — `TempPrepmtPurchLine.MODIFY;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE → IF (CompleteFunctionality) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779352` — `TempPrepmtPurchLine.VALIDATE(Type,TempPrepmtPurchLine.Type::"G/L Account")`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779355` — `TempPrepmtPurchLine.VALIDATE("No.",GenPostingSetup."Purch. Prepayments Account");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779356` — `TempPrepmtPurchLine.VALIDATE(Quantity,-1);`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779360` — `TempPrepmtPurchLine.VALIDATE("Direct Unit Cost","Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779361` — `TempPrepmtPurchLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779373` — `TempPrepmtPurchLine.INSERT;`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779386` — `TempPrepmtPurchLine.INSERT;`

---

### Codeunit 90.CreateWhseJnlLine

- Depth: 0
- Call path: Codeunit 90.CreateWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

---

### Codeunit 90.DecrementPrepmtAmtInvLCY

- Depth: 0
- Call path: Codeunit 90.DecrementPrepmtAmtInvLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779658` — `TempPrepmtDeductLCYPurchLine.RESET;`

---

### Codeunit 90.DeleteHeader

- Depth: 0
- Call path: Codeunit 90.DeleteHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 120 | WRITE | 1 |
| Table 121 | WRITE | 1 |
| Table 122 | WRITE | 2 |
| Table 123 | WRITE | 2 |
| Table 124 | WRITE | 2 |
| Table 125 | WRITE | 2 |
| Table 6650 | WRITE | 1 |
| Table 6651 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (PurchRcptHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777977` — `PurchRcptHeader.INSERT;`
- **record_write** — IF (PurchRcptHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777982` — `PurchRcptLine.INSERT;`
- **record_write** — IF (ReturnShptHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777986` — `ReturnShptHeader.INSERT;`
- **record_write** — IF (ReturnShptHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777991` — `ReturnShptLine.INSERT;`
- **record_write** — IF (PurchInvHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777995` — `PurchInvHeader.INSERT;`
- **record_write** — IF (PurchInvHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778000` — `PurchInvLine.INSERT;`
- **record_write** — IF (PurchCrMemoHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778004` — `PurchCrMemoHeader.INSERT(TRUE);`
- **record_write** — IF (PurchCrMemoHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778009` — `PurchCrMemoLine.INSERT;`
- **record_write** — IF (PurchInvHeaderPrepmt."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778013` — `PurchInvHeaderPrepmt.INSERT;`
- **record_write** — IF (PurchInvHeaderPrepmt."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778017` — `PurchInvLine.INSERT;`
- **record_write** — IF (PurchCrMemoHeaderPrepmt."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778021` — `PurchCrMemoHeaderPrepmt.INSERT;`
- **record_write** — IF (PurchCrMemoHeaderPrepmt."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778026` — `PurchCrMemoLine.INSERT;`

---

### Codeunit 90.DeleteItemChargeAssgnt

- Depth: 0
- Call path: Codeunit 90.DeleteItemChargeAssgnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5805 | READ | 3 |
| Table 5805 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778295` — `ItemChargeAssgntPurch.SETRANGE("Document Type",PurchLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778296` — `ItemChargeAssgntPurch.SETRANGE("Document No.",PurchLine."Document No.");`
- **record_write** — IF (NOT ItemChargeAssgntPurch.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778298` — `ItemChargeAssgntPurch.DELETEALL;`

---

### Codeunit 90.DeleteReservationEntryRelateJobNo

- Depth: 0
- Call path: Codeunit 90.DeleteReservationEntryRelateJobNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (JobNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780296` — `EXIT;`

---

### Codeunit 90.DivideAmount

- Depth: 0
- Call path: Codeunit 90.DivideAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777479` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777489-2777491` — `TempVATAmountLine.GET(
            "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax",
            "Line Amount" >= 0);`
- **record_write** — IF (NOT TempVATAmountLineRemainder.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777497` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777583` — `TempVATAmountLineRemainder.MODIFY;`

---

### Codeunit 90.DividePrepmtAmountLCY

- Depth: 0
- Call path: Codeunit 90.DividePrepmtAmountLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.FillInvPostingBuffer

- Depth: 0
- Call path: Codeunit 90.FillInvPostingBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 252 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
         (PurchLine."Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777163` — `GenPostingSetup.GET(PurchLine."Gen. Bus. Posting Group",PurchLine."Gen. Prod. Posting Group");`
- **record_validation** — IF (PurchSetup."Discount Posting" IN
         [PurchSetup."Discount Posting"::"Invoice Discounts",PurchSetup."Discount Posting"::"All Discounts"]) THEN → IF ((InvPostingBuffer[1].Amount <> 0) OR
           (InvPostingBuffer[1]."Amount (ACY)" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777203` — `GenPostingSetup.TESTFIELD("Purch. Inv. Disc. Account");`
- **record_validation** — IF (PurchSetup."Discount Posting" IN
         [PurchSetup."Discount Posting"::"Invoice Discounts",PurchSetup."Discount Posting"::"All Discounts"]) THEN → IF ((InvPostingBuffer[1].Amount <> 0) OR
           (InvPostingBuffer[1]."Amount (ACY)" <> 0)) THEN → IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") THEN → IF (DeprBook."Subtract Disc. in Purch. Inv.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777206` — `GenPostingSetup.TESTFIELD("Purch. FA Disc. Account");`
- **record_validation** — IF (PurchSetup."Discount Posting" IN
         [PurchSetup."Discount Posting"::"Line Discounts",PurchSetup."Discount Posting"::"All Discounts"]) THEN → IF ((InvPostingBuffer[1].Amount <> 0) OR
           (InvPostingBuffer[1]."Amount (ACY)" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777277` — `GenPostingSetup.TESTFIELD("Purch. Line Disc. Account");`
- **record_validation** — IF (PurchSetup."Discount Posting" IN
         [PurchSetup."Discount Posting"::"Line Discounts",PurchSetup."Discount Posting"::"All Discounts"]) THEN → IF ((InvPostingBuffer[1].Amount <> 0) OR
           (InvPostingBuffer[1]."Amount (ACY)" <> 0)) THEN → IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") THEN → IF (DeprBook."Subtract Disc. in Purch. Inv.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777280` — `GenPostingSetup.TESTFIELD("Purch. FA Disc. Account");`
- **record_validation** — IF ((PurchLine.Type = PurchLine.Type::"G/L Account") OR (PurchLine.Type = PurchLine.Type::"Fixed Asset")) ELSE → IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::"Credit Memo"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777352` — `GenPostingSetup.TESTFIELD("Purch. Credit Memo Account");`
- **record_validation** — IF ((PurchLine.Type = PurchLine.Type::"G/L Account") OR (PurchLine.Type = PurchLine.Type::"Fixed Asset")) ELSE → IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::"Credit Memo"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777360` — `GenPostingSetup.TESTFIELD("Purch. Account");`

---

### Codeunit 90.FillPrepmtAdjInvPostingBuffer

- Depth: 0
- Call path: Codeunit 90.FillPrepmtAdjInvPostingBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.FindTempItemChargeAssgntPurch

- Depth: 0
- Call path: Codeunit 90.FindTempItemChargeAssgntPurch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780368` — `TempItemChargeAssgntPurch.SETCURRENTKEY("Applies-to Doc. Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780369` — `TempItemChargeAssgntPurch.SETRANGE("Document Line No.",PurchLineNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780370` — `EXIT(TempItemChargeAssgntPurch.FINDSET);`

---

### Codeunit 90.FindVendorLedgerEntry

- Depth: 0
- Call path: Codeunit 90.FindVendorLedgerEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 25 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778183` — `VendorLedgerEntry.SETRANGE("Document Type",DocType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778184` — `VendorLedgerEntry.SETRANGE("Document No.",DocNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778185` — `VendorLedgerEntry.FINDLAST;`

---

### Codeunit 90.GetCountryCode

- Depth: 0
- Call path: Codeunit 90.GetCountryCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesLine."Shipment No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780189` — `SalesShipmentHeader.GET(SalesLine."Shipment No.");`
- **exit** — IF (SalesLine."Shipment No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780190-2780194` — `EXIT(
          GetCountryRegionCode(
            SalesLine."Sell-to Customer No.",
            SalesShipmentHeader."Ship-to Code",
            SalesShipmentHeader."Sell-to Country/Region Code"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780196-2780200` — `EXIT(
        GetCountryRegionCode(
          SalesLine."Sell-to Customer No.",
          SalesHeader."Ship-to Code",
          SalesHeader."Sell-to Country/Region Code"));`

---

### Codeunit 90.GetCountryRegionCode

- Depth: 0
- Call path: Codeunit 90.GetCountryRegionCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 222 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ShipToCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780208` — `ShipToAddress.GET(CustNo,ShipToCode);`
- **exit** — IF (ShipToCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780209` — `EXIT(ShipToAddress."Country/Region Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780211` — `EXIT(SellToCountryRegionCode);`

---

### Codeunit 90.GetCurrency

- Depth: 0
- Call path: Codeunit 90.GetCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777471` — `Currency.GET("Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777472` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Codeunit 90.GetGLSetup

- Depth: 0
- Call path: Codeunit 90.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778694` — `GLSetup.GET;`

---

### Codeunit 90.GetItemChargeLine

- Depth: 0
- Call path: Codeunit 90.GetItemChargeLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778622-2778627` — `WITH TempItemChargeAssgntPurch DO BEGIN
        IF (ItemChargePurchLine."Document Type" <> "Document Type") OR
           (ItemChargePurchLine."Document No." <> "Document No.") OR
           (ItemChargePurchLine."Line No." <> "Document Line No.")
        THEN BEGIN
          ItemChargePurchLine.GET("Document Type","Document No.","Document Line No.");`

---

### Codeunit 90.GetLineDataFromOrder

- Depth: 0
- Call path: Codeunit 90.GetLineDataFromOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 121 | READ | 1 |
| Table 39 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779557-2779558` — `WITH PurchLine DO BEGIN
        PurchRcptLine.GET("Receipt No.","Receipt Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779559` — `PurchOrderLine.GET("Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLine."Order Line No.");`

---

### Codeunit 90.GetLocation

- Depth: 0
- Call path: Codeunit 90.GetLocation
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
  - Evidence: `AllObjects.txt:2778829` — `Location.GET(LocationCode);`

---

### Codeunit 90.GetNextItemLedgEntryNo

- Depth: 0
- Call path: Codeunit 90.GetNextItemLedgEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.GetNextPurchline

- Depth: 0
- Call path: Codeunit 90.GetNextPurchline
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 2 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT PurchaseLinesProcessed) THEN → IF (PurchLine.NEXT = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779245` — `EXIT(FALSE);`
- **record_write** — IF (TempPrepmtPurchLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779249` — `TempPrepmtPurchLine.DELETE;`
- **exit** — IF (TempPrepmtPurchLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779250` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779252` — `EXIT(TRUE);`

---

### Codeunit 90.GetPrepmtDiffToLineAmount

- Depth: 0
- Call path: Codeunit 90.GetPrepmtDiffToLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779695-2779698` — `WITH TempPrepmtDeductLCYPurchLine DO
        IF PurchLine."Prepayment %" = 100 THEN
          IF GET(PurchLine."Document Type",PurchLine."Document No.",PurchLine."Line No.") THEN
            EXIT("Prepmt Amt to Deduct" - "Line Amount");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779699` — `EXIT(0);`

---

### Codeunit 90.GetPurchLines

- Depth: 0
- Call path: Codeunit 90.GetPurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.GetPurchOrderLine

- Depth: 0
- Call path: Codeunit 90.GetPurchOrderLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 121 | READ | 1 |
| Table 39 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779649` — `PurchRcptLine.GET(PurchLine."Receipt No.",PurchLine."Receipt Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779650-2779652` — `PurchOrderLine.GET(
        PurchOrderLine."Document Type"::Order,
        PurchRcptLine."Order No.",PurchRcptLine."Order Line No.");`

---

### Codeunit 90.GetQtyToInvoice

- Depth: 0
- Call path: Codeunit 90.GetQtyToInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Qty. to Invoice" > AllowedQtyToInvoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779547` — `EXIT(AllowedQtyToInvoice);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779548` — `EXIT("Qty. to Invoice");`

---

### Codeunit 90.GetSign

- Depth: 0
- Call path: Codeunit 90.GetSign
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Value > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780360` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780362` — `EXIT(-1);`

---

### Codeunit 90.GetTrackingQuantities

- Depth: 0
- Call path: Codeunit 90.GetTrackingQuantities
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 2 |
| Table 337 | READ | 7 |
| Table 39 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — CASE (FunctionType) = FunctionType::CheckTrackingExists (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778998` — `TrackingSpecification.SETRANGE(Correction,FALSE);`
- **exit** — CASE (FunctionType) = FunctionType::CheckTrackingExists → IF (NOT TrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779000` — `EXIT(TRUE);`
- **record_filter** — CASE (FunctionType) = FunctionType::CheckTrackingExists (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779001` — `ReservEntry.SETFILTER("Serial No.",'<>%1','');`
- **exit** — CASE (FunctionType) = FunctionType::CheckTrackingExists → IF (NOT ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779003` — `EXIT(TRUE);`
- **record_filter** — CASE (FunctionType) = FunctionType::CheckTrackingExists (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779004` — `ReservEntry.SETRANGE("Serial No.");`
- **record_filter** — CASE (FunctionType) = FunctionType::CheckTrackingExists (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779005` — `ReservEntry.SETFILTER("Lot No.",'<>%1','');`
- **exit** — CASE (FunctionType) = FunctionType::CheckTrackingExists → IF (NOT ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779007` — `EXIT(TRUE);`

---

### Codeunit 90.IncrAmount

- Depth: 0
- Call path: Codeunit 90.IncrAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.Increment

- Depth: 0
- Call path: Codeunit 90.Increment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.InitProgressWindow

- Depth: 0
- Call path: Codeunit 90.InitProgressWindow
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.InsertAssocOrderCharge

- Depth: 0
- Call path: Codeunit 90.InsertAssocOrderCharge
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.InsertedPrepmtVATBaseToDeduct

- Depth: 0
- Call path: Codeunit 90.InsertedPrepmtVATBaseToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779423` — `EXIT(PrepmtVATBaseToDeduct);`

---

### Codeunit 90.InsertICGenJnlLine

- Depth: 0
- Call path: Codeunit 90.InsertICGenJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 2 |
| Table 4 | READ | 1 |
| Table 410 | READ | 1 |
| Table 413 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779731` — `PurchHeader.TESTFIELD("Buy-from IC Partner Code",'');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779732` — `PurchHeader.TESTFIELD("Pay-to IC Partner Code",'');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779733` — `PurchLine.TESTFIELD("IC Partner Ref. Type",PurchLine."IC Partner Ref. Type"::"G/L Account");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779734` — `ICGLAccount.GET(PurchLine."IC Partner Reference");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779738` — `TempICGenJnlLine.VALIDATE("Posting Date",PurchHeader."Posting Date");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779745` — `TempICGenJnlLine.VALIDATE("Account Type",TempICGenJnlLine."Account Type"::"IC Partner");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779746` — `TempICGenJnlLine.VALIDATE("Account No.",PurchLine."IC Partner Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779756` — `TempICGenJnlLine.VALIDATE("Bal. Account Type",TempICGenJnlLine."Bal. Account Type"::"G/L Account");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779757` — `TempICGenJnlLine.VALIDATE("Bal. Account No.",PurchLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779761` — `Cust.SETRANGE("IC Partner Code",PurchLine."IC Partner Code");`
- **record_validation** — IF (Cust.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779763` — `TempICGenJnlLine.VALIDATE("Bal. Gen. Bus. Posting Group",Cust."Gen. Bus. Posting Group");`
- **record_validation** — IF (Cust.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779764` — `TempICGenJnlLine.VALIDATE("Bal. VAT Bus. Posting Group",Cust."VAT Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779766` — `TempICGenJnlLine.VALIDATE("Bal. VAT Prod. Posting Group",PurchLine."VAT Prod. Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779770` — `ICPartner.GET(PurchLine."IC Partner Code");`
- **record_lookup** — IF (ICPartner."Cost Distribution in LCY" AND (PurchLine."Currency Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779774` — `Currency.GET(PurchLine."Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779803` — `TempICGenJnlLine.VALIDATE(Amount);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779804` — `TempICGenJnlLine.INSERT;`

---

### Codeunit 90.InsertInvoiceOrCrMemoLine

- Depth: 0
- Call path: Codeunit 90.InsertInvoiceOrCrMemoLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 123 | WRITE | 1 |
| Table 125 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780277` — `PurchInvLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780286` — `PurchCrMemoLine.INSERT;`

---

### Codeunit 90.InsertPrepmtAdjInvPostingBuf

- Depth: 0
- Call path: Codeunit 90.InsertPrepmtAdjInvPostingBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.InsertRcptEntryRelation

- Depth: 0
- Call path: Codeunit 90.InsertRcptEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6507 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778836` — `TempTrackingSpecificationInv.RESET;`
- **record_write** — IF (TempTrackingSpecificationInv.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778842` — `TempTrackingSpecificationInv.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778845` — `TempHandlingSpecification.RESET;`
- **record_write** — IF (TempHandlingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778853` — `ItemEntryRelation.INSERT;`
- **record_write** — IF (TempHandlingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778855` — `TempHandlingSpecification.DELETEALL;`
- **exit** — IF (TempHandlingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778856` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778858` — `EXIT(ItemLedgShptEntryNo);`

---

### Codeunit 90.InsertReturnEntryRelation

- Depth: 0
- Call path: Codeunit 90.InsertReturnEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6507 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778865` — `TempTrackingSpecificationInv.RESET;`
- **record_write** — IF (TempTrackingSpecificationInv.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778871` — `TempTrackingSpecificationInv.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778874` — `TempHandlingSpecification.RESET;`
- **record_write** — IF (TempHandlingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778882` — `ItemEntryRelation.INSERT;`
- **record_write** — IF (TempHandlingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778884` — `TempHandlingSpecification.DELETEALL;`
- **exit** — IF (TempHandlingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778885` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778887` — `EXIT(ItemLedgShptEntryNo);`

---

### Codeunit 90.InsertTempSKU

- Depth: 0
- Call path: Codeunit 90.InsertTempSKU
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.InsertTrackingSpecification

- Depth: 0
- Call path: Codeunit 90.InsertTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779047` — `TempTrackingSpecification.RESET;`
- **record_write** — IF (TempTrackingSpecification.FINDSET) THEN → IF (TempTrackingSpecification."Buffer Status" = TempTrackingSpecification."Buffer Status"::MODIFY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779056` — `TrackingSpecification.MODIFY`
- **record_write** — IF (TempTrackingSpecification.FINDSET) THEN → IF (TempTrackingSpecification."Buffer Status" = TempTrackingSpecification."Buffer Status"::MODIFY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779058` — `TrackingSpecification.INSERT;`
- **record_write** — IF (TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779060` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 90.InsertValueEntryRelation

- Depth: 0
- Call path: Codeunit 90.InsertValueEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6508 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779079` — `TempValueEntryRelation.RESET;`
- **record_write** — IF (TempValueEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779083` — `ValueEntryRelation.INSERT;`
- **record_write** — IF (TempValueEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779085` — `TempValueEntryRelation.DELETEALL;`

---

### Codeunit 90.InvoiceRounding

- Depth: 0
- Call path: Codeunit 90.InvoiceRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 93 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777698` — `Currency.TESTFIELD("Invoice Rounding Precision");`
- **record_lookup** — IF (InvoiceRoundingAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777708` — `VendPostingGr.GET(PurchHeader."Vendor Posting Group");`
- **record_validation** — IF (InvoiceRoundingAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777709` — `VendPostingGr.TESTFIELD("Invoice Rounding Account");`

---

### Codeunit 90.ItemLedgerEntryExist

- Depth: 0
- Call path: Codeunit 90.ItemLedgerEntryExist
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780019` — `EXIT(HasItemLedgerEntry);`

---

### Codeunit 90.LockTables

- Depth: 0
- Call path: Codeunit 90.LockTables
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 17 | READ | 1 |

---

### Codeunit 90.MAX

- Depth: 0
- Call path: Codeunit 90.MAX
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (number1 > number2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780036` — `EXIT(number1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780037` — `EXIT(number2);`

---

### Codeunit 90.MergePurchLines

- Depth: 0
- Call path: Codeunit 90.MergePurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779710` — `MergedPurchLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779719` — `MergedPurchLine.INSERT;`

---

### Codeunit 90.OnlyAssgntPosting

- Depth: 0
- Call path: Codeunit 90.OnlyAssgntPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778653` — `PurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778654` — `PurchLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778655` — `PurchLine.SETRANGE(Type,PurchLine.Type::"Charge (Item)");`
- **record_calculation** — IF (PurchLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778657-2778658` — `REPEAT
            PurchLine.CALCFIELDS("Qty. Assigned");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778666` — `TempItemChargeAssgntPurch.SETCURRENTKEY("Applies-to Doc. Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778667` — `TempItemChargeAssgntPurch.SETFILTER("Applies-to Doc. Type",'<>%1',"Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778668` — `PurchLine.SETRANGE(Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778669` — `PurchLine.SETRANGE("Quantity Invoiced");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778670` — `PurchLine.SETFILTER("Qty. to Assign",'<>0');`
- **record_filter** — IF (PurchLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778672-2778673` — `REPEAT
            TempItemChargeAssgntPurch.SETRANGE("Document Line No.",PurchLine."Line No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778680` — `EXIT(ItemChargeAssgntOnly);`

---

### Codeunit 90.PostAssocItemJnlLine

- Depth: 0
- Call path: Codeunit 90.PostAssocItemJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 37 | READ | 1 |
| Table 111 | REF | 1 |
| Table 37 | REF | 1 |
| Table 6507 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777022-2777024` — `SalesOrderHeader.GET(
        SalesOrderHeader."Document Type"::Order,
        PurchLine."Sales Order No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777025-2777027` — `SalesOrderLine.GET(
        SalesOrderLine."Document Type"::Order,
        PurchLine."Sales Order No.",PurchLine."Sales Order Line No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777047` — `ItemJnlLine."Entry/Exit Point" := SalesOrderLine."Exit Point";`
- **record_write** — IF (SalesOrderLine."Job Contract Entry No." = 0) THEN → IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777104` — `ItemEntryRelation.INSERT;`
- **exit** — IF (SalesOrderLine."Job Contract Entry No." = 0) THEN → IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777106` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777110` — `EXIT(ItemJnlLine."Item Shpt. Entry No.");`

---

### Codeunit 90.PostICGenJnl

- Depth: 0
- Call path: Codeunit 90.PostICGenJnl
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779811` — `TempICGenJnlLine.RESET;`

---

### Codeunit 90.PostItemCharge

- Depth: 0
- Call path: Codeunit 90.PostItemCharge
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.PostItemChargePerITTransfer

- Depth: 0
- Call path: Codeunit 90.PostItemChargePerITTransfer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5747 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (TempItemLedgEntry.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776888` — `ERROR(Text042);`

---

### Codeunit 90.PostItemChargePerOrder

- Depth: 0
- Call path: Codeunit 90.PostItemChargePerOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776501-2776502` — `WITH TempItemChargeAssgntPurch DO BEGIN
        PurchLine.TESTFIELD("Allow Item Charge Assignment",TRUE);`

---

### Codeunit 90.PostItemChargePerRcpt

- Depth: 0
- Call path: Codeunit 90.PostItemChargePerRcpt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 121 | READ | 1 |
| Table 121 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (NOT PurchRcptLine.GET(
           TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAssgntPurch."Applies-to Doc. Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776648` — `ERROR(Text014);`
- **error** — IF (DistributeCharge) THEN → IF (TempItemLedgEntry.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776685` — `ERROR(Text042)`

---

### Codeunit 90.PostItemChargePerRetRcpt

- Depth: 0
- Call path: Codeunit 90.PostItemChargePerRetRcpt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6661 | READ | 1 |
| Table 6661 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (NOT ReturnRcptLine.GET(
           TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAssgntPurch."Applies-to Doc. Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776972` — `ERROR(Text042);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776973` — `ReturnRcptLine.TESTFIELD("Job No.",'');`
- **error** — IF (DistributeCharge) THEN → IF (TempItemLedgEntry.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777009` — `ERROR(Text042)`

---

### Codeunit 90.PostItemChargePerRetShpt

- Depth: 0
- Call path: Codeunit 90.PostItemChargePerRetShpt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6651 | READ | 1 |
| Table 6651 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776708-2776709` — `ReturnShptLine.GET(
        TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAssgntPurch."Applies-to Doc. Line No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776710` — `ReturnShptLine.TESTFIELD("Job No.",'');`
- **error** — IF (DistributeCharge) THEN → IF (TempItemLedgEntry.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776750` — `ERROR(Text042)`

---

### Codeunit 90.PostItemChargePerSalesShpt

- Depth: 0
- Call path: Codeunit 90.PostItemChargePerSalesShpt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 1 |
| Table 111 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (NOT SalesShptLine.GET(
           TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAssgntPurch."Applies-to Doc. Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776909` — `ERROR(Text042);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776910` — `SalesShptLine.TESTFIELD("Job No.",'');`
- **error** — IF (DistributeCharge) THEN → IF (TempItemLedgEntry.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776947` — `ERROR(Text042)`

---

### Codeunit 90.PostItemChargePerTransfer

- Depth: 0
- Call path: Codeunit 90.PostItemChargePerTransfer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 339 | READ | 6 |
| Table 5747 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776778-2776779` — `WITH TempItemChargeAssgntPurch DO BEGIN
        TransRcptLine.GET("Applies-to Doc. No.","Applies-to Doc. Line No.");`
- **record_filter** — IF (TransRcptLine."Item Rcpt. Entry No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776811` — `ItemApplnEntry.SETCURRENTKEY("Outbound Item Entry No.","Item Ledger Entry No.","Cost Application");`
- **record_filter** — IF (TransRcptLine."Item Rcpt. Entry No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776812` — `ItemApplnEntry.SETRANGE("Outbound Item Entry No.",TransRcptLine."Item Rcpt. Entry No.");`
- **record_filter** — IF (TransRcptLine."Item Rcpt. Entry No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776813` — `ItemApplnEntry.SETFILTER("Item Ledger Entry No.",'<>%1',TransRcptLine."Item Rcpt. Entry No.");`
- **record_filter** — IF (TransRcptLine."Item Rcpt. Entry No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776814` — `ItemApplnEntry.SETRANGE("Cost Application",TRUE);`

---

### Codeunit 90.PostItemJnlLine

- Depth: 0
- Call path: Codeunit 90.PostItemJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |
| Table 39 | READ | 1 |
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776226` — `ItemJnlLine."Entry/Exit Point" := "Entry Point";`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776375` — `ReservationEntry3.DELETEALL;`
- **record_write** — IF ("Job No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776384` — `ReservationEntry3.INSERT;`
- **record_write** — IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification)) THEN → IF (ItemJnlLine.Subcontracting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776419` — `TempHandlingSpecification.DELETEALL;`
- **record_write** — IF (PostWhseJnlLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776461` — `TempWhseTrackingSpecification.DELETEALL;`
- **record_filter** — IF ((Type = Type::Item) AND PurchHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776466-2776467` — `TempItemChargeAssgntPurch.SETCURRENTKEY(
            "Applies-to Doc. Type","Applies-to Doc. No.","Applies-to Doc. Line No.");`
- **record_filter** — IF ((Type = Type::Item) AND PurchHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776468` — `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Type","Document Type");`
- **record_filter** — IF ((Type = Type::Item) AND PurchHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776469` — `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. No.","Document No.");`
- **record_filter** — IF ((Type = Type::Item) AND PurchHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776470` — `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Line No.","Line No.");`
- **record_calculation** — IF ((Type = Type::Item) AND PurchHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776475` — `ItemChargePurchLine.CALCFIELDS("Qty. Assigned");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2776487` — `EXIT(ItemJnlLine."Item Shpt. Entry No.");`

---

### Codeunit 90.PostItemJrnlLineJobConsumption

- Depth: 0
- Call path: Codeunit 90.PostItemJrnlLineJobConsumption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 167 | READ | 1 |
| Table 32 | READ | 5 |
| Table 337 | READ | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779934` — `Job.GET("Job No.");`
- **record_filter** — IF (PurchHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779937` — `ItemLedgEntry.RESET;`
- **record_filter** — IF (PurchHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779938` — `ItemLedgEntry.SETRANGE("Document No.",ReturnShptLine."Document No.");`
- **record_filter** — IF (PurchHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779939` — `ItemLedgEntry.SETRANGE("Item No.",ReturnShptLine."No.");`
- **record_filter** — IF (PurchHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779940` — `ItemLedgEntry.SETRANGE("Entry Type",ItemLedgEntry."Entry Type"::"Negative Adjmt.");`
- **record_filter** — IF (PurchHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779941` — `ItemLedgEntry.SETRANGE("Completely Invoiced",FALSE);`
- **record_filter** — IF (QtyToBeReceived <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779952` — `ReservationEntry2.RESET;`
- **record_write** — IF (QtyToBeReceived <> 0) THEN → IF (ReservationEntry3.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779971` — `ReservationEntry2.INSERT;`

---

### Codeunit 90.ReverseAmount

- Depth: 0
- Call path: Codeunit 90.ReverseAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.RevertWarehouseEntry

- Depth: 0
- Call path: Codeunit 90.RevertWarehouseEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (PostJobConsumptionBeforePurch OR (JobNo = '') OR PositiveWhseEntrycreated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780062` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780070` — `EXIT(TRUE);`

---

### Codeunit 90.RoundAmount

- Depth: 0
- Call path: Codeunit 90.RoundAmount
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.RunGenJnlPostLine

- Depth: 0
- Call path: Codeunit 90.RunGenJnlPostLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778203` — `EXIT(GenJnlPostLine.RunWithCheck(GenJnlLine));`

---

### Codeunit 90.SaveInvoiceSpecification

- Depth: 0
- Call path: Codeunit 90.SaveInvoiceSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779022` — `TempInvoicingSpecification.RESET;`
- **record_lookup** — IF (TempInvoicingSpecification.FINDSET) THEN → IF (NOT TempTrackingSpecification.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779029` — `TempTrackingSpecification.GET(TempInvoicingSpecification."Entry No.");`
- **record_write** — IF (TempInvoicingSpecification.FINDSET) THEN → IF (NOT TempTrackingSpecification.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779036` — `TempTrackingSpecification.MODIFY;`
- **record_write** — IF (TempInvoicingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779039` — `TempInvoicingSpecification.DELETEALL;`

---

### Codeunit 90.SaveTempWhseSplitSpec

- Depth: 0
- Call path: Codeunit 90.SaveTempWhseSplitSpec
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779151` — `TempWhseSplitSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779152` — `TempWhseSplitSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779160` — `TempWhseSplitSpecification.INSERT;`

---

### Codeunit 90.SetPostingDate

- Depth: 0
- Call path: Codeunit 90.SetPostingDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.SetWhseRcptHeader

- Depth: 0
- Call path: Codeunit 90.SetWhseRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779215` — `TempWhseRcptHeader.INSERT;`

---

### Codeunit 90.SetWhseShptHeader

- Depth: 0
- Call path: Codeunit 90.SetWhseShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779222` — `TempWhseShptHeader.INSERT;`

---

### Codeunit 90.SortLines

- Depth: 0
- Call path: Codeunit 90.SortLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — IF (GLSetup.OptimGLEntLockForMultiuserEnv) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780044` — `PurchaseLine.SETCURRENTKEY("Document Type","Document No.",Type,"No.")`
- **record_filter** — IF (GLSetup.OptimGLEntLockForMultiuserEnv) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780046` — `PurchaseLine.SETCURRENTKEY("Document Type","Document No.","Line No.");`

---

### Codeunit 90.SumPurchLines

- Depth: 0
- Call path: Codeunit 90.SumPurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.SumPurchLines2

- Depth: 0
- Call path: Codeunit 90.SumPurchLines2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |
| Table 39 | READ | 4 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777819` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777823` — `PurchSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777825` — `OldPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777826` — `OldPurchLine.SETRANGE("Document No.","No.");`
- **record_write** — IF (InsertPurchLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777859` — `NewPurchLine.INSERT;`

---

### Codeunit 90.SumPurchLinesTemp

- Depth: 0
- Call path: Codeunit 90.SumPurchLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.TestDeleteHeader

- Depth: 0
- Call path: Codeunit 90.TestDeleteHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 230 | READ | 1 |
| Table 242 | READ | 1 |
| Table 312 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777880` — `PurchSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777882` — `SourceCodeSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777883` — `SourceCodeSetup.TESTFIELD("Deleted Document");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777884` — `SourceCode.GET(SourceCodeSetup."Deleted Document");`

---

### Codeunit 90.TestGetRcptPPmtAmtToDeduct

- Depth: 0
- Call path: Codeunit 90.TestGetRcptPPmtAmtToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 121 | READ | 1 |
| Table 39 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779829` — `PurchLine2.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779830` — `PurchLine2.SETRANGE("Document No.",PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779831` — `PurchLine2.SETFILTER(Quantity,'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779832` — `PurchLine2.SETFILTER("Qty. to Invoice",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779833` — `PurchLine2.SETFILTER("Receipt No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779834` — `PurchLine2.SETFILTER("Prepmt Amt to Deduct",'<>0');`
- **exit** — IF (PurchLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779836` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779837` — `PurchLine2.SETRANGE("Prepmt Amt to Deduct");`
- **record_lookup** — IF (PurchLine2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779840-2779842` — `REPEAT
          IF PurchRcptLine.GET(PurchLine2."Receipt No.",PurchLine2."Receipt Line No.") THEN BEGIN
            TempPurchLine3 := PurchLine2;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779843` — `TempPurchLine3.INSERT;`
- **record_write** — IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLine."Order Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779853` — `TempTotalPurchLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779858` — `TempTotalPurchLine.MODIFY;`
- **record_lookup** — IF (TempPurchLine3.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779863-2779869` — `REPEAT
          IF TempPurchRcptLine.GET(TempPurchLine3."Receipt No.",TempPurchLine3."Receipt Line No.") THEN BEGIN
            IF PurchLine2.GET(TempPurchLine3."Document Type"::Order,TempPurchRcptLine."Order No.",TempPurchRcptLine."Order Line No.") THEN
              IF TempTotalPurchLine.GET(
                   TempPurchLine3."Document Type"::Order,TempPurchRcptLine."Order No.",TempPurchRcptLine."Order Line No.")
              THEN BEGIN
                MaxAmtToDeduct := PurchLine2."Prepmt. Amt. Inv." - PurchLine2."Prepmt Amt Deducted";`
- **error** — IF (TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779872` — `ERROR(STRSUBSTNO(Text050,PurchLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`
- **error** — IF ((TempTotalPurchLine."Qty. to Invoice" = PurchLine2.Quantity - PurchLine2."Quantity Invoiced") AND
                   (TempTotalPurchLine."Prepmt Amt to Deduct" <> MaxAmtToDeduct)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779877` — `ERROR(STRSUBSTNO(Text051,PurchLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`

---

### Codeunit 90.TransferReservToItemJnlLine

- Depth: 0
- Call path: Codeunit 90.TransferReservToItemJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (QtyToBeShippedBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779172` — `EXIT;`
- **record_filter** — IF (NOT ApplySpecificItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779178` — `TempTrackingSpecification.RESET;`
- **record_filter** — IF (NOT ApplySpecificItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779179` — `TempTrackingSpecification.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- **record_filter** — IF (NOT ApplySpecificItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779180` — `TempTrackingSpecification.SETRANGE("Source Subtype",PurchLine."Document Type");`
- **record_filter** — IF (NOT ApplySpecificItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779181` — `TempTrackingSpecification.SETRANGE("Source ID",PurchLine."Document No.");`
- **record_filter** — IF (NOT ApplySpecificItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779182` — `TempTrackingSpecification.SETRANGE("Source Batch Name",'');`
- **record_filter** — IF (NOT ApplySpecificItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779183` — `TempTrackingSpecification.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — IF (NOT ApplySpecificItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779184` — `TempTrackingSpecification.SETRANGE("Source Ref. No.",PurchLine."Line No.");`
- **record_lookup** — IF (NOT ApplySpecificItemTracking) ELSE → IF (TempTrackingSpecification.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779191` — `TempTrackingSpecification.FINDSET;`
- **error** — IF (NOT ApplySpecificItemTracking) ELSE → IF (TempTrackingSpecification.ISEMPTY) ELSE → IF (TempTrackingSpecification."Quantity (Base)" / QtyToBeShippedBase < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779193` — `ERROR(Text043);`
- **error** — IF (NOT ApplySpecificItemTracking) ELSE → IF (TempTrackingSpecification.ISEMPTY) ELSE → IF (RemainingQuantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779202` — `ERROR(Text044);`

---

### Codeunit 90.UpdateAssocOrder

- Depth: 0
- Call path: Codeunit 90.UpdateAssocOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 36 | READ | 1 |
| Table 37 | READ | 1 |
| Table 36 | WRITE | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777118` — `DropShptPostBuffer.RESET;`
- **exit** — IF (DropShptPostBuffer.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777120` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777121` — `SalesSetup.GET;`
- **record_lookup** — IF (DropShptPostBuffer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777123-2777126` — `REPEAT
          SalesOrderHeader.GET(
            SalesOrderHeader."Document Type"::Order,
            DropShptPostBuffer."Order No.");`
- **record_write** — IF (DropShptPostBuffer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777129` — `SalesOrderHeader.MODIFY;`
- **record_filter** — IF (DropShptPostBuffer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777131` — `DropShptPostBuffer.SETRANGE("Order No.",DropShptPostBuffer."Order No.");`
- **record_lookup** — IF (DropShptPostBuffer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777132-2777135` — `REPEAT
            SalesOrderLine.GET(
              SalesOrderLine."Document Type"::Order,
              DropShptPostBuffer."Order No.",DropShptPostBuffer."Order Line No.");`
- **record_write** — IF (DropShptPostBuffer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777145` — `SalesOrderLine.MODIFY;`
- **record_filter** — IF (DropShptPostBuffer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777147` — `DropShptPostBuffer.SETRANGE("Order No.");`
- **record_write** — IF (DropShptPostBuffer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777149` — `DropShptPostBuffer.DELETEALL;`

---

### Codeunit 90.UpdateBlanketOrderLine

- Depth: 0
- Call path: Codeunit 90.UpdateBlanketOrderLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 2 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::"Credit Memo"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778038` — `EXIT;`
- **record_validation** — IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND
         ((Receive AND (PurchLine."Qty. to Receive" <> 0)) OR
          (Ship AND (PurchLine."Return Qty. to Ship" <> 0)) OR
          (Invoice AND (PurchLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderPurchLine.GET(
             BlanketOrderPurchLine."Document Type"::"Blanket Order",PurchLine."Blanket Order No.",
             PurchLine."Blanket Order Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778048` — `BlanketOrderPurchLine.TESTFIELD(Type,PurchLine.Type);`
- **record_validation** — IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND
         ((Receive AND (PurchLine."Qty. to Receive" <> 0)) OR
          (Ship AND (PurchLine."Return Qty. to Ship" <> 0)) OR
          (Invoice AND (PurchLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderPurchLine.GET(
             BlanketOrderPurchLine."Document Type"::"Blanket Order",PurchLine."Blanket Order No.",
             PurchLine."Blanket Order Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778049` — `BlanketOrderPurchLine.TESTFIELD("No.",PurchLine."No.");`
- **record_validation** — IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND
         ((Receive AND (PurchLine."Qty. to Receive" <> 0)) OR
          (Ship AND (PurchLine."Return Qty. to Ship" <> 0)) OR
          (Invoice AND (PurchLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderPurchLine.GET(
             BlanketOrderPurchLine."Document Type"::"Blanket Order",PurchLine."Blanket Order No.",
             PurchLine."Blanket Order Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778050` — `BlanketOrderPurchLine.TESTFIELD("Buy-from Vendor No.",PurchLine."Buy-from Vendor No.");`
- **record_validation** — IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND
         ((Receive AND (PurchLine."Qty. to Receive" <> 0)) OR
          (Ship AND (PurchLine."Return Qty. to Ship" <> 0)) OR
          (Invoice AND (PurchLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderPurchLine.GET(
             BlanketOrderPurchLine."Document Type"::"Blanket Order",PurchLine."Blanket Order No.",
             PurchLine."Blanket Order Line No.")) THEN → IF (ModifyLine) THEN → IF ((BlanketOrderPurchLine.Quantity *
                BlanketOrderPurchLine."Quantity Received" < 0) OR
               (ABS(BlanketOrderPurchLine.Quantity) <
                ABS(BlanketOrderPurchLine."Quantity Received"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778125-2778129` — `BlanketOrderPurchLine.FIELDERROR(
                "Quantity Received",
                STRSUBSTNO(
                  Text023,
                  BlanketOrderPurchLine.FIELDCAPTION(Quantity)));`
- **record_validation** — IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND
         ((Receive AND (PurchLine."Qty. to Receive" <> 0)) OR
          (Ship AND (PurchLine."Return Qty. to Ship" <> 0)) OR
          (Invoice AND (PurchLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderPurchLine.GET(
             BlanketOrderPurchLine."Document Type"::"Blanket Order",PurchLine."Blanket Order No.",
             PurchLine."Blanket Order Line No.")) THEN → IF (ModifyLine) THEN → IF ((BlanketOrderPurchLine."Quantity (Base)" *
                BlanketOrderPurchLine."Qty. Received (Base)" < 0) OR
               (ABS(BlanketOrderPurchLine."Quantity (Base)") <
                ABS(BlanketOrderPurchLine."Qty. Received (Base)"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778136-2778140` — `BlanketOrderPurchLine.FIELDERROR(
                "Qty. Received (Base)",
                STRSUBSTNO(
                  Text023,
                  BlanketOrderPurchLine.FIELDCAPTION("Quantity Received")));`
- **record_calculation** — IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND
         ((Receive AND (PurchLine."Qty. to Receive" <> 0)) OR
          (Ship AND (PurchLine."Return Qty. to Ship" <> 0)) OR
          (Invoice AND (PurchLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderPurchLine.GET(
             BlanketOrderPurchLine."Document Type"::"Blanket Order",PurchLine."Blanket Order No.",
             PurchLine."Blanket Order Line No.")) THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778142` — `BlanketOrderPurchLine.CALCFIELDS("Reserved Qty. (Base)");`
- **record_validation** — IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND
         ((Receive AND (PurchLine."Qty. to Receive" <> 0)) OR
          (Ship AND (PurchLine."Return Qty. to Ship" <> 0)) OR
          (Invoice AND (PurchLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderPurchLine.GET(
             BlanketOrderPurchLine."Document Type"::"Blanket Order",PurchLine."Blanket Order No.",
             PurchLine."Blanket Order Line No.")) THEN → IF (ModifyLine) THEN → IF (ABS(BlanketOrderPurchLine."Outstanding Qty. (Base)") <
               ABS(BlanketOrderPurchLine."Reserved Qty. (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778146-2778147` — `BlanketOrderPurchLine.FIELDERROR(
                "Reserved Qty. (Base)",Text024);`
- **record_write** — IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND
         ((Receive AND (PurchLine."Qty. to Receive" <> 0)) OR
          (Ship AND (PurchLine."Return Qty. to Ship" <> 0)) OR
          (Invoice AND (PurchLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderPurchLine.GET(
             BlanketOrderPurchLine."Document Type"::"Blanket Order",PurchLine."Blanket Order No.",
             PurchLine."Blanket Order Line No.")) THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778158` — `BlanketOrderPurchLine.MODIFY;`

---

### Codeunit 90.UpdateIncomingDocument

- Depth: 0
- Call path: Codeunit 90.UpdateIncomingDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.UpdateInvoicedQtyOnPurchRcptLine

- Depth: 0
- Call path: Codeunit 90.UpdateInvoicedQtyOnPurchRcptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.UpdateItemChargeAssgnt

- Depth: 0
- Call path: Codeunit 90.UpdateItemChargeAssgnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5805 | READ | 1 |
| Table 5805 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778309-2778310` — `REPEAT
            ItemChargeAssgntPurch.GET("Document Type","Document No.","Document Line No.","Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778315` — `ItemChargeAssgntPurch.MODIFY;`

---

### Codeunit 90.UpdatePrepmtAmountInvBuf

- Depth: 0
- Call path: Codeunit 90.UpdatePrepmtAmountInvBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.UpdatePrepmtPurchLineWithRounding

- Depth: 0
- Call path: Codeunit 90.UpdatePrepmtPurchLineWithRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.UpdatePurchaseHeader

- Depth: 0
- Call path: Codeunit 90.UpdatePurchaseHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 122 | WRITE | 1 |
| Table 124 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — CASE (GenJnlLineDocType) = GenJnlLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778170` — `PurchInvHeader.MODIFY;`
- **record_write** — CASE (GenJnlLineDocType) = GenJnlLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778176` — `PurchCrMemoHeader.MODIFY;`

---

### Codeunit 90.UpdatePurchChargeAssgntLines

- Depth: 0
- Call path: Codeunit 90.UpdatePurchChargeAssgntLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5805 | READ | 17 |
| Table 5805 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778386` — `ItemChargeAssgntPurch.SETRANGE("Document Type",PurchOrderLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778387` — `ItemChargeAssgntPurch.SETRANGE("Document No.",PurchOrderLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778388` — `ItemChargeAssgntPurch.SETRANGE("Document Line No.",PurchOrderLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778389` — `ItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Type",ApplToDocType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778390` — `ItemChargeAssgntPurch.SETRANGE("Applies-to Doc. No.",ApplToDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778391` — `ItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Line No.",ApplToDocLineNo);`
- **record_write** — IF (ItemChargeAssgntPurch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778397` — `ItemChargeAssgntPurch.MODIFY;`
- **record_filter** — IF (ItemChargeAssgntPurch.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778399` — `ItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Type");`
- **record_filter** — IF (ItemChargeAssgntPurch.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778400` — `ItemChargeAssgntPurch.SETRANGE("Applies-to Doc. No.");`
- **record_filter** — IF (ItemChargeAssgntPurch.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778401` — `ItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Line No.");`
- **record_calculation** — IF (ItemChargeAssgntPurch.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778402` — `ItemChargeAssgntPurch.CALCSUMS("Qty. to Assign");`
- **record_filter** — IF (ItemChargeAssgntPurch.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778404` — `TempItemChargeAssgntPurch2.SETRANGE("Document Type",TempItemChargeAssgntPurch."Document Type");`
- **record_filter** — IF (ItemChargeAssgntPurch.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778405` — `TempItemChargeAssgntPurch2.SETRANGE("Document No.",TempItemChargeAssgntPurch."Document No.");`
- **record_filter** — IF (ItemChargeAssgntPurch.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778406` — `TempItemChargeAssgntPurch2.SETRANGE("Document Line No.",TempItemChargeAssgntPurch."Document Line No.");`
- **record_calculation** — IF (ItemChargeAssgntPurch.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778407` — `TempItemChargeAssgntPurch2.CALCSUMS("Qty. to Assign");`
- **record_write** — IF (ItemChargeAssgntPurch.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778420` — `ItemChargeAssgntPurch.MODIFY;`

---

### Codeunit 90.UpdatePurchLineDimSetIDFromAppliedEntry

- Depth: 0
- Call path: Codeunit 90.UpdatePurchLineDimSetIDFromAppliedEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780319-2780321` — `WITH PurchLineToPost DO BEGIN
        IF "Appl.-to Item Entry" <> 0 THEN BEGIN
          ItemLedgEntry.GET("Appl.-to Item Entry");`

---

### Codeunit 90.UpdatePurchOrderChargeAssgnt

- Depth: 0
- Call path: Codeunit 90.UpdatePurchOrderChargeAssgnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 121 | READ | 1 |
| Table 39 | READ | 3 |
| Table 6651 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778328` — `TempItemChargeAssgntPurch.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778329` — `TempItemChargeAssgntPurch.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778330` — `TempItemChargeAssgntPurch.SETRANGE("Document Line No.","Line No.");`
- **record_lookup** — IF (TempItemChargeAssgntPurch.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778333-2778338` — `REPEAT
            IF TempItemChargeAssgntPurch."Applies-to Doc. Type" = "Document Type" THEN BEGIN
              PurchOrderInvLine2.GET(
                TempItemChargeAssgntPurch."Applies-to Doc. Type",
                TempItemChargeAssgntPurch."Applies-to Doc. No.",
                TempItemChargeAssgntPurch."Applies-to Doc. Line No.");`
- **error** — IF (((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::Order) AND
                  (PurchOrderInvLine2."Receipt No." = "Receipt No.")) OR
                 ((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::"Return Order") AND
                  (PurchOrderInvLine2."Return Shipment No." = "Return Shipment No."))) THEN → IF (PurchLine."Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) THEN → IF (NOT
                     PurchRcptLine.GET(PurchOrderInvLine2."Receipt No.",PurchOrderInvLine2."Receipt Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778348` — `ERROR(Text014);`
- **record_lookup** — IF (((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::Order) AND
                  (PurchOrderInvLine2."Receipt No." = "Receipt No.")) OR
                 ((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::"Return Order") AND
                  (PurchOrderInvLine2."Return Shipment No." = "Return Shipment No."))) THEN → IF (PurchLine."Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778349-2778351` — `PurchOrderLine2.GET(
                    PurchOrderLine2."Document Type"::Order,
                    PurchRcptLine."Order No.",PurchRcptLine."Order Line No.");`
- **error** — IF (((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::Order) AND
                  (PurchOrderInvLine2."Receipt No." = "Receipt No.")) OR
                 ((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::"Return Order") AND
                  (PurchOrderInvLine2."Return Shipment No." = "Return Shipment No."))) THEN → IF (PurchLine."Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) ELSE → IF (NOT
                     ReturnShptLine.GET(PurchOrderInvLine2."Return Shipment No.",PurchOrderInvLine2."Return Shipment Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778356` — `ERROR(Text040);`
- **record_lookup** — IF (((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::Order) AND
                  (PurchOrderInvLine2."Receipt No." = "Receipt No.")) OR
                 ((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::"Return Order") AND
                  (PurchOrderInvLine2."Return Shipment No." = "Return Shipment No."))) THEN → IF (PurchLine."Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778357-2778359` — `PurchOrderLine2.GET(
                    PurchOrderLine2."Document Type"::"Return Order",
                    ReturnShptLine."Return Order No.",ReturnShptLine."Return Order Line No.");`

---

### Codeunit 90.UpdateQtyPerUnitOfMeasure

- Depth: 0
- Call path: Codeunit 90.UpdateQtyPerUnitOfMeasure
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

---

### Codeunit 90.UpdateQtyToBeInvoiced

- Depth: 0
- Call path: Codeunit 90.UpdateQtyToBeInvoiced
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — IF (PurchLine."Qty. to Invoice" * PurchRcptLine.Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2780160` — `PurchLine.FIELDERROR("Qty. to Invoice",Text012);`

---

### Codeunit 90.UpdateRemainingQtyToBeInvoiced

- Depth: 0
- Call path: Codeunit 90.UpdateRemainingQtyToBeInvoiced
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.UpdInvPostingBuffer

- Depth: 0
- Call path: Codeunit 90.UpdInvPostingBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.WhseHandlingRequired

- Depth: 0
- Call path: Codeunit 90.WhseHandlingRequired
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((PurchLine.Type = PurchLine.Type::Item) AND
         (NOT PurchLine."Drop Shipment")) THEN → IF (PurchLine."Location Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778806` — `WhseSetup.GET;`
- **exit** — IF ((PurchLine.Type = PurchLine.Type::Item) AND
         (NOT PurchLine."Drop Shipment")) THEN → IF (PurchLine."Location Code" = '') THEN → IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778808` — `EXIT(WhseSetup."Require Pick");`
- **exit** — IF ((PurchLine.Type = PurchLine.Type::Item) AND
         (NOT PurchLine."Drop Shipment")) THEN → IF (PurchLine."Location Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778810` — `EXIT(WhseSetup."Require Receive");`
- **exit** — IF ((PurchLine.Type = PurchLine.Type::Item) AND
         (NOT PurchLine."Drop Shipment")) THEN → IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778815` — `EXIT(Location."Require Pick");`
- **exit** — IF ((PurchLine.Type = PurchLine.Type::Item) AND
         (NOT PurchLine."Drop Shipment")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778817` — `EXIT(Location."Require Receive");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2778820` — `EXIT(FALSE);`

---

### Codeunit 22.CollectTrackingSpecification

- Depth: 1
- Call path: Codeunit 90.PostAssocItemJnlLine → Codeunit 22.CollectTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 22.CollectValueEntryRelation

- Depth: 1
- Call path: Codeunit 90.InsertInvoiceOrCrMemoLine → Codeunit 22.CollectValueEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 378.PrepmtGetAnyExtText

- Depth: 1
- Call path: Codeunit 90.CreatePrepmtLines → Codeunit 378.PrepmtGetAnyExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 279 | READ | 6 |
| Table 113 | REF | 1 |
| Table 115 | REF | 1 |
| Table 123 | REF | 1 |
| Table 125 | REF | 1 |
| Table 280 | WRITE | 2 |

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 408.CheckDimIDComb

- Depth: 1
- Call path: Codeunit 90.CheckDimComb → Codeunit 408.CheckDimIDComb
- Object origin: MODIFIED_STANDARD
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |
| Table 360 | REF | 1 |

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 408.CheckDimValuePosting

- Depth: 1
- Call path: Codeunit 90.CheckDimValuePosting → Codeunit 408.CheckDimValuePosting
- Object origin: CHANGED
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 5 |
| Table 480 | READ | 7 |

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 408.GetDimCombErr

- Depth: 1
- Call path: Codeunit 90.CheckDimComb → Codeunit 408.GetDimCombErr
- Object origin: MODIFIED_STANDARD
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 408.GetDimValuePostingErr

- Depth: 1
- Call path: Codeunit 90.CheckDimValuePosting → Codeunit 408.GetDimValuePostingErr
- Object origin: MODIFIED_STANDARD
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 408.TypeToTableID3

- Depth: 1
- Call path: Codeunit 90.CheckDimValuePosting → Codeunit 408.TypeToTableID3
- Object origin: MODIFIED_STANDARD
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | REF | 1 |
| Table 156 | REF | 1 |
| Table 27 | REF | 1 |
| Table 5600 | REF | 1 |
| Table 5800 | REF | 1 |

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 444.GetCorrBalAccNo

- Depth: 1
- Call path: Codeunit 90.InsertPrepmtAdjInvPostingBuf → Codeunit 444.GetCorrBalAccNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 444.GetInvRoundingAccNo

- Depth: 1
- Call path: Codeunit 90.InsertPrepmtAdjInvPostingBuf → Codeunit 444.GetInvRoundingAccNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 93 | READ | 1 |

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 5063.ArchPurchDocumentNoConfirm

- Depth: 1
- Call path: Codeunit 90.ArchiveUnpostedOrder → Codeunit 5063.ArchPurchDocumentNoConfirm
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 1
- Call path: Codeunit 90.CalcBaseQty → Codeunit 5402.GetQtyPerUnitOfMeasure
- Object origin: STANDARD_UNCHANGED
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 5775.GetSourceDocument

- Depth: 1
- Call path: Codeunit 90.CreateWhseJnlLine → Codeunit 5775.GetSourceDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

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

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 5777.WhseLinesExist

- Depth: 1
- Call path: Codeunit 90.CheckWarehouse → Codeunit 5777.WhseLinesExist
- Object origin: MODIFIED_STANDARD
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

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

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 6500.GetItemTrackingSettings

- Depth: 1
- Call path: Codeunit 90.CheckTrackingSpecification → Codeunit 6500.GetItemTrackingSettings
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6502 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (ItemTrackingCode.Code = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923113` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923115` — `ItemTrackingCode.GET(ItemTrackingCode.Code);`

---

### Codeunit 7302.CheckAdjmtBin

- Depth: 1
- Call path: Codeunit 90.CreateWhseJnlLine → Codeunit 7302.CheckAdjmtBin
- Object origin: MODIFIED_STANDARD
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 7302.CreateWhseJnlLine

- Depth: 1
- Call path: Codeunit 90.CreateWhseJnlLine → Codeunit 7302.CreateWhseJnlLine
- Object origin: CHANGED
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 83 | REF | 1 |

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 99000830.SignFactor

- Depth: 1
- Call path: Codeunit 90.CheckTrackingSpecification → Codeunit 99000830.SignFactor
- Object origin: STANDARD_UNCHANGED
- Source resolution: missing
- Condition analysis: source_unavailable
- Effects inventoried: 0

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

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Codeunit 99000834.UpdateItemTrackingAfterPosting

- Depth: 1
- Call path: Codeunit 90.InsertTrackingSpecification → Codeunit 99000834.UpdateItemTrackingAfterPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 5 |
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006423` — `ReservEntry.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006424` — `ReservEntry.SETRANGE("Source Subtype",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006425` — `ReservEntry.SETRANGE("Source ID",PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006426` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006427` — `ReservEntry.SETRANGE("Source Prod. Order Line",0);`

---

### Table 123.RowID1

- Depth: 1
- Call path: Codeunit 90.InsertInvoiceOrCrMemoLine → Table 123.RowID1
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 123 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:44827-44828` — `EXIT(ItemTrackingMgt.ComposeRowID(DATABASE::"Purch. Inv. Line",
          0,"Document No.",'',0,"Line No."));`

---

### Table 125.RowID1

- Depth: 1
- Call path: Codeunit 90.InsertInvoiceOrCrMemoLine → Table 125.RowID1
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 125 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:45688-45689` — `EXIT(ItemTrackingMgt.ComposeRowID(DATABASE::"Purch. Cr. Memo Line",
          0,"Document No.",'',0,"Line No."));`

---

### Table 14.GetLocationSetup

- Depth: 1
- Call path: Codeunit 90.GetLocation → Table 14.GetLocationSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1671` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1680` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1684` — `EXIT(TRUE);`

---

### Table 330.ExchangeAmtFCYToLCY

- Depth: 1
- Call path: Codeunit 90.DividePrepmtAmountLCY → Table 330.ExchangeAmtFCYToLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69830` — `EXIT(Amount);`
- **exit** — IF ("Relational Currency Code" = '') ELSE → CASE (FixExchangeRateAmt) = "Fix Exchange Rate Amount"::Both → CASE ("Fix Exchange Rate Amount") = "Fix Exchange Rate Amount"::Both (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69884` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69891` — `EXIT(Amount);`

---

### Table 336.InitQtyToShip

- Depth: 1
- Call path: Codeunit 90.InsertTrackingSpecification → Table 336.InitQtyToShip
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.InitRoundingPrecision

- Depth: 1
- Call path: Codeunit 90.GetCurrency → Table 4.InitRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:386` — `GLSetup.GET;`

---

### Table 4.InvoiceRoundingDirection

- Depth: 1
- Call path: Codeunit 90.InvoiceRounding → Table 4.InvoiceRoundingDirection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE ("Invoice Rounding Type") = "Invoice Rounding Type"::Nearest (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:427` — `EXIT('=');`
- **exit** — CASE ("Invoice Rounding Type") = "Invoice Rounding Type"::Up (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:429` — `EXIT('>');`
- **exit** — CASE ("Invoice Rounding Type") = "Invoice Rounding Type"::Down (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:431` — `EXIT('<');`

---

### Table 6507.TransferFieldsPurchRcptLine

- Depth: 1
- Call path: Codeunit 90.InsertRcptEntryRelation → Table 6507.TransferFieldsPurchRcptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 121 | REF | 1 |

---

### Table 6507.TransferFieldsReturnShptLine

- Depth: 1
- Call path: Codeunit 90.InsertReturnEntryRelation → Table 6507.TransferFieldsReturnShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6651 | REF | 1 |

---

### Table 780.InitFromPurchase

- Depth: 1
- Call path: Codeunit 90.CheckCertificateOfSupplyStatus → Table 780.InitFromPurchase
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 780.InitFromSales

- Depth: 1
- Call path: Codeunit 90.CheckSalesCertificateOfSupplyStatus → Table 780.InitFromSales
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 780.SetRequired

- Depth: 1
- Call path: Codeunit 90.CheckCertificateOfSupplyStatus → Table 780.SetRequired
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 98.OptimGLEntLockForMultiuserEnv

- Depth: 1
- Call path: Codeunit 90.LockTables → Table 98.OptimGLEntLockForMultiuserEnv
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 313 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ("Use Legacy G/L Entry Locking") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:39660` — `EXIT(FALSE);`
- **exit** — IF (InventorySetup.GET) THEN → IF (InventorySetup."Automatic Cost Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:39664` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:39666` — `EXIT(TRUE);`

---

## 4. Condition-to-data lineage

### Codeunit 90.AdjustFinalInvWith100PctPrepmt

IF condition: FINDSET(TRUE)
- Source: AllObjects.txt:2779673
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Order
- Source: AllObjects.txt:2779677
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE)) = True
  - Incoming path 2: IF (FINDSET(TRUE)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DiffToLineDiscAmt <> 0
- Source: AllObjects.txt:2779679
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - DiffToLineDiscAmt := DiffToLineDiscAmt * Quantity / "Qty. to Invoice" (source line 2779678)
      - Depends on DiffToLineDiscAmt assigned DiffToLineDiscAmt * Quantity / "Qty. to Invoice" at line 2779678
      - Upstream Quantity has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE)) = False -> IF ("Document Type" = "Document Type"::Order) = True
    - DiffToLineDiscAmt := DiffToLineDiscAmt * Quantity / "Qty. to Invoice" (source line 2779678)
      - Depends on DiffToLineDiscAmt assigned DiffToLineDiscAmt * Quantity / "Qty. to Invoice" at line 2779678
      - Upstream Quantity has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Order) = False
    - Unresolved incoming values: DiffToLineDiscAmt
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.AdjustInvLineWith100PctPrepmt

IF condition: PurchInvoiceLine."Prepayment %" = 100
- Source: AllObjects.txt:2779888
- Table field references:
  - PurchInvoiceLine -> Table 39 (Purchase Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchInvoiceLine."Prepayment %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTotalPurchLine."Qty. to Invoice" = PurchOrderLine.Quantity - PurchOrderLine."Quantity Invoiced"
- Source: AllObjects.txt:2779891
- Table field references:
  - TempTotalPurchLine -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
  - PurchOrderLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - PurchOrderLine -> Table 39 (Purchase Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchInvoiceLine."Prepayment %" = 100) = True
    - Unresolved incoming values: TempTotalPurchLine."Qty. to Invoice", PurchOrderLine.Quantity, PurchOrderLine."Quantity Invoiced"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DiffAmtToDeduct <> 0
- Source: AllObjects.txt:2779894
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchInvoiceLine."Prepayment %" = 100) = True -> IF (TempTotalPurchLine."Qty. to Invoice" = PurchOrderLine.Quantity - PurchOrderLine."Quantity Invoiced") = True
    - DiffAmtToDeduct := PurchOrderLine."Prepmt. Amt. Inv." - PurchOrderLine."Prepmt Amt Deducted" - TempTotalPurchLine."Prepmt Amt to Deduct" (source line 2779892)
      - Upstream PurchOrderLine."Prepmt. Amt. Inv." has no tracked assignment on this path
      - Upstream PurchOrderLine."Prepmt Amt Deducted" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.AdjustPrepmtAmountLCY

IF condition: PrepmtPurchLine."Prepayment Line"
- Source: AllObjects.txt:2779480
- Table field references:
  - PrepmtPurchLine -> Table 39 (Purchase Line).Prepayment Line [Field 123, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PrepmtPurchLine."Prepayment Line"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET(TRUE)
- Source: AllObjects.txt:2779487
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtPurchLine."Prepayment Line") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Invoice
- Source: AllObjects.txt:2779492
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtPurchLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Qty. to Invoice" <> "Qty. to Invoice"
- Source: AllObjects.txt:2779497
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtPurchLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True
    - PurchLine."Qty. to Invoice" := PurchInvoiceLine."Qty. to Invoice" (source line 2779495)
      - Upstream PurchInvoiceLine."Qty. to Invoice" has no tracked assignment on this path
  - Incoming path 2: IF (PrepmtPurchLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = False
    - Unresolved incoming values: PurchLine."Qty. to Invoice"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepayment %" <> 100) OR IsFinalInvoice
- Source: AllObjects.txt:2779505
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtPurchLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (PurchLine."Qty. to Invoice" <> "Qty. to Invoice") = True
    - Unresolved incoming values: IsFinalInvoice
  - Incoming path 2: IF (PrepmtPurchLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = False -> IF (PurchLine."Qty. to Invoice" <> "Qty. to Invoice") = True
    - Unresolved incoming values: IsFinalInvoice
  - Incoming path 3: IF (PrepmtPurchLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (PurchLine."Qty. to Invoice" <> "Qty. to Invoice") = False
    - Unresolved incoming values: IsFinalInvoice
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: AllObjects.txt:2779509
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtPurchLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (PurchLine."Qty. to Invoice" <> "Qty. to Invoice") = True -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (PrepmtPurchLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = False -> IF (PurchLine."Qty. to Invoice" <> "Qty. to Invoice") = True -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: IF (PrepmtPurchLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (PurchLine."Qty. to Invoice" <> "Qty. to Invoice") = False -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Prepayment %" <> 100) OR IsFinalInvoice) AND (DeductionFactor = 1)
- Source: AllObjects.txt:2779510
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtPurchLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (PurchLine."Qty. to Invoice" <> "Qty. to Invoice") = True -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: IsFinalInvoice, DeductionFactor
  - Incoming path 2: IF (PrepmtPurchLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = False -> IF (PurchLine."Qty. to Invoice" <> "Qty. to Invoice") = True -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: IsFinalInvoice, DeductionFactor
  - Incoming path 3: IF (PrepmtPurchLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (PurchLine."Qty. to Invoice" <> "Qty. to Invoice") = False -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: IsFinalInvoice, DeductionFactor
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" <> "VAT Calculation Type"::"Full VAT"
- Source: AllObjects.txt:2779515
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (PurchLine."Qty. to Invoice" <> "Qty. to Invoice") = True -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((("Prepayment %" <> 100) OR IsFinalInvoice) AND (DeductionFactor = 1)) = True
  - Incoming path 2: IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = False -> IF (PurchLine."Qty. to Invoice" <> "Qty. to Invoice") = True -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((("Prepayment %" <> 100) OR IsFinalInvoice) AND (DeductionFactor = 1)) = True
  - Incoming path 3: IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (PurchLine."Qty. to Invoice" <> "Qty. to Invoice") = False -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((("Prepayment %" <> 100) OR IsFinalInvoice) AND (DeductionFactor = 1)) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.ArchiveUnpostedOrder

IF condition: NOT PurchSetup."Archive Quotes and Orders"
- Source: AllObjects.txt:2779909
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Archive Quotes and Orders [Field 37, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Archive Quotes and Orders"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (PurchHeader."Document Type" IN [PurchHeader."Document Type"::Order,PurchHeader."Document Type"::"Return Order"])
- Source: AllObjects.txt:2779911
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchSetup."Archive Quotes and Orders") = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 2: IF (NOT PurchSetup."Archive Quotes and Orders") = False
    - Unresolved incoming values: PurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" = PurchHeader."Document Type"::Order
- Source: AllObjects.txt:2779917
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchSetup."Archive Quotes and Orders") = True -> IF (NOT (PurchHeader."Document Type" IN [PurchHeader."Document Type"::Order,PurchHeader."Document Type"…) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 2: IF (NOT PurchSetup."Archive Quotes and Orders") = False -> IF (NOT (PurchHeader."Document Type" IN [PurchHeader."Document Type"::Order,PurchHeader."Document Type"…) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 3: IF (NOT PurchSetup."Archive Quotes and Orders") = True -> IF (NOT (PurchHeader."Document Type" IN [PurchHeader."Document Type"::Order,PurchHeader."Document Type"…) = False
    - Unresolved incoming values: PurchHeader."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchLine.ISEMPTY
- Source: AllObjects.txt:2779921
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchSetup."Archive Quotes and Orders") = True -> IF (NOT (PurchHeader."Document Type" IN [PurchHeader."Document Type"::Order,PurchHeader."Document Type"…) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True
    - Unresolved incoming values: PurchLine.ISEMPTY
  - Incoming path 2: IF (NOT PurchSetup."Archive Quotes and Orders") = False -> IF (NOT (PurchHeader."Document Type" IN [PurchHeader."Document Type"::Order,PurchHeader."Document Type"…) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True
    - Unresolved incoming values: PurchLine.ISEMPTY
  - Incoming path 3: IF (NOT PurchSetup."Archive Quotes and Orders") = True -> IF (NOT (PurchHeader."Document Type" IN [PurchHeader."Document Type"::Order,PurchHeader."Document Type"…) = False -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True
    - Unresolved incoming values: PurchLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CalcQtyToInvoice

IF condition: ABS(QtyToHandle) > ABS(QtyToInvoice)
- Source: AllObjects.txt:2778685
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToHandle, QtyToInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CheckCertificateOfSupplyStatus

IF condition: ReturnShptLine.Quantity <> 0
- Source: AllObjects.txt:2780334
- Table field references:
  - ReturnShptLine -> Table 6651 (Return Shipment Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReturnShptLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup.GET(ReturnShptHeader."VAT Bus. Posting Group",ReturnShptLine."VAT Prod. Posting Group") AND            VATPostingSetup."Certificate of Supply Required"
- Source: AllObjects.txt:2780335
- Table field references:
  - ReturnShptHeader -> Table 6650 (Return Shipment Header).VAT Bus. Posting Group [Field 116, Code10]
  - ReturnShptLine -> Table 6651 (Return Shipment Line).VAT Prod. Posting Group [Field 90, Code10]
  - VATPostingSetup -> Table 325 (VAT Posting Setup).Certificate of Supply Required [Field 16, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReturnShptLine.Quantity <> 0) = True
    - Unresolved incoming values: ReturnShptHeader."VAT Bus. Posting Group", ReturnShptLine."VAT Prod. Posting Group", VATPostingSetup."Certificate of Supply Required"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CheckDim

IF condition: PurchLine2.FINDSET
- Source: AllObjects.txt:2778217
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CheckDimComb

IF condition: PurchLine."Line No." = 0
- Source: AllObjects.txt:2778231
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID")
- Source: AllObjects.txt:2778232
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." = 0) = True
    - Unresolved incoming values: PurchHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Line No." <> 0
- Source: AllObjects.txt:2778237
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID")) = True
    - Unresolved incoming values: PurchLine."Line No."
  - Incoming path 2: IF (PurchLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID")) = False
    - Unresolved incoming values: PurchLine."Line No."
  - Incoming path 3: IF (PurchLine."Line No." = 0) = False
    - Unresolved incoming values: PurchLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb(PurchLine."Dimension Set ID")
- Source: AllObjects.txt:2778238
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID")) = True -> IF (PurchLine."Line No." <> 0) = True
    - Unresolved incoming values: PurchLine."Dimension Set ID"
  - Incoming path 2: IF (PurchLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID")) = False -> IF (PurchLine."Line No." <> 0) = True
    - Unresolved incoming values: PurchLine."Dimension Set ID"
  - Incoming path 3: IF (PurchLine."Line No." = 0) = False -> IF (PurchLine."Line No." <> 0) = True
    - Unresolved incoming values: PurchLine."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CheckDimValuePosting

IF condition: PurchLine2."Line No." = 0
- Source: AllObjects.txt:2778249
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine2."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchHeader."Dimension Set ID")
- Source: AllObjects.txt:2778258
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2."Line No." = 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, PurchHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchLine2."Dimension Set ID")
- Source: AllObjects.txt:2778269
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2."Line No." = 0) = False
    - Unresolved incoming values: TableIDArr, NumberArr, PurchLine2."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CheckGudangWMS

IF condition: "Document Type" = "Document Type"::Order
- Source: AllObjects.txt:2780393
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (UPPERCASE(USERID) = 'DATASCRIP\ARI_FERDIAN')
- Source: AllObjects.txt:2780397
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: USERID
  - Incoming path 2: IF ("Document Type" = "Document Type"::Order) = False
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CheckItemReservDisruption

IF condition: Nonstock OR            "Special Order" OR            "Drop Shipment" OR            IsServiceItem OR            TempSKU.GET("Location Code","No.","Variant Code")
- Source: AllObjects.txt:2780226
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Nonstock, IsServiceItem
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Reserved Qty. on Inventory" > 0) AND            (AvailableQty < "Return Qty. to Ship (Base)") AND            (Item."Reserved Qty. on Inventory" > ABS("Reserved Qty. (Base)"))
- Source: AllObjects.txt:2780241
- Table field references:
  - Item -> Table 27 (Item).Reserved Qty. on Inventory [Field 101, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Nonstock OR            "Special Order" OR            "Drop Shipment" OR            IsServiceItem OR…) = True
    - AvailableQty := Item."Net Change" - (Item."Reserved Qty. on Inventory" - "Reserved Qty. (Base)") (source line 2780239)
      - Upstream Item."Net Change" has no tracked assignment on this path
      - Upstream Item."Reserved Qty. on Inventory" has no tracked assignment on this path
    - Unresolved incoming values: Item."Reserved Qty. on Inventory"
  - Incoming path 2: IF (Nonstock OR            "Special Order" OR            "Drop Shipment" OR            IsServiceItem OR…) = False
    - AvailableQty := Item."Net Change" - (Item."Reserved Qty. on Inventory" - "Reserved Qty. (Base)") (source line 2780239)
      - Upstream Item."Net Change" has no tracked assignment on this path
      - Upstream Item."Reserved Qty. on Inventory" has no tracked assignment on this path
    - Unresolved incoming values: Item."Reserved Qty. on Inventory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(                Text061Qst,FALSE,FIELDCAPTION("No."),Item."No.",FIELDCAPTION("Location Code"),                "Location Code",FIELDCAPTION("Variant Code"),"Variant Code")
- Source: AllObjects.txt:2780246
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Nonstock OR            "Special Order" OR            "Drop Shipment" OR            IsServiceItem OR…) = True -> IF ((Item."Reserved Qty. on Inventory" > 0) AND            (AvailableQty < "Return Qty. to Ship (Base)"…) = True
    - Unresolved incoming values: Text061Qst
  - Incoming path 2: IF (Nonstock OR            "Special Order" OR            "Drop Shipment" OR            IsServiceItem OR…) = False -> IF ((Item."Reserved Qty. on Inventory" > 0) AND            (AvailableQty < "Return Qty. to Ship (Base)"…) = True
    - Unresolved incoming values: Text061Qst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CheckSalesCertificateOfSupplyStatus

IF condition: SalesShptLine.Quantity <> 0
- Source: AllObjects.txt:2780348
- Table field references:
  - SalesShptLine -> Table 111 (Sales Shipment Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesShptLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup.GET(SalesShptHeader."VAT Bus. Posting Group",SalesShptLine."VAT Prod. Posting Group") AND            VATPostingSetup."Certificate of Supply Required"
- Source: AllObjects.txt:2780349
- Table field references:
  - SalesShptHeader -> Table 110 (Sales Shipment Header).VAT Bus. Posting Group [Field 116, Code10]
  - SalesShptLine -> Table 111 (Sales Shipment Line).VAT Prod. Posting Group [Field 90, Code10]
  - VATPostingSetup -> Table 325 (VAT Posting Setup).Certificate of Supply Required [Field 16, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptLine.Quantity <> 0) = True
    - Unresolved incoming values: SalesShptHeader."VAT Bus. Posting Group", SalesShptLine."VAT Prod. Posting Group", VATPostingSetup."Certificate of Supply Required"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CheckTrackingSpecification

IF condition: PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document Type"::"Return Order"] = FALSE
- Source: AllObjects.txt:2778912
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader.Receive
- Source: AllObjects.txt:2778921
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Receive [Field 57, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = True
    - Unresolved incoming values: PurchHeader.Receive
  - Incoming path 2: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = False
    - Unresolved incoming values: PurchHeader.Receive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLineToCheck.FINDSET
- Source: AllObjects.txt:2778929
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = True -> IF (PurchHeader.Receive) = True
    - Unresolved incoming values: PurchLineToCheck.FINDSET
  - Incoming path 2: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = False -> IF (PurchHeader.Receive) = True
    - Unresolved incoming values: PurchLineToCheck.FINDSET
  - Incoming path 3: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = True -> IF (PurchHeader.Receive) = False
    - Unresolved incoming values: PurchLineToCheck.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2778936
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = True -> IF (PurchHeader.Receive) = True -> IF (PurchLineToCheck.FINDSET) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = False -> IF (PurchHeader.Receive) = True -> IF (PurchLineToCheck.FINDSET) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 3: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = True -> IF (PurchHeader.Receive) = False -> IF (PurchLineToCheck.FINDSET) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckPurchLine
- Source: AllObjects.txt:2778947
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = True -> IF (PurchHeader.Receive) = True -> IF (PurchLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True
    - CheckPurchLine := (SNRequired = FALSE) AND (LotRequired = FALSE) (source line 2778946)
      - Upstream SNRequired has no tracked assignment on this path
      - Upstream LotRequired has no tracked assignment on this path
  - Incoming path 2: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = False -> IF (PurchHeader.Receive) = True -> IF (PurchLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True
    - CheckPurchLine := (SNRequired = FALSE) AND (LotRequired = FALSE) (source line 2778946)
      - Upstream SNRequired has no tracked assignment on this path
      - Upstream LotRequired has no tracked assignment on this path
  - Incoming path 3: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = True -> IF (PurchHeader.Receive) = False -> IF (PurchLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True
    - CheckPurchLine := (SNRequired = FALSE) AND (LotRequired = FALSE) (source line 2778946)
      - Upstream SNRequired has no tracked assignment on this path
      - Upstream LotRequired has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckPurchLine
- Source: AllObjects.txt:2778954
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = True -> IF (PurchHeader.Receive) = True -> IF (PurchLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckPurchLine) = True
    - CheckPurchLine := GetTrackingQuantities(PurchLineToCheck,0,TrackingQtyToHandle) (source line 2778948)
      - Upstream PurchLineToCheck has no tracked assignment on this path
      - Depends on TrackingQtyToHandle assigned 0 at line 2778952
  - Incoming path 2: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = False -> IF (PurchHeader.Receive) = True -> IF (PurchLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckPurchLine) = True
    - CheckPurchLine := GetTrackingQuantities(PurchLineToCheck,0,TrackingQtyToHandle) (source line 2778948)
      - Upstream PurchLineToCheck has no tracked assignment on this path
      - Depends on TrackingQtyToHandle assigned 0 at line 2778952
  - Incoming path 3: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = True -> IF (PurchHeader.Receive) = False -> IF (PurchLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckPurchLine) = True
    - CheckPurchLine := GetTrackingQuantities(PurchLineToCheck,0,TrackingQtyToHandle) (source line 2778948)
      - Upstream PurchLineToCheck has no tracked assignment on this path
      - Depends on TrackingQtyToHandle assigned 0 at line 2778952
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader.Receive
- Source: AllObjects.txt:2778957
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Receive [Field 57, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = True -> IF (PurchHeader.Receive) = True -> IF (PurchLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckPurchLine) = True -> IF (CheckPurchLine) = True
    - Unresolved incoming values: PurchHeader.Receive
  - Incoming path 2: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = False -> IF (PurchHeader.Receive) = True -> IF (PurchLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckPurchLine) = True -> IF (CheckPurchLine) = True
    - Unresolved incoming values: PurchHeader.Receive
  - Incoming path 3: IF (PurchHeader."Document Type" IN          [PurchHeader."Document Type"::Order,PurchHeader."Document T…) = True -> IF (PurchHeader.Receive) = False -> IF (PurchLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckPurchLine) = True -> IF (CheckPurchLine) = True
    - Unresolved incoming values: PurchHeader.Receive
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingQtyToHandle <> PurchLineQtyToHandle
- Source: AllObjects.txt:2778961
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader.Receive) = True -> IF (PurchLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckPurchLine) = True -> IF (CheckPurchLine) = True -> IF (PurchHeader.Receive) = True
    - PurchLineQtyToHandle := PurchLineToCheck."Qty. to Receive (Base)" (source line 2778958)
      - Upstream PurchLineToCheck."Qty. to Receive (Base)" has no tracked assignment on this path
    - Unresolved incoming values: TrackingQtyToHandle
  - Incoming path 2: IF (PurchHeader.Receive) = True -> IF (PurchLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckPurchLine) = True -> IF (CheckPurchLine) = True -> IF (PurchHeader.Receive) = True
    - PurchLineQtyToHandle := PurchLineToCheck."Qty. to Receive (Base)" (source line 2778958)
      - Upstream PurchLineToCheck."Qty. to Receive (Base)" has no tracked assignment on this path
    - Unresolved incoming values: TrackingQtyToHandle
  - Incoming path 3: IF (PurchHeader.Receive) = False -> IF (PurchLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckPurchLine) = True -> IF (CheckPurchLine) = True -> IF (PurchHeader.Receive) = True
    - PurchLineQtyToHandle := PurchLineToCheck."Qty. to Receive (Base)" (source line 2778958)
      - Upstream PurchLineToCheck."Qty. to Receive (Base)" has no tracked assignment on this path
    - Unresolved incoming values: TrackingQtyToHandle
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CheckWarehouse

IF condition: PurchLine2."Prod. Order No." <> ''
- Source: AllObjects.txt:2778705
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Prod. Order No. [Field 5401, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine2."Prod. Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine2.FINDSET
- Source: AllObjects.txt:2778709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2."Prod. Order No." <> '') = True
    - Unresolved incoming values: PurchLine2.FINDSET
  - Incoming path 2: IF (PurchLine2."Prod. Order No." <> '') = False
    - Unresolved incoming values: PurchLine2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine2."Document Type"
- Source: AllObjects.txt:2778712
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Location."Require Receive" OR Location."Require Put-away") AND                   (PurchLine2.Quantity >= 0)) OR                  ((Location."Require Shipment" OR Location."Require Pick") AND                   (PurchLine2.Quantity < 0))
- Source: AllObjects.txt:2778714
- Table field references:
  - Location -> Table 14 (Location).Require Receive [Field 5730, Boolean]
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - Location -> Table 14 (Location).Require Shipment [Field 5731, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2."Prod. Order No." <> '') = False -> IF (PurchLine2.FINDSET) = False -> CASE PurchLine2."Document Type" IN (PurchLine2."Document Type"::Order)
    - Unresolved incoming values: Location."Require Receive", Location."Require Put-away", PurchLine2.Quantity, Location."Require Shipment", Location."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2778719
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2."Prod. Order No." <> '') = False -> IF (PurchLine2.FINDSET) = False -> CASE PurchLine2."Document Type" IN (PurchLine2."Document Type"::Order) -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (PurchLine2.Quan…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseValidateSourceLine.WhseLinesExist(                        DATABASE::"Purchase Line",                        PurchLine2."Document Type",                        PurchLine2."Document No.",                        PurchLine2."Line No.",    …
- Source: AllObjects.txt:2778722
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - PurchLine2 -> Table 39 (Purchase Line).Document No. [Field 3, Code20]
  - PurchLine2 -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2."Prod. Order No." <> '') = False -> IF (PurchLine2.FINDSET) = False -> CASE PurchLine2."Document Type" IN (PurchLine2."Document Type"::Order) -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (PurchLine2.Quan…) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: DATABASE, PurchLine2."Document Type", PurchLine2."Document No.", PurchLine2."Line No.", PurchLine2.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Location."Require Receive" OR Location."Require Put-away") AND                   (PurchLine2.Quantity < 0)) OR                  ((Location."Require Shipment" OR Location."Require Pick") AND                   (PurchLine2.Quantity >= 0))
- Source: AllObjects.txt:2778733
- Table field references:
  - Location -> Table 14 (Location).Require Receive [Field 5730, Boolean]
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - Location -> Table 14 (Location).Require Shipment [Field 5731, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2."Prod. Order No." <> '') = False -> IF (PurchLine2.FINDSET) = False -> CASE PurchLine2."Document Type" IN (PurchLine2."Document Type"::"Return Order")
    - Unresolved incoming values: Location."Require Receive", Location."Require Put-away", PurchLine2.Quantity, Location."Require Shipment", Location."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2778738
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2."Prod. Order No." <> '') = False -> IF (PurchLine2.FINDSET) = False -> CASE PurchLine2."Document Type" IN (PurchLine2."Document Type"::"Return Order") -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (PurchLine2.Quan…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseValidateSourceLine.WhseLinesExist(                        DATABASE::"Purchase Line",                        PurchLine2."Document Type",                        PurchLine2."Document No.",                        PurchLine2."Line No.",    …
- Source: AllObjects.txt:2778741
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - PurchLine2 -> Table 39 (Purchase Line).Document No. [Field 3, Code20]
  - PurchLine2 -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2."Prod. Order No." <> '') = False -> IF (PurchLine2.FINDSET) = False -> CASE PurchLine2."Document Type" IN (PurchLine2."Document Type"::"Return Order") -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (PurchLine2.Quan…) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: DATABASE, PurchLine2."Document Type", PurchLine2."Document No.", PurchLine2."Line No.", PurchLine2.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2778752
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2."Prod. Order No." <> '') = False -> IF (PurchLine2.FINDSET) = False -> CASE PurchLine2."Document Type" IN (PurchLine2."Document Type"::Invoice,PurchLine2."Document Type"::"Cre…
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2778755
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2."Prod. Order No." <> '') = True -> IF (PurchLine2.FINDSET) = True -> CASE PurchLine2."Document Type" IN (PurchLine2."Document Type"::Order) -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (PurchLine2.Quan…) = True -> IF (Location."Directed Put-away and Pick") = True
    - ShowError := TRUE (source line 2778720)
  - Incoming path 2: IF (PurchLine2."Prod. Order No." <> '') = True -> IF (PurchLine2.FINDSET) = True -> CASE PurchLine2."Document Type" IN (PurchLine2."Document Type"::Order) -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (PurchLine2.Quan…) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (WhseValidateSourceLine.WhseLinesExist(                        DATABASE::"Purchase Line",           …) = True
    - ShowError := TRUE (source line 2778730)
  - Incoming path 3: IF (PurchLine2."Prod. Order No." <> '') = True -> IF (PurchLine2.FINDSET) = True -> CASE PurchLine2."Document Type" IN (PurchLine2."Document Type"::Order) -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (PurchLine2.Quan…) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (WhseValidateSourceLine.WhseLinesExist(                        DATABASE::"Purchase Line",           …) = False
    - Unresolved incoming values: ShowError
  - 41 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CopyAndCheckItemCharge

IF condition: PurchLine2.ISEMPTY
- Source: AllObjects.txt:2778475
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntPurch.FINDSET
- Source: AllObjects.txt:2778485
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDSET
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine2."Qty. to Invoice" <> 0
- Source: AllObjects.txt:2778492
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True
    - Unresolved incoming values: PurchLine2."Qty. to Invoice"
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (ItemChargeAssgntPurch.FINDSET) = True
    - Unresolved incoming values: PurchLine2."Qty. to Invoice"
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (ItemChargeAssgntPurch.FINDSET) = False
    - Unresolved incoming values: PurchLine2."Qty. to Invoice"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Ship" <> 0) AND              ((PurchHeader.Ship OR PurchHeader.Receive) OR               (ABS(PurchLine2."Qty. to Invoice") >                AB…
- Source: AllObjects.txt:2778494
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Receive [Field 18, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Return Qty. to Ship [Field 5803, Decimal]
  - PurchHeader.Ship OR PurchHeader: unresolved (field_not_found)
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Qty. Rcd. Not Invoiced [Field 58, Decimal]
  - PurchLine2.Ret. Qty. Shpd Not Invd.(Base) Return Qty. to Ship: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchLine2."Qty. to Invoice" <> 0) = True
    - Unresolved incoming values: PurchLine2."Qty. to Receive", PurchLine2."Return Qty. to Ship", PurchHeader.Ship OR PurchHeader, PurchLine2."Qty. to Invoice", PurchLine2."Qty. Rcd. Not Invoiced", PurchLine2."Ret. Qty. Shpd Not Invd.(Base)"
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchLine2."Qty. to Invoice" <> 0) = True
    - Unresolved incoming values: PurchLine2."Qty. to Receive", PurchLine2."Return Qty. to Ship", PurchHeader.Ship OR PurchHeader, PurchLine2."Qty. to Invoice", PurchLine2."Qty. Rcd. Not Invoiced", PurchLine2."Ret. Qty. Shpd Not Invd.(Base)"
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (ItemChargeAssgntPurch.FINDSET) = False -> IF (PurchLine2."Qty. to Invoice" <> 0) = True
    - Unresolved incoming values: PurchLine2."Qty. to Receive", PurchLine2."Return Qty. to Ship", PurchHeader.Ship OR PurchHeader, PurchLine2."Qty. to Invoice", PurchLine2."Qty. Rcd. Not Invoiced", PurchLine2."Ret. Qty. Shpd Not Invd.(Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchHeader.Receive
- Source: AllObjects.txt:2778503
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Receive [Field 57, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True
    - Unresolved incoming values: PurchHeader.Receive
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True
    - Unresolved incoming values: PurchHeader.Receive
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (ItemChargeAssgntPurch.FINDSET) = False -> IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True
    - Unresolved incoming values: PurchHeader.Receive
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchHeader.Ship
- Source: AllObjects.txt:2778505
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Ship [Field 5803, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True
    - Unresolved incoming values: PurchHeader.Ship
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True
    - Unresolved incoming values: PurchHeader.Ship
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (ItemChargeAssgntPurch.FINDSET) = False -> IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True
    - Unresolved incoming values: PurchHeader.Ship
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Qty. to Receive" +                PurchLine2."Return Qty. Shipped" + PurchLine2."Return Qty. to Ship" -                PurchLine2."Quantity I…
- Source: AllObjects.txt:2778507
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity Received [Field 60, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Receive [Field 18, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Return Qty. Shipped [Field 5809, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Return Qty. to Ship [Field 5803, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True
    - PurchLine2."Qty. to Receive" := 0 (source line 2778504)
    - PurchLine2."Return Qty. to Ship" := 0 (source line 2778506)
    - Unresolved incoming values: PurchLine2."Qty. to Invoice", PurchLine2."Quantity Received", PurchLine2."Return Qty. Shipped", PurchLine2."Quantity Invoiced"
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True
    - PurchLine2."Qty. to Receive" := 0 (source line 2778504)
    - PurchLine2."Return Qty. to Ship" := 0 (source line 2778506)
    - Unresolved incoming values: PurchLine2."Qty. to Invoice", PurchLine2."Quantity Received", PurchLine2."Return Qty. Shipped", PurchLine2."Quantity Invoiced"
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (ItemChargeAssgntPurch.FINDSET) = False -> IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True
    - PurchLine2."Qty. to Receive" := 0 (source line 2778504)
    - PurchLine2."Return Qty. to Ship" := 0 (source line 2778506)
    - Unresolved incoming values: PurchLine2."Qty. to Invoice", PurchLine2."Quantity Received", PurchLine2."Return Qty. Shipped", PurchLine2."Quantity Invoiced"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced")
- Source: AllObjects.txt:2778518
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Assign [Field 5801, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Qty. Assigned [Field 5802, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True
    - PurchLine2."Qty. to Invoice" := PurchLine2."Quantity Received" + PurchLine2."Qty. to Receive" +               PurchLine2."Return Qty. Shipped (Base)" + PurchLine2."Return Qty. to Ship (Base)" -               PurchLine2."Quantity Invoiced" (source line 2778512)
      - Upstream PurchLine2."Quantity Received" has no tracked assignment on this path
      - Upstream PurchLine2."Qty. to Receive" has no tracked assignment on this path
    - Unresolved incoming values: PurchLine2."Qty. to Assign", PurchLine2."Qty. Assigned", PurchLine2."Quantity Invoiced"
  - Incoming path 2: IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True
    - PurchLine2."Qty. to Invoice" := PurchLine2."Quantity Received" + PurchLine2."Qty. to Receive" +               PurchLine2."Return Qty. Shipped (Base)" + PurchLine2."Return Qty. to Ship (Base)" -               PurchLine2."Quantity Invoiced" (source line 2778512)
      - Upstream PurchLine2."Quantity Received" has no tracked assignment on this path
      - Upstream PurchLine2."Qty. to Receive" has no tracked assignment on this path
    - Unresolved incoming values: PurchLine2."Qty. to Assign", PurchLine2."Qty. Assigned", PurchLine2."Quantity Invoiced"
  - Incoming path 3: IF (ItemChargeAssgntPurch.FINDSET) = False -> IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True
    - PurchLine2."Qty. to Invoice" := PurchLine2."Quantity Received" + PurchLine2."Qty. to Receive" +               PurchLine2."Return Qty. Shipped (Base)" + PurchLine2."Return Qty. to Ship (Base)" -               PurchLine2."Quantity Invoiced" (source line 2778512)
      - Upstream PurchLine2."Quantity Received" has no tracked assignment on this path
      - Upstream PurchLine2."Qty. to Receive" has no tracked assignment on this path
    - Unresolved incoming values: PurchLine2."Qty. to Assign", PurchLine2."Qty. Assigned", PurchLine2."Quantity Invoiced"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine2.Quantity =              PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced"
- Source: AllObjects.txt:2778527
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True -> IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. t…) = True
    - Unresolved incoming values: PurchLine2.Quantity, PurchLine2."Qty. to Invoice", PurchLine2."Quantity Invoiced"
  - Incoming path 2: IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True -> IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. t…) = True
    - Unresolved incoming values: PurchLine2.Quantity, PurchLine2."Qty. to Invoice", PurchLine2."Quantity Invoiced"
  - Incoming path 3: IF (PurchLine2."Qty. to Invoice" <> 0) = True -> IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True -> IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. t…) = True
    - Unresolved incoming values: PurchLine2.Quantity, PurchLine2."Qty. to Invoice", PurchLine2."Quantity Invoiced"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine2."Qty. to Assign" <> 0
- Source: AllObjects.txt:2778530
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Assign [Field 5801, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True -> IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. t…) = True -> IF (PurchLine2.Quantity =              PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") = True
    - Unresolved incoming values: PurchLine2."Qty. to Assign"
  - Incoming path 2: IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True -> IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. t…) = True -> IF (PurchLine2.Quantity =              PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") = True
    - Unresolved incoming values: PurchLine2."Qty. to Assign"
  - Incoming path 3: IF (PurchHeader.Invoice AND              (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Shi…) = True -> IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True -> IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. t…) = True -> IF (PurchLine2.Quantity =              PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") = True
    - Unresolved incoming values: PurchLine2."Qty. to Assign"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine2.Quantity = PurchLine2."Quantity Invoiced"
- Source: AllObjects.txt:2778531
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True -> IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. t…) = True -> IF (PurchLine2.Quantity =              PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") = True -> IF (PurchLine2."Qty. to Assign" <> 0) = True
    - Unresolved incoming values: PurchLine2.Quantity, PurchLine2."Quantity Invoiced"
  - Incoming path 2: IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True -> IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. t…) = True -> IF (PurchLine2.Quantity =              PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") = True -> IF (PurchLine2."Qty. to Assign" <> 0) = True
    - Unresolved incoming values: PurchLine2.Quantity, PurchLine2."Quantity Invoiced"
  - Incoming path 3: IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True -> IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. t…) = True -> IF (PurchLine2.Quantity =              PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") = True -> IF (PurchLine2."Qty. to Assign" <> 0) = True
    - Unresolved incoming values: PurchLine2.Quantity, PurchLine2."Quantity Invoiced"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemChargeAssgntPurch.FINDSET
- Source: AllObjects.txt:2778534
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True -> IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. t…) = True -> IF (PurchLine2.Quantity =              PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") = True -> IF (PurchLine2."Qty. to Assign" <> 0) = True -> IF (PurchLine2.Quantity = PurchLine2."Quantity Invoiced") = True
    - Unresolved incoming values: TempItemChargeAssgntPurch.FINDSET
  - Incoming path 2: IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True -> IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. t…) = True -> IF (PurchLine2.Quantity =              PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") = True -> IF (PurchLine2."Qty. to Assign" <> 0) = True -> IF (PurchLine2.Quantity = PurchLine2."Quantity Invoiced") = True
    - Unresolved incoming values: TempItemChargeAssgntPurch.FINDSET
  - Incoming path 3: IF (NOT PurchHeader.Ship) = True -> IF (ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Q…) = True -> IF (ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >              ABS(PurchLine2."Qty. t…) = True -> IF (PurchLine2.Quantity =              PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced") = True -> IF (PurchLine2."Qty. to Assign" <> 0) = True -> IF (PurchLine2.Quantity = PurchLine2."Quantity Invoiced") = True
    - Unresolved incoming values: TempItemChargeAssgntPurch.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine3.Quantity = PurchLine3."Quantity Invoiced"
- Source: AllObjects.txt:2778540
- Table field references:
  - PurchLine3 -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - PurchLine3 -> Table 39 (Purchase Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PurchLine3.Quantity, PurchLine3."Quantity Invoiced"
  - Incoming path 2: CASE 
    - Unresolved incoming values: PurchLine3.Quantity, PurchLine3."Quantity Invoiced"
  - Incoming path 3: CASE 
    - Unresolved incoming values: PurchLine3.Quantity, PurchLine3."Quantity Invoiced"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine2.Quantity <>                PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned"
- Source: AllObjects.txt:2778548
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Assign [Field 5801, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Qty. Assigned [Field 5802, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PurchLine3.Quantity = PurchLine3."Quantity Invoiced") = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: PurchLine2.Quantity, PurchLine2."Qty. to Assign", PurchLine2."Qty. Assigned"
  - Incoming path 2: CASE  -> IF (PurchLine3.Quantity = PurchLine3."Quantity Invoiced") = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: PurchLine2.Quantity, PurchLine2."Qty. to Assign", PurchLine2."Qty. Assigned"
  - Incoming path 3: CASE  -> IF (PurchLine3.Quantity = PurchLine3."Quantity Invoiced") = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: PurchLine2.Quantity, PurchLine2."Qty. to Assign", PurchLine2."Qty. Assigned"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") <              (PurchLine2."Qty. to Invoice" + PurchLine2."Quantity Invoiced")
- Source: AllObjects.txt:2778554
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Assign [Field 5801, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Qty. Assigned [Field 5802, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF (PurchLine2.Quantity <>                PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") = True -> CASE  -> CASE 
    - Unresolved incoming values: PurchLine2."Qty. to Assign", PurchLine2."Qty. Assigned", PurchLine2."Qty. to Invoice", PurchLine2."Quantity Invoiced"
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (PurchLine2.Quantity <>                PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") = True -> CASE  -> CASE 
    - Unresolved incoming values: PurchLine2."Qty. to Assign", PurchLine2."Qty. Assigned", PurchLine2."Qty. to Invoice", PurchLine2."Quantity Invoiced"
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (PurchLine2.Quantity <>                PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") = True -> CASE  -> CASE 
    - Unresolved incoming values: PurchLine2."Qty. to Assign", PurchLine2."Qty. Assigned", PurchLine2."Qty. to Invoice", PurchLine2."Quantity Invoiced"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemChargeAssgntPurch.FINDSET
- Source: AllObjects.txt:2778562
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PurchLine2.Quantity <>                PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") = True -> CASE  -> CASE  -> IF ((PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") <              (PurchLine2."Qty. to Invo…) = True -> CASE 
    - Unresolved incoming values: TempItemChargeAssgntPurch.FINDSET
  - Incoming path 2: CASE  -> IF (PurchLine2.Quantity <>                PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") = True -> CASE  -> CASE  -> IF ((PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") <              (PurchLine2."Qty. to Invo…) = True -> CASE 
    - Unresolved incoming values: TempItemChargeAssgntPurch.FINDSET
  - Incoming path 3: CASE  -> IF (PurchLine2.Quantity <>                PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") = True -> CASE  -> CASE  -> IF ((PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") <              (PurchLine2."Qty. to Invo…) = True -> CASE 
    - Unresolved incoming values: TempItemChargeAssgntPurch.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgerEntryExist(PurchLine3)
- Source: AllObjects.txt:2778573
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.Quantity <>                PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") = True -> CASE  -> CASE  -> IF ((PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") <              (PurchLine2."Qty. to Invo…) = True -> CASE  -> IF (TempItemChargeAssgntPurch.FINDSET) = False
    - Unresolved incoming values: PurchLine3
  - Incoming path 2: IF (PurchLine2.Quantity <>                PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") = True -> CASE  -> CASE  -> IF ((PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") <              (PurchLine2."Qty. to Invo…) = True -> CASE  -> IF (TempItemChargeAssgntPurch.FINDSET) = False
    - Unresolved incoming values: PurchLine3
  - Incoming path 3: IF (PurchLine2.Quantity <>                PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") = True -> CASE  -> CASE  -> IF ((PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") <              (PurchLine2."Qty. to Invo…) = True -> CASE  -> IF (TempItemChargeAssgntPurch.FINDSET) = False
    - Unresolved incoming values: PurchLine3
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyNeeded > 0
- Source: AllObjects.txt:2778578
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") <              (PurchLine2."Qty. to Invo…) = True -> CASE  -> IF (TempItemChargeAssgntPurch.FINDSET) = True -> CASE 
    - Unresolved incoming values: QtyNeeded
  - Incoming path 2: CASE  -> CASE  -> IF ((PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") <              (PurchLine2."Qty. to Invo…) = True -> CASE  -> IF (TempItemChargeAssgntPurch.FINDSET) = True -> CASE 
    - Unresolved incoming values: QtyNeeded
  - Incoming path 3: CASE  -> CASE  -> IF ((PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") <              (PurchLine2."Qty. to Invo…) = True -> CASE  -> IF (TempItemChargeAssgntPurch.FINDSET) = True -> CASE 
    - Unresolved incoming values: QtyNeeded
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssignError
- Source: AllObjects.txt:2778584
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: AssignError
  - Incoming path 2: CASE  -> IF (TempItemChargeAssgntPurch.FINDSET) = True -> CASE  -> IF (QtyNeeded > 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: AssignError
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: AssignError
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" IN            [PurchHeader."Document Type"::Invoice,PurchHeader."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2778585
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (AssignError) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 2: IF (TempItemChargeAssgntPurch.FINDSET) = True -> CASE  -> IF (QtyNeeded > 0) = True -> CASE  -> CASE  -> IF (AssignError) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 3: CASE  -> CASE  -> IF (AssignError) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine2.FINDSET
- Source: AllObjects.txt:2778594
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (AssignError) = True -> IF (PurchHeader."Document Type" IN            [PurchHeader."Document Type"::Invoice,PurchHeader."Docume…) = False
    - Unresolved incoming values: PurchLine2.FINDSET
  - Incoming path 2: CASE  -> IF (QtyNeeded > 0) = True -> CASE  -> CASE  -> IF (AssignError) = True -> IF (PurchHeader."Document Type" IN            [PurchHeader."Document Type"::Invoice,PurchHeader."Docume…) = False
    - Unresolved incoming values: PurchLine2.FINDSET
  - Incoming path 3: CASE  -> CASE  -> IF (AssignError) = True -> IF (PurchHeader."Document Type" IN            [PurchHeader."Document Type"::Invoice,PurchHeader."Docume…) = False
    - Unresolved incoming values: PurchLine2.FINDSET
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceEverything AND AssignError
- Source: AllObjects.txt:2778607
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE 
    - InvoiceEverything := TRUE (source line 2778588)
    - Unresolved incoming values: AssignError
  - Incoming path 2: CASE  -> CASE  -> IF (AssignError) = True -> IF (PurchHeader."Document Type" IN            [PurchHeader."Document Type"::Invoice,PurchHeader."Docume…) = True -> CASE  -> CASE 
    - InvoiceEverything := TRUE (source line 2778588)
    - Unresolved incoming values: AssignError
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - InvoiceEverything := TRUE (source line 2778588)
    - Unresolved incoming values: AssignError
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CopyAprvlToTempApprvl

IF condition: ApprovalEntry.FIND('-')
- Source: AllObjects.txt:2778283
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CopyCommentLines

IF condition: PurchCommentLine.FINDSET
- Source: AllObjects.txt:2778192
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchCommentLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CopySalesCommentLines

IF condition: SalesCommentLine.FINDSET
- Source: AllObjects.txt:2779232
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesCommentLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CreateJobPurchLine

IF condition: PricesIncludingVAT
- Source: AllObjects.txt:2780052
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PricesIncludingVAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobPurchLine2."VAT Calculation Type" = JobPurchLine2."VAT Calculation Type"::"Full VAT"
- Source: AllObjects.txt:2780053
- Table field references:
  - JobPurchLine2 -> Table 39 (Purchase Line).VAT Calculation Type [Field 77, Option]
- Option member: VAT Calculation Type::Full VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PricesIncludingVAT) = True
    - Unresolved incoming values: JobPurchLine2."VAT Calculation Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CreatePositiveEntry

IF condition: PostJobConsumptionBeforePurch OR (JobNo <> '')
- Source: AllObjects.txt:2780075
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostJobConsumptionBeforePurch, JobNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CreatePrepmtLines

IF condition: NOT FIND('+')
- Source: AllObjects.txt:2779272
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2779277
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" <> 100
- Source: AllObjects.txt:2779286
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2779287
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrePmtTestRun
- Source: AllObjects.txt:2779312
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched
    - Unresolved incoming values: PrePmtTestRun
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt Amt to Deduct" <> 0
- Source: AllObjects.txt:2779318
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: AllObjects.txt:2779319
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Compress Prepayment"
- Source: AllObjects.txt:2779327
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Compress Prepayment [Field 136, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
  - Incoming path 2: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempLineFound
- Source: AllObjects.txt:2779333
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 2779331)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 2779331)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 2779331)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" < TempPrepmtPurchLine."Prepayment %"
- Source: AllObjects.txt:2779342
- Table field references:
  - TempPrepmtPurchLine -> Table 39 (Purchase Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtPurchLine."Prepayment %"
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtPurchLine."Prepayment %"
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtPurchLine."Prepayment %"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompleteFunctionality
- Source: AllObjects.txt:2779351
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempExtTextLine.FIND('-')
- Source: AllObjects.txt:2779378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CreateWhseJnlLine

CASE condition: "Document Type"
- Source: AllObjects.txt:2778780
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.DecrementPrepmtAmtInvLCY

IF condition: TempPrepmtDeductLCYPurchLine.FIND
- Source: AllObjects.txt:2779660
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempPrepmtDeductLCYPurchLine.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.DeleteHeader

IF condition: PurchRcptHeader."No." <> ''
- Source: AllObjects.txt:2777976
- Table field references:
  - PurchRcptHeader -> Table 120 (Purch. Rcpt. Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchRcptHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReturnShptHeader."No." <> ''
- Source: AllObjects.txt:2777985
- Table field references:
  - ReturnShptHeader -> Table 6650 (Return Shipment Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchRcptHeader."No." <> '') = True
    - Unresolved incoming values: ReturnShptHeader."No."
  - Incoming path 2: IF (PurchRcptHeader."No." <> '') = False
    - Unresolved incoming values: ReturnShptHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchInvHeader."No." <> ''
- Source: AllObjects.txt:2777994
- Table field references:
  - PurchInvHeader -> Table 122 (Purch. Inv. Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchRcptHeader."No." <> '') = True -> IF (ReturnShptHeader."No." <> '') = True
    - Unresolved incoming values: PurchInvHeader."No."
  - Incoming path 2: IF (PurchRcptHeader."No." <> '') = False -> IF (ReturnShptHeader."No." <> '') = True
    - Unresolved incoming values: PurchInvHeader."No."
  - Incoming path 3: IF (PurchRcptHeader."No." <> '') = True -> IF (ReturnShptHeader."No." <> '') = False
    - Unresolved incoming values: PurchInvHeader."No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchCrMemoHeader."No." <> ''
- Source: AllObjects.txt:2778003
- Table field references:
  - PurchCrMemoHeader -> Table 124 (Purch. Cr. Memo Hdr.).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchRcptHeader."No." <> '') = True -> IF (ReturnShptHeader."No." <> '') = True -> IF (PurchInvHeader."No." <> '') = True
    - Unresolved incoming values: PurchCrMemoHeader."No."
  - Incoming path 2: IF (PurchRcptHeader."No." <> '') = False -> IF (ReturnShptHeader."No." <> '') = True -> IF (PurchInvHeader."No." <> '') = True
    - Unresolved incoming values: PurchCrMemoHeader."No."
  - Incoming path 3: IF (PurchRcptHeader."No." <> '') = True -> IF (ReturnShptHeader."No." <> '') = False -> IF (PurchInvHeader."No." <> '') = True
    - Unresolved incoming values: PurchCrMemoHeader."No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchInvHeaderPrepmt."No." <> ''
- Source: AllObjects.txt:2778012
- Table field references:
  - PurchInvHeaderPrepmt -> Table 122 (Purch. Inv. Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchRcptHeader."No." <> '') = True -> IF (ReturnShptHeader."No." <> '') = True -> IF (PurchInvHeader."No." <> '') = True -> IF (PurchCrMemoHeader."No." <> '') = True
    - Unresolved incoming values: PurchInvHeaderPrepmt."No."
  - Incoming path 2: IF (PurchRcptHeader."No." <> '') = False -> IF (ReturnShptHeader."No." <> '') = True -> IF (PurchInvHeader."No." <> '') = True -> IF (PurchCrMemoHeader."No." <> '') = True
    - Unresolved incoming values: PurchInvHeaderPrepmt."No."
  - Incoming path 3: IF (PurchRcptHeader."No." <> '') = True -> IF (ReturnShptHeader."No." <> '') = False -> IF (PurchInvHeader."No." <> '') = True -> IF (PurchCrMemoHeader."No." <> '') = True
    - Unresolved incoming values: PurchInvHeaderPrepmt."No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchCrMemoHeaderPrepmt."No." <> ''
- Source: AllObjects.txt:2778020
- Table field references:
  - PurchCrMemoHeaderPrepmt -> Table 124 (Purch. Cr. Memo Hdr.).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchRcptHeader."No." <> '') = True -> IF (ReturnShptHeader."No." <> '') = True -> IF (PurchInvHeader."No." <> '') = True -> IF (PurchCrMemoHeader."No." <> '') = True -> IF (PurchInvHeaderPrepmt."No." <> '') = True
    - Unresolved incoming values: PurchCrMemoHeaderPrepmt."No."
  - Incoming path 2: IF (PurchRcptHeader."No." <> '') = False -> IF (ReturnShptHeader."No." <> '') = True -> IF (PurchInvHeader."No." <> '') = True -> IF (PurchCrMemoHeader."No." <> '') = True -> IF (PurchInvHeaderPrepmt."No." <> '') = True
    - Unresolved incoming values: PurchCrMemoHeaderPrepmt."No."
  - Incoming path 3: IF (PurchRcptHeader."No." <> '') = True -> IF (ReturnShptHeader."No." <> '') = False -> IF (PurchInvHeader."No." <> '') = True -> IF (PurchCrMemoHeader."No." <> '') = True -> IF (PurchInvHeaderPrepmt."No." <> '') = True
    - Unresolved incoming values: PurchCrMemoHeaderPrepmt."No."
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.DeleteItemChargeAssgnt

IF condition: NOT ItemChargeAssgntPurch.ISEMPTY
- Source: AllObjects.txt:2778297
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemChargeAssgntPurch.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.DeleteReservationEntryRelateJobNo

IF condition: JobNo = ''
- Source: AllObjects.txt:2780295
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = PurchLine."Document Type"::Order
- Source: AllObjects.txt:2780304
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (JobNo = '') = True
    - Unresolved incoming values: DocumentType, PurchLine."Document Type"
  - Incoming path 2: IF (JobNo = '') = False
    - Unresolved incoming values: DocumentType, PurchLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = PurchLine."Document Type"::"Return Order"
- Source: AllObjects.txt:2780306
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (JobNo = '') = True -> IF (DocumentType = PurchLine."Document Type"::Order) = True
    - Unresolved incoming values: DocumentType, PurchLine."Document Type"
  - Incoming path 2: IF (JobNo = '') = False -> IF (DocumentType = PurchLine."Document Type"::Order) = True
    - Unresolved incoming values: DocumentType, PurchLine."Document Type"
  - Incoming path 3: IF (JobNo = '') = True -> IF (DocumentType = PurchLine."Document Type"::Order) = False
    - Unresolved incoming values: DocumentType, PurchLine."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.DivideAmount

IF condition: RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")
- Source: AllObjects.txt:2777478
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RoundingLineInserted, RoundingLineNo, PurchLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: AllObjects.txt:2777492
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.FIND
- Source: AllObjects.txt:2777495
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLineQty <> Quantity
- Source: AllObjects.txt:2777500
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: PurchLineQty, Quantity
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: PurchLineQty, Quantity
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: PurchLineQty, Quantity
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)
- Source: AllObjects.txt:2777504
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Inv. Disc. Base Amount [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: AllObjects.txt:2777505
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: AllObjects.txt:2777519
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR                ("Line Amount" = 0)
- Source: AllObjects.txt:2777520
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: AllObjects.txt:2777537
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: AllObjects.txt:2777553
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: AllObjects.txt:2777554
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine."VAT Base" = 0
- Source: AllObjects.txt:2777565
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).VAT Base [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: AllObjects.txt:2777573
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - Incoming path 2: IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - Incoming path 3: IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.DividePrepmtAmountLCY

IF condition: FINDSET
- Source: AllObjects.txt:2779433
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.FillInvPostingBuffer

IF condition: (PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (PurchLine."Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: AllObjects.txt:2777160
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Gen. Bus. Posting Group [Field 74, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - PurchLine -> Table 39 (Purchase Line).Gen. Prod. Posting Group [Field 75, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Gen. Bus. Posting Group", GenPostingSetup."Gen. Bus. Posting Group", PurchLine."Gen. Prod. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",PurchSetup."Discount Posting"::"All Discounts"]
- Source: AllObjects.txt:2777172
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Discount Posting [Field 2, Option]
- Option member: Discount Posting::Invoice Discounts - resolved; allowed values: No Discounts, Invoice Discounts, Line Discounts, All Discounts
- Option member: Discount Posting::All Discounts - resolved; allowed values: No Discounts, Invoice Discounts, Line Discounts, All Discounts
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True
    - Unresolved incoming values: PurchSetup."Discount Posting"
  - Incoming path 2: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = False
    - Unresolved incoming values: PurchSetup."Discount Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine."VAT Calculation Type"
- Source: AllObjects.txt:2777175
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).VAT Calculation Type [Field 77, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchLine."Use Tax"
- Source: AllObjects.txt:2777186
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Use Tax [Field 88, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = False -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Sales Tax")
    - Unresolved incoming values: PurchLine."Use Tax"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax"
- Source: AllObjects.txt:2777197
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).VAT Calculation Type [Field 77, Option]
- Option member: VAT Calculation Type::Sales Tax - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Normal VAT",PurchLine."VAT …
    - Unresolved incoming values: PurchLine."VAT Calculation Type"
  - Incoming path 2: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Reverse Charge VAT")
    - Unresolved incoming values: PurchLine."VAT Calculation Type"
  - Incoming path 3: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Sales Tax") -> IF (NOT PurchLine."Use Tax") = True
    - Unresolved incoming values: PurchLine."VAT Calculation Type"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)
- Source: AllObjects.txt:2777200
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Normal VAT",PurchLine."VAT … -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 2: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Reverse Charge VAT") -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 3: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Sales Tax") -> IF (NOT PurchLine."Use Tax") = True -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: InvPostingBuffer
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset"
- Source: AllObjects.txt:2777204
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Normal VAT",PurchLine."VAT … -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 2: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Reverse Charge VAT") -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 3: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Sales Tax") -> IF (NOT PurchLine."Use Tax") = True -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True
    - Unresolved incoming values: InvPostingBuffer
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeprBook."Subtract Disc. in Purch. Inv."
- Source: AllObjects.txt:2777205
- Table field references:
  - DeprBook -> Table 5611 (Depreciation Book).Subtract Disc. in Purch. Inv. [Field 43, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Normal VAT",PurchLine."VAT … -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True
    - Unresolved incoming values: DeprBook."Subtract Disc. in Purch. Inv."
  - Incoming path 2: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Reverse Charge VAT") -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True
    - Unresolved incoming values: DeprBook."Subtract Disc. in Purch. Inv."
  - Incoming path 3: IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Sales Tax") -> IF (NOT PurchLine."Use Tax") = True -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True
    - Unresolved incoming values: DeprBook."Subtract Disc. in Purch. Inv."
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Line Discounts",PurchSetup."Discount Posting"::"All Discounts"]
- Source: AllObjects.txt:2777246
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Discount Posting [Field 2, Option]
- Option member: Discount Posting::Line Discounts - resolved; allowed values: No Discounts, Invoice Discounts, Line Discounts, All Discounts
- Option member: Discount Posting::All Discounts - resolved; allowed values: No Discounts, Invoice Discounts, Line Discounts, All Discounts
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Normal VAT",PurchLine."VAT … -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (DeprBook."Subtract Disc. in Purch. Inv.") = True
    - Unresolved incoming values: PurchSetup."Discount Posting"
  - Incoming path 2: IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Reverse Charge VAT") -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (DeprBook."Subtract Disc. in Purch. Inv.") = True
    - Unresolved incoming values: PurchSetup."Discount Posting"
  - Incoming path 3: CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Sales Tax") -> IF (NOT PurchLine."Use Tax") = True -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (DeprBook."Subtract Disc. in Purch. Inv.") = True
    - Unresolved incoming values: PurchSetup."Discount Posting"
  - 79 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine."VAT Calculation Type"
- Source: AllObjects.txt:2777249
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).VAT Calculation Type [Field 77, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchLine."Use Tax"
- Source: AllObjects.txt:2777260
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Use Tax [Field 88, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = False -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = False -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Line Discounts",PurchSet…) = True -> CASE PurchLine."VAT Calculation Type" IN (PurchLine."VAT Calculation Type"::"Sales Tax")
    - Unresolved incoming values: PurchLine."Use Tax"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax"
- Source: AllObjects.txt:2777271
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).VAT Calculation Type [Field 77, Option]
- Option member: VAT Calculation Type::Sales Tax - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (DeprBook."Subtract Disc. in Purch. Inv.") = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Line Discounts",PurchSet…) = True -> CASE 
    - Unresolved incoming values: PurchLine."VAT Calculation Type"
  - Incoming path 2: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE 
    - Unresolved incoming values: PurchLine."VAT Calculation Type"
  - Incoming path 3: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE 
    - Unresolved incoming values: PurchLine."VAT Calculation Type"
  - 100 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)
- Source: AllObjects.txt:2777274
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE 
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 2: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE 
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 3: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE 
    - Unresolved incoming values: InvPostingBuffer
  - 100 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset"
- Source: AllObjects.txt:2777278
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE  -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 2: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE  -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 3: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE  -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True
    - Unresolved incoming values: InvPostingBuffer
  - 100 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeprBook."Subtract Disc. in Purch. Inv."
- Source: AllObjects.txt:2777279
- Table field references:
  - DeprBook -> Table 5611 (Depreciation Book).Subtract Disc. in Purch. Inv. [Field 43, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE  -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True
    - Unresolved incoming values: DeprBook."Subtract Disc. in Purch. Inv."
  - Incoming path 2: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE  -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True
    - Unresolved incoming values: DeprBook."Subtract Disc. in Purch. Inv."
  - Incoming path 3: IF ((PurchLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Pur…) = True -> IF (PurchSetup."Discount Posting" IN          [PurchSetup."Discount Posting"::"Invoice Discounts",Purch…) = True -> CASE  -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True
    - Unresolved incoming values: DeprBook."Subtract Disc. in Purch. Inv."
  - 100 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Reverse Charge VAT"
- Source: AllObjects.txt:2777320
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).VAT Calculation Type [Field 77, Option]
- Option member: VAT Calculation Type::Reverse Charge VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PurchLine."VAT Calculation Type"
  - Incoming path 2: CASE 
    - Unresolved incoming values: PurchLine."VAT Calculation Type"
  - Incoming path 3: CASE 
    - Unresolved incoming values: PurchLine."VAT Calculation Type"
  - 90 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT PurchLine."Use Tax") OR (PurchLine."VAT Calculation Type" <> PurchLine."VAT Calculation Type"::"Sales Tax")
- Source: AllObjects.txt:2777326
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Use Tax [Field 88, Boolean]
  - PurchLine -> Table 39 (Purchase Line).VAT Calculation Type [Field 77, Option]
- Option member: VAT Calculation Type::Sales Tax - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Reverse Charge VAT") = False
    - Unresolved incoming values: PurchLine."Use Tax", PurchLine."VAT Calculation Type"
  - Incoming path 2: CASE  -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Reverse Charge VAT") = False
    - Unresolved incoming values: PurchLine."Use Tax", PurchLine."VAT Calculation Type"
  - Incoming path 3: CASE  -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Reverse Charge VAT") = False
    - Unresolved incoming values: PurchLine."Use Tax", PurchLine."VAT Calculation Type"
  - 90 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax"
- Source: AllObjects.txt:2777339
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).VAT Calculation Type [Field 77, Option]
- Option member: VAT Calculation Type::Sales Tax - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> CASE 
    - Unresolved incoming values: PurchLine."VAT Calculation Type"
  - Incoming path 2: CASE 
    - Unresolved incoming values: PurchLine."VAT Calculation Type"
  - Incoming path 3: CASE  -> IF (PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> CASE 
    - Unresolved incoming values: PurchLine."VAT Calculation Type"
  - 90 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchLine.Type = PurchLine.Type::"G/L Account") OR (PurchLine.Type = PurchLine.Type::"Fixed Asset")
- Source: AllObjects.txt:2777342
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::G/L Account - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Option member: Type::Fixed Asset - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PurchLine.Type
  - Incoming path 2: CASE 
    - Unresolved incoming values: PurchLine.Type
  - Incoming path 3: CASE 
    - Unresolved incoming values: PurchLine.Type
  - 90 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2777350
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((PurchLine.Type = PurchLine.Type::"G/L Account") OR (PurchLine.Type = PurchLine.Type::"Fixed Asset")) = False
    - Unresolved incoming values: PurchLine."Document Type"
  - Incoming path 2: CASE  -> IF ((PurchLine.Type = PurchLine.Type::"G/L Account") OR (PurchLine.Type = PurchLine.Type::"Fixed Asset")) = False
    - Unresolved incoming values: PurchLine."Document Type"
  - Incoming path 3: CASE  -> IF ((PurchLine.Type = PurchLine.Type::"G/L Account") OR (PurchLine.Type = PurchLine.Type::"Fixed Asset")) = False
    - Unresolved incoming values: PurchLine."Document Type"
  - 90 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.FillPrepmtAdjInvPostingBuffer

IF condition: RoundingEntry
- Source: AllObjects.txt:2777444
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RoundingEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvPostingBuffer[2].FIND
- Source: AllObjects.txt:2777455
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingEntry) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 2: IF (RoundingEntry) = False
    - Unresolved incoming values: InvPostingBuffer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetCountryCode

IF condition: SalesLine."Shipment No." <> ''
- Source: AllObjects.txt:2780188
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Shipment No. [Field 63, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Shipment No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetCountryRegionCode

IF condition: ShipToCode <> ''
- Source: AllObjects.txt:2780207
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShipToCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetGLSetup

IF condition: NOT GLSetupRead
- Source: AllObjects.txt:2778693
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetItemChargeLine

IF condition: NOT PurchHeader.Receive
- Source: AllObjects.txt:2778628
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Receive [Field 57, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader.Receive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchHeader.Ship
- Source: AllObjects.txt:2778630
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Ship [Field 5803, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchHeader.Receive) = True
    - Unresolved incoming values: PurchHeader.Ship
  - Incoming path 2: IF (NOT PurchHeader.Receive) = False
    - Unresolved incoming values: PurchHeader.Ship
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(PurchLine2."Qty. to Invoice") >              ABS(PurchLine2."Quantity Received" + PurchLine2."Qty. to Receive" +                PurchLine2."Return Qty. Shipped" + PurchLine2."Return Qty. to Ship" -                PurchLine2."Quantity I…
- Source: AllObjects.txt:2778632
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity Received [Field 60, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Qty. to Receive [Field 18, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Return Qty. Shipped [Field 5809, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Return Qty. to Ship [Field 5803, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = True
    - PurchLine2."Qty. to Receive" := 0 (source line 2778629)
    - PurchLine2."Return Qty. to Ship" := 0 (source line 2778631)
    - Unresolved incoming values: PurchLine2."Qty. to Invoice", PurchLine2."Quantity Received", PurchLine2."Return Qty. Shipped", PurchLine2."Quantity Invoiced"
  - Incoming path 2: IF (NOT PurchHeader.Receive) = False -> IF (NOT PurchHeader.Ship) = True
    - PurchLine2."Return Qty. to Ship" := 0 (source line 2778631)
    - Unresolved incoming values: PurchLine2."Qty. to Invoice", PurchLine2."Quantity Received", PurchLine2."Qty. to Receive", PurchLine2."Return Qty. Shipped", PurchLine2."Quantity Invoiced"
  - Incoming path 3: IF (NOT PurchHeader.Receive) = True -> IF (NOT PurchHeader.Ship) = False
    - PurchLine2."Qty. to Receive" := 0 (source line 2778629)
    - Unresolved incoming values: PurchLine2."Qty. to Invoice", PurchLine2."Quantity Received", PurchLine2."Return Qty. Shipped", PurchLine2."Return Qty. to Ship", PurchLine2."Quantity Invoiced"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetLocation

IF condition: LocationCode = ''
- Source: AllObjects.txt:2778825
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:2778828
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetNextItemLedgEntryNo

IF condition: FINDLAST
- Source: AllObjects.txt:2779998
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetNextPurchline

IF condition: NOT PurchaseLinesProcessed
- Source: AllObjects.txt:2779243
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseLinesProcessed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.NEXT = 1
- Source: AllObjects.txt:2779244
- Table field references:
  - PurchLine.NEXT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchaseLinesProcessed) = True
    - Unresolved incoming values: PurchLine.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPrepmtPurchLine.FIND('-')
- Source: AllObjects.txt:2779247
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchaseLinesProcessed) = True -> IF (PurchLine.NEXT = 1) = True
  - Incoming path 2: IF (NOT PurchaseLinesProcessed) = True -> IF (PurchLine.NEXT = 1) = False
  - Incoming path 3: IF (NOT PurchaseLinesProcessed) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetPurchLines

IF condition: QtyType = QtyType::Invoicing
- Source: AllObjects.txt:2777780
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetQtyToInvoice

IF condition: PurchHeader.Receive
- Source: AllObjects.txt:2779544
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Receive [Field 57, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader.Receive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > AllowedQtyToInvoice
- Source: AllObjects.txt:2779546
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader.Receive) = True
    - AllowedQtyToInvoice := AllowedQtyToInvoice + "Qty. to Receive" (source line 2779545)
      - Depends on AllowedQtyToInvoice assigned AllowedQtyToInvoice + "Qty. to Receive" at line 2779545
  - Incoming path 2: IF (PurchHeader.Receive) = False
    - Unresolved incoming values: AllowedQtyToInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetSign

IF condition: Value > 0
- Source: AllObjects.txt:2780359
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Value
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetTrackingQuantities

CASE condition: FunctionType
- Source: AllObjects.txt:2778995
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TrackingSpecification.ISEMPTY
- Source: AllObjects.txt:2778999
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FunctionType IN (FunctionType::CheckTrackingExists)
    - Unresolved incoming values: TrackingSpecification.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.ISEMPTY
- Source: AllObjects.txt:2779002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE FunctionType IN (FunctionType::CheckTrackingExists) -> IF (NOT TrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 2: CASE FunctionType IN (FunctionType::CheckTrackingExists) -> IF (NOT TrackingSpecification.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.ISEMPTY
- Source: AllObjects.txt:2779006
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE FunctionType IN (FunctionType::CheckTrackingExists) -> IF (NOT TrackingSpecification.ISEMPTY) = True -> IF (NOT ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 2: CASE FunctionType IN (FunctionType::CheckTrackingExists) -> IF (NOT TrackingSpecification.ISEMPTY) = False -> IF (NOT ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 3: CASE FunctionType IN (FunctionType::CheckTrackingExists) -> IF (NOT TrackingSpecification.ISEMPTY) = True -> IF (NOT ReservEntry.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET
- Source: AllObjects.txt:2779011
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FunctionType IN (FunctionType::GetQty)
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.InitProgressWindow

IF condition: PurchHeader.Invoice
- Source: AllObjects.txt:2780128
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Invoice [Field 58, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader.Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.InsertedPrepmtVATBaseToDeduct

IF condition: "Document Type" = "Document Type"::Order
- Source: AllObjects.txt:2779413
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.InsertICGenJnlLine

IF condition: Cust.FINDFIRST
- Source: AllObjects.txt:2779762
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Cust.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ICPartner."Cost Distribution in LCY" AND (PurchLine."Currency Code" <> '')
- Source: AllObjects.txt:2779771
- Table field references:
  - ICPartner -> Table 413 (IC Partner).Cost Distribution in LCY [Field 16, Boolean]
  - PurchLine -> Table 39 (Purchase Line).Currency Code [Field 91, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Cust.FINDFIRST) = True
    - Unresolved incoming values: ICPartner."Cost Distribution in LCY", PurchLine."Currency Code"
  - Incoming path 2: IF (Cust.FINDFIRST) = False
    - Unresolved incoming values: ICPartner."Cost Distribution in LCY", PurchLine."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" IN            [PurchHeader."Document Type"::"Return Order",PurchHeader."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2779775
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Cust.FINDFIRST) = True -> IF (ICPartner."Cost Distribution in LCY" AND (PurchLine."Currency Code" <> '')) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 2: IF (Cust.FINDFIRST) = False -> IF (ICPartner."Cost Distribution in LCY" AND (PurchLine."Currency Code" <> '')) = True
    - Unresolved incoming values: PurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" IN            [PurchHeader."Document Type"::"Return Order",PurchHeader."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2779793
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Cust.FINDFIRST) = True -> IF (ICPartner."Cost Distribution in LCY" AND (PurchLine."Currency Code" <> '')) = False
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 2: IF (Cust.FINDFIRST) = False -> IF (ICPartner."Cost Distribution in LCY" AND (PurchLine."Currency Code" <> '')) = False
    - Unresolved incoming values: PurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempICGenJnlLine."Bal. VAT %" <> 0
- Source: AllObjects.txt:2779800
- Table field references:
  - TempICGenJnlLine -> Table 81 (Gen. Journal Line).Bal. VAT % [Field 68, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Cust.FINDFIRST) = True -> IF (ICPartner."Cost Distribution in LCY" AND (PurchLine."Currency Code" <> '')) = True -> IF (PurchHeader."Document Type" IN            [PurchHeader."Document Type"::"Return Order",PurchHeader.…) = True
    - Unresolved incoming values: TempICGenJnlLine."Bal. VAT %"
  - Incoming path 2: IF (Cust.FINDFIRST) = False -> IF (ICPartner."Cost Distribution in LCY" AND (PurchLine."Currency Code" <> '')) = True -> IF (PurchHeader."Document Type" IN            [PurchHeader."Document Type"::"Return Order",PurchHeader.…) = True
    - Unresolved incoming values: TempICGenJnlLine."Bal. VAT %"
  - Incoming path 3: IF (Cust.FINDFIRST) = True -> IF (ICPartner."Cost Distribution in LCY" AND (PurchLine."Currency Code" <> '')) = True -> IF (PurchHeader."Document Type" IN            [PurchHeader."Document Type"::"Return Order",PurchHeader.…) = False
    - Unresolved incoming values: TempICGenJnlLine."Bal. VAT %"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.InsertPrepmtAdjInvPostingBuf

IF condition: ("Prepayment %" = 100) AND ("Prepmt. VAT Amount Inv. (LCY)" <> 0)
- Source: AllObjects.txt:2777429
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.InsertRcptEntryRelation

IF condition: TempTrackingSpecificationInv.FINDSET
- Source: AllObjects.txt:2778837
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecificationInv.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.INSERT
- Source: AllObjects.txt:2778840
- Table field references:
  - TempHandlingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecificationInv.FINDSET) = True
    - Unresolved incoming values: TempHandlingSpecification.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.FINDSET
- Source: AllObjects.txt:2778846
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecificationInv.FINDSET) = True -> IF (TempHandlingSpecification.INSERT) = True
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - Incoming path 2: IF (TempTrackingSpecificationInv.FINDSET) = True -> IF (TempHandlingSpecification.INSERT) = False
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - Incoming path 3: IF (TempTrackingSpecificationInv.FINDSET) = False
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.InsertReturnEntryRelation

IF condition: TempTrackingSpecificationInv.FINDSET
- Source: AllObjects.txt:2778866
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecificationInv.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.INSERT
- Source: AllObjects.txt:2778869
- Table field references:
  - TempHandlingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecificationInv.FINDSET) = True
    - Unresolved incoming values: TempHandlingSpecification.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.FINDSET
- Source: AllObjects.txt:2778875
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecificationInv.FINDSET) = True -> IF (TempHandlingSpecification.INSERT) = True
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - Incoming path 2: IF (TempTrackingSpecificationInv.FINDSET) = True -> IF (TempHandlingSpecification.INSERT) = False
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - Incoming path 3: IF (TempTrackingSpecificationInv.FINDSET) = False
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.InsertTrackingSpecification

IF condition: TempTrackingSpecification.FINDSET
- Source: AllObjects.txt:2779048
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification."Buffer Status" = TempTrackingSpecification."Buffer Status"::MODIFY
- Source: AllObjects.txt:2779055
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Buffer Status [Field 70, Option]
- Option member: Buffer Status::MODIFY - resolved; allowed values: [, MODIFY, INSERT]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True
    - Unresolved incoming values: TempTrackingSpecification."Buffer Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.InsertValueEntryRelation

IF condition: TempValueEntryRelation.FINDSET
- Source: AllObjects.txt:2779080
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempValueEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.InvoiceRounding

IF condition: InvoiceRoundingAmount <> 0
- Source: AllObjects.txt:2777707
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvoiceRoundingAmount := -ROUND(           TotalPurchLine."Amount Including VAT" -           ROUND(             TotalPurchLine."Amount Including VAT",             Currency."Invoice Rounding Precision",             Currency.InvoiceRoundingDirection),           Curr… (source line 2777699)
      - Upstream TotalPurchLine."Amount Including VAT" has no tracked assignment on this path
      - Upstream Currency."Invoice Rounding Precision" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseTempData
- Source: AllObjects.txt:2777714
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True
    - Unresolved incoming values: UseTempData
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2777723
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: AllObjects.txt:2777727
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.ItemLedgerEntryExist

IF condition: PurchHeader.Receive OR PurchHeader.Ship
- Source: AllObjects.txt:2780007
- Table field references:
  - PurchHeader.Receive OR PurchHeader: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader.Receive OR PurchHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.LockTables

IF condition: NOT GLSetup.OptimGLEntLockForMultiuserEnv
- Source: AllObjects.txt:2780027
- Table field references:
  - GLSetup.OptimGLEntLockForMultiuserEnv: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup.OptimGLEntLockForMultiuserEnv
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLEntry.FINDLAST
- Source: AllObjects.txt:2780029
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLSetup.OptimGLEntLockForMultiuserEnv) = True
    - Unresolved incoming values: GLEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.MAX

IF condition: number1 > number2
- Source: AllObjects.txt:2780035
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: number1, number2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.MergePurchLines

IF condition: FIND('-')
- Source: AllObjects.txt:2779707
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2779716
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.OnlyAssgntPosting

IF condition: PurchLine.FINDSET
- Source: AllObjects.txt:2778656
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Quantity Invoiced" > PurchLine."Qty. Assigned"
- Source: AllObjects.txt:2778659
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Quantity Invoiced [Field 61, Decimal]
  - PurchLine -> Table 39 (Purchase Line).Qty. Assigned [Field 5802, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FINDSET) = True
    - Unresolved incoming values: PurchLine."Quantity Invoiced", PurchLine."Qty. Assigned"
  - Incoming path 2: IF (PurchLine.FINDSET) = False
    - Unresolved incoming values: PurchLine."Quantity Invoiced", PurchLine."Qty. Assigned"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyLeftToAssign
- Source: AllObjects.txt:2778663
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FINDSET) = True -> IF (PurchLine."Quantity Invoiced" > PurchLine."Qty. Assigned") = True
    - QtyLeftToAssign := TRUE (source line 2778660)
  - Incoming path 2: IF (PurchLine.FINDSET) = False -> IF (PurchLine."Quantity Invoiced" > PurchLine."Qty. Assigned") = True
    - QtyLeftToAssign := TRUE (source line 2778660)
  - Incoming path 3: IF (PurchLine.FINDSET) = True -> IF (PurchLine."Quantity Invoiced" > PurchLine."Qty. Assigned") = False
    - QtyLeftToAssign := FALSE (source line 2778652)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.FINDSET
- Source: AllObjects.txt:2778671
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FINDSET) = True -> IF (PurchLine."Quantity Invoiced" > PurchLine."Qty. Assigned") = True -> IF (QtyLeftToAssign) = True
    - Unresolved incoming values: PurchLine.FINDSET
  - Incoming path 2: IF (PurchLine.FINDSET) = False -> IF (PurchLine."Quantity Invoiced" > PurchLine."Qty. Assigned") = True -> IF (QtyLeftToAssign) = True
    - Unresolved incoming values: PurchLine.FINDSET
  - Incoming path 3: IF (PurchLine.FINDSET) = True -> IF (PurchLine."Quantity Invoiced" > PurchLine."Qty. Assigned") = False -> IF (QtyLeftToAssign) = True
    - Unresolved incoming values: PurchLine.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemChargeAssgntPurch.FINDFIRST
- Source: AllObjects.txt:2778674
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FINDSET) = True -> IF (PurchLine."Quantity Invoiced" > PurchLine."Qty. Assigned") = True -> IF (QtyLeftToAssign) = True -> IF (PurchLine.FINDSET) = True
    - Unresolved incoming values: TempItemChargeAssgntPurch.FINDFIRST
  - Incoming path 2: IF (PurchLine.FINDSET) = False -> IF (PurchLine."Quantity Invoiced" > PurchLine."Qty. Assigned") = True -> IF (QtyLeftToAssign) = True -> IF (PurchLine.FINDSET) = True
    - Unresolved incoming values: TempItemChargeAssgntPurch.FINDFIRST
  - Incoming path 3: IF (PurchLine.FINDSET) = True -> IF (PurchLine."Quantity Invoiced" > PurchLine."Qty. Assigned") = False -> IF (QtyLeftToAssign) = True -> IF (PurchLine.FINDSET) = True
    - Unresolved incoming values: TempItemChargeAssgntPurch.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.PostAssocItemJnlLine

IF condition: SalesOrderLine."Job Contract Entry No." = 0
- Source: AllObjects.txt:2777080
- Table field references:
  - SalesOrderLine -> Table 37 (Sales Line).Job Contract Entry No. [Field 1002, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesOrderLine."Job Contract Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)
- Source: AllObjects.txt:2777084
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesOrderLine."Job Contract Entry No." = 0) = True
    - Unresolved incoming values: TempHandlingSpecification2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification2.FINDSET
- Source: AllObjects.txt:2777085
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesOrderLine."Job Contract Entry No." = 0) = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)) = True
    - Unresolved incoming values: TempHandlingSpecification2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.INSERT
- Source: AllObjects.txt:2777094
- Table field references:
  - TempTrackingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesOrderLine."Job Contract Entry No." = 0) = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)) = True -> IF (TempHandlingSpecification2.FINDSET) = True
    - Unresolved incoming values: TempTrackingSpecification.INSERT
  - Incoming path 2: IF (SalesOrderLine."Job Contract Entry No." = 0) = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)) = True -> IF (TempHandlingSpecification2.FINDSET) = False
    - Unresolved incoming values: TempTrackingSpecification.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.PostICGenJnl

IF condition: TempICGenJnlLine.FIND('-')
- Source: AllObjects.txt:2779812
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempICGenJnlLine.Amount <> 0
- Source: AllObjects.txt:2779816
- Table field references:
  - TempICGenJnlLine -> Table 81 (Gen. Journal Line).Amount [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempICGenJnlLine.FIND('-')) = True
    - Unresolved incoming values: TempICGenJnlLine.Amount
  - Incoming path 2: IF (TempICGenJnlLine.FIND('-')) = False
    - Unresolved incoming values: TempICGenJnlLine.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.PostItemCharge

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2779103
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLineToPost."Currency Code" <> ''
- Source: AllObjects.txt:2779106
- Table field references:
  - PurchLineToPost -> Table 39 (Purchase Line).Currency Code [Field 91, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: PurchLineToPost."Currency Code"
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False
    - Unresolved incoming values: PurchLineToPost."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: AllObjects.txt:2779114
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineToPost."Currency Code" <> '') = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (PurchLineToPost."Currency Code" <> '') = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineToPost."Currency Code" <> '') = False
    - Unresolved incoming values: PurchHeader."Currency Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: AllObjects.txt:2779120
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineToPost."Currency Code" <> '') = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (PurchLineToPost."Currency Code" <> '') = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineToPost."Currency Code" <> '') = False -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.PostItemChargePerITTransfer

IF condition: TempItemLedgEntry.FINDSET
- Source: AllObjects.txt:2776867
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Factor < 1
- Source: AllObjects.txt:2776875
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: Factor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.PostItemChargePerOrder

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2776510
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine2."Invoiced Quantity" = 0
- Source: AllObjects.txt:2776516
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Invoiced Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: ItemJnlLine2."Invoiced Quantity"
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False
    - Unresolved incoming values: ItemJnlLine2."Invoiced Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2776521
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: AllObjects.txt:2776529
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: AllObjects.txt:2776544
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISEMPTY
- Source: AllObjects.txt:2776570
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: ISEMPTY
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Quantity (Base)" / OriginalQty) > 0
- Source: AllObjects.txt:2776579
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (ISEMPTY) = False
    - OriginalQty := NonDistrItemJnlLine."Quantity (Base)" (source line 2776578)
      - Upstream NonDistrItemJnlLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (ISEMPTY) = False
    - OriginalQty := NonDistrItemJnlLine."Quantity (Base)" (source line 2776578)
      - Upstream NonDistrItemJnlLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (ISEMPTY) = False
    - OriginalQty := NonDistrItemJnlLine."Quantity (Base)" (source line 2776578)
      - Upstream NonDistrItemJnlLine."Quantity (Base)" has no tracked assignment on this path
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS("Quantity (Base)") < ABS(NonDistrItemJnlLine."Quantity (Base)")
- Source: AllObjects.txt:2776585
- Table field references:
  - NonDistrItemJnlLine -> Table 83 (Item Journal Line).Quantity (Base) [Field 5413, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (ISEMPTY) = False -> IF (("Quantity (Base)" / OriginalQty) > 0) = True
    - Unresolved incoming values: NonDistrItemJnlLine."Quantity (Base)"
  - Incoming path 2: IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (ISEMPTY) = False -> IF (("Quantity (Base)" / OriginalQty) > 0) = True
    - Unresolved incoming values: NonDistrItemJnlLine."Quantity (Base)"
  - Incoming path 3: IF (ItemJnlLine2."Invoiced Quantity" = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (ISEMPTY) = False -> IF (("Quantity (Base)" / OriginalQty) > 0) = True
    - Unresolved incoming values: NonDistrItemJnlLine."Quantity (Base)"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.PostItemChargePerRcpt

IF condition: NOT PurchRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAssgntPurch."Applies-to Doc. Line No.")
- Source: AllObjects.txt:2776645
- Table field references:
  - TempItemChargeAssgntPurch -> Table 5805 (Item Charge Assignment (Purch)).Applies-to Doc. No. [Field 13, Code20]
  - TempItemChargeAssgntPurch -> Table 5805 (Item Charge Assignment (Purch)).Applies-to Doc. Line No. [Field 14, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemChargeAssgntPurch."Applies-to Doc. No.", TempItemChargeAssgntPurch."Applies-to Doc. Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchRcptLine."Item Rcpt. Entry No." <> 0
- Source: AllObjects.txt:2776652
- Table field references:
  - PurchRcptLine -> Table 121 (Purch. Rcpt. Line).Item Rcpt. Entry No. [Field 39, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True
    - Unresolved incoming values: PurchRcptLine."Item Rcpt. Entry No."
  - Incoming path 2: IF (NOT PurchRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = False
    - Unresolved incoming values: PurchRcptLine."Item Rcpt. Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DistributeCharge
- Source: AllObjects.txt:2776663
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (PurchRcptLine."Item Rcpt. Entry No." <> 0) = True
    - DistributeCharge := CostCalcMgt.SplitItemLedgerEntriesExist(             TempItemLedgEntry,PurchRcptLine."Quantity (Base)",PurchRcptLine."Item Rcpt. Entry No.") (source line 2776653)
      - Upstream TempItemLedgEntry has no tracked assignment on this path
      - Upstream PurchRcptLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (NOT PurchRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = False -> IF (PurchRcptLine."Item Rcpt. Entry No." <> 0) = True
    - DistributeCharge := CostCalcMgt.SplitItemLedgerEntriesExist(             TempItemLedgEntry,PurchRcptLine."Quantity (Base)",PurchRcptLine."Item Rcpt. Entry No.") (source line 2776653)
      - Upstream TempItemLedgEntry has no tracked assignment on this path
      - Upstream PurchRcptLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (NOT PurchRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (PurchRcptLine."Item Rcpt. Entry No." <> 0) = False
    - Unresolved incoming values: DistributeCharge
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.FINDSET
- Source: AllObjects.txt:2776664
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (PurchRcptLine."Item Rcpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
  - Incoming path 2: IF (NOT PurchRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = False -> IF (PurchRcptLine."Item Rcpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
  - Incoming path 3: IF (NOT PurchRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (PurchRcptLine."Item Rcpt. Entry No." <> 0) = False -> IF (DistributeCharge) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Factor < 1
- Source: AllObjects.txt:2776672
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (PurchRcptLine."Item Rcpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True -> IF (TempItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: Factor
  - Incoming path 2: IF (NOT PurchRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = False -> IF (PurchRcptLine."Item Rcpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True -> IF (TempItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: Factor
  - Incoming path 3: IF (NOT PurchRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (PurchRcptLine."Item Rcpt. Entry No." <> 0) = False -> IF (DistributeCharge) = True -> IF (TempItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: Factor
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.PostItemChargePerRetRcpt

IF condition: NOT ReturnRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAssgntPurch."Applies-to Doc. Line No.")
- Source: AllObjects.txt:2776969
- Table field references:
  - TempItemChargeAssgntPurch -> Table 5805 (Item Charge Assignment (Purch)).Applies-to Doc. No. [Field 13, Code20]
  - TempItemChargeAssgntPurch -> Table 5805 (Item Charge Assignment (Purch)).Applies-to Doc. Line No. [Field 14, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemChargeAssgntPurch."Applies-to Doc. No.", TempItemChargeAssgntPurch."Applies-to Doc. Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReturnRcptLine."Item Rcpt. Entry No." <> 0
- Source: AllObjects.txt:2776976
- Table field references:
  - ReturnRcptLine -> Table 6661 (Return Receipt Line).Item Rcpt. Entry No. [Field 39, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAs…) = True
    - Unresolved incoming values: ReturnRcptLine."Item Rcpt. Entry No."
  - Incoming path 2: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAs…) = False
    - Unresolved incoming values: ReturnRcptLine."Item Rcpt. Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DistributeCharge
- Source: AllObjects.txt:2776987
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAs…) = True -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = True
    - DistributeCharge := CostCalcMgt.SplitItemLedgerEntriesExist(             TempItemLedgEntry,ReturnRcptLine."Quantity (Base)",ReturnRcptLine."Item Rcpt. Entry No.") (source line 2776977)
      - Upstream TempItemLedgEntry has no tracked assignment on this path
      - Upstream ReturnRcptLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAs…) = False -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = True
    - DistributeCharge := CostCalcMgt.SplitItemLedgerEntriesExist(             TempItemLedgEntry,ReturnRcptLine."Quantity (Base)",ReturnRcptLine."Item Rcpt. Entry No.") (source line 2776977)
      - Upstream TempItemLedgEntry has no tracked assignment on this path
      - Upstream ReturnRcptLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAs…) = True -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = False
    - Unresolved incoming values: DistributeCharge
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.FINDSET
- Source: AllObjects.txt:2776988
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAs…) = True -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
  - Incoming path 2: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAs…) = False -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
  - Incoming path 3: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAs…) = True -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = False -> IF (DistributeCharge) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Factor < 1
- Source: AllObjects.txt:2776996
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAs…) = True -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True -> IF (TempItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: Factor
  - Incoming path 2: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAs…) = False -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True -> IF (TempItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: Factor
  - Incoming path 3: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAs…) = True -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = False -> IF (DistributeCharge) = True -> IF (TempItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: Factor
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.PostItemChargePerRetShpt

IF condition: ReturnShptLine."Item Shpt. Entry No." <> 0
- Source: AllObjects.txt:2776717
- Table field references:
  - ReturnShptLine -> Table 6651 (Return Shipment Line).Item Shpt. Entry No. [Field 39, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReturnShptLine."Item Shpt. Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DistributeCharge
- Source: AllObjects.txt:2776728
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReturnShptLine."Item Shpt. Entry No." <> 0) = True
    - DistributeCharge := CostCalcMgt.SplitItemLedgerEntriesExist(             TempItemLedgEntry,-ReturnShptLine."Quantity (Base)",ReturnShptLine."Item Shpt. Entry No.") (source line 2776718)
      - Upstream TempItemLedgEntry has no tracked assignment on this path
      - Upstream ReturnShptLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (ReturnShptLine."Item Shpt. Entry No." <> 0) = False
    - Unresolved incoming values: DistributeCharge
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.FINDSET
- Source: AllObjects.txt:2776729
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReturnShptLine."Item Shpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
  - Incoming path 2: IF (ReturnShptLine."Item Shpt. Entry No." <> 0) = False -> IF (DistributeCharge) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Factor < 1
- Source: AllObjects.txt:2776737
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReturnShptLine."Item Shpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True -> IF (TempItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: Factor
  - Incoming path 2: IF (ReturnShptLine."Item Shpt. Entry No." <> 0) = False -> IF (DistributeCharge) = True -> IF (TempItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: Factor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.PostItemChargePerSalesShpt

IF condition: NOT SalesShptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAssgntPurch."Applies-to Doc. Line No.")
- Source: AllObjects.txt:2776906
- Table field references:
  - TempItemChargeAssgntPurch -> Table 5805 (Item Charge Assignment (Purch)).Applies-to Doc. No. [Field 13, Code20]
  - TempItemChargeAssgntPurch -> Table 5805 (Item Charge Assignment (Purch)).Applies-to Doc. Line No. [Field 14, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemChargeAssgntPurch."Applies-to Doc. No.", TempItemChargeAssgntPurch."Applies-to Doc. Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesShptLine."Item Shpt. Entry No." <> 0
- Source: AllObjects.txt:2776914
- Table field references:
  - SalesShptLine -> Table 111 (Sales Shipment Line).Item Shpt. Entry No. [Field 39, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True
    - Unresolved incoming values: SalesShptLine."Item Shpt. Entry No."
  - Incoming path 2: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = False
    - Unresolved incoming values: SalesShptLine."Item Shpt. Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DistributeCharge
- Source: AllObjects.txt:2776925
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = True
    - DistributeCharge := CostCalcMgt.SplitItemLedgerEntriesExist(             TempItemLedgEntry,-SalesShptLine."Quantity (Base)",SalesShptLine."Item Shpt. Entry No.") (source line 2776915)
      - Upstream TempItemLedgEntry has no tracked assignment on this path
      - Upstream SalesShptLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = False -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = True
    - DistributeCharge := CostCalcMgt.SplitItemLedgerEntriesExist(             TempItemLedgEntry,-SalesShptLine."Quantity (Base)",SalesShptLine."Item Shpt. Entry No.") (source line 2776915)
      - Upstream TempItemLedgEntry has no tracked assignment on this path
      - Upstream SalesShptLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = False
    - Unresolved incoming values: DistributeCharge
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.FINDSET
- Source: AllObjects.txt:2776926
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
  - Incoming path 2: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = False -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
  - Incoming path 3: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = False -> IF (DistributeCharge) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Factor < 1
- Source: AllObjects.txt:2776934
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True -> IF (TempItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: Factor
  - Incoming path 2: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = False -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True -> IF (TempItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: Factor
  - Incoming path 3: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = False -> IF (DistributeCharge) = True -> IF (TempItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: Factor
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.PostItemChargePerTransfer

IF condition: TransRcptLine."Item Rcpt. Entry No." = 0
- Source: AllObjects.txt:2776787
- Table field references:
  - TransRcptLine -> Table 5747 (Transfer Receipt Line).Item Rcpt. Entry No. [Field 31, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransRcptLine."Item Rcpt. Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: AllObjects.txt:2776791
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TransRcptLine."Item Rcpt. Entry No." = 0) = False
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemApplnEntry.FINDSET
- Source: AllObjects.txt:2776815
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransRcptLine."Item Rcpt. Entry No." = 0) = False -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: ItemApplnEntry.FINDSET
  - Incoming path 2: IF (TransRcptLine."Item Rcpt. Entry No." = 0) = False -> IF (PurchHeader."Currency Code" <> '') = False
    - Unresolved incoming values: ItemApplnEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2776840
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransRcptLine."Item Rcpt. Entry No." = 0) = False -> IF (PurchHeader."Currency Code" <> '') = True -> IF (ItemApplnEntry.FINDSET) = True
  - Incoming path 2: IF (TransRcptLine."Item Rcpt. Entry No." = 0) = False -> IF (PurchHeader."Currency Code" <> '') = False -> IF (ItemApplnEntry.FINDSET) = True
  - Incoming path 3: IF (TransRcptLine."Item Rcpt. Entry No." = 0) = False -> IF (PurchHeader."Currency Code" <> '') = True -> IF (ItemApplnEntry.FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.PostItemJnlLine

IF condition: NOT ItemJnlRollRndg
- Source: AllObjects.txt:2776191
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlRollRndg
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Job No." <> ''
- Source: AllObjects.txt:2776221
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Job No. [Field 1000, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True
    - ItemJnlLine."Job No." := "Job No." (source line 2776219)
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False
    - ItemJnlLine."Job No." := "Job No." (source line 2776219)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prod. Order No." <> ''
- Source: AllObjects.txt:2776231
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = True
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (ItemJnlLine."Job No." <> '') = True
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeReceived = 0
- Source: AllObjects.txt:2776239
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True
    - Unresolved incoming values: QtyToBeReceived
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True
    - Unresolved incoming values: QtyToBeReceived
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = False -> IF ("Prod. Order No." <> '') = True
    - Unresolved incoming values: QtyToBeReceived
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2776240
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = True
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = True
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = False -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeInvoiced <> 0
- Source: AllObjects.txt:2776247
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = False -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2776250
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = False
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = False
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = False -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = False
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeInvoiced <> 0
- Source: AllObjects.txt:2776261
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = False -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Document No." = ''
- Source: AllObjects.txt:2776264
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Document No. [Field 7, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True
    - ItemJnlLine."Document No." := ReturnShptHeader."No." (source line 2776252)
      - Upstream ReturnShptHeader."No." has no tracked assignment on this path
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True
    - ItemJnlLine."Document No." := ReturnShptHeader."No." (source line 2776252)
      - Upstream ReturnShptHeader."No." has no tracked assignment on this path
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = False -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True
    - ItemJnlLine."Document No." := ReturnShptHeader."No." (source line 2776252)
      - Upstream ReturnShptHeader."No." has no tracked assignment on this path
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Credit Memo"
- Source: AllObjects.txt:2776265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemJnlLine."Document No." = '') = True
  - Incoming path 2: IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemJnlLine."Document No." = '') = True
  - Incoming path 3: IF (ItemJnlLine."Job No." <> '') = False -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemJnlLine."Document No." = '') = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeNo <> ''
- Source: AllObjects.txt:2776284
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: ItemChargeNo
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (ItemJnlLine."Job No." <> '') = True -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: ItemChargeNo
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (ItemJnlLine."Job No." <> '') = False -> IF ("Prod. Order No." <> '') = True -> IF (QtyToBeReceived = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: ItemChargeNo
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeInvoiced <> 0
- Source: AllObjects.txt:2776289
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 2: CASE 
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 3: CASE 
    - Unresolved incoming values: QtyToBeInvoiced
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (QtyToBeInvoicedBase <> 0) AND (Type = Type::Item)
- Source: AllObjects.txt:2776290
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: QtyToBeInvoicedBase, Type
  - Incoming path 2: CASE  -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: QtyToBeInvoicedBase, Type
  - Incoming path 3: CASE  -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: QtyToBeInvoicedBase, Type
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: AllObjects.txt:2776295
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyToBeInvoiced <> 0) = True -> IF ((QtyToBeInvoicedBase <> 0) AND (Type = Type::Item)) = True -> CASE 
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: CASE  -> IF (QtyToBeInvoiced <> 0) = True -> IF ((QtyToBeInvoicedBase <> 0) AND (Type = Type::Item)) = True -> CASE 
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: CASE  -> IF (QtyToBeInvoiced <> 0) = True -> IF ((QtyToBeInvoicedBase <> 0) AND (Type = Type::Item)) = True -> CASE 
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: AllObjects.txt:2776306
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyToBeInvoiced <> 0) = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: CASE  -> IF (QtyToBeInvoiced <> 0) = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: CASE  -> IF (QtyToBeInvoiced <> 0) = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: AllObjects.txt:2776313
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyToBeInvoiced <> 0) = False -> IF (PurchHeader."Prices Including VAT") = True -> CASE 
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: CASE  -> IF (QtyToBeInvoiced <> 0) = False -> IF (PurchHeader."Prices Including VAT") = True -> CASE 
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 3: CASE  -> IF (QtyToBeInvoiced <> 0) = False -> IF (PurchHeader."Prices Including VAT") = True -> CASE 
    - Unresolved incoming values: PurchHeader."Currency Code"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prod. Order No." <> ''
- Source: AllObjects.txt:2776329
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeInvoiced <> 0) = True -> IF ((QtyToBeInvoicedBase <> 0) AND (Type = Type::Item)) = True -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE  -> CASE 
  - Incoming path 2: IF (QtyToBeInvoiced <> 0) = True -> IF ((QtyToBeInvoicedBase <> 0) AND (Type = Type::Item)) = True -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE  -> CASE 
  - Incoming path 3: IF (QtyToBeInvoiced <> 0) = True -> IF ((QtyToBeInvoicedBase <> 0) AND (Type = Type::Item)) = True -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE  -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Finished
- Source: AllObjects.txt:2776345
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((QtyToBeInvoicedBase <> 0) AND (Type = Type::Item)) = True -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE  -> CASE  -> IF ("Prod. Order No." <> '') = True
    - Unresolved incoming values: Finished
  - Incoming path 2: IF ((QtyToBeInvoicedBase <> 0) AND (Type = Type::Item)) = True -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE  -> CASE  -> IF ("Prod. Order No." <> '') = True
    - Unresolved incoming values: Finished
  - Incoming path 3: IF ((QtyToBeInvoicedBase <> 0) AND (Type = Type::Item)) = True -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE  -> CASE  -> IF ("Prod. Order No." <> '') = True
    - Unresolved incoming values: Finished
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Location Code" <> '') AND            (Type = Type::Item) AND            (ItemJnlLine.Quantity <> 0) AND            NOT ItemJnlLine.Subcontracting
- Source: AllObjects.txt:2776361
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
  - ItemJnlLine -> Table 83 (Item Journal Line).Subcontracting [Field 5888, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ("Prod. Order No." <> '') = True -> IF (Finished) = True -> CASE  -> CASE 
    - Unresolved incoming values: Type, ItemJnlLine.Quantity, ItemJnlLine.Subcontracting
  - Incoming path 2: CASE  -> CASE  -> IF ("Prod. Order No." <> '') = True -> IF (Finished) = True -> CASE  -> CASE 
    - Unresolved incoming values: Type, ItemJnlLine.Quantity, ItemJnlLine.Subcontracting
  - Incoming path 3: CASE  -> CASE  -> IF ("Prod. Order No." <> '') = True -> IF (Finished) = True -> CASE  -> CASE 
    - Unresolved incoming values: Type, ItemJnlLine.Quantity, ItemJnlLine.Subcontracting
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Document Type" IN ["Document Type"::Invoice,"Document Type"::"Credit Memo"]) AND               Location."Directed Put-away and Pick") OR              (Location."Bin Mandatory" AND NOT (WhseReceive OR WhseShip OR InvtPickPutaway OR "Drop…
- Source: AllObjects.txt:2776367
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Prod. Order No." <> '') = True -> IF (Finished) = True -> CASE  -> CASE  -> IF (("Location Code" <> '') AND            (Type = Type::Item) AND            (ItemJnlLine.Quantity <> …) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick", Location."Bin Mandatory", WhseReceive, WhseShip, InvtPickPutaway
  - Incoming path 2: CASE  -> IF ("Prod. Order No." <> '') = True -> IF (Finished) = True -> CASE  -> CASE  -> IF (("Location Code" <> '') AND            (Type = Type::Item) AND            (ItemJnlLine.Quantity <> …) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick", Location."Bin Mandatory", WhseReceive, WhseShip, InvtPickPutaway
  - Incoming path 3: CASE  -> IF ("Prod. Order No." <> '') = True -> IF (Finished) = True -> CASE  -> CASE  -> IF (("Location Code" <> '') AND            (Type = Type::Item) AND            (ItemJnlLine.Quantity <> …) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick", Location."Bin Mandatory", WhseReceive, WhseShip, InvtPickPutaway
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: AllObjects.txt:2776379
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyToBeInvoiced <> 0) = True -> CASE 
  - Incoming path 2: CASE  -> IF (QtyToBeInvoiced <> 0) = True -> CASE 
  - Incoming path 3: CASE  -> IF (QtyToBeInvoiced <> 0) = True -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservationEntry2.FIND('-')
- Source: AllObjects.txt:2776381
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyToBeInvoiced <> 0) = True -> CASE  -> IF ("Job No." <> '') = True
  - Incoming path 2: CASE  -> IF (QtyToBeInvoiced <> 0) = True -> CASE  -> IF ("Job No." <> '') = True
  - Incoming path 3: CASE  -> IF (QtyToBeInvoiced <> 0) = True -> CASE  -> IF ("Job No." <> '') = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeReceivedBase <> 0
- Source: AllObjects.txt:2776388
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: QtyToBeReceivedBase
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: QtyToBeReceivedBase
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: QtyToBeReceivedBase
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2776389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (QtyToBeReceivedBase <> 0) = True
  - Incoming path 2: CASE  -> CASE  -> IF (QtyToBeReceivedBase <> 0) = True
  - Incoming path 3: CASE  -> CASE  -> IF (QtyToBeReceivedBase <> 0) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckApplToItemEntry AND (NOT IsServiceItem)
- Source: AllObjects.txt:2776396
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (QtyToBeReceivedBase <> 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> CASE 
    - Unresolved incoming values: CheckApplToItemEntry, IsServiceItem
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: CheckApplToItemEntry, IsServiceItem
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: CheckApplToItemEntry, IsServiceItem
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: AllObjects.txt:2776402
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostJobConsumptionBeforePurch
- Source: AllObjects.txt:2776405
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ("Job No." <> '') = True
    - PostJobConsumptionBeforePurch := ItemJnlLine.IsPurchaseReturn (source line 2776403)
      - Upstream ItemJnlLine.IsPurchaseReturn has no tracked assignment on this path
  - Incoming path 2: CASE  -> CASE  -> IF ("Job No." <> '') = True
    - PostJobConsumptionBeforePurch := ItemJnlLine.IsPurchaseReturn (source line 2776403)
      - Upstream ItemJnlLine.IsPurchaseReturn has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE  -> IF ("Job No." <> '') = True
    - PostJobConsumptionBeforePurch := ItemJnlLine.IsPurchaseReturn (source line 2776403)
      - Upstream ItemJnlLine.IsPurchaseReturn has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification)
- Source: AllObjects.txt:2776417
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TempHandlingSpecification
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TempHandlingSpecification
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TempHandlingSpecification
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine.Subcontracting
- Source: AllObjects.txt:2776418
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Subcontracting [Field 5888, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification)) = True
    - Unresolved incoming values: ItemJnlLine.Subcontracting
  - Incoming path 2: CASE  -> CASE  -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification)) = True
    - Unresolved incoming values: ItemJnlLine.Subcontracting
  - Incoming path 3: CASE  -> CASE  -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification)) = True
    - Unresolved incoming values: ItemJnlLine.Subcontracting
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.FIND('-')
- Source: AllObjects.txt:2776420
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.INSERT
- Source: AllObjects.txt:2776429
- Table field references:
  - TempTrackingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TempTrackingSpecification.INSERT
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TempTrackingSpecification.INSERT
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TempTrackingSpecification.INSERT
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeInvoiced <> 0
- Source: AllObjects.txt:2776430
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: QtyToBeInvoiced
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecificationInv.INSERT
- Source: AllObjects.txt:2776432
- Table field references:
  - TempTrackingSpecificationInv.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: TempTrackingSpecificationInv.INSERT
  - Incoming path 2: CASE  -> CASE  -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: TempTrackingSpecificationInv.INSERT
  - Incoming path 3: CASE  -> CASE  -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: TempTrackingSpecificationInv.INSERT
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostWhseJnlLine
- Source: AllObjects.txt:2776434
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: PostWhseJnlLine
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: PostWhseJnlLine
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: PostWhseJnlLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseTrackingSpecification.INSERT
- Source: AllObjects.txt:2776436
- Table field references:
  - TempWhseTrackingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (PostWhseJnlLine) = True
    - Unresolved incoming values: TempWhseTrackingSpecification.INSERT
  - Incoming path 2: CASE  -> CASE  -> IF (PostWhseJnlLine) = True
    - Unresolved incoming values: TempWhseTrackingSpecification.INSERT
  - Incoming path 3: CASE  -> CASE  -> IF (PostWhseJnlLine) = True
    - Unresolved incoming values: TempWhseTrackingSpecification.INSERT
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: AllObjects.txt:2776441
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PostJobConsumptionBeforePurch
- Source: AllObjects.txt:2776442
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ("Job No." <> '') = True
    - Unresolved incoming values: PostJobConsumptionBeforePurch
  - Incoming path 2: CASE  -> CASE  -> IF ("Job No." <> '') = True
    - Unresolved incoming values: PostJobConsumptionBeforePurch
  - Incoming path 3: CASE  -> CASE  -> IF ("Job No." <> '') = True
    - Unresolved incoming values: PostJobConsumptionBeforePurch
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostWhseJnlLine
- Source: AllObjects.txt:2776451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: PostWhseJnlLine
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: PostWhseJnlLine
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: PostWhseJnlLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine2.FIND('-')
- Source: AllObjects.txt:2776453
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (PostWhseJnlLine) = True
  - Incoming path 2: CASE  -> CASE  -> IF (PostWhseJnlLine) = True
  - Incoming path 3: CASE  -> CASE  -> IF (PostWhseJnlLine) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RevertWarehouseEntry(TempWhseJnlLine2,"Job No.",PostJobConsumptionBeforePurch)
- Source: AllObjects.txt:2776458
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TempWhseJnlLine2, PostJobConsumptionBeforePurch
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TempWhseJnlLine2, PostJobConsumptionBeforePurch
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TempWhseJnlLine2, PostJobConsumptionBeforePurch
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

- 3 additional IF/CASE nodes omitted for report size.

### Codeunit 90.PostItemJrnlLineJobConsumption

IF condition: PurchHeader.Invoice
- Source: AllObjects.txt:2779936
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Invoice [Field 58, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader.Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDFIRST
- Source: AllObjects.txt:2779942
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader.Invoice) = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Quantity Received" <> 0
- Source: AllObjects.txt:2779947
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader.Invoice) = True -> IF (ItemLedgEntry.FINDFIRST) = True
  - Incoming path 2: IF (PurchHeader.Invoice) = True -> IF (ItemLedgEntry.FINDFIRST) = False
  - Incoming path 3: IF (PurchHeader.Invoice) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeReceived <> 0
- Source: AllObjects.txt:2779950
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader.Invoice) = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF ("Quantity Received" <> 0) = True
    - Unresolved incoming values: QtyToBeReceived
  - Incoming path 2: IF (PurchHeader.Invoice) = True -> IF (ItemLedgEntry.FINDFIRST) = False -> IF ("Quantity Received" <> 0) = True
    - Unresolved incoming values: QtyToBeReceived
  - Incoming path 3: IF (PurchHeader.Invoice) = False -> IF ("Quantity Received" <> 0) = True
    - Unresolved incoming values: QtyToBeReceived
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservationEntry3.FIND('-')
- Source: AllObjects.txt:2779953
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader.Invoice) = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True
  - Incoming path 2: IF (PurchHeader.Invoice) = True -> IF (ItemLedgEntry.FINDFIRST) = False -> IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True
  - Incoming path 3: IF (PurchHeader.Invoice) = False -> IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservationEntry2.FIND('+')
- Source: AllObjects.txt:2779954
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader.Invoice) = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True
  - Incoming path 2: IF (PurchHeader.Invoice) = True -> IF (ItemLedgEntry.FINDFIRST) = False -> IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True
  - Incoming path 3: IF (PurchHeader.Invoice) = False -> IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservationEntry2.Positive
- Source: AllObjects.txt:2779961
- Table field references:
  - ReservationEntry2 -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader.Invoice) = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True -> IF (ReservationEntry2.FIND('+')) = True
    - Unresolved incoming values: ReservationEntry2.Positive
  - Incoming path 2: IF (PurchHeader.Invoice) = True -> IF (ItemLedgEntry.FINDFIRST) = False -> IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True -> IF (ReservationEntry2.FIND('+')) = True
    - Unresolved incoming values: ReservationEntry2.Positive
  - Incoming path 3: IF (PurchHeader.Invoice) = False -> IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True -> IF (ReservationEntry2.FIND('+')) = True
    - Unresolved incoming values: ReservationEntry2.Positive
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeReceivedBase <> 0
- Source: AllObjects.txt:2779974
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry.FINDFIRST) = True -> IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True -> IF (ReservationEntry2.FIND('+')) = True -> IF (ReservationEntry2.Positive) = True
    - Unresolved incoming values: QtyToBeReceivedBase
  - Incoming path 2: IF (ItemLedgEntry.FINDFIRST) = False -> IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True -> IF (ReservationEntry2.FIND('+')) = True -> IF (ReservationEntry2.Positive) = True
    - Unresolved incoming values: QtyToBeReceivedBase
  - Incoming path 3: IF (PurchHeader.Invoice) = False -> IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True -> IF (ReservationEntry2.FIND('+')) = True -> IF (ReservationEntry2.Positive) = True
    - Unresolved incoming values: QtyToBeReceivedBase
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2779975
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True -> IF (ReservationEntry2.FIND('+')) = True -> IF (ReservationEntry2.Positive) = True -> IF (QtyToBeReceivedBase <> 0) = True
  - Incoming path 2: IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True -> IF (ReservationEntry2.FIND('+')) = True -> IF (ReservationEntry2.Positive) = True -> IF (QtyToBeReceivedBase <> 0) = True
  - Incoming path 3: IF ("Quantity Received" <> 0) = True -> IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True -> IF (ReservationEntry2.FIND('+')) = True -> IF (ReservationEntry2.Positive) = True -> IF (QtyToBeReceivedBase <> 0) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeInvoiced <> 0
- Source: AllObjects.txt:2779984
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True -> IF (ReservationEntry2.FIND('+')) = True -> IF (ReservationEntry2.Positive) = True -> IF (QtyToBeReceivedBase <> 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 2: IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True -> IF (ReservationEntry2.FIND('+')) = True -> IF (ReservationEntry2.Positive) = True -> IF (QtyToBeReceivedBase <> 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 3: IF (QtyToBeReceived <> 0) = True -> IF (ReservationEntry3.FIND('-')) = True -> IF (ReservationEntry2.FIND('+')) = True -> IF (ReservationEntry2.Positive) = True -> IF (QtyToBeReceivedBase <> 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.RevertWarehouseEntry

IF condition: PostJobConsumptionBeforePurch OR (JobNo = '') OR PositiveWhseEntrycreated
- Source: AllObjects.txt:2780061
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostJobConsumptionBeforePurch, JobNo, PositiveWhseEntrycreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.RoundAmount

IF condition: "Units per Parcel" > 0
- Source: AllObjects.txt:2777597
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: AllObjects.txt:2777604
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF ("Units per Parcel" > 0) = False
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Posting Date" = 0D
- Source: AllObjects.txt:2777605
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: PurchHeader."Posting Date"
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: PurchHeader."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::" "
- Source: AllObjects.txt:2777620
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = False
    - Unresolved incoming values: Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No." <> '')
- Source: AllObjects.txt:2777621
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = False -> IF (Type <> Type::" ") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoVAT
- Source: AllObjects.txt:2777634
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = False -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SaveInvoiceSpecification

IF condition: TempInvoicingSpecification.FINDSET
- Source: AllObjects.txt:2779023
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempInvoicingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrackingSpecification.INSERT
- Source: AllObjects.txt:2779028
- Table field references:
  - TempTrackingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempInvoicingSpecification.FINDSET) = True
    - Unresolved incoming values: TempTrackingSpecification.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempInvoicingSpecification."Qty. to Invoice (Base)" = TempInvoicingSpecification."Quantity Invoiced (Base)"
- Source: AllObjects.txt:2779031
- Table field references:
  - TempInvoicingSpecification.Qty. to Invoice (Base) Quantity Invoiced (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempInvoicingSpecification.FINDSET) = True -> IF (NOT TempTrackingSpecification.INSERT) = True
    - Unresolved incoming values: TempInvoicingSpecification."Qty. to Invoice (Base)", TempInvoicingSpecification."Quantity Invoiced (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SaveTempWhseSplitSpec

IF condition: TempHandlingSpecification.FINDSET
- Source: AllObjects.txt:2779153
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SortLines

IF condition: GLSetup.OptimGLEntLockForMultiuserEnv
- Source: AllObjects.txt:2780043
- Table field references:
  - GLSetup.OptimGLEntLockForMultiuserEnv: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup.OptimGLEntLockForMultiuserEnv
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SumPurchLines2

IF condition: OldPurchLine.FINDSET
- Source: AllObjects.txt:2777828
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldPurchLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: AllObjects.txt:2777832
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2777839
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLineQty <> 0
- Source: AllObjects.txt:2777847
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General)
    - Unresolved incoming values: PurchLineQty
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing)
    - Unresolved incoming values: PurchLineQty
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: PurchLineQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchLine.Amount <> 0) AND NOT RoundingLineInserted
- Source: AllObjects.txt:2777848
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True
    - Unresolved incoming values: PurchLine.Amount, RoundingLineInserted
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True
    - Unresolved incoming values: PurchLine.Amount, RoundingLineInserted
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True
    - Unresolved incoming values: PurchLine.Amount, RoundingLineInserted
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalPurchLine.Amount = 0
- Source: AllObjects.txt:2777849
- Table field references:
  - TotalPurchLine -> Table 39 (Purchase Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalPurchLine.Amount
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalPurchLine.Amount
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalPurchLine.Amount
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalPurchLine."VAT %" <> PurchLine."VAT %"
- Source: AllObjects.txt:2777852
- Table field references:
  - TotalPurchLine.VAT % VAT %: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = False
    - Unresolved incoming values: TotalPurchLine."VAT %", PurchLine."VAT %"
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = False
    - Unresolved incoming values: TotalPurchLine."VAT %", PurchLine."VAT %"
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = False
    - Unresolved incoming values: TotalPurchLine."VAT %", PurchLine."VAT %"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertPurchLine
- Source: AllObjects.txt:2777857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True
    - Unresolved incoming values: InsertPurchLine
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True
    - Unresolved incoming values: InsertPurchLine
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True
    - Unresolved incoming values: InsertPurchLine
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: AllObjects.txt:2777861
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True
    - Unresolved incoming values: RoundingLineInserted
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLineRetrieved AND PurchSetup."Invoice Rounding"
- Source: AllObjects.txt:2777866
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 2777865)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 2: CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 2777865)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 2777865)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SumPurchLinesTemp

IF condition: TotalPurchLine."VAT %" = 0
- Source: AllObjects.txt:2777805
- Table field references:
  - TotalPurchLine -> Table 39 (Purchase Line).VAT % [Field 25, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalPurchLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.TestDeleteHeader

IF condition: ("Receiving No. Series" <> '') AND ("Receiving No." <> '')
- Source: AllObjects.txt:2777886
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')
- Source: AllObjects.txt:2777894
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = True
  - Incoming path 2: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND             ("Posting No." <> '') OR             ("Document Type" = "Document Type"::Invoice) AND             ("No. Ser…
- Source: AllObjects.txt:2777902
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = True -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = True
  - Incoming path 2: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = False -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = True
  - Incoming path 3: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = True -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting No." <> ''
- Source: AllObjects.txt:2777909
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = True -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True
  - Incoming path 2: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = False -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True
  - Incoming path 3: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = True -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = False -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Invoice
- Source: AllObjects.txt:2777911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = True -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True
  - Incoming path 2: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = False -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True
  - Incoming path 3: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = True -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = False -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND             ("Posting No." <> '') OR             ("Document Type" = "Document Type"::"Credit Memo") AND …
- Source: AllObjects.txt:2777925
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = True -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True
  - Incoming path 2: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = False -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True
  - Incoming path 3: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = True -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = False -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting No." <> ''
- Source: AllObjects.txt:2777932
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = True -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True
  - Incoming path 2: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = False -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True
  - Incoming path 3: IF (("Receiving No. Series" <> '') AND ("Receiving No." <> '')) = True -> IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = False -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepayment No. Series" <> '') AND ("Prepayment No." <> '')
- Source: AllObjects.txt:2777941
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True -> IF ("Posting No." <> '') = True
  - Incoming path 2: IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True -> IF ("Posting No." <> '') = True
  - Incoming path 3: IF (("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '')) = False -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True -> IF ("Posting No." <> '') = True
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepmt. Cr. Memo No. Series" <> '') AND ("Prepmt. Cr. Memo No." <> '')
- Source: AllObjects.txt:2777955
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True -> IF ("Posting No." <> '') = True -> IF (("Prepayment No. Series" <> '') AND ("Prepayment No." <> '')) = True
  - Incoming path 2: IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True -> IF ("Posting No." <> '') = True -> IF (("Prepayment No. Series" <> '') AND ("Prepayment No." <> '')) = True
  - Incoming path 3: IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True -> IF ("Posting No." <> '') = True -> IF (("Prepayment No. Series" <> '') AND ("Prepayment No." <> '')) = True
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.TestGetRcptPPmtAmtToDeduct

IF condition: PurchLine2.ISEMPTY
- Source: AllObjects.txt:2779835
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine2.FINDSET
- Source: AllObjects.txt:2779839
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True
    - Unresolved incoming values: PurchLine2.FINDSET
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False
    - Unresolved incoming values: PurchLine2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPurchRcptLine.INSERT
- Source: AllObjects.txt:2779845
- Table field references:
  - TempPurchRcptLine.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = True
    - Unresolved incoming values: TempPurchRcptLine.INSERT
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (PurchLine2.FINDSET) = True
    - Unresolved incoming values: TempPurchRcptLine.INSERT
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = False
    - Unresolved incoming values: TempPurchRcptLine.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLine."Order Line No.")
- Source: AllObjects.txt:2779847
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - PurchRcptLine -> Table 121 (Purch. Rcpt. Line).Order No. [Field 65, Code20]
  - PurchRcptLine -> Table 121 (Purch. Rcpt. Line).Order Line No. [Field 66, Integer]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True
    - Unresolved incoming values: PurchLine2."Document Type", PurchRcptLine."Order No.", PurchRcptLine."Order Line No."
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True
    - Unresolved incoming values: PurchLine2."Document Type", PurchRcptLine."Order No.", PurchRcptLine."Order Line No."
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = False -> IF (TempPurchRcptLine.INSERT) = True
    - Unresolved incoming values: PurchLine2."Document Type", PurchRcptLine."Order No.", PurchRcptLine."Order Line No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPurchLine3.FINDSET
- Source: AllObjects.txt:2779862
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True
    - Unresolved incoming values: TempPurchLine3.FINDSET
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True
    - Unresolved incoming values: TempPurchLine3.FINDSET
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = False -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True
    - Unresolved incoming values: TempPurchLine3.FINDSET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct
- Source: AllObjects.txt:2779871
- Table field references:
  - TempTotalPurchLine -> Table 39 (Purchase Line).Prepmt Amt to Deduct [Field 121, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True -> IF (TempPurchLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalPurchLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True -> IF (TempPurchLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalPurchLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = False -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True -> IF (TempPurchLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalPurchLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempTotalPurchLine."Qty. to Invoice" = PurchLine2.Quantity - PurchLine2."Quantity Invoiced") AND                    (TempTotalPurchLine."Prepmt Amt to Deduct" <> MaxAmtToDeduct)
- Source: AllObjects.txt:2779874
- Table field references:
  - TempTotalPurchLine -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity Invoiced [Field 61, Decimal]
  - TempTotalPurchLine -> Table 39 (Purchase Line).Prepmt Amt to Deduct [Field 121, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True -> IF (TempPurchLine3.FINDSET) = True -> IF (TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalPurchLine."Qty. to Invoice", PurchLine2.Quantity, PurchLine2."Quantity Invoiced", TempTotalPurchLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True -> IF (TempPurchLine3.FINDSET) = True -> IF (TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalPurchLine."Qty. to Invoice", PurchLine2.Quantity, PurchLine2."Quantity Invoiced", TempTotalPurchLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = False -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True -> IF (TempPurchLine3.FINDSET) = True -> IF (TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalPurchLine."Qty. to Invoice", PurchLine2.Quantity, PurchLine2."Quantity Invoiced", TempTotalPurchLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.TransferReservToItemJnlLine

IF condition: QtyToBeShippedBase = 0
- Source: AllObjects.txt:2779171
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToBeShippedBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApplySpecificItemTracking
- Source: AllObjects.txt:2779174
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeShippedBase = 0) = True
    - Unresolved incoming values: ApplySpecificItemTracking
  - Incoming path 2: IF (QtyToBeShippedBase = 0) = False
    - Unresolved incoming values: ApplySpecificItemTracking
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.ISEMPTY
- Source: AllObjects.txt:2779185
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeShippedBase = 0) = True -> IF (NOT ApplySpecificItemTracking) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 2: IF (QtyToBeShippedBase = 0) = False -> IF (NOT ApplySpecificItemTracking) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification."Quantity (Base)" / QtyToBeShippedBase < 0
- Source: AllObjects.txt:2779192
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeShippedBase = 0) = True -> IF (NOT ApplySpecificItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = False
    - Unresolved incoming values: TempTrackingSpecification."Quantity (Base)", QtyToBeShippedBase
  - Incoming path 2: IF (QtyToBeShippedBase = 0) = False -> IF (NOT ApplySpecificItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = False
    - Unresolved incoming values: TempTrackingSpecification."Quantity (Base)", QtyToBeShippedBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainingQuantity <> 0
- Source: AllObjects.txt:2779201
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeShippedBase = 0) = True -> IF (NOT ApplySpecificItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = False -> IF (TempTrackingSpecification."Quantity (Base)" / QtyToBeShippedBase < 0) = True
    - RemainingQuantity := ReserveSalesLine.TransferSalesLineToItemJnlLine(                 SalesOrderLine,ItemJnlLine,TempTrackingSpecification."Quantity (Base)",CheckApplFromItemEntry,FALSE) (source line 2779198)
      - Upstream SalesOrderLine has no tracked assignment on this path
      - Upstream ItemJnlLine has no tracked assignment on this path
  - Incoming path 2: IF (QtyToBeShippedBase = 0) = False -> IF (NOT ApplySpecificItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = False -> IF (TempTrackingSpecification."Quantity (Base)" / QtyToBeShippedBase < 0) = True
    - RemainingQuantity := ReserveSalesLine.TransferSalesLineToItemJnlLine(                 SalesOrderLine,ItemJnlLine,TempTrackingSpecification."Quantity (Base)",CheckApplFromItemEntry,FALSE) (source line 2779198)
      - Upstream SalesOrderLine has no tracked assignment on this path
      - Upstream ItemJnlLine has no tracked assignment on this path
  - Incoming path 3: IF (QtyToBeShippedBase = 0) = True -> IF (NOT ApplySpecificItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = False -> IF (TempTrackingSpecification."Quantity (Base)" / QtyToBeShippedBase < 0) = False
    - RemainingQuantity := ReserveSalesLine.TransferSalesLineToItemJnlLine(                 SalesOrderLine,ItemJnlLine,TempTrackingSpecification."Quantity (Base)",CheckApplFromItemEntry,FALSE) (source line 2779198)
      - Upstream SalesOrderLine has no tracked assignment on this path
      - Upstream ItemJnlLine has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdateAssocOrder

IF condition: DropShptPostBuffer.ISEMPTY
- Source: AllObjects.txt:2777119
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DropShptPostBuffer.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DropShptPostBuffer.FINDSET
- Source: AllObjects.txt:2777122
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DropShptPostBuffer.ISEMPTY) = True
    - Unresolved incoming values: DropShptPostBuffer.FINDSET
  - Incoming path 2: IF (DropShptPostBuffer.ISEMPTY) = False
    - Unresolved incoming values: DropShptPostBuffer.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Default Quantity to Ship" <> SalesSetup."Default Quantity to Ship"::Blank
- Source: AllObjects.txt:2777139
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Default Quantity to Ship [Field 36, Option]
- Option member: Default Quantity to Ship::Blank - resolved; allowed values: Remainder, Blank
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DropShptPostBuffer.ISEMPTY) = True -> IF (DropShptPostBuffer.FINDSET) = True
    - Unresolved incoming values: SalesSetup."Default Quantity to Ship"
  - Incoming path 2: IF (DropShptPostBuffer.ISEMPTY) = False -> IF (DropShptPostBuffer.FINDSET) = True
    - Unresolved incoming values: SalesSetup."Default Quantity to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdateBlanketOrderLine

IF condition: PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2778037
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((Receive AND (PurchLine."Qty. to Receive" <> 0)) OR           (Ship AND (PurchLine."Return Qty. to Ship" <> 0)) OR           (Invoice AND (Pu…
- Source: AllObjects.txt:2778039
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Blanket Order No. [Field 97, Code20]
  - PurchLine -> Table 39 (Purchase Line).Blanket Order Line No. [Field 98, Integer]
  - PurchLine -> Table 39 (Purchase Line).Qty. to Receive [Field 18, Decimal]
  - PurchLine -> Table 39 (Purchase Line).Return Qty. to Ship [Field 5803, Decimal]
  - PurchLine -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True
    - Unresolved incoming values: PurchLine."Blanket Order No.", PurchLine."Blanket Order Line No.", Receive, PurchLine."Qty. to Receive", Ship, PurchLine."Return Qty. to Ship", Invoice, PurchLine."Qty. to Invoice"
  - Incoming path 2: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = False
    - Unresolved incoming values: PurchLine."Blanket Order No.", PurchLine."Blanket Order Line No.", Receive, PurchLine."Qty. to Receive", Ship, PurchLine."Return Qty. to Ship", Invoice, PurchLine."Qty. to Invoice"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",PurchLine."Blanket Order No.",              PurchLine."Blanket Order Line No.")
- Source: AllObjects.txt:2778044
- Table field references:
  - BlanketOrderPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - PurchLine -> Table 39 (Purchase Line).Blanket Order No. [Field 97, Code20]
  - PurchLine -> Table 39 (Purchase Line).Blanket Order Line No. [Field 98, Integer]
- Option member: Document Type::Blanket Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True
    - Unresolved incoming values: BlanketOrderPurchLine."Document Type", PurchLine."Blanket Order No.", PurchLine."Blanket Order Line No."
  - Incoming path 2: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = False -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True
    - Unresolved incoming values: BlanketOrderPurchLine."Document Type", PurchLine."Blanket Order No.", PurchLine."Blanket Order Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine."Document Type"
- Source: AllObjects.txt:2778053
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Receive AND (PurchLine."Receipt No." = '')
- Source: AllObjects.txt:2778061
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Receipt No. [Field 63, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::Order,             PurchLine."Document Typ…
    - Unresolved incoming values: Receive, PurchLine."Receipt No."
  - Incoming path 2: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::"Return Order",             PurchLine."Doc…
    - Unresolved incoming values: Receive, PurchLine."Receipt No."
  - Incoming path 3: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" unmatched
    - Unresolved incoming values: Receive, PurchLine."Receipt No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:2778062
- Table field references:
  - BlanketOrderPurchLine -> Table 39 (Purchase Line).Qty. per Unit of Measure [Field 5404, Decimal]
  - PurchLine -> Table 39 (Purchase Line).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::Order,             PurchLine."Document Typ… -> IF (Receive AND (PurchLine."Receipt No." = '')) = True
    - Unresolved incoming values: BlanketOrderPurchLine."Qty. per Unit of Measure", PurchLine."Qty. per Unit of Measure"
  - Incoming path 2: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::"Return Order",             PurchLine."Doc… -> IF (Receive AND (PurchLine."Receipt No." = '')) = True
    - Unresolved incoming values: BlanketOrderPurchLine."Qty. per Unit of Measure", PurchLine."Qty. per Unit of Measure"
  - Incoming path 3: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" unmatched -> IF (Receive AND (PurchLine."Receipt No." = '')) = True
    - Unresolved incoming values: BlanketOrderPurchLine."Qty. per Unit of Measure", PurchLine."Qty. per Unit of Measure"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ship AND (PurchLine."Return Shipment No." = '')
- Source: AllObjects.txt:2778079
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Return Shipment No. [Field 6600, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::Order,             PurchLine."Document Typ… -> IF (Receive AND (PurchLine."Receipt No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True
    - Unresolved incoming values: Ship, PurchLine."Return Shipment No."
  - Incoming path 2: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::"Return Order",             PurchLine."Doc… -> IF (Receive AND (PurchLine."Receipt No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True
    - Unresolved incoming values: Ship, PurchLine."Return Shipment No."
  - Incoming path 3: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" unmatched -> IF (Receive AND (PurchLine."Receipt No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True
    - Unresolved incoming values: Ship, PurchLine."Return Shipment No."
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:2778080
- Table field references:
  - BlanketOrderPurchLine -> Table 39 (Purchase Line).Qty. per Unit of Measure [Field 5404, Decimal]
  - PurchLine -> Table 39 (Purchase Line).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::Order,             PurchLine."Document Typ… -> IF (Receive AND (PurchLine."Receipt No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True -> IF (Ship AND (PurchLine."Return Shipment No." = '')) = True
    - Unresolved incoming values: BlanketOrderPurchLine."Qty. per Unit of Measure", PurchLine."Qty. per Unit of Measure"
  - Incoming path 2: IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::"Return Order",             PurchLine."Doc… -> IF (Receive AND (PurchLine."Receipt No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True -> IF (Ship AND (PurchLine."Return Shipment No." = '')) = True
    - Unresolved incoming values: BlanketOrderPurchLine."Qty. per Unit of Measure", PurchLine."Qty. per Unit of Measure"
  - Incoming path 3: IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" unmatched -> IF (Receive AND (PurchLine."Receipt No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True -> IF (Ship AND (PurchLine."Return Shipment No." = '')) = True
    - Unresolved incoming values: BlanketOrderPurchLine."Qty. per Unit of Measure", PurchLine."Qty. per Unit of Measure"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: AllObjects.txt:2778098
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::Order,             PurchLine."Document Typ… -> IF (Receive AND (PurchLine."Receipt No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True -> IF (Ship AND (PurchLine."Return Shipment No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::"Return Order",             PurchLine."Doc… -> IF (Receive AND (PurchLine."Receipt No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True -> IF (Ship AND (PurchLine."Return Shipment No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True
    - Unresolved incoming values: Invoice
  - Incoming path 3: IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE PurchLine."Document Type" unmatched -> IF (Receive AND (PurchLine."Receipt No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True -> IF (Ship AND (PurchLine."Return Shipment No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True
    - Unresolved incoming values: Invoice
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:2778099
- Table field references:
  - BlanketOrderPurchLine -> Table 39 (Purchase Line).Qty. per Unit of Measure [Field 5404, Decimal]
  - PurchLine -> Table 39 (Purchase Line).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE PurchLine."Document Type" IN (PurchLine."Document Type"::Order,             PurchLine."Document Typ… -> IF (Receive AND (PurchLine."Receipt No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True -> IF (Ship AND (PurchLine."Return Shipment No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True -> IF (Invoice) = True
    - Unresolved incoming values: BlanketOrderPurchLine."Qty. per Unit of Measure", PurchLine."Qty. per Unit of Measure"
  - Incoming path 2: CASE PurchLine."Document Type" IN (PurchLine."Document Type"::"Return Order",             PurchLine."Doc… -> IF (Receive AND (PurchLine."Receipt No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True -> IF (Ship AND (PurchLine."Return Shipment No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True -> IF (Invoice) = True
    - Unresolved incoming values: BlanketOrderPurchLine."Qty. per Unit of Measure", PurchLine."Qty. per Unit of Measure"
  - Incoming path 3: CASE PurchLine."Document Type" unmatched -> IF (Receive AND (PurchLine."Receipt No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True -> IF (Ship AND (PurchLine."Return Shipment No." = '')) = True -> IF (BlanketOrderPurchLine."Qty. per Unit of Measure" =                PurchLine."Qty. per Unit of Measu…) = True -> IF (Invoice) = True
    - Unresolved incoming values: BlanketOrderPurchLine."Qty. per Unit of Measure", PurchLine."Qty. per Unit of Measure"
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2778117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE 
    - ModifyLine := TRUE (source line 2778114)
  - Incoming path 2: CASE 
    - ModifyLine := TRUE (source line 2778114)
  - Incoming path 3: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = False -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE 
    - ModifyLine := TRUE (source line 2778114)
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BlanketOrderPurchLine.Quantity *                 BlanketOrderPurchLine."Quantity Received" < 0) OR                (ABS(BlanketOrderPurchLine.Quantity) <                 ABS(BlanketOrderPurchLine."Quantity Received"))
- Source: AllObjects.txt:2778120
- Table field references:
  - BlanketOrderPurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - BlanketOrderPurchLine -> Table 39 (Purchase Line).Quantity Received [Field 60, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = True -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE  -> IF (ModifyLine) = True
    - Unresolved incoming values: BlanketOrderPurchLine.Quantity, BlanketOrderPurchLine."Quantity Received"
  - Incoming path 2: CASE  -> IF (ModifyLine) = True
    - Unresolved incoming values: BlanketOrderPurchLine.Quantity, BlanketOrderPurchLine."Quantity Received"
  - Incoming path 3: IF (PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::…) = False -> IF ((PurchLine."Blanket Order No." <> '') AND (PurchLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderPurchLine.GET(              BlanketOrderPurchLine."Document Type"::"Blanket Order",Purc…) = True -> CASE  -> IF (ModifyLine) = True
    - Unresolved incoming values: BlanketOrderPurchLine.Quantity, BlanketOrderPurchLine."Quantity Received"
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BlanketOrderPurchLine."Quantity (Base)" *                 BlanketOrderPurchLine."Qty. Received (Base)" < 0) OR                (ABS(BlanketOrderPurchLine."Quantity (Base)") <                 ABS(BlanketOrderPurchLine."Qty. Received (Base)"…
- Source: AllObjects.txt:2778131
- Table field references:
  - BlanketOrderPurchLine.Quantity (Base) Qty. Received (Base) Quantity (Base) Qty. Received (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: BlanketOrderPurchLine."Quantity (Base)", BlanketOrderPurchLine."Qty. Received (Base)"
  - Incoming path 2: CASE 
    - Unresolved incoming values: BlanketOrderPurchLine."Quantity (Base)", BlanketOrderPurchLine."Qty. Received (Base)"
  - Incoming path 3: CASE 
    - Unresolved incoming values: BlanketOrderPurchLine."Quantity (Base)", BlanketOrderPurchLine."Qty. Received (Base)"
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(BlanketOrderPurchLine."Outstanding Qty. (Base)") <                ABS(BlanketOrderPurchLine."Reserved Qty. (Base)")
- Source: AllObjects.txt:2778143
- Table field references:
  - BlanketOrderPurchLine.Outstanding Qty. (Base) Reserved Qty. (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((BlanketOrderPurchLine."Quantity (Base)" *                 BlanketOrderPurchLine."Qty. Received (Ba…) = True -> CASE 
    - Unresolved incoming values: BlanketOrderPurchLine."Outstanding Qty. (Base)", BlanketOrderPurchLine."Reserved Qty. (Base)"
  - Incoming path 2: CASE  -> IF ((BlanketOrderPurchLine."Quantity (Base)" *                 BlanketOrderPurchLine."Qty. Received (Ba…) = True -> CASE 
    - Unresolved incoming values: BlanketOrderPurchLine."Outstanding Qty. (Base)", BlanketOrderPurchLine."Reserved Qty. (Base)"
  - Incoming path 3: CASE  -> IF ((BlanketOrderPurchLine."Quantity (Base)" *                 BlanketOrderPurchLine."Qty. Received (Ba…) = True -> CASE 
    - Unresolved incoming values: BlanketOrderPurchLine."Outstanding Qty. (Base)", BlanketOrderPurchLine."Reserved Qty. (Base)"
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdateItemChargeAssgnt

IF condition: FINDSET
- Source: AllObjects.txt:2778308
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdatePrepmtAmountInvBuf

IF condition: FINDSET(TRUE)
- Source: AllObjects.txt:2779459
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdatePrepmtPurchLineWithRounding

IF condition: (PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)
- Source: AllObjects.txt:2779602
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PricesInclVATRoundingAmount, TotalRoundingAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepayment %" = 100) AND FinalInvoice AND              (Amount - TotalPrepmtAmount[2] = "Amount Including VAT")
- Source: AllObjects.txt:2779603
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True
    - Amount := -(TotalPrepmtAmount[1] + TotalRoundingAmount[1]) (source line 2779600)
      - Upstream TotalPrepmtAmount has no tracked assignment on this path
      - Upstream TotalRoundingAmount has no tracked assignment on this path
    - Unresolved incoming values: FinalInvoice, TotalPrepmtAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) AND (TotalRoundingAmount[1] = 0)
- Source: AllObjects.txt:2779610
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount - TotalPrepmtAmount[2] = "Amount I…) = True
    - Unresolved incoming values: TotalRoundingAmount, GLSetup."Amount Rounding Precision", FinalInvoice
  - Incoming path 2: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount - TotalPrepmtAmount[2] = "Amount I…) = False
    - Unresolved incoming values: TotalRoundingAmount, GLSetup."Amount Rounding Precision", FinalInvoice
  - Incoming path 3: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = False
    - Unresolved incoming values: TotalRoundingAmount, GLSetup."Amount Rounding Precision", FinalInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)
- Source: AllObjects.txt:2779613
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount - TotalPrepmtAmount[2] = "Amount I…) = True -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True
  - Incoming path 2: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount - TotalPrepmtAmount[2] = "Amount I…) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True
  - Incoming path 3: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)
- Source: AllObjects.txt:2779618
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount - TotalPrepmtAmount[2] = "Amount I…) = True -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True
    - Unresolved incoming values: PricesInclVATRoundingAmount, TotalRoundingAmount
  - Incoming path 2: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount - TotalPrepmtAmount[2] = "Amount I…) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True
    - Unresolved incoming values: PricesInclVATRoundingAmount, TotalRoundingAmount
  - Incoming path 3: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True
    - Unresolved incoming values: PricesInclVATRoundingAmount, TotalRoundingAmount
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PricesInclVATRoundingAmount[1] = 0) AND (PricesInclVATRoundingAmount[2] = 0) OR            ("Currency Code" <> '') AND FinalInvoice
- Source: AllObjects.txt:2779625
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount - TotalPrepmtAmount[2] = "Amount I…) = True -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True -> IF ((PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)) = True
    - Unresolved incoming values: PricesInclVATRoundingAmount, FinalInvoice
  - Incoming path 2: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount - TotalPrepmtAmount[2] = "Amount I…) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True -> IF ((PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)) = True
    - Unresolved incoming values: PricesInclVATRoundingAmount, FinalInvoice
  - Incoming path 3: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True -> IF ((PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)) = True
    - Unresolved incoming values: PricesInclVATRoundingAmount, FinalInvoice
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: AllObjects.txt:2779631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount - TotalPrepmtAmount[2] = "Amount I…) = True -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True -> IF ((PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)) = True -> IF ((PricesInclVATRoundingAmount[1] = 0) AND (PricesInclVATRoundingAmount[2] = 0) OR            ("Curre…) = True
  - Incoming path 2: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount - TotalPrepmtAmount[2] = "Amount I…) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True -> IF ((PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)) = True -> IF ((PricesInclVATRoundingAmount[1] = 0) AND (PricesInclVATRoundingAmount[2] = 0) OR            ("Curre…) = True
  - Incoming path 3: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True -> IF ((PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)) = True -> IF ((PricesInclVATRoundingAmount[1] = 0) AND (PricesInclVATRoundingAmount[2] = 0) OR            ("Curre…) = True
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdatePurchaseHeader

CASE condition: GenJnlLineDocType
- Source: AllObjects.txt:2778165
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdatePurchChargeAssgntLines

IF condition: ItemChargeAssgntPurch.FINDFIRST
- Source: AllObjects.txt:2778392
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntPurch.FINDLAST
- Source: AllObjects.txt:2778412
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemChargeAssgntPurch.FINDFIRST) = False
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchOrderLine.Quantity < TotalToAssign
- Source: AllObjects.txt:2778415
- Table field references:
  - PurchOrderLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF (ItemChargeAssgntPurch.FINDLAST) = True
    - TotalToAssign := ItemChargeAssgntPurch."Qty. to Assign" +           TempItemChargeAssgntPurch2."Qty. to Assign" (source line 2778409)
      - Upstream ItemChargeAssgntPurch."Qty. to Assign" has no tracked assignment on this path
      - Upstream TempItemChargeAssgntPurch2."Qty. to Assign" has no tracked assignment on this path
    - Unresolved incoming values: PurchOrderLine.Quantity
  - Incoming path 2: IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF (ItemChargeAssgntPurch.FINDLAST) = False
    - TotalToAssign := ItemChargeAssgntPurch."Qty. to Assign" +           TempItemChargeAssgntPurch2."Qty. to Assign" (source line 2778409)
      - Upstream ItemChargeAssgntPurch."Qty. to Assign" has no tracked assignment on this path
      - Upstream TempItemChargeAssgntPurch2."Qty. to Assign" has no tracked assignment on this path
    - Unresolved incoming values: PurchOrderLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdatePurchOrderChargeAssgnt

IF condition: TempItemChargeAssgntPurch.FINDSET
- Source: AllObjects.txt:2778332
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemChargeAssgntPurch.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::Order) AND                   (PurchOrderInvLine2."Receipt No." = "Receipt No.")) OR                  ((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::"Ret…
- Source: AllObjects.txt:2778339
- Table field references:
  - PurchOrderLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - PurchOrderInvLine2 -> Table 39 (Purchase Line).Receipt No. [Field 63, Code20]
  - PurchOrderInvLine2 -> Table 39 (Purchase Line).Return Shipment No. [Field 6600, Code20]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemChargeAssgntPurch.FINDSET) = True
    - Unresolved incoming values: PurchOrderLine."Document Type", PurchOrderInvLine2."Receipt No.", PurchOrderInvLine2."Return Shipment No."
  - Incoming path 2: IF (TempItemChargeAssgntPurch.FINDSET) = False
    - Unresolved incoming values: PurchOrderLine."Document Type", PurchOrderInvLine2."Receipt No.", PurchOrderInvLine2."Return Shipment No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]
- Source: AllObjects.txt:2778344
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemChargeAssgntPurch.FINDSET) = True -> IF (((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::Order) AND                   (Pu…) = True
    - Unresolved incoming values: PurchLine."Document Type"
  - Incoming path 2: IF (TempItemChargeAssgntPurch.FINDSET) = False -> IF (((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::Order) AND                   (Pu…) = True
    - Unresolved incoming values: PurchLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                      PurchRcptLine.GET(PurchOrderInvLine2."Receipt No.",PurchOrderInvLine2."Receipt Line No.")
- Source: AllObjects.txt:2778345
- Table field references:
  - PurchOrderInvLine2 -> Table 39 (Purchase Line).Receipt No. [Field 63, Code20]
  - PurchOrderInvLine2 -> Table 39 (Purchase Line).Receipt Line No. [Field 64, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemChargeAssgntPurch.FINDSET) = True -> IF (((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::Order) AND                   (Pu…) = True -> IF (PurchLine."Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = True
    - Unresolved incoming values: PurchOrderInvLine2."Receipt No.", PurchOrderInvLine2."Receipt Line No."
  - Incoming path 2: IF (TempItemChargeAssgntPurch.FINDSET) = False -> IF (((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::Order) AND                   (Pu…) = True -> IF (PurchLine."Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = True
    - Unresolved incoming values: PurchOrderInvLine2."Receipt No.", PurchOrderInvLine2."Receipt Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                      ReturnShptLine.GET(PurchOrderInvLine2."Return Shipment No.",PurchOrderInvLine2."Return Shipment Line No.")
- Source: AllObjects.txt:2778353
- Table field references:
  - PurchOrderInvLine2 -> Table 39 (Purchase Line).Return Shipment No. [Field 6600, Code20]
  - PurchOrderInvLine2 -> Table 39 (Purchase Line).Return Shipment Line No. [Field 6601, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemChargeAssgntPurch.FINDSET) = True -> IF (((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::Order) AND                   (Pu…) = True -> IF (PurchLine."Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = False
    - Unresolved incoming values: PurchOrderInvLine2."Return Shipment No.", PurchOrderInvLine2."Return Shipment Line No."
  - Incoming path 2: IF (TempItemChargeAssgntPurch.FINDSET) = False -> IF (((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::Order) AND                   (Pu…) = True -> IF (PurchLine."Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = False
    - Unresolved incoming values: PurchOrderInvLine2."Return Shipment No.", PurchOrderInvLine2."Return Shipment Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdateQtyPerUnitOfMeasure

IF condition: PurchLine."Qty. per Unit of Measure" = 0
- Source: AllObjects.txt:2780147
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchLine.Type = PurchLine.Type::Item) AND            (PurchLine."Unit of Measure" <> '') AND            ItemUnitOfMeasure.GET(PurchLine."No.",PurchLine."Unit of Measure")
- Source: AllObjects.txt:2780148
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - PurchLine -> Table 39 (Purchase Line).Unit of Measure [Field 13, Text10]
  - PurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Qty. per Unit of Measure" = 0) = True
    - Unresolved incoming values: PurchLine.Type, PurchLine."Unit of Measure", PurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdateQtyToBeInvoiced

IF condition: PurchLine."Qty. to Invoice" * PurchRcptLine.Quantity < 0
- Source: AllObjects.txt:2780159
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
  - PurchRcptLine -> Table 121 (Purch. Rcpt. Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Qty. to Invoice", PurchRcptLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecificationExists
- Source: AllObjects.txt:2780161
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Qty. to Invoice" * PurchRcptLine.Quantity < 0) = True
    - Unresolved incoming values: TrackingSpecificationExists
  - Incoming path 2: IF (PurchLine."Qty. to Invoice" * PurchRcptLine.Quantity < 0) = False
    - Unresolved incoming values: TrackingSpecificationExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToBeInvoiced) > ABS(PurchRcptLine.Quantity - PurchRcptLine."Quantity Invoiced")
- Source: AllObjects.txt:2780168
- Table field references:
  - PurchRcptLine -> Table 121 (Purch. Rcpt. Line).Quantity [Field 15, Decimal]
  - PurchRcptLine -> Table 121 (Purch. Rcpt. Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Qty. to Invoice" * PurchRcptLine.Quantity < 0) = True -> IF (TrackingSpecificationExists) = True
    - Unresolved incoming values: QtyToBeInvoiced, PurchRcptLine.Quantity, PurchRcptLine."Quantity Invoiced"
  - Incoming path 2: IF (PurchLine."Qty. to Invoice" * PurchRcptLine.Quantity < 0) = False -> IF (TrackingSpecificationExists) = True
    - Unresolved incoming values: QtyToBeInvoiced, PurchRcptLine.Quantity, PurchRcptLine."Quantity Invoiced"
  - Incoming path 3: IF (PurchLine."Qty. to Invoice" * PurchRcptLine.Quantity < 0) = True -> IF (TrackingSpecificationExists) = False
    - Unresolved incoming values: QtyToBeInvoiced, PurchRcptLine.Quantity, PurchRcptLine."Quantity Invoiced"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdateRemainingQtyToBeInvoiced

IF condition: RemQtyToInvoiceCurrLine > RemQtyToBeInvoiced
- Source: AllObjects.txt:2780178
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RemQtyToInvoiceCurrLine, RemQtyToBeInvoiced
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdInvPostingBuffer

IF condition: InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset"
- Source: AllObjects.txt:2777378
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvPostingBuffer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Line Discount %" = 100
- Source: AllObjects.txt:2777382
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Line Discount % [Field 27, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True
    - Unresolved incoming values: PurchLine."Line Discount %"
  - Incoming path 2: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = False
    - Unresolved incoming values: PurchLine."Line Discount %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvPostingBuffer[2].FIND
- Source: AllObjects.txt:2777389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (PurchLine."Line Discount %" = 100) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 2: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = False -> IF (PurchLine."Line Discount %" = 100) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 3: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (PurchLine."Line Discount %" = 100) = False
    - Unresolved incoming values: InvPostingBuffer
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT InvPostingBuffer[1]."System-Created Entry"
- Source: AllObjects.txt:2777407
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (PurchLine."Line Discount %" = 100) = True -> IF (InvPostingBuffer[2].FIND) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 2: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = False -> IF (PurchLine."Line Discount %" = 100) = True -> IF (InvPostingBuffer[2].FIND) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 3: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (PurchLine."Line Discount %" = 100) = False -> IF (InvPostingBuffer[2].FIND) = True
    - Unresolved incoming values: InvPostingBuffer
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.WhseHandlingRequired

IF condition: (PurchLine.Type = PurchLine.Type::Item) AND          (NOT PurchLine."Drop Shipment")
- Source: AllObjects.txt:2778802
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - PurchLine -> Table 39 (Purchase Line).Drop Shipment [Field 73, Boolean]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine.Type, PurchLine."Drop Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Location Code" = ''
- Source: AllObjects.txt:2778805
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Location Code [Field 7, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine.Type = PurchLine.Type::Item) AND          (NOT PurchLine."Drop Shipment")) = True
    - Unresolved incoming values: PurchLine."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Document Type" = PurchLine."Document Type"::"Return Order"
- Source: AllObjects.txt:2778807
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine.Type = PurchLine.Type::Item) AND          (NOT PurchLine."Drop Shipment")) = True -> IF (PurchLine."Location Code" = '') = True
    - Unresolved incoming values: PurchLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Document Type" = PurchLine."Document Type"::"Return Order"
- Source: AllObjects.txt:2778814
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchLine.Type = PurchLine.Type::Item) AND          (NOT PurchLine."Drop Shipment")) = True -> IF (PurchLine."Location Code" = '') = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True
    - Unresolved incoming values: PurchLine."Document Type"
  - Incoming path 2: IF ((PurchLine.Type = PurchLine.Type::Item) AND          (NOT PurchLine."Drop Shipment")) = True -> IF (PurchLine."Location Code" = '') = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = False
    - Unresolved incoming values: PurchLine."Document Type"
  - Incoming path 3: IF ((PurchLine.Type = PurchLine.Type::Item) AND          (NOT PurchLine."Drop Shipment")) = True -> IF (PurchLine."Location Code" = '') = False
    - Unresolved incoming values: PurchLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.GetItemTrackingSettings

IF condition: ItemTrackingCode.Code = ''
- Source: AllObjects.txt:2923111
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemTrackingCode.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking"
- Source: AllObjects.txt:2923123
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
  - Incoming path 2: IF (ItemTrackingCode.Code = '') = False
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: EntryType
- Source: AllObjects.txt:2923126
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923128
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::Purchase)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923133
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::Sale)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923138
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::"Positive Adjmt.")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923143
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::"Negative Adjmt.")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923150
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::Consumption,EntryType::Output)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923155
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::"Assembly Consumption",EntryType::"Assembly Output")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."Lot Specific Tracking"
- Source: AllObjects.txt:2923161
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = True -> IF (ItemTrackingCode."SN Specific Tracking") = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 2: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 3: IF (ItemTrackingCode.Code = '') = True -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::Purchase) -> IF (Inbound) = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking"
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: EntryType
- Source: AllObjects.txt:2923164
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923166
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::Purchase)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923171
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::Sale)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923176
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::"Positive Adjmt.")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923181
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::"Negative Adjmt.")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923188
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::Consumption,EntryType::Output)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923193
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::"Assembly Consumption",EntryType::"Assembly Output")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.GetLocationSetup

IF condition: NOT GET(LocationCode)
- Source: AllObjects.txt:1668
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtFCYToLCY

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:69829
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69832
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: AllObjects.txt:69841
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: AllObjects.txt:69842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69852
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: AllObjects.txt:69861
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: AllObjects.txt:69871
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.InitRoundingPrecision

IF condition: GLSetup."Amount Rounding Precision" <> 0
- Source: AllObjects.txt:387
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unit-Amount Rounding Precision" <> 0
- Source: AllObjects.txt:391
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unit-Amount Rounding Precision [Field 74, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Amount Rounding Precision" <> 0) = True
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
  - Incoming path 2: IF (GLSetup."Amount Rounding Precision" <> 0) = False
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.InvoiceRoundingDirection

CASE condition: "Invoice Rounding Type"
- Source: AllObjects.txt:425
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 780.InitFromPurchase

IF condition: NOT GET("Document Type"::"Return Shipment",ReturnShipmentHeader."No.")
- Source: AllObjects.txt:91759
- Table field references:
  - ReturnShipmentHeader -> Table 6650 (Return Shipment Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReturnShipmentHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 780.InitFromSales

IF condition: NOT GET("Document Type"::"Sales Shipment",SalesShipmentHeader."No.")
- Source: AllObjects.txt:91744
- Table field references:
  - SalesShipmentHeader -> Table 110 (Sales Shipment Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesShipmentHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 98.OptimGLEntLockForMultiuserEnv

IF condition: "Use Legacy G/L Entry Locking"
- Source: AllObjects.txt:39659
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InventorySetup.GET
- Source: AllObjects.txt:39662
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Use Legacy G/L Entry Locking") = True
    - Unresolved incoming values: InventorySetup.GET
  - Incoming path 2: IF ("Use Legacy G/L Entry Locking") = False
    - Unresolved incoming values: InventorySetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InventorySetup."Automatic Cost Posting"
- Source: AllObjects.txt:39663
- Table field references:
  - InventorySetup -> Table 313 (Inventory Setup).Automatic Cost Posting [Field 2, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Use Legacy G/L Entry Locking") = True -> IF (InventorySetup.GET) = True
    - Unresolved incoming values: InventorySetup."Automatic Cost Posting"
  - Incoming path 2: IF ("Use Legacy G/L Entry Locking") = False -> IF (InventorySetup.GET) = True
    - Unresolved incoming values: InventorySetup."Automatic Cost Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 3 | 0 |
| Table 110 — Sales Shipment Header | READ | 7 | 0 |
| Table 111 — Sales Shipment Line | READ | 5 | 0 |
| Table 112 — Sales Invoice Header | READ | 3 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 16 | 0 |
| Table 122 — Purch. Inv. Header | READ | 6 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 14 — Location | READ | 19 | 1 |
| Table 15 — G/L Account | READ | 11 | 0 |
| Table 156 — Resource | READ | 2 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 169 — Job Ledger Entry | READ | 1 | 0 |
| Table 17 — G/L Entry | READ | 5 | 1 |
| Table 18 — Customer | READ | 3 | 0 |
| Table 203 — Res. Ledger Entry | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 3 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 23 — Vendor | READ | 8 | 0 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 6 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 16 | 0 |
| Table 252 — General Posting Setup | READ | 4 | 0 |
| Table 262 — Intrastat Jnl. Batch | READ | 4 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 2 | 0 |
| Table 27 — Item | READ | 35 | 1 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | READ | 1 | 0 |
| Table 290 — VAT Amount Line | READ | 2 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 3 — Payment Terms | READ | 1 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 3 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 6 | 0 |
| Table 313 — Inventory Setup | READ | 5 | 0 |
| Table 32 — Item Ledger Entry | READ | 144 | 1 |
| Table 320 — Tax Jurisdiction | READ | 6 | 0 |
| Table 325 — VAT Posting Setup | READ | 10 | 0 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 76 | 1 |
| Table 337 — Reservation Entry | READ | 213 | 1 |
| Table 339 — Item Application Entry | READ | 36 | 0 |
| Table 343 — Item Application Entry History | READ | 2 | 0 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 25 | 0 |
| Table 36 — Sales Header | READ | 13 | 1 |
| Table 363 — Analysis View | READ | 2 | 0 |
| Table 365 — Analysis View Entry | READ | 1 | 0 |
| Table 366 — Analysis View Budget Entry | READ | 1 | 0 |
| Table 37 — Sales Line | READ | 39 | 0 |
| Table 38 — Purchase Header | READ | 11 | 0 |
| Table 39 — Purchase Line | READ | 210 | 1 |
| Table 4 — Currency | READ | 5 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 3 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 6 | 0 |
| Table 43 — Purch. Comment Line | READ | 25 | 0 |
| Table 436 — IC Inbox Purchase Header | READ | 6 | 0 |
| Table 44 — Sales Comment Line | READ | 12 | 0 |
| Table 454 — Approval Entry | READ | 5 | 0 |
| Table 46 — Item Register | READ | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | READ | 12 | 0 |
| Table 480 — Dimension Set Entry | READ | 39 | 1 |
| Table 50035 — Ownership Ledger Entry | READ | 7 | 1 |
| Table 5107 — Sales Header Archive | READ | 7 | 0 |
| Table 5108 — Sales Line Archive | READ | 6 | 0 |
| Table 5109 — Purchase Header Archive | READ | 7 | 0 |
| Table 5126 — Sales Comment Line Archive | READ | 6 | 0 |
| Table 5404 — Item Unit of Measure | READ | 3 | 0 |
| Table 5405 — Production Order | READ | 4 | 0 |
| Table 5406 — Prod. Order Line | READ | 11 | 0 |
| Table 5407 — Prod. Order Component | READ | 7 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 8 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 13 | 0 |
| Table 5600 — Fixed Asset | READ | 2 | 0 |
| Table 5601 — FA Ledger Entry | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5625 — Maintenance Ledger Entry | READ | 1 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | READ | 1 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 2 | 0 |
| Table 5714 — Responsibility Center | READ | 2 | 1 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 5 | 0 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5747 — Transfer Receipt Line | READ | 1 | 0 |
| Table 5748 — Inventory Comment Line | READ | 4 | 1 |
| Table 5765 — Warehouse Request | READ | 5 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 32 | 0 |
| Table 5769 — Warehouse Setup | READ | 6 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5802 — Value Entry | READ | 79 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 27 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 3 | 0 |
| Table 5832 — Capacity Ledger Entry | READ | 2 | 0 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 14 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5990 — Service Shipment Header | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 6 | 1 |
| Table 6504 — Serial No. Information | READ | 6 | 0 |
| Table 6505 — Lot No. Information | READ | 6 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 67 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 6650 — Return Shipment Header | READ | 2 | 0 |
| Table 6651 — Return Shipment Line | READ | 13 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 6661 — Return Receipt Line | READ | 1 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 9 | 0 |
| Table 7302 — Bin Content | READ | 42 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 4 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 26 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 14 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 34 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 5 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 14 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 33 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 2 | 0 |
| Table 7354 — Bin | READ | 12 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 83 — Item Journal Line | READ | 7 | 0 |
| Table 900 — Assembly Header | READ | 3 | 0 |
| Table 901 — Assembly Line | READ | 8 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 93 — Vendor Posting Group | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 4 | 0 |
| Table 99000754 — Work Center | READ | 5 | 0 |
| Table 99000758 — Machine Center | READ | 2 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 1003 — Job Planning Line | REF | 2 | 0 |
| Table 110 — Sales Shipment Header | REF | 2 | 0 |
| Table 111 — Sales Shipment Line | REF | 7 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 3 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 4 | 0 |
| Table 122 — Purch. Inv. Header | REF | 3 | 0 |
| Table 123 — Purch. Inv. Line | REF | 6 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 6 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 3 | 0 |
| Table 14 — Location | REF | 7 | 0 |
| Table 15 — G/L Account | REF | 7 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 5 | 0 |
| Table 167 — Job | REF | 10 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 210 — Job Journal Line | REF | 5 | 0 |
| Table 23 — Vendor | REF | 5 | 0 |
| Table 246 — Requisition Line | REF | 2 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 32 — Item Ledger Entry | REF | 8 | 0 |
| Table 36 — Sales Header | REF | 4 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 31 | 0 |
| Table 38 — Purchase Header | REF | 6 | 0 |
| Table 39 — Purchase Line | REF | 45 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 3 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 14 | 0 |
| Table 5407 — Prod. Order Component | REF | 31 | 0 |
| Table 5600 — Fixed Asset | REF | 3 | 0 |
| Table 5628 — Insurance | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 4 | 0 |
| Table 5723 — Product Group | REF | 1 | 1 |
| Table 5741 — Transfer Line | REF | 23 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 3 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 3 | 0 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 12 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 1 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 4 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 3 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 4 | 0 |
| Table 6661 — Return Receipt Line | REF | 3 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 8 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 7 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 3 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 2 | 0 |
| Table 83 — Item Journal Line | REF | 16 | 0 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 900 — Assembly Header | REF | 7 | 0 |
| Table 901 — Assembly Line | REF | 16 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 911 — Posted Assembly Line | REF | 3 | 0 |
| Table 99000754 — Work Center | REF | 4 | 0 |
| Table 99000829 — Planning Component | REF | 3 | 0 |
| Table 1001 — Job Task | RELATION | 2 | 0 |
| Table 110 — Sales Shipment Header | RELATION | 1 | 0 |
| Table 122 — Purch. Inv. Header | RELATION | 1 | 0 |
| Table 1222 — Posting Exch. Def | RELATION | 1 | 0 |
| Table 123 — Purch. Inv. Line | RELATION | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | RELATION | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 20 | 0 |
| Table 15 — G/L Account | RELATION | 12 | 0 |
| Table 167 — Job | RELATION | 6 | 0 |
| Table 18 — Customer | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 2 | 0 |
| Table 225 — Post Code | RELATION | 4 | 0 |
| Table 23 — Vendor | RELATION | 5 | 0 |
| Table 232 — Gen. Journal Batch | RELATION | 1 | 1 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 2 | 0 |
| Table 258 — Transaction Type | RELATION | 2 | 0 |
| Table 259 — Transport Method | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 29 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 2 | 0 |
| Table 284 — Area | RELATION | 2 | 0 |
| Table 285 — Transaction Specification | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 3 | 0 |
| Table 321 — Tax Group | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 22 | 0 |
| Table 349 — Dimension Value | RELATION | 10 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 3 | 0 |
| Table 413 — IC Partner | RELATION | 2 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 0 |
| Table 5401 — Item Variant | RELATION | 3 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 4 | 0 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 4 | 0 |
| Table 5606 — FA Posting Group | RELATION | 2 | 0 |
| Table 5611 — Depreciation Book | RELATION | 4 | 0 |
| Table 5626 — Maintenance | RELATION | 2 | 0 |
| Table 5628 — Insurance | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 2 | 0 |
| Table 5721 — Purchasing | RELATION | 2 | 0 |
| Table 5722 — Item Category | RELATION | 2 | 0 |
| Table 5723 — Product Group | RELATION | 2 | 0 |
| Table 5800 — Item Charge | RELATION | 2 | 0 |
| Table 5990 — Service Shipment Header | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 2 | 0 |
| Table 6650 — Return Shipment Header | RELATION | 1 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 14 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 80 — Gen. Journal Template | RELATION | 1 | 1 |
| Table 94 — Inventory Posting Group | RELATION | 2 | 0 |
| Table 99000754 — Work Center | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 38 — Purchase Header | SOURCE | 1 | 0 |
| Table 83 — Item Journal Line | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 8 | 0 |
| Table 111 — Sales Shipment Line | VAR | 5 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 4 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 10 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 11 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 11 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 3 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 18 | 0 |
| Table 15 — G/L Account | VAR | 6 | 0 |
| Table 156 — Resource | VAR | 2 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 169 — Job Ledger Entry | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 203 — Res. Ledger Entry | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 6 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 5 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 5 | 0 |
| Table 252 — General Posting Setup | VAR | 3 | 0 |
| Table 262 — Intrastat Jnl. Batch | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 1 | 0 |
| Table 27 — Item | VAR | 25 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 6 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 3 — Payment Terms | VAR | 1 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 4 | 0 |
| Table 313 — Inventory Setup | VAR | 6 | 0 |
| Table 32 — Item Ledger Entry | VAR | 100 | 0 |
| Table 320 — Tax Jurisdiction | VAR | 1 | 0 |
| Table 325 — VAT Posting Setup | VAR | 5 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 4 | 0 |
| Table 336 — Tracking Specification | VAR | 40 | 0 |
| Table 337 — Reservation Entry | VAR | 85 | 0 |
| Table 339 — Item Application Entry | VAR | 15 | 0 |
| Table 343 — Item Application Entry History | VAR | 1 | 0 |
| Table 348 — Dimension | VAR | 1 | 0 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 13 | 1 |
| Table 363 — Analysis View | VAR | 1 | 0 |
| Table 365 — Analysis View Entry | VAR | 1 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 29 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 55 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 169 | 0 |
| Table 4 — Currency | VAR | 11 | 0 |
| Table 410 — IC G/L Account | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 9 | 0 |
| Table 436 — IC Inbox Purchase Header | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 5 | 0 |
| Table 454 — Approval Entry | VAR | 1 | 0 |
| Table 46 — Item Register | VAR | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | VAR | 25 | 0 |
| Table 480 — Dimension Set Entry | VAR | 3 | 0 |
| Table 49 — Invoice Post. Buffer | VAR | 1 | 0 |
| Table 50035 — Ownership Ledger Entry | VAR | 2 | 1 |
| Table 50049 — Handheld Login | VAR | 1 | 1 |
| Table 5107 — Sales Header Archive | VAR | 5 | 0 |
| Table 5108 — Sales Line Archive | VAR | 2 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 4 | 0 |
| Table 5110 — Purchase Line Archive | VAR | 1 | 0 |
| Table 5125 — Purch. Comment Line Archive | VAR | 1 | 0 |
| Table 5126 — Sales Comment Line Archive | VAR | 2 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 3 | 0 |
| Table 5405 — Production Order | VAR | 6 | 0 |
| Table 5406 — Prod. Order Line | VAR | 11 | 0 |
| Table 5407 — Prod. Order Component | VAR | 13 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 5 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5601 — FA Ledger Entry | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5625 — Maintenance Ledger Entry | VAR | 1 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 3 | 0 |
| Table 5741 — Transfer Line | VAR | 8 | 0 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5745 — Transfer Shipment Line | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5747 — Transfer Receipt Line | VAR | 3 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 2 | 1 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 7 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 11 | 0 |
| Table 5769 — Warehouse Setup | VAR | 2 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 65 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | VAR | 2 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 7 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 1 | 0 |
| Table 5811 — Post Value Entry to G/L | VAR | 1 | 0 |
| Table 5814 — Inventory Period | VAR | 4 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 4 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 13 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5990 — Service Shipment Header | VAR | 2 | 0 |
| Table 5991 — Service Shipment Line | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 9 | 0 |
| Table 6504 — Serial No. Information | VAR | 4 | 0 |
| Table 6505 — Lot No. Information | VAR | 4 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 11 | 0 |
| Table 6508 — Value Entry Relation | VAR | 3 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6650 — Return Shipment Header | VAR | 7 | 0 |
| Table 6651 — Return Shipment Line | VAR | 6 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 6661 — Return Receipt Line | VAR | 2 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 5 | 0 |
| Table 7302 — Bin Content | VAR | 9 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 2 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 13 | 0 |
| Table 7312 — Warehouse Entry | VAR | 9 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 6 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 4 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 7 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 6 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 10 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 2 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 10 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 5 | 0 |
| Table 780 — Certificate of Supply | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 4 | 0 |
| Table 83 — Item Journal Line | VAR | 41 | 0 |
| Table 900 — Assembly Header | VAR | 3 | 0 |
| Table 901 — Assembly Line | VAR | 7 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 2 | 0 |
| Table 911 — Posted Assembly Line | VAR | 2 | 0 |
| Table 93 — Vendor Posting Group | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 4 | 0 |
| Table 99000754 — Work Center | VAR | 3 | 0 |
| Table 99000758 — Machine Center | VAR | 2 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 1 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 2 | 0 |
| Table 122 — Purch. Inv. Header | WRITE | 5 | 0 |
| Table 123 — Purch. Inv. Line | WRITE | 5 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | WRITE | 5 | 0 |
| Table 125 — Purch. Cr. Memo Line | WRITE | 5 | 0 |
| Table 17 — G/L Entry | WRITE | 1 | 1 |
| Table 263 — Intrastat Jnl. Line | WRITE | 1 | 0 |
| Table 27 — Item | WRITE | 1 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 5 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 15 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 7 | 0 |
| Table 337 — Reservation Entry | WRITE | 33 | 1 |
| Table 339 — Item Application Entry | WRITE | 3 | 0 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 36 — Sales Header | WRITE | 5 | 0 |
| Table 363 — Analysis View | WRITE | 2 | 0 |
| Table 365 — Analysis View Entry | WRITE | 1 | 0 |
| Table 366 — Analysis View Budget Entry | WRITE | 1 | 0 |
| Table 37 — Sales Line | WRITE | 6 | 1 |
| Table 39 — Purchase Line | WRITE | 29 | 1 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 1 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 5 | 0 |
| Table 44 — Sales Comment Line | WRITE | 3 | 0 |
| Table 46 — Item Register | WRITE | 2 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | WRITE | 4 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 3 | 0 |
| Table 50035 — Ownership Ledger Entry | WRITE | 1 | 1 |
| Table 50049 — Handheld Login | WRITE | 1 | 1 |
| Table 5107 — Sales Header Archive | WRITE | 1 | 0 |
| Table 5109 — Purchase Header Archive | WRITE | 1 | 0 |
| Table 5125 — Purch. Comment Line Archive | WRITE | 1 | 0 |
| Table 5126 — Sales Comment Line Archive | WRITE | 1 | 0 |
| Table 5407 — Prod. Order Component | WRITE | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | WRITE | 1 | 0 |
| Table 5410 — Prod. Order Capacity Need | WRITE | 3 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5748 — Inventory Comment Line | WRITE | 1 | 1 |
| Table 5765 — Warehouse Request | WRITE | 1 | 0 |
| Table 5802 — Value Entry | WRITE | 10 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | WRITE | 4 | 0 |
| Table 5811 — Post Value Entry to G/L | WRITE | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | WRITE | 2 | 0 |
| Table 5902 — Service Line | WRITE | 2 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 4 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 2 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 6650 — Return Shipment Header | WRITE | 2 | 0 |
| Table 6651 — Return Shipment Line | WRITE | 3 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |

## 6. Unresolved call targets

- `Codeunit 90.CreatePositiveEntry` → `Codeunit 7301`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 90.ArchiveUnpostedOrder | MODIFIED_STANDARD | Codeunit 5063.ArchPurchDocumentNoConfirm | STANDARD_UNCHANGED |
| Codeunit 90.CalcBaseQty | MODIFIED_STANDARD | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Codeunit 90.CheckCertificateOfSupplyStatus | MODIFIED_STANDARD | Table 780.InitFromPurchase | STANDARD_UNCHANGED |
| Codeunit 90.CheckCertificateOfSupplyStatus | MODIFIED_STANDARD | Table 780.SetRequired | STANDARD_UNCHANGED |
| Codeunit 90.CheckDimValuePosting | MODIFIED_STANDARD | Codeunit 408.CheckDimValuePosting | CHANGED |
| Codeunit 90.CheckSalesCertificateOfSupplyStatus | MODIFIED_STANDARD | Table 780.InitFromSales | STANDARD_UNCHANGED |
| Codeunit 90.CheckSalesCertificateOfSupplyStatus | MODIFIED_STANDARD | Table 780.SetRequired | STANDARD_UNCHANGED |
| Codeunit 90.CheckTrackingSpecification | MODIFIED_STANDARD | Codeunit 99000830.SignFactor | STANDARD_UNCHANGED |
| Codeunit 90.CreatePrepmtLines | MODIFIED_STANDARD | Codeunit 378.PrepmtGetAnyExtText | STANDARD_UNCHANGED |
| Codeunit 90.CreateWhseJnlLine | MODIFIED_STANDARD | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 90.CreateWhseJnlLine | MODIFIED_STANDARD | Codeunit 7302.CreateWhseJnlLine | CHANGED |
| Codeunit 90.GetCurrency | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 90.InsertICGenJnlLine | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 90.InsertPrepmtAdjInvPostingBuf | MODIFIED_STANDARD | Codeunit 444.GetCorrBalAccNo | STANDARD_UNCHANGED |
| Codeunit 90.InsertPrepmtAdjInvPostingBuf | MODIFIED_STANDARD | Codeunit 444.GetInvRoundingAccNo | STANDARD_UNCHANGED |
| Codeunit 90.InsertRcptEntryRelation | MODIFIED_STANDARD | Table 6507.TransferFieldsPurchRcptLine | STANDARD_UNCHANGED |
| Codeunit 90.InsertReturnEntryRelation | MODIFIED_STANDARD | Table 6507.TransferFieldsReturnShptLine | STANDARD_UNCHANGED |
| Codeunit 90.InsertTrackingSpecification | MODIFIED_STANDARD | Table 336.InitQtyToShip | STANDARD_UNCHANGED |
| Codeunit 90.InvoiceRounding | MODIFIED_STANDARD | Table 4.InvoiceRoundingDirection | STANDARD_UNCHANGED |
| Codeunit 90.PostItemCharge | MODIFIED_STANDARD | Codeunit 90.PostItemJnlLine | CHANGED |
| Codeunit 90.PostItemChargePerTransfer | MODIFIED_STANDARD | Codeunit 90.PostItemJnlLine | CHANGED |
| Codeunit 90.PostItemJnlLine | CHANGED | Codeunit 22.CollectTrackingSpecification | MODIFIED_STANDARD |
| Codeunit 90.PostItemJnlLine | CHANGED | Codeunit 90.CalcBaseQty | MODIFIED_STANDARD |
| Codeunit 90.PostItemJnlLine | CHANGED | Codeunit 90.ClearItemChargeAssgntFilter | MODIFIED_STANDARD |
| Codeunit 90.PostItemJnlLine | CHANGED | Codeunit 90.CreatePositiveEntry | MODIFIED_STANDARD |
| Codeunit 90.PostItemJnlLine | CHANGED | Codeunit 90.CreateWhseJnlLine | MODIFIED_STANDARD |
| Codeunit 90.PostItemJnlLine | CHANGED | Codeunit 90.GetItemChargeLine | MODIFIED_STANDARD |
| Codeunit 90.PostItemJnlLine | CHANGED | Codeunit 90.GetLocation | MODIFIED_STANDARD |
| Codeunit 90.PostItemJnlLine | CHANGED | Codeunit 90.PostItemChargePerOrder | MODIFIED_STANDARD |
| Codeunit 90.PostItemJnlLine | CHANGED | Codeunit 90.PostItemJrnlLineJobConsumption | MODIFIED_STANDARD |
| Codeunit 90.PostItemJnlLine | CHANGED | Codeunit 90.RevertWarehouseEntry | MODIFIED_STANDARD |
| Codeunit 90.PostItemJnlLine | CHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Codeunit 90.RoundAmount | CHANGED | Codeunit 90.IncrAmount | MODIFIED_STANDARD |
| Codeunit 90.RoundAmount | CHANGED | Codeunit 90.Increment | MODIFIED_STANDARD |
| Codeunit 90.RoundAmount | CHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Codeunit 90.SumPurchLines2 | MODIFIED_STANDARD | Codeunit 90.RoundAmount | CHANGED |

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

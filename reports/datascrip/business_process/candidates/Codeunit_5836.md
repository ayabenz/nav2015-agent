# NAV Business Process: Codeunit 5836

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5836`
- Maximum call depth: `5`
- Procedures discovered: `75`
- CALL edges: `55`
- Procedures with condition analysis: `75`
- Table metadata loaded: `62`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 75 |
| Call edges | 55 |
| Tables referenced | 62 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 2 |
| Table usage INSERT | 1 |
| Table usage MODIFYALL | 1 |
| Table usage READ | 138 |
| Table usage REF | 11 |
| Table usage RELATION | 20 |
| Table usage VALIDATE | 2 |
| Table usage VAR | 161 |
| Table usage WRITE | 4 |
| Source effect exit | 66 |
| Source effect object_run | 3 |
| Source effect record_calculation | 1 |
| Source effect record_filter | 51 |
| Source effect record_lookup | 18 |
| Source effect record_validation | 7 |
| Source effect record_write | 3 |

## 3. Procedure call paths

### Codeunit 5836.AdjustForRevNegCon

- Depth: 0
- Call path: Codeunit 5836.AdjustForRevNegCon
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 3 |
| Table 5802 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:1124` — `ValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:1125` — `ItemLedgEntry.SETRANGE(Positive,TRUE);`
- **record_filter** — IF (ItemLedgEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:1127-1128` — `REPEAT
          ValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntry."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:1129` — `ValueEntry.SETRANGE("Entry Type",ValueEntry."Entry Type"::Revaluation);`

---

### Codeunit 5836.CalcActNeededQtyBase

- Depth: 0
- Call path: Codeunit 5836.CalcActNeededQtyBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:414` — `EXIT(CalcQtyAdjdForBOMScrap(OutputQtyBase * CompQtyBasePerMfgQtyBase,ProdOrderComp."Scrap %"));`

---

### Codeunit 5836.CalcActOperOutputAndScrap

- Depth: 0
- Call path: Codeunit 5836.CalcActOperOutputAndScrap
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:388-390` — `WITH CapLedgEntry DO BEGIN
        IF ProdOrderLine.Status < ProdOrderLine.Status::Released THEN
          EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:405` — `EXIT(OutputQtyBase);`

---

### Codeunit 5836.CalcActOutputQtyBase

- Depth: 0
- Call path: Codeunit 5836.CalcActOutputQtyBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:367-369` — `WITH CapLedgEntry DO BEGIN
        IF ProdOrderLine.Status < ProdOrderLine.Status::Released THEN
          EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:380` — `EXIT("Output Quantity");`

---

### Codeunit 5836.CalcActTimeAndQtyBase

- Depth: 0
- Call path: Codeunit 5836.CalcActTimeAndQtyBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcBayangnSalesInvLineCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcBayangnSalesInvLineCostLCY
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:1143-1145` — `WITH BayanganSalesInvLine DO BEGIN
        IF Quantity = 0 THEN
          EXIT(0);`

---

### Codeunit 5836.CalcCompItemQtyBase

- Depth: 0
- Call path: Codeunit 5836.CalcCompItemQtyBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000764 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:449-451` — `WITH ProdBOMComponent DO BEGIN
        IF (RtngNo <> '') AND AdjdForRtngScrap THEN BEGIN
          RtngLine.SETRANGE("Routing No.",RtngNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:452` — `RtngLine.SETRANGE("Version Code",VersionMgt.GetRtngVersion(RtngNo,CalculationDate,TRUE));`
- **record_filter** — IF (NOT RtngLine.ISEMPTY) THEN → IF ("Routing Link Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:455` — `RtngLine.SETRANGE("Routing Link Code","Routing Link Code");`
- **record_lookup** — IF (NOT RtngLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:456` — `OK := RtngLine.FINDFIRST;`
- **record_filter** — IF (NOT RtngLine.ISEMPTY) THEN → IF (NOT OK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:458` — `RtngLine.SETRANGE("Routing Link Code");`
- **record_lookup** — IF (NOT RtngLine.ISEMPTY) THEN → IF (NOT OK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:459` — `OK := RtngLine.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:467-468` — `EXIT(
          CalcQtyAdjdForBOMScrap(MfgItemQtyBase * Quantity * GetQtyPerUnitOfMeasure,"Scrap %"));`

---

### Codeunit 5836.CalcCostTime

- Depth: 0
- Call path: Codeunit 5836.CalcCostTime
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcCustActualCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcCustActualCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:940` — `EXIT("Cost Amount (Actual)");`

---

### Codeunit 5836.CalcCustAdjmtCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcCustAdjmtCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:899` — `EXIT("Cost Amount (Actual)");`

---

### Codeunit 5836.CalcCustLedgActualCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcCustLedgActualCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:911` — `ValueEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:912` — `ValueEntry.SETRANGE("Document No.","Document No.");`
- **record_filter** — IF ("Document Type" = "Document Type"::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:914-917` — `ValueEntry.SETFILTER(
            "Document Type",
            '%1|%2',
            ValueEntry."Document Type"::"Sales Invoice",ValueEntry."Document Type"::"Service Invoice")`
- **record_filter** — IF ("Document Type" = "Document Type"::Invoice) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:919-922` — `ValueEntry.SETFILTER(
            "Document Type",
            '%1|%2',
            ValueEntry."Document Type"::"Sales Credit Memo",ValueEntry."Document Type"::"Service Credit Memo");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:923` — `ValueEntry.SETFILTER("Entry Type",'<> %1',ValueEntry."Entry Type"::Revaluation);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:924` — `EXIT(SumValueEntriesCostAmt(ValueEntry));`

---

### Codeunit 5836.CalcCustLedgAdjmtCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcCustLedgAdjmtCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:868` — `ValueEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:869` — `ValueEntry.SETRANGE("Document No.","Document No.");`
- **record_filter** — IF ("Document Type" = "Document Type"::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:871-874` — `ValueEntry.SETFILTER(
            "Document Type",
            '%1|%2',
            ValueEntry."Document Type"::"Sales Invoice",ValueEntry."Document Type"::"Service Invoice")`
- **record_filter** — IF ("Document Type" = "Document Type"::Invoice) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:876-879` — `ValueEntry.SETFILTER(
            "Document Type",
            '%1|%2',
            ValueEntry."Document Type"::"Sales Credit Memo",ValueEntry."Document Type"::"Service Credit Memo");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:880` — `ValueEntry.SETRANGE(Adjustment,TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:881` — `EXIT(SumValueEntriesCostAmt(ValueEntry));`

---

### Codeunit 5836.CalcDirCost

- Depth: 0
- Call path: Codeunit 5836.CalcDirCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:521` — `EXIT(Cost - OvhdCost - VarPurchCost);`

---

### Codeunit 5836.CalcDirUnitCost

- Depth: 0
- Call path: Codeunit 5836.CalcDirUnitCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:526` — `EXIT((UnitCost - OvhdRate) / (1 + IndirCostPct / 100));`

---

### Codeunit 5836.CalcOutputQtyBaseOnPurchOrder

- Depth: 0
- Call path: Codeunit 5836.CalcOutputQtyBaseOnPurchOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:352-354` — `REPEAT
            IF Item."No." <> "No." THEN
              Item.GET("No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:359` — `EXIT(OutstandingBaseQty);`

---

### Codeunit 5836.CalcOvhdCost

- Depth: 0
- Call path: Codeunit 5836.CalcOvhdCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:531` — `EXIT(DirCost * IndirCostPct / 100 + OvhdRate * QtyBase);`

---

### Codeunit 5836.CalcPostedDocLineCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcPostedDocLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:797` — `ValueEntry.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:798` — `ValueEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`

---

### Codeunit 5836.CalcProdOrderActTimeUsed

- Depth: 0
- Call path: Codeunit 5836.CalcProdOrderActTimeUsed
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000754 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:292-294` — `WITH CapLedgEntry DO BEGIN
        IF ProdOrder.Status < ProdOrder.Status::Released THEN
          EXIT(0);`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:300-303` — `REPEAT
            IF Type = Type::"Work Center" THEN BEGIN
              IF NOT WorkCenter.GET("No.") THEN
                CLEAR(WorkCenter);`
- **object_run** — IF (DrillDown) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:320` — `PAGE.RUN(0,CapLedgEntry,Quantity)`
- **exit** — IF (DrillDown) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:322` — `EXIT(Qty);`

---

### Codeunit 5836.CalcProdOrderExpCapNeed

- Depth: 0
- Call path: Codeunit 5836.CalcProdOrderExpCapNeed
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5409 | READ | 4 |
| Table 5410 | READ | 9 |
| Table 99000754 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:234-236` — `WITH ProdOrder DO
        IF Status <> Status::Finished THEN BEGIN
          ProdOrderCapNeed.SETRANGE(Status,Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:237` — `ProdOrderCapNeed.SETRANGE("Prod. Order No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:238` — `ProdOrderCapNeed.SETFILTER(Type,GETFILTER("Capacity Type Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:239` — `ProdOrderCapNeed.SETFILTER("No.","Capacity No. Filter");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:240` — `ProdOrderCapNeed.SETFILTER("Work Center No.","Work Center Filter");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:241` — `ProdOrderCapNeed.SETFILTER(Date,GETFILTER("Date Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:242` — `ProdOrderCapNeed.SETRANGE("Requested Only",FALSE);`
- **record_lookup** — IF (ProdOrderCapNeed.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:244-247` — `REPEAT
              IF ProdOrderCapNeed.Type = ProdOrderCapNeed.Type::"Work Center" THEN BEGIN
                IF NOT WorkCenter.GET(ProdOrderCapNeed."No.") THEN
                  CLEAR(WorkCenter);`
- **object_run** — IF (DrillDown) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:258` — `PAGE.RUN(0,ProdOrderCapNeed,ProdOrderCapNeed."Needed Time")`
- **exit** — IF (DrillDown) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:260` — `EXIT(NeededTime);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:262` — `ProdOrderRtngLine.SETRANGE(Status,Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:263` — `ProdOrderRtngLine.SETRANGE("Prod. Order No.","No.");`
- **record_lookup** — IF (ProdOrderRtngLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:265-268` — `REPEAT
              IF ProdOrderRtngLine.Type = ProdOrderRtngLine.Type::"Work Center" THEN BEGIN
                IF NOT WorkCenter.GET(ProdOrderRtngLine."No.") THEN
                  CLEAR(WorkCenter);`
- **object_run** — IF (DrillDown) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:279` — `PAGE.RUN(0,ProdOrderRtngLine,ProdOrderRtngLine."Expected Capacity Need")`
- **exit** — IF (DrillDown) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:281` — `EXIT(ExpectedCapNeed);`

---

### Codeunit 5836.CalcProdOrderLineActCost

- Depth: 0
- Call path: Codeunit 5836.CalcProdOrderLineActCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (ProdOrderLine.Status < ProdOrderLine.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:205` — `EXIT;`

---

### Codeunit 5836.CalcProdOrderLineExpCost

- Depth: 0
- Call path: Codeunit 5836.CalcProdOrderLineExpCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 6 |
| Table 5409 | READ | 6 |
| Table 99000754 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:145-146` — `WITH ProdOrderLine DO BEGIN
        ProdOrderComp.SETCURRENTKEY(Status,"Prod. Order No.","Prod. Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:147` — `ProdOrderComp.SETRANGE(Status,Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:148` — `ProdOrderComp.SETRANGE("Prod. Order No.","Prod. Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:149` — `ProdOrderComp.SETRANGE("Prod. Order Line No.","Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:155` — `ProdOrderRtngLine.SETRANGE(Status,Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:156` — `ProdOrderRtngLine.SETRANGE("Prod. Order No.","Prod. Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:157` — `ProdOrderRtngLine.SETRANGE("Routing No.","Routing No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:158` — `ProdOrderRtngLine.SETRANGE("Routing Reference No.","Routing Reference No.");`

---

### Codeunit 5836.CalcProdOrderLineStdCost

- Depth: 0
- Call path: Codeunit 5836.CalcProdOrderLineStdCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5896 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:106-110` — `WITH ProdOrderLine DO BEGIN
        IF InvtAdjmtEntryOrder.GET(InvtAdjmtEntryOrder."Order Type"::Production,"Prod. Order No.","Line No.") AND
           InvtAdjmtEntryOrder."Completely Invoiced"
        THEN BEGIN
          Item."Single-Level Material Cost" := InvtAdjmtEntryOrder."Single-Level Material Cost";`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:117` — `Item.GET("Item No.");`

---

### Codeunit 5836.CalcQtyAdjdForBOMScrap

- Depth: 0
- Call path: Codeunit 5836.CalcQtyAdjdForBOMScrap
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:511` — `EXIT(Qty * (1 + ScrapPct / 100));`

---

### Codeunit 5836.CalcQtyAdjdForRoutingScrap

- Depth: 0
- Call path: Codeunit 5836.CalcQtyAdjdForRoutingScrap
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:516` — `EXIT(Qty * (1 + ScrapFactorPctAccum) + FixedScrapQtyAccum);`

---

### Codeunit 5836.CalcReturnRcptLineCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcReturnRcptLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:768-770` — `WITH ReturnRcptLine DO BEGIN
        IF (Quantity = 0) OR (Type = Type::"Charge (Item)") THEN
          EXIT(0);`
- **exit** — IF (Type = Type::Item) THEN → IF (ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:775` — `EXIT(0);`

---

### Codeunit 5836.CalcSalesCrMemoLineCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcSalesCrMemoLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:832-834` — `WITH SalesCrMemoLine DO BEGIN
        IF Quantity = 0 THEN
          EXIT(0);`

---

### Codeunit 5836.CalcSalesInvLineCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcSalesInvLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:816-818` — `WITH SalesInvLine DO BEGIN
        IF Quantity = 0 THEN
          EXIT(0);`

---

### Codeunit 5836.CalcSalesLineCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcSalesLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcSalesLineRcptAdjCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcSalesLineRcptAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcSalesLineShptAdjCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcSalesLineShptAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcSalesShptLineCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcSalesShptLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:746-748` — `WITH SalesShptLine DO BEGIN
        IF (Quantity = 0) OR (Type = Type::"Charge (Item)") THEN
          EXIT(0);`
- **exit** — IF (Type = Type::Item) THEN → IF (ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:753` — `EXIT(0);`

---

### Codeunit 5836.CalcServCrMemoLineCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcServCrMemoLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:848-850` — `WITH ServCrMemoLine DO BEGIN
        IF Quantity = 0 THEN
          EXIT(0);`

---

### Codeunit 5836.CalcServInvLineCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcServInvLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:1108-1110` — `WITH ServInvLine DO BEGIN
        IF Quantity = 0 THEN
          EXIT(0);`

---

### Codeunit 5836.CalcServLineCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcServLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcServLineShptAdjCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcServLineShptAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcServShptLineCostLCY

- Depth: 0
- Call path: Codeunit 5836.CalcServShptLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:1086-1088` — `WITH ServShptLine DO BEGIN
        IF Quantity = 0 THEN
          EXIT(0);`
- **exit** — IF (Type = Type::Item) THEN → IF (ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:1093` — `EXIT(0);`

---

### Codeunit 5836.CalcShareOfTotalCapCost

- Depth: 0
- Call path: Codeunit 5836.CalcShareOfTotalCapCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcUnitCost

- Depth: 0
- Call path: Codeunit 5836.CalcUnitCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:536` — `EXIT(ROUND(DirCost * (1 + IndirCostPct / 100) + OvhdRate,RndgPrec));`

---

### Codeunit 5836.GetCapacityUoM

- Depth: 0
- Call path: Codeunit 5836.GetCapacityUoM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000754 | READ | 1 |

---

### Codeunit 5836.GetDocType

- Depth: 0
- Call path: Codeunit 5836.GetDocType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | REF | 1 |
| Table 112 | REF | 1 |
| Table 114 | REF | 1 |
| Table 120 | REF | 1 |
| Table 122 | REF | 1 |
| Table 124 | REF | 1 |
| Table 5744 | REF | 1 |
| Table 5746 | REF | 1 |
| Table 6650 | REF | 1 |
| Table 6660 | REF | 1 |
| Table 910 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:973-976` — `WITH ItemLedgEntry DO
        CASE TableNo OF
          DATABASE::"Purch. Rcpt. Header":
            EXIT("Document Type"::"Purchase Receipt");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:977-978` — `DATABASE::"Purch. Inv. Header":
            EXIT("Document Type"::"Purchase Invoice");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:979-980` — `DATABASE::"Purch. Cr. Memo Hdr.":
            EXIT("Document Type"::"Purchase Credit Memo");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:981-982` — `DATABASE::"Return Shipment Header":
            EXIT("Document Type"::"Purchase Return Shipment");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:983-984` — `DATABASE::"Sales Shipment Header":
            EXIT("Document Type"::"Sales Shipment");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:985-986` — `DATABASE::"Sales Invoice Header":
            EXIT("Document Type"::"Sales Invoice");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:987-988` — `DATABASE::"Sales Cr.Memo Header":
            EXIT("Document Type"::"Sales Credit Memo");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:989-990` — `DATABASE::"Return Receipt Header":
            EXIT("Document Type"::"Sales Return Receipt");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:991-992` — `DATABASE::"Transfer Shipment Header":
            EXIT("Document Type"::"Transfer Shipment");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:993-994` — `DATABASE::"Transfer Receipt Header":
            EXIT("Document Type"::"Transfer Receipt");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:995-996` — `DATABASE::"Posted Assembly Header":
            EXIT("Document Type"::"Posted Assembly");`

---

### Codeunit 5836.GetRndgSetup

- Depth: 0
- Call path: Codeunit 5836.GetRndgSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (RndgSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:542` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:543` — `GLSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:544` — `GLSetup.TESTFIELD("Amount Rounding Precision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:545` — `GLSetup.TESTFIELD("Unit-Amount Rounding Precision");`
- **record_lookup** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:547` — `Currency.GET(GLSetup."Additional Reporting Currency");`
- **record_validation** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:548` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **record_validation** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:549` — `Currency.TESTFIELD("Unit-Amount Rounding Precision");`

---

### Codeunit 5836.IsSameDocLineItemLedgEntry

- Depth: 0
- Call path: Codeunit 5836.IsSameDocLineItemLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:586-599` — `WITH ItemLedgEntry2 DO
        EXIT(
          ("Document Type" = ItemLedgEntry."Document Type") AND
          ("Document No." = ItemLedgEntry."Document No.") AND
          ("Document Line No." = ItemLedgEntry."Document Line No.") AND
          ("Posting Date" = ItemLedgEntry."Posting Date") AND
          ("Source Type" = ItemLedgEntry."Source Type") AND
          ("Source No." = ItemLedgEntry."Source No.") AND
          ("Entry Type" = ItemLedgEntry."Entry Type") AND
          ("Item No." = ItemLedgEntry."Item No.") AND
          ("Location Code" = ItemLedgEntry."Location Code") AND
          ("Variant Code" = ItemLedgEntry."Variant Code") AND
          (QtyBase = Quantity + ItemLedgEntry.Quantity) AND
          (Quantity = "Invoiced Quantity"));`

---

### Codeunit 5836.NonInvtblCostAmt

- Depth: 0
- Call path: Codeunit 5836.NonInvtblCostAmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:955` — `EXIT("Cost Amount (Non-Invtbl.)");`

---

### Codeunit 5836.ResourceCostPerUnit

- Depth: 0
- Call path: Codeunit 5836.ResourceCostPerUnit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 156 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:27` — `Resource.GET(No);`

---

### Codeunit 5836.RoutingCostPerUnit

- Depth: 0
- Call path: Codeunit 5836.RoutingCostPerUnit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000754 | READ | 1 |
| Table 99000758 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — CASE (Type) = Type::"Work Center" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:41` — `WorkCenter.GET(No);`
- **record_lookup** — CASE (Type) = Type::"Machine Center" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:43` — `MachineCenter.GET(No);`

---

### Codeunit 5836.RoutingCostPerUnit2

- Depth: 0
- Call path: Codeunit 5836.RoutingCostPerUnit2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — CASE (Type) = Type::"Machine Center" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:66` — `MachineCenter.TESTFIELD("Work Center No.");`

---

### Codeunit 5836.SplitItemLedgerEntriesExist

- Depth: 0
- Call path: Codeunit 5836.SplitItemLedgerEntriesExist
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (ItemLedgEntryNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:567` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:568` — `TempItemLedgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:569` — `TempItemLedgEntry.DELETEALL;`
- **record_write** — IF (ItemLedgEntry.GET(ItemLedgEntryNo) AND (ItemLedgEntry.Quantity <> QtyBase)) THEN → IF (ItemLedgEntry2.GET(ItemLedgEntry."Entry No." - 1) AND
           IsSameDocLineItemLedgEntry(ItemLedgEntry,ItemLedgEntry2,QtyBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:575` — `TempItemLedgEntry.INSERT;`
- **record_write** — IF (ItemLedgEntry.GET(ItemLedgEntryNo) AND (ItemLedgEntry.Quantity <> QtyBase)) THEN → IF (ItemLedgEntry2.GET(ItemLedgEntry."Entry No." - 1) AND
           IsSameDocLineItemLedgEntry(ItemLedgEntry,ItemLedgEntry2,QtyBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:577` — `TempItemLedgEntry.INSERT;`
- **exit** — IF (ItemLedgEntry.GET(ItemLedgEntryNo) AND (ItemLedgEntry.Quantity <> QtyBase)) THEN → IF (ItemLedgEntry2.GET(ItemLedgEntry."Entry No." - 1) AND
           IsSameDocLineItemLedgEntry(ItemLedgEntry,ItemLedgEntry2,QtyBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:578` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:581` — `EXIT(FALSE);`

---

### Codeunit 5836.SumValueEntriesCostAmt

- Depth: 0
- Call path: Codeunit 5836.SumValueEntriesCostAmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:966` — `EXIT(CostAmt);`

---

### Codeunit 5836.TransferCost

- Depth: 0
- Call path: Codeunit 5836.TransferCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 1
- Call path: Codeunit 5836.CalcOutputQtyBaseOnPurchOrder → Codeunit 5402.GetQtyPerUnitOfMeasure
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

### Codeunit 5896.CalcActualUsageCosts

- Depth: 1
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5896.CalcOutputQty

- Depth: 1
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcOutputQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000755.QtyperTimeUnitofMeasure

- Depth: 1
- Call path: Codeunit 5836.CalcCostTime → Codeunit 99000755.QtyperTimeUnitofMeasure
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000754 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000755.txt:25` — `WorkCenter.GET(WorkCenterNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000755.txt:27` — `EXIT(TimeFactor(UnitOfMeasureCode) / TimeFactor(WorkCenter."Unit of Measure Code"));`

---

### Codeunit 99000755.TimeFactor

- Depth: 1
- Call path: Codeunit 5836.CalcProdOrderActTimeUsed → Codeunit 99000755.TimeFactor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000780 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (UnitOfMeasureCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000755.txt:35` — `EXIT(1);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000755.txt:37` — `CapUnitOfMeasure.GET(UnitOfMeasureCode);`
- **exit** — CASE (CapUnitOfMeasure.Type) = CapUnitOfMeasure.Type::Minutes (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000755.txt:41` — `EXIT(60000);`
- **exit** — CASE (CapUnitOfMeasure.Type) = CapUnitOfMeasure.Type::"100/Hour" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000755.txt:43` — `EXIT(36000);`
- **exit** — CASE (CapUnitOfMeasure.Type) = CapUnitOfMeasure.Type::Hours (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000755.txt:45` — `EXIT(3600000);`
- **exit** — CASE (CapUnitOfMeasure.Type) = CapUnitOfMeasure.Type::Days (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000755.txt:47` — `EXIT(86400000);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000755.txt:49` — `EXIT(1);`

---

### Codeunit 99000756.GetRtngVersion

- Depth: 1
- Call path: Codeunit 5836.CalcCompItemQtyBase → Codeunit 99000756.GetRtngVersion
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000786 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:56` — `RtngVersion.SETCURRENTKEY("Routing No.","Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:57` — `RtngVersion.SETRANGE("Routing No.",RoutingNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:58` — `RtngVersion.SETFILTER("Starting Date",'%1|..%2',0D,Date);`
- **record_filter** — IF (OnlyCertified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:60` — `RtngVersion.SETRANGE(Status,RtngVersion.Status::Certified)`
- **record_filter** — IF (OnlyCertified) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:62` — `RtngVersion.SETFILTER(Status,'<>%1',RtngVersion.Status::Closed);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:67` — `EXIT(RtngVersion."Version Code");`

---

### Codeunit 5896.CalcActualCapacityCosts

- Depth: 2
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Codeunit 5896.CalcActualCapacityCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5896.CalcActualMaterialCosts

- Depth: 2
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Codeunit 5896.CalcActualMaterialCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — IF (FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5896.txt:245-246` — `REPEAT
            ValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5896.txt:247` — `ValueEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5896.txt:248` — `ValueEntry.SETFILTER("Entry Type",'<>%1',ValueEntry."Entry Type"::Rounding);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5896.txt:249` — `ValueEntry.CALCSUMS("Cost Amount (Actual)","Cost Amount (Actual) (ACY)");`

---

### Table 5896.CalcDirectCostFromCostShares

- Depth: 2
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcDirectCostFromCostShares
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.CalcIndirectCostFromCostShares

- Depth: 2
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcIndirectCostFromCostShares
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.CalcOvhdCost

- Depth: 2
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcOvhdCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.CalcUnitCost

- Depth: 2
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcUnitCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.RoundCosts

- Depth: 2
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Table 5896.RoundCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5896.AdjustForRevNegCon

- Depth: 3
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Codeunit 5896.CalcActualMaterialCosts → Codeunit 5896.AdjustForRevNegCon
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5896.CalcShareOfCapCost

- Depth: 3
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Codeunit 5896.CalcActualCapacityCosts → Codeunit 5896.CalcShareOfCapCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Assembly) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5896.txt:327` — `EXIT(1);`

---

### Table 5896.AddSingleLvlCapacityCost

- Depth: 3
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Codeunit 5896.CalcActualCapacityCosts → Table 5896.AddSingleLvlCapacityCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.AddSingleLvlCapOvhdCost

- Depth: 3
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Codeunit 5896.CalcActualCapacityCosts → Table 5896.AddSingleLvlCapOvhdCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.AddSingleLvlMaterialCost

- Depth: 3
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Codeunit 5896.CalcActualMaterialCosts → Table 5896.AddSingleLvlMaterialCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.AddSingleLvlSubcontrdCost

- Depth: 3
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Codeunit 5896.CalcActualCapacityCosts → Table 5896.AddSingleLvlSubcontrdCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.CalcCurrencyFactor

- Depth: 3
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcOvhdCost → Table 5896.CalcCurrencyFactor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:197` — `OutputItemLedgEntry.SETCURRENTKEY("Order Type","Order No.","Order Line No.","Entry Type");`
- **record_filter** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:198` — `OutputItemLedgEntry.SETRANGE("Order Type","Order Type");`
- **record_filter** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:199` — `OutputItemLedgEntry.SETRANGE("Order No.","Order No.");`
- **record_filter** — IF (GLSetup."Additional Reporting Currency" <> '') THEN → IF ("Order Type" = "Order Type"::Production) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:201` — `OutputItemLedgEntry.SETRANGE("Order Line No.","Order Line No.");`
- **record_filter** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:202` — `OutputItemLedgEntry.SETRANGE("Entry Type",OutputItemLedgEntry."Entry Type"::Output);`
- **exit** — IF (GLSetup."Additional Reporting Currency" <> '') THEN → IF (OutputItemLedgEntry.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:204` — `EXIT(CurrExchRate.ExchangeRate(OutputItemLedgEntry."Posting Date",GLSetup."Additional Reporting Currency"));`

---

### Table 5896.GetRoundingPrecision

- Depth: 3
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcOvhdCost → Table 5896.GetRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:340` — `GLSetup.GET;`
- **record_lookup** — IF (GLSetup."Additional Reporting Currency" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:344` — `Currency.GET(GLSetup."Additional Reporting Currency");`

---

### Table 5896.RoundAmounts

- Depth: 3
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Table 5896.RoundCosts → Table 5896.RoundAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.ExchangeRate

- Depth: 4
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcOvhdCost → Table 5896.CalcCurrencyFactor → Table 330.ExchangeRate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:251` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:280` — `EXIT(CurrencyFactor);`

---

### Table 4.CheckAmountRoundingPrecision

- Depth: 4
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcOvhdCost → Table 5896.GetRoundingPrecision → Table 4.CheckAmountRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5896.RoundCost

- Depth: 4
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Table 5896.RoundCosts → Table 5896.RoundAmounts → Table 5896.RoundCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Cost <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5896.txt:375` — `EXIT(Cost);`

---

### Table 330.FindCurrency

- Depth: 5
- Call path: Codeunit 5836.CalcProdOrderLineActCost → Codeunit 5896.CalcActualUsageCosts → Table 5896.CalcOvhdCost → Table 5896.CalcCurrencyFactor → Table 330.ExchangeRate → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 5836.AdjustForRevNegCon

IF condition: ItemLedgEntry.FINDSET
- Source: Codeunit5836.txt:1126
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry.FINDSET
- Source: Codeunit5836.txt:1130
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 2: IF (ItemLedgEntry.FINDSET) = False
    - Unresolved incoming values: ValueEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcActOperOutputAndScrap

IF condition: FIND('-')
- Source: Codeunit5836.txt:400
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcActTimeAndQtyBase

IF condition: FIND('-')
- Source: Codeunit5836.txt:432
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcBayangnSalesInvLineCostLCY

IF condition: Type IN [Type::Item,Type::"Charge (Item)"]
- Source: Codeunit5836.txt:1147
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcCompItemQtyBase

IF condition: NOT RtngLine.ISEMPTY
- Source: Codeunit5836.txt:453
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RtngLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Routing Link Code" <> ''
- Source: Codeunit5836.txt:454
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RtngLine.ISEMPTY) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OK
- Source: Codeunit5836.txt:457
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RtngLine.ISEMPTY) = True -> IF ("Routing Link Code" <> '') = True
    - OK := RtngLine.FINDFIRST (source line 456)
      - Upstream RtngLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF (NOT RtngLine.ISEMPTY) = True -> IF ("Routing Link Code" <> '') = False
    - OK := RtngLine.FINDFIRST (source line 456)
      - Upstream RtngLine.FINDFIRST has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Codeunit5836.txt:462
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RtngLine.ISEMPTY) = True -> IF ("Routing Link Code" <> '') = True -> IF (NOT OK) = True
    - OK := RtngLine.FINDFIRST (source line 459)
      - Upstream RtngLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF (NOT RtngLine.ISEMPTY) = True -> IF ("Routing Link Code" <> '') = False -> IF (NOT OK) = True
    - OK := RtngLine.FINDFIRST (source line 459)
      - Upstream RtngLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF (NOT RtngLine.ISEMPTY) = True -> IF ("Routing Link Code" <> '') = True -> IF (NOT OK) = False
    - OK := RtngLine.FINDFIRST (source line 456)
      - Upstream RtngLine.FINDFIRST has no tracked assignment on this path
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcCostTime

IF condition: ConcurrentCapacities = 0
- Source: Codeunit5836.txt:477
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ConcurrentCapacities
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: UnitCostCalculation
- Source: Codeunit5836.txt:480
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RtngLotSize = 0
- Source: Codeunit5836.txt:483
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ConcurrentCapacities = 0) = False -> CASE UnitCostCalculation IN (UnitCostCalculation::Time)
    - Unresolved incoming values: RtngLotSize
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostInclSetup
- Source: Codeunit5836.txt:496
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ConcurrentCapacities = 0) = False -> CASE UnitCostCalculation IN (UnitCostCalculation::Time) -> IF (RtngLotSize = 0) = True
    - Unresolved incoming values: CostInclSetup
  - Incoming path 2: IF (ConcurrentCapacities = 0) = False -> CASE UnitCostCalculation IN (UnitCostCalculation::Time) -> IF (RtngLotSize = 0) = False
    - Unresolved incoming values: CostInclSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcCustLedgActualCostLCY

IF condition: "Document Type" = "Document Type"::Invoice
- Source: Codeunit5836.txt:913
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcCustLedgAdjmtCostLCY

IF condition: "Document Type" = "Document Type"::Invoice
- Source: Codeunit5836.txt:870
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcOutputQtyBaseOnPurchOrder

IF condition: FIND('-')
- Source: Codeunit5836.txt:351
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcPostedDocLineCostLCY

IF condition: ValueEntry.FINDSET
- Source: Codeunit5836.txt:799
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcProdOrderActTimeUsed

IF condition: FINDSET
- Source: Codeunit5836.txt:299
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WorkCenter."Subcontractor No." = ''
- Source: Codeunit5836.txt:306
- Table field references:
  - WorkCenter -> Table 99000754 (Work Center).Subcontractor No. [Field 18, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: WorkCenter."Subcontractor No."
  - Incoming path 2: IF (FINDSET) = False
    - Unresolved incoming values: WorkCenter."Subcontractor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Cap. Unit of Measure" = 0
- Source: Codeunit5836.txt:307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = True
  - Incoming path 2: IF (FINDSET) = False -> IF (WorkCenter."Subcontractor No." = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DrillDown
- Source: Codeunit5836.txt:319
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = True -> IF ("Qty. per Cap. Unit of Measure" = 0) = True
    - Unresolved incoming values: DrillDown
  - Incoming path 2: IF (FINDSET) = False -> IF (WorkCenter."Subcontractor No." = '') = True -> IF ("Qty. per Cap. Unit of Measure" = 0) = True
    - Unresolved incoming values: DrillDown
  - Incoming path 3: IF (FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = True -> IF ("Qty. per Cap. Unit of Measure" = 0) = False
    - Unresolved incoming values: DrillDown
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcProdOrderExpCapNeed

IF condition: ProdOrderCapNeed.FINDSET
- Source: Codeunit5836.txt:243
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdOrderCapNeed.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WorkCenter."Subcontractor No." = ''
- Source: Codeunit5836.txt:250
- Table field references:
  - WorkCenter -> Table 99000754 (Work Center).Subcontractor No. [Field 18, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderCapNeed.FINDSET) = True
    - Unresolved incoming values: WorkCenter."Subcontractor No."
  - Incoming path 2: IF (ProdOrderCapNeed.FINDSET) = False
    - Unresolved incoming values: WorkCenter."Subcontractor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DrillDown
- Source: Codeunit5836.txt:257
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderCapNeed.FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = True
    - Unresolved incoming values: DrillDown
  - Incoming path 2: IF (ProdOrderCapNeed.FINDSET) = False -> IF (WorkCenter."Subcontractor No." = '') = True
    - Unresolved incoming values: DrillDown
  - Incoming path 3: IF (ProdOrderCapNeed.FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = False
    - Unresolved incoming values: DrillDown
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderRtngLine.FINDSET
- Source: Codeunit5836.txt:264
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderCapNeed.FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = True -> IF (DrillDown) = True
    - Unresolved incoming values: ProdOrderRtngLine.FINDSET
  - Incoming path 2: IF (ProdOrderCapNeed.FINDSET) = False -> IF (WorkCenter."Subcontractor No." = '') = True -> IF (DrillDown) = True
    - Unresolved incoming values: ProdOrderRtngLine.FINDSET
  - Incoming path 3: IF (ProdOrderCapNeed.FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = False -> IF (DrillDown) = True
    - Unresolved incoming values: ProdOrderRtngLine.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WorkCenter."Subcontractor No." = ''
- Source: Codeunit5836.txt:271
- Table field references:
  - WorkCenter -> Table 99000754 (Work Center).Subcontractor No. [Field 18, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderCapNeed.FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = True -> IF (DrillDown) = True -> IF (ProdOrderRtngLine.FINDSET) = True
    - Unresolved incoming values: WorkCenter."Subcontractor No."
  - Incoming path 2: IF (ProdOrderCapNeed.FINDSET) = False -> IF (WorkCenter."Subcontractor No." = '') = True -> IF (DrillDown) = True -> IF (ProdOrderRtngLine.FINDSET) = True
    - Unresolved incoming values: WorkCenter."Subcontractor No."
  - Incoming path 3: IF (ProdOrderCapNeed.FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = False -> IF (DrillDown) = True -> IF (ProdOrderRtngLine.FINDSET) = True
    - Unresolved incoming values: WorkCenter."Subcontractor No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DrillDown
- Source: Codeunit5836.txt:278
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderCapNeed.FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = True -> IF (DrillDown) = True -> IF (ProdOrderRtngLine.FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = True
    - Unresolved incoming values: DrillDown
  - Incoming path 2: IF (ProdOrderCapNeed.FINDSET) = False -> IF (WorkCenter."Subcontractor No." = '') = True -> IF (DrillDown) = True -> IF (ProdOrderRtngLine.FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = True
    - Unresolved incoming values: DrillDown
  - Incoming path 3: IF (ProdOrderCapNeed.FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = False -> IF (DrillDown) = True -> IF (ProdOrderRtngLine.FINDSET) = True -> IF (WorkCenter."Subcontractor No." = '') = True
    - Unresolved incoming values: DrillDown
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcProdOrderLineActCost

IF condition: ProdOrderLine.Status < ProdOrderLine.Status::Released
- Source: Codeunit5836.txt:194
- Table field references:
  - ProdOrderLine -> Table 5406 (Prod. Order Line).Status [Field 1, Option]
- Option member: Status::Released - resolved; allowed values: Simulated, Planned, Firm Planned, Released, Finished
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdOrderLine.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcProdOrderLineExpCost

IF condition: ProdOrderComp.FIND('-')
- Source: Codeunit5836.txt:150
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderRtngLine.FIND('-')
- Source: Codeunit5836.txt:159
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderComp.FIND('-')) = True
  - Incoming path 2: IF (ProdOrderComp.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderRtngLine.Type = ProdOrderRtngLine.Type::"Work Center"
- Source: Codeunit5836.txt:165
- Table field references:
  - ProdOrderRtngLine -> Table 5409 (Prod. Order Routing Line).Type [Field 7, Option]
- Option member: Type::Work Center - resolved; allowed values: Work Center, Machine Center
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderComp.FIND('-')) = True -> IF (ProdOrderRtngLine.FIND('-')) = True
    - Unresolved incoming values: ProdOrderRtngLine.Type
  - Incoming path 2: IF (ProdOrderComp.FIND('-')) = False -> IF (ProdOrderRtngLine.FIND('-')) = True
    - Unresolved incoming values: ProdOrderRtngLine.Type
  - Incoming path 3: IF (ProdOrderComp.FIND('-')) = True -> IF (ProdOrderRtngLine.FIND('-')) = False
    - Unresolved incoming values: ProdOrderRtngLine.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WorkCenter.GET(ProdOrderRtngLine."No.")
- Source: Codeunit5836.txt:166
- Table field references:
  - ProdOrderRtngLine -> Table 5409 (Prod. Order Routing Line).No. [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderComp.FIND('-')) = True -> IF (ProdOrderRtngLine.FIND('-')) = True -> IF (ProdOrderRtngLine.Type = ProdOrderRtngLine.Type::"Work Center") = True
    - Unresolved incoming values: ProdOrderRtngLine."No."
  - Incoming path 2: IF (ProdOrderComp.FIND('-')) = False -> IF (ProdOrderRtngLine.FIND('-')) = True -> IF (ProdOrderRtngLine.Type = ProdOrderRtngLine.Type::"Work Center") = True
    - Unresolved incoming values: ProdOrderRtngLine."No."
  - Incoming path 3: IF (ProdOrderComp.FIND('-')) = True -> IF (ProdOrderRtngLine.FIND('-')) = False -> IF (ProdOrderRtngLine.Type = ProdOrderRtngLine.Type::"Work Center") = True
    - Unresolved incoming values: ProdOrderRtngLine."No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WorkCenter."Subcontractor No." <> ''
- Source: Codeunit5836.txt:171
- Table field references:
  - WorkCenter -> Table 99000754 (Work Center).Subcontractor No. [Field 18, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderComp.FIND('-')) = True -> IF (ProdOrderRtngLine.FIND('-')) = True -> IF (ProdOrderRtngLine.Type = ProdOrderRtngLine.Type::"Work Center") = True -> IF (NOT WorkCenter.GET(ProdOrderRtngLine."No.")) = True
    - Unresolved incoming values: WorkCenter."Subcontractor No."
  - Incoming path 2: IF (ProdOrderComp.FIND('-')) = False -> IF (ProdOrderRtngLine.FIND('-')) = True -> IF (ProdOrderRtngLine.Type = ProdOrderRtngLine.Type::"Work Center") = True -> IF (NOT WorkCenter.GET(ProdOrderRtngLine."No.")) = True
    - Unresolved incoming values: WorkCenter."Subcontractor No."
  - Incoming path 3: IF (ProdOrderComp.FIND('-')) = True -> IF (ProdOrderRtngLine.FIND('-')) = False -> IF (ProdOrderRtngLine.Type = ProdOrderRtngLine.Type::"Work Center") = True -> IF (NOT WorkCenter.GET(ProdOrderRtngLine."No.")) = True
    - Unresolved incoming values: WorkCenter."Subcontractor No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcReturnRcptLineCostLCY

IF condition: Type = Type::Item
- Source: Codeunit5836.txt:772
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.ISEMPTY
- Source: Codeunit5836.txt:774
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit5836.txt:778
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = False
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesCrMemoLineCostLCY

IF condition: Type IN [Type::Item,Type::"Charge (Item)"]
- Source: Codeunit5836.txt:836
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesInvLineCostLCY

IF condition: Type IN [Type::Item,Type::"Charge (Item)"]
- Source: Codeunit5836.txt:820
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesLineCostLCY

CASE condition: SalesLine."Document Type"
- Source: Codeunit5836.txt:607
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((SalesLine."Quantity Shipped" <> 0) OR (SalesLine."Shipment No." <> '')) AND              ((QtyType = QtyType::General) OR (SalesLine."Qty. to Invoice" > SalesLine."Qty. to Ship"))
- Source: Codeunit5836.txt:609
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity Shipped [Field 60, Decimal]
  - SalesLine -> Table 37 (Sales Line).Shipment No. [Field 63, Code20]
  - SalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine -> Table 37 (Sales Line).Qty. to Ship [Field 18, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SalesLine."Document Type" IN (SalesLine."Document Type"::Order,SalesLine."Document Type"::Invoice)
    - Unresolved incoming values: SalesLine."Quantity Shipped", SalesLine."Shipment No.", QtyType, SalesLine."Qty. to Invoice", SalesLine."Qty. to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((SalesLine."Return Qty. Received" <> 0) OR (SalesLine."Return Receipt No." <> '')) AND              ((QtyType = QtyType::General) OR (SalesLine."Qty. to Invoice" > SalesLine."Return Qty. to Receive"))
- Source: Codeunit5836.txt:614
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Return Qty. Received [Field 5809, Decimal]
  - SalesLine -> Table 37 (Sales Line).Return Receipt No. [Field 6600, Code20]
  - SalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine -> Table 37 (Sales Line).Return Qty. to Receive [Field 5803, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SalesLine."Document Type" IN (SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…
    - Unresolved incoming values: SalesLine."Return Qty. Received", SalesLine."Return Receipt No.", QtyType, SalesLine."Qty. to Invoice", SalesLine."Return Qty. to Receive"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesLineRcptAdjCostLCY

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit5836.txt:697
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit5836.txt:704
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (QtyType = QtyType::Invoicing) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit5836.txt:714
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToCalcBase > RtrnQtyRcvdNotInvcdBase
- Source: Codeunit5836.txt:716
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = False -> IF (FINDSET) = False -> CASE TRUE IN (QtyType = QtyType::Invoicing)
    - Unresolved incoming values: RemQtyToCalcBase, RtrnQtyRcvdNotInvcdBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesLineShptAdjCostLCY

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit5836.txt:637
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit5836.txt:643
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (QtyType = QtyType::Invoicing) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit5836.txt:653
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToCalcBase > QtyShippedNotInvcdBase
- Source: Codeunit5836.txt:655
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = False -> IF (FINDSET) = False -> CASE TRUE IN (QtyType = QtyType::Invoicing)
    - Unresolved incoming values: RemQtyToCalcBase, QtyShippedNotInvcdBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesShptLineCostLCY

IF condition: Type = Type::Item
- Source: Codeunit5836.txt:750
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.ISEMPTY
- Source: Codeunit5836.txt:752
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit5836.txt:756
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = False
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcServCrMemoLineCostLCY

IF condition: Type = Type::Item
- Source: Codeunit5836.txt:852
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcServInvLineCostLCY

IF condition: Type = Type::Item
- Source: Codeunit5836.txt:1112
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcServLineCostLCY

CASE condition: ServLine."Document Type"
- Source: Codeunit5836.txt:1005
- Table field references:
  - ServLine -> Table 5902 (Service Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ServLine."Quantity Shipped" <> 0) OR (ServLine."Shipment No." <> '')) AND              ((QtyType = QtyType::General) OR               (QtyType = QtyType::ServLineItems) OR               (QtyType = QtyType::ServLineResources) OR          …
- Source: Codeunit5836.txt:1007
- Table field references:
  - ServLine -> Table 5902 (Service Line).Quantity Shipped [Field 60, Decimal]
  - ServLine -> Table 5902 (Service Line).Shipment No. [Field 63, Code20]
  - ServLine -> Table 5902 (Service Line).Qty. to Invoice [Field 17, Decimal]
  - ServLine -> Table 5902 (Service Line).Qty. to Ship [Field 18, Decimal]
  - ServLine -> Table 5902 (Service Line).Qty. to Consume [Field 5917, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ServLine."Document Type" IN (ServLine."Document Type"::Order,ServLine."Document Type"::Invoice)
    - Unresolved incoming values: ServLine."Quantity Shipped", ServLine."Shipment No.", QtyType, ServLine."Qty. to Invoice", ServLine."Qty. to Ship", ServLine."Qty. to Consume"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcServLineShptAdjCostLCY

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit5836.txt:1035
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (QtyType = QtyType::Consuming) AND (ServLine."Qty. to Consume" > 0)
- Source: Codeunit5836.txt:1039
- Table field references:
  - ServLine -> Table 5902 (Service Line).Qty. to Consume [Field 5917, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = False
    - Unresolved incoming values: QtyType, ServLine."Qty. to Consume"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit5836.txt:1044
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (QtyType = QtyType::Invoicing) = False -> IF ((QtyType = QtyType::Consuming) AND (ServLine."Qty. to Consume" > 0)) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (QtyType = QtyType::Invoicing) = False -> IF ((QtyType = QtyType::Consuming) AND (ServLine."Qty. to Consume" > 0)) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit5836.txt:1054
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToCalcBase > QtyShippedNotInvcdBase
- Source: Codeunit5836.txt:1056
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = False -> IF ((QtyType = QtyType::Consuming) AND (ServLine."Qty. to Consume" > 0)) = False -> IF (FINDSET) = False -> CASE TRUE IN (QtyType = QtyType::Invoicing,QtyType = QtyType::Consuming)
    - Unresolved incoming values: RemQtyToCalcBase, QtyShippedNotInvcdBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcServShptLineCostLCY

IF condition: Type = Type::Item
- Source: Codeunit5836.txt:1090
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.ISEMPTY
- Source: Codeunit5836.txt:1092
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit5836.txt:1096
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = False
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcShareOfTotalCapCost

IF condition: Status = Status::Finished
- Source: Codeunit5836.txt:86
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Finished Quantity" <> 0
- Source: Codeunit5836.txt:89
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Status = Status::Finished) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <> 0
- Source: Codeunit5836.txt:94
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Status = Status::Finished) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.GetCapacityUoM

IF condition: WorkCenter.GET(CapacityLedgerEntry."Work Center No.")
- Source: Codeunit5836.txt:331
- Table field references:
  - CapacityLedgerEntry -> Table 5832 (Capacity Ledger Entry).Work Center No. [Field 9, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CapacityLedgerEntry."Work Center No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.GetRndgSetup

IF condition: RndgSetupRead
- Source: Codeunit5836.txt:541
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RndgSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: Codeunit5836.txt:546
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RndgSetupRead) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (RndgSetupRead) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.RoutingCostPerUnit

CASE condition: Type
- Source: Codeunit5836.txt:39
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.RoutingCostPerUnit2

CASE condition: Type
- Source: Codeunit5836.txt:51
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WorkCenter."Specific Unit Cost"
- Source: Codeunit5836.txt:57
- Table field references:
  - WorkCenter -> Table 99000754 (Work Center).Specific Unit Cost [Field 51, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Type IN (Type::"Work Center")
    - Unresolved incoming values: WorkCenter."Specific Unit Cost"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.SplitItemLedgerEntriesExist

IF condition: ItemLedgEntryNo = 0
- Source: Codeunit5836.txt:566
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.GET(ItemLedgEntryNo) AND (ItemLedgEntry.Quantity <> QtyBase)
- Source: Codeunit5836.txt:570
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryNo = 0) = True
    - Unresolved incoming values: ItemLedgEntryNo, ItemLedgEntry.Quantity, QtyBase
  - Incoming path 2: IF (ItemLedgEntryNo = 0) = False
    - Unresolved incoming values: ItemLedgEntryNo, ItemLedgEntry.Quantity, QtyBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry2.GET(ItemLedgEntry."Entry No." - 1) AND            IsSameDocLineItemLedgEntry(ItemLedgEntry,ItemLedgEntry2,QtyBase)
- Source: Codeunit5836.txt:571
- Table field references:
  - ItemLedgEntry -> Table 32 (Item Ledger Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryNo = 0) = True -> IF (ItemLedgEntry.GET(ItemLedgEntryNo) AND (ItemLedgEntry.Quantity <> QtyBase)) = True
    - Unresolved incoming values: ItemLedgEntry."Entry No.", ItemLedgEntry, ItemLedgEntry2, QtyBase
  - Incoming path 2: IF (ItemLedgEntryNo = 0) = False -> IF (ItemLedgEntry.GET(ItemLedgEntryNo) AND (ItemLedgEntry.Quantity <> QtyBase)) = True
    - Unresolved incoming values: ItemLedgEntry."Entry No.", ItemLedgEntry, ItemLedgEntry2, QtyBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.TransferCost

IF condition: Qty <> 0
- Source: Codeunit5836.txt:557
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Qty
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

### Codeunit 5896.CalcOutputQty

IF condition: InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production
- Source: Codeunit5896.txt:311
- Table field references:
  - InvtAdjmtEntryOrder -> Table 5896 (Inventory Adjmt. Entry (Order)).Order Type [Field 1, Option]
- Option member: Order Type::Production - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtAdjmtEntryOrder."Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5896.txt:313
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True
  - Incoming path 2: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OnlyInbounds AND NOT Positive
- Source: Codeunit5896.txt:316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: OnlyInbounds, Positive
  - Incoming path 2: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = False -> IF (FIND('-')) = True
    - Unresolved incoming values: OnlyInbounds, Positive
  - Incoming path 3: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True -> IF (FIND('-')) = False
    - Unresolved incoming values: OnlyInbounds, Positive
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000755.TimeFactor

IF condition: UnitOfMeasureCode = ''
- Source: Codeunit99000755.txt:34
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UnitOfMeasureCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CapUnitOfMeasure.Type
- Source: Codeunit99000755.txt:39
- Table field references:
  - CapUnitOfMeasure -> Table 99000780 (Capacity Unit of Measure).Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000756.GetRtngVersion

IF condition: OnlyCertified
- Source: Codeunit99000756.txt:59
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OnlyCertified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RtngVersion.FINDLAST
- Source: Codeunit99000756.txt:64
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyCertified) = True
    - Unresolved incoming values: RtngVersion.FINDLAST
  - Incoming path 2: IF (OnlyCertified) = False
    - Unresolved incoming values: RtngVersion.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.CalcActualCapacityCosts

IF condition: FIND('-')
- Source: Codeunit5896.txt:285
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Subcontracting
- Source: Codeunit5896.txt:288
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: Subcontracting
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: Subcontracting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.CalcActualMaterialCosts

IF condition: InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production
- Source: Codeunit5896.txt:242
- Table field references:
  - InvtAdjmtEntryOrder -> Table 5896 (Inventory Adjmt. Entry (Order)).Order Type [Field 1, Option]
- Option member: Order Type::Production - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtAdjmtEntryOrder."Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5896.txt:244
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True
  - Incoming path 2: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit5896.txt:251
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = False -> IF (FIND('-')) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True -> IF (FIND('-')) = False
    - Unresolved incoming values: Positive
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.AdjustForRevNegCon

IF condition: FINDSET
- Source: Codeunit5896.txt:265
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5896.CalcShareOfCapCost

IF condition: InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Assembly
- Source: Codeunit5896.txt:326
- Table field references:
  - InvtAdjmtEntryOrder -> Table 5896 (Inventory Adjmt. Entry (Order)).Order Type [Field 1, Option]
- Option member: Order Type::Assembly - unverified; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtAdjmtEntryOrder."Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production
- Source: Codeunit5896.txt:339
- Table field references:
  - InvtAdjmtEntryOrder -> Table 5896 (Inventory Adjmt. Entry (Order)).Order Type [Field 1, Option]
- Option member: Order Type::Production - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Assembly) = True
    - Unresolved incoming values: InvtAdjmtEntryOrder."Order Type"
  - Incoming path 2: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Assembly) = False
    - Unresolved incoming values: InvtAdjmtEntryOrder."Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Output Quantity" <> 0
- Source: Codeunit5896.txt:342
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Assembly) = True -> IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True
  - Incoming path 2: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Assembly) = False -> IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = True
  - Incoming path 3: IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Assembly) = True -> IF (InvtAdjmtEntryOrder."Order Type" = InvtAdjmtEntryOrder."Order Type"::Production) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5896.CalcCurrencyFactor

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: Table5896.txt:196
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Order Type" = "Order Type"::Production
- Source: Table5896.txt:200
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Additional Reporting Currency" <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutputItemLedgEntry.FINDLAST
- Source: Table5896.txt:203
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Additional Reporting Currency" <> '') = True -> IF ("Order Type" = "Order Type"::Production) = True
    - Unresolved incoming values: OutputItemLedgEntry.FINDLAST
  - Incoming path 2: IF (GLSetup."Additional Reporting Currency" <> '') = True -> IF ("Order Type" = "Order Type"::Production) = False
    - Unresolved incoming values: OutputItemLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5896.GetRoundingPrecision

IF condition: NOT GLSetupRead
- Source: Table5896.txt:339
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: Table5896.txt:343
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLSetupRead) = True
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (NOT GLSetupRead) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeRate

IF condition: CurrencyCode = ''
- Source: Table330.txt:250
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:269
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5896.RoundCost

IF condition: Cost <> 0
- Source: Table5896.txt:371
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Cost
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 99000757 — Calendar Entry | DELETEALL | 1 | 0 |
| Table 99000757 — Calendar Entry | INSERT | 1 | 0 |
| Table 99000760 — Calendar Absence Entry | MODIFYALL | 1 | 0 |
| Table 15 — G/L Account | READ | 1 | 0 |
| Table 156 — Resource | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 3 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 3 | 0 |
| Table 27 — Item | READ | 4 | 0 |
| Table 32 — Item Ledger Entry | READ | 18 | 0 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 4 — Currency | READ | 4 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5407 — Prod. Order Component | READ | 6 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 10 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 9 | 0 |
| Table 5802 — Value Entry | READ | 23 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 4 | 0 |
| Table 99000752 — Shop Calendar Working Days | READ | 4 | 0 |
| Table 99000753 — Shop Calendar Holiday | READ | 1 | 0 |
| Table 99000754 — Work Center | READ | 8 | 0 |
| Table 99000757 — Calendar Entry | READ | 3 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000760 — Calendar Absence Entry | READ | 8 | 0 |
| Table 99000764 — Routing Line | READ | 7 | 0 |
| Table 99000771 — Production BOM Header | READ | 1 | 0 |
| Table 99000779 — Production BOM Version | READ | 7 | 0 |
| Table 99000780 — Capacity Unit of Measure | READ | 1 | 0 |
| Table 99000786 — Routing Version | READ | 6 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 15 — G/L Account | RELATION | 10 | 0 |
| Table 18 — Customer | RELATION | 1 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 2 | 0 |
| Table 349 — Dimension Value | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 99000757 — Calendar Entry | VALIDATE | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 1 | 0 |
| Table 156 — Resource | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 3 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 1 | 0 |
| Table 27 — Item | VAR | 5 | 0 |
| Table 32 — Item Ledger Entry | VAR | 20 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 3 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 4 | 0 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 10 | 0 |
| Table 5407 — Prod. Order Component | VAR | 2 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 5 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 16 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 7 | 0 |
| Table 5895 — Inventory Adjustment Buffer | VAR | 3 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 26 | 0 |
| Table 5902 — Service Line | VAR | 2 | 0 |
| Table 5991 — Service Shipment Line | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5995 — Service Cr.Memo Line | VAR | 1 | 0 |
| Table 6661 — Return Receipt Line | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 99000752 — Shop Calendar Working Days | VAR | 1 | 0 |
| Table 99000753 — Shop Calendar Holiday | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 8 | 0 |
| Table 99000757 — Calendar Entry | VAR | 2 | 0 |
| Table 99000758 — Machine Center | VAR | 2 | 0 |
| Table 99000760 — Calendar Absence Entry | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000771 — Production BOM Header | VAR | 1 | 0 |
| Table 99000772 — Production BOM Line | VAR | 1 | 0 |
| Table 99000779 — Production BOM Version | VAR | 2 | 0 |
| Table 99000780 — Capacity Unit of Measure | VAR | 1 | 0 |
| Table 99000786 — Routing Version | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 99000757 — Calendar Entry | WRITE | 2 | 0 |
| Table 99000760 — Calendar Absence Entry | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5836.CalcBayangnSalesInvLineCostLCY | ADDED | Codeunit 5836.SumValueEntriesCostAmt | MODIFIED_STANDARD |
| Codeunit 5836.CalcCompItemQtyBase | MODIFIED_STANDARD | Codeunit 99000756.GetRtngVersion | STANDARD_UNCHANGED |
| Codeunit 5836.CalcCostTime | MODIFIED_STANDARD | Codeunit 99000755.QtyperTimeUnitofMeasure | STANDARD_UNCHANGED |
| Codeunit 5836.CalcOutputQtyBaseOnPurchOrder | MODIFIED_STANDARD | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Codeunit 5836.CalcProdOrderActTimeUsed | MODIFIED_STANDARD | Codeunit 99000755.TimeFactor | STANDARD_UNCHANGED |
| Codeunit 5836.CalcProdOrderLineActCost | MODIFIED_STANDARD | Codeunit 5896.CalcActualUsageCosts | STANDARD_UNCHANGED |
| Codeunit 5836.CalcProdOrderLineActCost | MODIFIED_STANDARD | Codeunit 5896.CalcOutputQty | STANDARD_UNCHANGED |
| Table 5896.CalcCurrencyFactor | STANDARD_UNCHANGED | Table 330.ExchangeRate | MODIFIED_STANDARD |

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

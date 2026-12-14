# NAV Business Process: Codeunit 311

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 311`
- Maximum call depth: `5`
- Procedures discovered: `117`
- CALL edges: `184`
- Procedures with condition analysis: `117`
- Table metadata loaded: `141`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 117 |
| Call edges | 184 |
| Tables referenced | 140 |
| Unresolved call targets | 0 |
| Table usage DELETE | 3 |
| Table usage DELETEALL | 10 |
| Table usage INSERT | 22 |
| Table usage MODIFY | 20 |
| Table usage READ | 673 |
| Table usage REF | 53 |
| Table usage RELATION | 155 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 40 |
| Table usage VAR | 613 |
| Table usage WRITE | 55 |
| Source effect commit | 1 |
| Source effect error | 3 |
| Source effect exit | 99 |
| Source effect record_calculation | 8 |
| Source effect record_filter | 44 |
| Source effect record_lookup | 17 |
| Source effect record_validation | 2 |
| Source effect record_write | 12 |

## 3. Procedure call paths

### Codeunit 311.AsmOrderCalculate

- Depth: 0
- Call path: Codeunit 311.AsmOrderCalculate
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

### Codeunit 311.AsmOrderLineShowWarning

- Depth: 0
- Call path: Codeunit 311.AsmOrderLineShowWarning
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

### Codeunit 311.AssemblyLineCheck

- Depth: 0
- Call path: Codeunit 311.AssemblyLineCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.Calculate

- Depth: 0
- Call path: Codeunit 311.Calculate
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

- Depth: 0
- Call path: Codeunit 311.ConvertQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:260` — `EXIT(ROUND(Qty / QtyPerUnitOfMeasure,0.00001));`

---

### Codeunit 311.ConvertQtyToBaseQty

- Depth: 0
- Call path: Codeunit 311.ConvertQtyToBaseQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:267` — `EXIT(ROUND(Qty * QtyPerUnitOfMeasure,0.00001));`

---

### Codeunit 311.EarliestAvailabilityDate

- Depth: 0
- Call path: Codeunit 311.EarliestAvailabilityDate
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

### Codeunit 311.FetchCalculation

- Depth: 0
- Call path: Codeunit 311.FetchCalculation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.FetchCalculation2

- Depth: 0
- Call path: Codeunit 311.FetchCalculation2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.ItemJnlCheckLine

- Depth: 0
- Call path: Codeunit 311.ItemJnlCheckLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.ItemJnlLineShowWarning

- Depth: 0
- Call path: Codeunit 311.ItemJnlLineShowWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT ShowWarningForThisItem(ItemJnlLine."Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:93` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:100-111` — `EXIT(
        ShowWarning(
          ItemJnlLine."Item No.",
          ItemJnlLine."Variant Code",
          ItemJnlLine."Location Code",
          ItemJnlLine."Unit of Measure Code",
          ItemJnlLine."Qty. per Unit of Measure",
          ItemNetChange,
          0,
          0D,
          0D,
          TRUE));`

---

### Codeunit 311.JobPlanningLineCheck

- Depth: 0
- Call path: Codeunit 311.JobPlanningLineCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.JobPlanningLineShowWarning

- Depth: 0
- Call path: Codeunit 311.JobPlanningLineShowWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT ShowWarningForThisItem(JobPlanningLine."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:346` — `EXIT(FALSE);`
- **record_calculation** — IF (OldJobPlanningLine.FIND) THEN → IF ((OldJobPlanningLine.Type = OldJobPlanningLine.Type::Item) AND
           (OldJobPlanningLine."No." = JobPlanningLine."No.") AND
           (OldJobPlanningLine."Variant Code" = JobPlanningLine."Variant Code") AND
           (OldJobPlanningLine."Location Code" = JobPlanningLine."Location Code") AND
           (OldJobPlanningLine."Bin Code" = JobPlanningLine."Bin Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:360` — `OldJobPlanningLine.CALCFIELDS("Reserved Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:365-375` — `EXIT(
        ShowWarning(
          JobPlanningLine."No.",
          JobPlanningLine."Variant Code",
          JobPlanningLine."Location Code",
          JobPlanningLine."Unit of Measure Code",
          JobPlanningLine."Qty. per Unit of Measure",
          -JobPlanningLine."Remaining Qty.",
          OldItemNetChange,
          JobPlanningLine."Planning Date",
          OldJobPlanningLine."Planning Date",TRUE));`

---

### Codeunit 311.QtyAvailToPromise

- Depth: 0
- Call path: Codeunit 311.QtyAvailToPromise
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.RaiseUpdateInterruptedError

- Depth: 0
- Call path: Codeunit 311.RaiseUpdateInterruptedError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:467` — `ERROR(Text000);`

---

### Codeunit 311.SalesLineCheck

- Depth: 0
- Call path: Codeunit 311.SalesLineCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.SalesLineShowWarning

- Depth: 0
- Call path: Codeunit 311.SalesLineShowWarning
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

### Codeunit 311.ServiceInvLineCheck

- Depth: 0
- Call path: Codeunit 311.ServiceInvLineCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.ServiceInvLineShowWarning

- Depth: 0
- Call path: Codeunit 311.ServiceInvLineShowWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT ShowWarningForThisItem(ServLine."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:309` — `EXIT(FALSE);`
- **record_calculation** — IF (OldServLine.FIND) THEN → IF ((OldServLine."Document Type" = OldServLine."Document Type"::Order) AND
           (OldServLine."No." = ServLine."No.") AND
           (OldServLine."Variant Code" = ServLine."Variant Code") AND
           (OldServLine."Location Code" = ServLine."Location Code") AND
           (OldServLine."Bin Code" = ServLine."Bin Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:323` — `OldServLine.CALCFIELDS("Reserved Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:328-338` — `EXIT(
        ShowWarning(
          ServLine."No.",
          ServLine."Variant Code",
          ServLine."Location Code",
          ServLine."Unit of Measure Code",
          ServLine."Qty. per Unit of Measure",
          -ServLine."Outstanding Quantity",
          OldItemNetChange,
          ServLine."Needed by Date",
          OldServLine."Needed by Date",TRUE));`

---

### Codeunit 311.SetFilterOnItem

- Depth: 0
- Call path: Codeunit 311.SetFilterOnItem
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

### Codeunit 311.ShowAndHandleAvailabilityPage

- Depth: 0
- Call path: Codeunit 311.ShowAndHandleAvailabilityPage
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

- Depth: 0
- Call path: Codeunit 311.ShowAsmWarningYesNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.ShowWarning

- Depth: 0
- Call path: Codeunit 311.ShowWarning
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

- Depth: 0
- Call path: Codeunit 311.ShowWarningForThisItem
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

### Codeunit 311.TransferLineCheck

- Depth: 0
- Call path: Codeunit 311.TransferLineCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.TransferLineShowWarning

- Depth: 0
- Call path: Codeunit 311.TransferLineShowWarning
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT ShowWarningForThisItem(TransLine."Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:275` — `EXIT(FALSE);`
- **record_calculation** — IF (OldTransLine.FIND) THEN → IF ((OldTransLine."Item No." = TransLine."Item No.") AND
           (OldTransLine."Variant Code" = TransLine."Variant Code") AND
           (OldTransLine."Transfer-from Code" = TransLine."Transfer-from Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:286` — `OldTransLine.CALCFIELDS("Reserved Qty. Outbnd. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:290-301` — `EXIT(
        ShowWarning(
          TransLine."Item No.",
          TransLine."Variant Code",
          TransLine."Transfer-from Code",
          TransLine."Unit of Measure Code",
          TransLine."Qty. per Unit of Measure",
          -TransLine.Quantity,                  //T00.01
          //-TransLine."Outstanding Quantity",  //T00.01
          OldItemNetChange,
          TransLine."Shipment Date",
          OldTransLine."Shipment Date",TRUE));`

---

### Codeunit 5790.AdjustedEndingDate

- Depth: 1
- Call path: Codeunit 311.SalesLineShowWarning → Codeunit 5790.AdjustedEndingDate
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

### Codeunit 5790.CalcAvailableInventory

- Depth: 1
- Call path: Codeunit 311.QtyAvailToPromise → Codeunit 5790.CalcAvailableInventory
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:43` — `Item.CALCFIELDS(Inventory,"Reserved Qty. on Inventory");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:44` — `EXIT(Item.Inventory - Item."Reserved Qty. on Inventory");`

---

### Codeunit 5790.CalcReservedReceipt

- Depth: 1
- Call path: Codeunit 311.QtyAvailToPromise → Codeunit 5790.CalcReservedReceipt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:134-139` — `EXIT("Reserved Qty. on Prod. Order" +
          "Res. Qty. on Req. Line" +
          "Reserved Qty. on Purch. Orders" +
          "Res. Qty. on Inbound Transfer" +
          "Res. Qty. on Assembly Order" +
          "Res. Qty. on Sales Returns");`

---

### Codeunit 5790.CalcReservedRequirement

- Depth: 1
- Call path: Codeunit 311.QtyAvailToPromise → Codeunit 5790.CalcReservedRequirement
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:86-93` — `EXIT(
          "Res. Qty. on Prod. Order Comp." +
          "Reserved Qty. on Sales Orders" +
          "Res. Qty. on Service Orders" +
          "Res. Qty. on Job Order" +
          "Res. Qty. on Outbound Transfer" +
          "Res. Qty. on  Asm. Comp." +
          "Res. Qty. on Purch. Returns");`

---

### Codeunit 5790.EarliestAvailabilityDate

- Depth: 1
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 2 |
| Table 390 | READ | 11 |

**Source-level effects by branch**

- **exit** — IF (FORMAT(LookaheadDateFormula) = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:159` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:162` — `Item.SETRANGE("Date Filter",0D,AdjustedEndingDate(CALCDATE(LookaheadDateFormula,StartDate),PeriodType));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:167` — `Date.SETRANGE("Period Type",PeriodType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:168` — `Date.SETRANGE("Period Start",0D,StartDate);`
- **record_filter** — IF (Date.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:170` — `AvailabilityAtDate.SETRANGE("Period Start",0D,Date."Period Start");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:187` — `AvailabilityAtDate.SETRANGE("Period Start",StartDate + 1,CALCDATE(LookaheadDateFormula,StartDate));`
- **record_lookup** — IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") ELSE → IF (QtyIsAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:198` — `AvailabilityAtDate.FINDLAST`
- **record_lookup** — IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") ELSE → IF (QtyIsAvailable) ELSE → IF (AvailableQty >= NeededQty) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:206` — `AvailabilityAtDate.FINDLAST;`
- **record_filter** — IF (QtyIsAvailable) THEN → IF (PeriodType <> PeriodType::Day) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:213` — `Item.SETRANGE("Date Filter",PeriodStart,PeriodEnd);`
- **record_filter** — IF (QtyIsAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:218` — `AvailabilityAtDate.SETRANGE("Period Start",PeriodStart,PeriodEnd);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:236` — `EXIT(AvailableDate);`

---

### Codeunit 5790.QtyAvailabletoPromise

- Depth: 1
- Call path: Codeunit 311.QtyAvailToPromise → Codeunit 5790.QtyAvailabletoPromise
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:35-38` — `EXIT(
        CalcAvailableInventory(Item) +
        (ScheduledReceipt - CalcReservedReceipt(Item)) -
        (GrossRequirement - CalcReservedRequirement(Item)));`

---

### Codeunit 5790.SetRecalculateShipmentDates

- Depth: 1
- Call path: Codeunit 311.Calculate → Codeunit 5790.SetRecalculateShipmentDates
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 905.ShowAvailability

- Depth: 1
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability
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

### Page 342.SetValues

- Depth: 1
- Call path: Codeunit 311.ShowAndHandleAvailabilityPage → Page 342.SetValues
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.FullQtyIsForAsmToOrder

- Depth: 1
- Call path: Codeunit 311.SalesLineShowWarning → Table 37.FullQtyIsForAsmToOrder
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

- Depth: 1
- Call path: Codeunit 311.SalesLineShowWarning → Table 37.IsServiceItem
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

- Depth: 1
- Call path: Codeunit 311.SalesLineShowWarning → Table 37.QtyBaseOnATO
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

### Table 904.SalesLineCheckAvailShowWarning

- Depth: 1
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning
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

### Codeunit 5790.CalcGrossRequirement

- Depth: 2
- Call path: Codeunit 311.QtyAvailToPromise → Codeunit 5790.QtyAvailabletoPromise → Codeunit 5790.CalcGrossRequirement
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:61-70` — `EXIT(
          "Scheduled Need (Qty.)" +
          "Planning Issues (Qty.)" +
          "Planning Transfer Ship. (Qty)." +
          "Qty. on Sales Order" +
          "Qty. on Service Order" +
          "Qty. on Job Order" +
          "Trans. Ord. Shipment (Qty.)" +
          "Qty. on Asm. Component" +
          "Qty. on Purch. Return");`

---

### Codeunit 5790.CalcScheduledReceipt

- Depth: 2
- Call path: Codeunit 311.QtyAvailToPromise → Codeunit 5790.QtyAvailabletoPromise → Codeunit 5790.CalcScheduledReceipt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:111-120` — `EXIT(
          "Scheduled Receipt (Qty.)" +
          "Planned Order Receipt (Qty.)" +
          "Purch. Req. Receipt (Qty.)" +
          "Qty. on Purch. Order" +
          "Trans. Ord. Receipt (Qty.)" +
          "Qty. in Transit" +
          "Qty. on Assembly Order" +
          "Planning Worksheet (Qty.)" +
          "Qty. on Sales Return");`

---

### Codeunit 5790.CalculateAvailability

- Depth: 2
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 390 | DELETEALL | 1 |
| Table 27 | READ | 4 |
| Table 390 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:278` — `Item.SETRANGE("Bin Filter");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:279` — `Item.SETRANGE("Global Dimension 1 Filter");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:280` — `Item.SETRANGE("Global Dimension 2 Filter");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:282` — `Item.CALCFIELDS(Inventory,"Reserved Qty. on Inventory");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:284` — `AvailabilityAtDate.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:285` — `AvailabilityAtDate.DELETEALL;`

---

### Codeunit 5790.CalculateAvailabilityByPeriod

- Depth: 2
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailabilityByPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 390 | DELETE | 1 |
| Table 390 | INSERT | 1 |
| Table 390 | READ | 5 |
| Table 390 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (PeriodType = PeriodType::Day) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:350` — `EXIT;`
- **record_filter** — IF (AvailabilityAtDate.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:353-354` — `REPEAT
          Date.SETRANGE("Period Type",PeriodType);`
- **record_filter** — IF (Date.FIND('=<')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:358` — `AvailabilityAtDate.SETRANGE("Period Start",Date."Period Start",Date."Period End");`
- **record_write** — IF (Date.FIND('=<')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:365` — `AvailabilityAtDate.DELETE;`
- **record_filter** — IF (Date.FIND('=<')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:367` — `AvailabilityAtDate.SETRANGE("Period Start");`
- **record_write** — IF (Date.FIND('=<')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:369` — `AvailabilityAtDate.INSERT;`

---

### Codeunit 5790.CalculateLookahead

- Depth: 2
- Call path: Codeunit 311.QtyAvailToPromise → Codeunit 5790.QtyAvailabletoPromise → Codeunit 5790.CalculateLookahead
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 390 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:247` — `Item.SETRANGE("Date Filter",StartDate,EndDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:250` — `AvailabilityAtDate.SETRANGE("Period Start",0D,StartDate - 1);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:256` — `AvailabilityAtDate.SETRANGE("Period Start",StartDate,EndDate);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:270` — `EXIT(LookaheadQty);`

---

### Codeunit 5790.UpdateScheduledReceipt

- Depth: 2
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.UpdateScheduledReceipt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 905.AvailToPromise

- Depth: 2
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise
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

- Depth: 2
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.GetWarningMode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:648` — `EXIT(NOT WarningModeOff);`

---

### Page 908.SetData

- Depth: 2
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Page 908.SetData
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 908.SetHeaderInventoryData

- Depth: 2
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Page 908.SetHeaderInventoryData
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.AsmToOrderExists

- Depth: 2
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 37.AsmToOrderExists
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

### Table 37.GetItem

- Depth: 2
- Call path: Codeunit 311.SalesLineShowWarning → Table 37.IsServiceItem → Table 37.GetItem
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

### Table 904.TransAvailAsmLinesToAsmLines

- Depth: 2
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines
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

- Depth: 2
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailBOMCompToAsmLines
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

- Depth: 2
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.UpdateAsmCompAvail

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateAsmCompAvail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.UpdateAsmOrderAvail

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateAsmOrderAvail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.UpdateAvailability

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.UpdateScheduledReceipt → Codeunit 5790.UpdateAvailability
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 390 | INSERT | 1 |
| Table 390 | MODIFY | 1 |
| Table 390 | READ | 1 |
| Table 390 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF ((ScheduledReceipt = 0) AND (GrossRequirement = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:319` — `EXIT;`
- **record_write** — IF (RecordExists) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:337` — `AvailabilityAtDate.MODIFY`
- **record_write** — IF (RecordExists) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:339` — `AvailabilityAtDate.INSERT;`

---

### Codeunit 5790.UpdateJobOrderAvail

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateJobOrderAvail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.UpdatePlanningIssuesAvail

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdatePlanningIssuesAvail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.UpdatePurchOrderAvail

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdatePurchOrderAvail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.UpdatePurchReqRcptAvail

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdatePurchReqRcptAvail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.UpdateSalesOrderAvail

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateSalesOrderAvail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.UpdateSchedNeedAvail

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateSchedNeedAvail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.UpdateSchedRcptAvail

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateSchedRcptAvail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.UpdateServOrderAvail

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateServOrderAvail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.UpdateTransOrderRcptAvail

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateTransOrderRcptAvail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.UpdateTransOrderShptAvail

- Depth: 3
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateTransOrderShptAvail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 905.CalcAvailToAssemble

- Depth: 3
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcAvailToAssemble
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 905.CalcEarliestDueDate

- Depth: 3
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcEarliestDueDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 905.SetLinkToItemLines

- Depth: 3
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.SetLinkToItemLines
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

### Table 900.InitRemainingQty

- Depth: 3
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.InitRemainingQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 900.ValidateDates

- Depth: 3
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates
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

- Depth: 3
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 901.UpdateAvailWarning
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table901.txt:681` — `EXIT("Avail. Warning");`

---

### Table 904.AsmExistsForSalesLine

- Depth: 3
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 37.AsmToOrderExists → Table 904.AsmExistsForSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:958` — `EXIT(FINDFIRST);`

---

### Table 904.TransAvailAsmHeaderToAsmLine

- Depth: 3
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.TransAvailAsmHeaderToAsmLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 904.TransAvailBOMCompToAsmLine

- Depth: 3
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailBOMCompToAsmLines → Table 904.TransAvailBOMCompToAsmLine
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

- Depth: 3
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.UpdateAsmLineQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5404.ManufacturingLeadTime

- Depth: 4
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcEarliestDueDate → Codeunit 5404.ManufacturingLeadTime
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:44` — `EXIT(FORMAT(SKU."Lead Time Calculation"));`

---

### Codeunit 5404.PlannedDueDate

- Depth: 4
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcEarliestDueDate → Codeunit 5404.PlannedDueDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (RefOrderType = RefOrderType::Transfer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:208` — `EXIT(ReceiptDate);`
- **exit** — IF ((VendorNo <> '') AND (RefOrderType = RefOrderType::Purchase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:211-215` — `EXIT(
          CalendarMgmt.CalcDateBOC(
            WhseInBoundHandlingTime(LocationCode) + FORMAT(SKU."Safety Lead Time"),EndingDate,
            CalChange."Source Type"::Location,LocationCode,'',
            CalChange."Source Type"::Vendor,VendorNo,'',TRUE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:217-221` — `EXIT(
        CalendarMgmt.CalcDateBOC(
          WhseInBoundHandlingTime(LocationCode) + FORMAT(SKU."Safety Lead Time"),EndingDate,
          CalChange."Source Type"::Location,LocationCode,'',
          CalChange."Source Type"::Location,LocationCode,'',FALSE));`

---

### Codeunit 5404.PlannedEndingDate2

- Depth: 4
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcEarliestDueDate → Codeunit 5404.PlannedEndingDate2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:175` — `EXIT(PlannedReceiptDate);`
- **exit** — IF (DateFormulaIsEmpty(LeadTime)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:178` — `EXIT(StartingDate);`
- **exit** — IF ((VendorNo <> '') AND (RefOrderType = RefOrderType::Purchase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:181-185` — `EXIT(
          CalendarMgmt.CalcDateBOC(
            LeadTime,StartingDate,
            CalChange."Source Type"::Vendor,VendorNo,'',
            CalChange."Source Type"::Location,LocationCode,'',TRUE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:187-191` — `EXIT(
        CalendarMgmt.CalcDateBOC(
          LeadTime,StartingDate,
          CalChange."Source Type"::Location,LocationCode,'',
          CalChange."Source Type"::Location,LocationCode,'',FALSE));`

---

### Codeunit 5790.CalcReqShipDate

- Depth: 4
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateSalesOrderAvail → Codeunit 5790.CalcReqShipDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | VALIDATE | 1 |

**Source-level effects by branch**

- **exit** — IF (KeepShipmentDates) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:395` — `EXIT(SalesLine."Shipment Date");`
- **record_validation** — IF (SalesLine."Requested Delivery Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:400` — `SalesLine.VALIDATE("Requested Delivery Date",SalesLine."Requested Delivery Date");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:402` — `EXIT(SalesLine."Shipment Date");`

---

### Codeunit 5790.UpdateGrossRequirement

- Depth: 4
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateAsmCompAvail → Codeunit 5790.UpdateGrossRequirement
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 905.SetLinkToLines

- Depth: 4
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.SetLinkToItemLines → Codeunit 905.SetLinkToLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:38` — `AssemblyLine.SETRANGE("Document Type",AsmHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:39` — `AssemblyLine.SETRANGE("Document No.",AsmHeader."No.");`

---

### Table 900.CalcDueDateFromEndDate

- Depth: 4
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.CalcDueDateFromEndDate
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

- Depth: 4
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.CalcEndDateFromDueDate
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

- Depth: 4
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.CalcEndDateFromStartDate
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

- Depth: 4
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.CalcStartDateFromEndDate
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

- Depth: 4
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.IsAsmToOrder
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table900.txt:1238` — `EXIT("Assemble to Order");`

---

### Table 900.RoundQty

- Depth: 4
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.UpdateAsmLineQty → Table 900.RoundQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 900.ValidateDueDate

- Depth: 4
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.ValidateDueDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 900.ValidateEndDate

- Depth: 4
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.ValidateEndDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 900.ValidateStartDate

- Depth: 4
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.ValidateStartDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 901.CalcAvailToAssemble

- Depth: 4
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcAvailToAssemble → Table 901.CalcAvailToAssemble
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 901.FindBin

- Depth: 4
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.TransAvailAsmHeaderToAsmLine → Table 901.FindBin
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (("Location Code" <> '') AND ("No." <> '')) THEN → IF (NewBinCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table901.txt:1274` — `EXIT;`

---

### Table 901.InitRemainingQty

- Depth: 4
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.UpdateAsmLineQty → Table 901.InitRemainingQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5402.QtyRndPrecision

- Depth: 5
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcAvailToAssemble → Table 901.CalcAvailToAssemble → Codeunit 5402.QtyRndPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:71` — `EXIT(0.00001);`

---

### Codeunit 5402.RoundQty

- Depth: 5
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.UpdateAsmLineQty → Table 900.RoundQty → Codeunit 5402.RoundQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:66` — `EXIT(ROUND(Qty,QtyRndPrecision));`

---

### Codeunit 5404.DateFormulaIsEmpty

- Depth: 5
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcEarliestDueDate → Codeunit 5404.PlannedEndingDate2 → Codeunit 5404.DateFormulaIsEmpty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (DateFormulaText = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:258` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:261` — `EXIT(CALCDATE(DateFormula,WORKDATE) = WORKDATE);`

---

### Codeunit 5404.FormatDateFormula

- Depth: 5
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcEarliestDueDate → Codeunit 5404.PlannedDueDate → Codeunit 5404.FormatDateFormula
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5404.PlannedEndingDate

- Depth: 5
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.CalcEndDateFromDueDate → Codeunit 5404.PlannedEndingDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:99` — `EXIT(PlannedReceiptDate);`
- **exit** — IF ((VendorNo <> '') AND (RefOrderType = RefOrderType::Purchase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:104-108` — `EXIT(
          CalendarMgmt.CalcDateBOC2(
            InternalLeadTimeDays(WhseInBoundHandlingTime(LocationCode) + FORMAT(SKU."Safety Lead Time")),DueDate,
            CalChange."Source Type"::Location,LocationCode,'',
            CalChange."Source Type"::Vendor,VendorNo,'',TRUE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:110-114` — `EXIT(
        CalendarMgmt.CalcDateBOC2(
          InternalLeadTimeDays(WhseInBoundHandlingTime(LocationCode) + FORMAT(SKU."Safety Lead Time")),DueDate,
          CalChange."Source Type"::Location,LocationCode,'',
          CalChange."Source Type"::Location,LocationCode,'',FALSE));`

---

### Codeunit 5404.PlannedStartingDate

- Depth: 5
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.CalcStartDateFromEndDate → Codeunit 5404.PlannedStartingDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:137` — `EXIT(PlannedShipmentDate);`
- **exit** — IF (DateFormulaIsEmpty(LeadTime)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:140` — `EXIT(EndingDate);`
- **exit** — IF ((VendorNo <> '') AND (RefOrderType = RefOrderType::Purchase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:143-147` — `EXIT(
          CalendarMgmt.CalcDateBOC2(
            InternalLeadTimeDays(LeadTime),EndingDate,
            CalChange."Source Type"::Vendor,VendorNo,'',
            CalChange."Source Type"::Location,LocationCode,'',TRUE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:149-153` — `EXIT(
        CalendarMgmt.CalcDateBOC2(
          InternalLeadTimeDays(LeadTime),EndingDate,
          CalChange."Source Type"::Location,LocationCode,'',
          CalChange."Source Type"::Location,LocationCode,'',FALSE));`

---

### Codeunit 5404.WhseInBoundHandlingTime

- Depth: 5
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcEarliestDueDate → Codeunit 5404.PlannedDueDate → Codeunit 5404.WhseInBoundHandlingTime
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 313 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LocationCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:65` — `InvtSetup.GET;`
- **exit** — IF (LocationCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:66` — `EXIT(FORMAT(InvtSetup."Inbound Whse. Handling Time"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5404.txt:70` — `EXIT(FORMAT(Location."Inbound Whse. Handling Time"));`

---

### Codeunit 7302.GetDefaultBin

- Depth: 5
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.TransAvailAsmHeaderToAsmLine → Table 901.FindBin → Codeunit 7302.GetDefaultBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:834` — `BinContent.SETCURRENTKEY(Default);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:835` — `BinContent.SETRANGE(Default,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:836` — `BinContent.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:837` — `BinContent.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:838` — `BinContent.SETRANGE("Variant Code",VariantCode);`
- **exit** — IF (BinContent.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:841` — `EXIT(TRUE);`

---

### Codeunit 7600.CalcDateBOC

- Depth: 5
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcEarliestDueDate → Codeunit 5404.PlannedDueDate → Codeunit 7600.CalcDateBOC
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Nonworking) ELSE → IF (NOT CheckBothCalendars) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:400` — `EXIT(NewDate);`
- **exit** — IF (Nonworking) ELSE → IF ((Nonworking = FALSE) AND
             (Nonworking2 = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:405` — `EXIT(NewDate);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:412` — `EXIT(NewDate);`

---

### Codeunit 905.UpdateAssemblyLines

- Depth: 5
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.ValidateStartDate → Codeunit 905.UpdateAssemblyLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | INSERT | 1 |
| Table 901 | MODIFY | 1 |
| Table 90 | READ | 2 |
| Table 901 | READ | 1 |
| Table 901 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than was originally intended.
         ((NOT (FieldNum IN [AsmHeader.FIELDNO("Item No."),
                             AsmHeader.FIELDNO("Variant Code"),
                             AsmHeader.FIELDNO("Location Code"),
                             AsmHeader.FIELDNO("Starting Date"),
                             AsmHeader.FIELDNO(Quantity),
                             AsmHeader.FIELDNO("Unit of Measure Code"),
                             AsmHeader.FIELDNO("Quantity to Assemble"),
                             AsmHeader.FIELDNO("Dimension Set ID")])) AND (NOT ReplaceLinesFromBOM))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:283` — `EXIT;`
- **record_write** — IF (ReplaceLinesFromBOM) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:287` — `TempAssemblyLine.DELETEALL;`
- **exit** — IF (ReplaceLinesFromBOM) ELSE → IF (NoOfLinesFound = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:299` — `EXIT;`
- **exit** — IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,
           UpdateDueDate,UpdateLocation,UpdateQuantity,UpdateUOM,UpdateQtyToConsume,UpdateDimension)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:305` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:311` — `TempCurrAsmLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:325` — `AssemblyLine.RESET;`
- **record_filter** — IF (ReplaceLinesFromBOM) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:328` — `TempAssemblyLine.RESET;`
- **record_lookup** — IF (TempAssemblyLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:332-334` — `REPEAT
          IF NOT ReplaceLinesFromBOM THEN
            AssemblyLine.GET(TempAssemblyLine."Document Type",TempAssemblyLine."Document No.",TempAssemblyLine."Line No.");`
- **record_write** — IF (ReplaceLinesFromBOM) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:337` — `AssemblyLine.INSERT(TRUE)`
- **record_write** — IF (ReplaceLinesFromBOM) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:339` — `AssemblyLine.MODIFY(TRUE);`

---

### Codeunit 99000815.AssemblyHeaderCheck

- Depth: 5
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.ValidateDueDate → Codeunit 99000815.AssemblyHeaderCheck
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NOT AssemblyHeaderReserve.FindReservEntry(AssemblyHeader,ReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000815.txt:118` — `EXIT;`

---

### Codeunit 99000855.AtSKU

- Depth: 5
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcEarliestDueDate → Codeunit 5404.ManufacturingLeadTime → Codeunit 99000855.AtSKU
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.SetHideValidationDialog

- Depth: 5
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateSalesOrderAvail → Codeunit 5790.CalcReqShipDate → Table 37.SetHideValidationDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.SuspendStatusCheck

- Depth: 5
- Call path: Codeunit 311.EarliestAvailabilityDate → Codeunit 5790.EarliestAvailabilityDate → Codeunit 5790.CalculateAvailability → Codeunit 5790.UpdateSalesOrderAvail → Codeunit 5790.CalcReqShipDate → Table 37.SuspendStatusCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5742.CalcReceiptDateForward

- Depth: 5
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcEarliestDueDate → Codeunit 5404.PlannedDueDate → Table 5742.CalcReceiptDateForward
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 900.CheckIsNotAsmToOrder

- Depth: 5
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.ValidateDueDate → Table 900.CheckIsNotAsmToOrder
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 900.ClearCurrentFieldNum

- Depth: 5
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.ValidateStartDate → Table 900.ClearCurrentFieldNum
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 900.SetCurrentFieldNum

- Depth: 5
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.ValidateStartDate → Table 900.SetCurrentFieldNum
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrentFieldNum = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table900.txt:1306` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table900.txt:1308` — `EXIT(FALSE);`

---

### Table 900.TestStatusOpen

- Depth: 5
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.ValidateDueDate → Table 900.TestStatusOpen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (StatusCheckSuspended) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table900.txt:1206` — `EXIT;`

---

### Table 901.CalcAvailQuantities

- Depth: 5
- Call path: Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcAvailToAssemble → Table 901.CalcAvailToAssemble → Table 901.CalcAvailQuantities
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table901.txt:1090` — `CompanyInfo.GET;`

---

### Table 901.GetLocation

- Depth: 5
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.TransAvailAsmHeaderToAsmLine → Table 901.FindBin → Table 901.GetLocation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LocationCode = '') ELSE → IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table901.txt:783` — `Location.GET(LocationCode);`

---

### Table 901.MaxValue

- Depth: 5
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.UpdateAsmLineQty → Table 901.InitRemainingQty → Table 901.MaxValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Value < Value2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table901.txt:1156` — `EXIT(Value2);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table901.txt:1158` — `EXIT(Value);`

---

## 4. Condition-to-data lineage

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

### Codeunit 311.AssemblyLineCheck

IF condition: AsmOrderLineShowWarning(AssemblyLine)
- Source: Codeunit311.txt:79
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AssemblyLine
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

### Codeunit 311.ConvertQtyToBaseQty

IF condition: QtyPerUnitOfMeasure = 0
- Source: Codeunit311.txt:265
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUnitOfMeasure
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ItemJnlCheckLine

IF condition: ItemJnlLineShowWarning(ItemJnlLine)
- Source: Codeunit311.txt:41
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ItemJnlLineShowWarning

IF condition: NOT ShowWarningForThisItem(ItemJnlLine."Item No.")
- Source: Codeunit311.txt:92
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Item No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemJnlLine."Entry Type"
- Source: Codeunit311.txt:94
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.JobPlanningLineCheck

IF condition: JobPlanningLineShowWarning(JobPlanningLine)
- Source: Codeunit311.txt:73
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobPlanningLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.JobPlanningLineShowWarning

IF condition: NOT ShowWarningForThisItem(JobPlanningLine."No.")
- Source: Codeunit311.txt:345
- Table field references:
  - JobPlanningLine -> Table 1003 (Job Planning Line).No. [Field 7, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobPlanningLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldJobPlanningLine.FIND
- Source: Codeunit311.txt:352
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowWarningForThisItem(JobPlanningLine."No.")) = True
    - Unresolved incoming values: OldJobPlanningLine.FIND
  - Incoming path 2: IF (NOT ShowWarningForThisItem(JobPlanningLine."No.")) = False
    - Unresolved incoming values: OldJobPlanningLine.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldJobPlanningLine.Type = OldJobPlanningLine.Type::Item) AND            (OldJobPlanningLine."No." = JobPlanningLine."No.") AND            (OldJobPlanningLine."Variant Code" = JobPlanningLine."Variant Code") AND            (OldJobPlanningL…
- Source: Codeunit311.txt:353
- Table field references:
  - OldJobPlanningLine -> Table 1003 (Job Planning Line).Type [Field 5, Option]
  - OldJobPlanningLine -> Table 1003 (Job Planning Line).No. [Field 7, Code20]
  - JobPlanningLine -> Table 1003 (Job Planning Line).No. [Field 7, Code20]
  - OldJobPlanningLine -> Table 1003 (Job Planning Line).Variant Code [Field 5402, Code10]
  - JobPlanningLine -> Table 1003 (Job Planning Line).Variant Code [Field 5402, Code10]
  - OldJobPlanningLine -> Table 1003 (Job Planning Line).Location Code [Field 20, Code10]
  - JobPlanningLine -> Table 1003 (Job Planning Line).Location Code [Field 20, Code10]
  - OldJobPlanningLine -> Table 1003 (Job Planning Line).Bin Code [Field 5403, Code20]
  - 1 additional field references omitted.
- Option member: Type::Item - resolved; allowed values: Resource, Item, G/L Account, Tex
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowWarningForThisItem(JobPlanningLine."No.")) = True -> IF (OldJobPlanningLine.FIND) = True
    - Unresolved incoming values: OldJobPlanningLine.Type, OldJobPlanningLine."No.", JobPlanningLine."No.", OldJobPlanningLine."Variant Code", JobPlanningLine."Variant Code", OldJobPlanningLine."Location Code", JobPlanningLine."Location Code", OldJobPlanningLine."Bin Code" (+1 more)
  - Incoming path 2: IF (NOT ShowWarningForThisItem(JobPlanningLine."No.")) = False -> IF (OldJobPlanningLine.FIND) = True
    - Unresolved incoming values: OldJobPlanningLine.Type, OldJobPlanningLine."No.", JobPlanningLine."No.", OldJobPlanningLine."Variant Code", JobPlanningLine."Variant Code", OldJobPlanningLine."Location Code", JobPlanningLine."Location Code", OldJobPlanningLine."Bin Code" (+1 more)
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

### Codeunit 311.ServiceInvLineCheck

IF condition: ServiceInvLineShowWarning(ServInvLine)
- Source: Codeunit311.txt:67
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServInvLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ServiceInvLineShowWarning

IF condition: NOT ShowWarningForThisItem(ServLine."No.")
- Source: Codeunit311.txt:308
- Table field references:
  - ServLine -> Table 5902 (Service Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldServLine.FIND
- Source: Codeunit311.txt:315
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowWarningForThisItem(ServLine."No.")) = True
    - Unresolved incoming values: OldServLine.FIND
  - Incoming path 2: IF (NOT ShowWarningForThisItem(ServLine."No.")) = False
    - Unresolved incoming values: OldServLine.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldServLine."Document Type" = OldServLine."Document Type"::Order) AND            (OldServLine."No." = ServLine."No.") AND            (OldServLine."Variant Code" = ServLine."Variant Code") AND            (OldServLine."Location Code" = Serv…
- Source: Codeunit311.txt:316
- Table field references:
  - OldServLine -> Table 5902 (Service Line).Document Type [Field 1, Option]
  - OldServLine -> Table 5902 (Service Line).No. [Field 6, Code20]
  - ServLine -> Table 5902 (Service Line).No. [Field 6, Code20]
  - OldServLine -> Table 5902 (Service Line).Variant Code [Field 5402, Code10]
  - ServLine -> Table 5902 (Service Line).Variant Code [Field 5402, Code10]
  - OldServLine -> Table 5902 (Service Line).Location Code [Field 7, Code10]
  - ServLine -> Table 5902 (Service Line).Location Code [Field 7, Code10]
  - OldServLine -> Table 5902 (Service Line).Bin Code [Field 5403, Code20]
  - 1 additional field references omitted.
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowWarningForThisItem(ServLine."No.")) = True -> IF (OldServLine.FIND) = True
    - Unresolved incoming values: OldServLine."Document Type", OldServLine."No.", ServLine."No.", OldServLine."Variant Code", ServLine."Variant Code", OldServLine."Location Code", ServLine."Location Code", OldServLine."Bin Code" (+1 more)
  - Incoming path 2: IF (NOT ShowWarningForThisItem(ServLine."No.")) = False -> IF (OldServLine.FIND) = True
    - Unresolved incoming values: OldServLine."Document Type", OldServLine."No.", ServLine."No.", OldServLine."Variant Code", ServLine."Variant Code", OldServLine."Location Code", ServLine."Location Code", OldServLine."Bin Code" (+1 more)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.SetFilterOnItem

IF condition: UseOrderPromise
- Source: Codeunit311.txt:195
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseOrderPromise
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ShowAndHandleAvailabilityPage

IF condition: NOT GUIALLOWED
- Source: Codeunit311.txt:485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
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

### Codeunit 311.TransferLineCheck

IF condition: TransferLineShowWarning(TransLine)
- Source: Codeunit311.txt:61
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.TransferLineShowWarning

IF condition: NOT ShowWarningForThisItem(TransLine."Item No.")
- Source: Codeunit311.txt:274
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldTransLine.FIND
- Source: Codeunit311.txt:280
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowWarningForThisItem(TransLine."Item No.")) = True
    - Unresolved incoming values: OldTransLine.FIND
  - Incoming path 2: IF (NOT ShowWarningForThisItem(TransLine."Item No.")) = False
    - Unresolved incoming values: OldTransLine.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldTransLine."Item No." = TransLine."Item No.") AND            (OldTransLine."Variant Code" = TransLine."Variant Code") AND            (OldTransLine."Transfer-from Code" = TransLine."Transfer-from Code")
- Source: Codeunit311.txt:281
- Table field references:
  - OldTransLine -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
  - TransLine -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
  - OldTransLine -> Table 5741 (Transfer Line).Variant Code [Field 30, Code10]
  - TransLine -> Table 5741 (Transfer Line).Variant Code [Field 30, Code10]
  - OldTransLine -> Table 5741 (Transfer Line).Transfer-from Code [Field 36, Code10]
  - TransLine -> Table 5741 (Transfer Line).Transfer-from Code [Field 36, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowWarningForThisItem(TransLine."Item No.")) = True -> IF (OldTransLine.FIND) = True
    - Unresolved incoming values: OldTransLine."Item No.", TransLine."Item No.", OldTransLine."Variant Code", TransLine."Variant Code", OldTransLine."Transfer-from Code", TransLine."Transfer-from Code"
  - Incoming path 2: IF (NOT ShowWarningForThisItem(TransLine."Item No.")) = False -> IF (OldTransLine.FIND) = True
    - Unresolved incoming values: OldTransLine."Item No.", TransLine."Item No.", OldTransLine."Variant Code", TransLine."Variant Code", OldTransLine."Transfer-from Code", TransLine."Transfer-from Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5790.AdjustedEndingDate

IF condition: PeriodType = PeriodType::Day
- Source: Codeunit5790.txt:378
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PeriodType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5790.EarliestAvailabilityDate

IF condition: FORMAT(LookaheadDateFormula) = ''
- Source: Codeunit5790.txt:158
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LookaheadDateFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date.FINDLAST
- Source: Codeunit5790.txt:169
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True
    - Unresolved incoming values: Date.FINDLAST
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False
    - Unresolved incoming values: Date.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate.FINDSET
- Source: Codeunit5790.txt:171
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailableQty >= NeededQty
- Source: Codeunit5790.txt:179
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True
    - AvailableQty := Item.Inventory - Item."Reserved Qty. on Inventory" + ScheduledReceipt - GrossRequirement (source line 178)
      - Upstream Item.Inventory has no tracked assignment on this path
      - Upstream Item."Reserved Qty. on Inventory" has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True
    - AvailableQty := Item.Inventory - Item."Reserved Qty. on Inventory" + ScheduledReceipt - GrossRequirement (source line 178)
      - Upstream Item.Inventory has no tracked assignment on this path
      - Upstream Item."Reserved Qty. on Inventory" has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - Incoming path 3: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = False
    - AvailableQty := Item.Inventory - Item."Reserved Qty. on Inventory" + ScheduledReceipt - GrossRequirement (source line 178)
      - Upstream Item.Inventory has no tracked assignment on this path
      - Upstream Item."Reserved Qty. on Inventory" has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement"
- Source: Codeunit5790.txt:191
- Table field references:
  - AvailabilityAtDate -> Table 390 (Availability at Date).Scheduled Receipt [Field 2, Decimal]
  - AvailabilityAtDate -> Table 390 (Availability at Date).Gross Requirement [Field 3, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True
    - Unresolved incoming values: AvailabilityAtDate."Scheduled Receipt", AvailabilityAtDate."Gross Requirement"
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True
    - Unresolved incoming values: AvailabilityAtDate."Scheduled Receipt", AvailabilityAtDate."Gross Requirement"
  - Incoming path 3: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailableQty >= NeededQty) = True
    - Unresolved incoming values: AvailabilityAtDate."Scheduled Receipt", AvailabilityAtDate."Gross Requirement"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailableQty < NeededQty
- Source: Codeunit5790.txt:194
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True
    - AvailableQty := AvailableQty + AvailableQtyPeriod (source line 192)
      - Depends on AvailableQty assigned AvailableQty + AvailableQtyPeriod at line 192
      - Upstream AvailableQtyPeriod has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True
    - AvailableQty := AvailableQty + AvailableQtyPeriod (source line 192)
      - Depends on AvailableQty assigned AvailableQty + AvailableQtyPeriod at line 192
      - Upstream AvailableQtyPeriod has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - Incoming path 3: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True
    - AvailableQty := AvailableQty + AvailableQtyPeriod (source line 192)
      - Depends on AvailableQty assigned AvailableQty + AvailableQtyPeriod at line 192
      - Upstream AvailableQtyPeriod has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyIsAvailable
- Source: Codeunit5790.txt:197
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = False
    - QtyIsAvailable := TRUE (source line 180)
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = False
    - QtyIsAvailable := TRUE (source line 180)
  - Incoming path 3: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = False
    - QtyIsAvailable := TRUE (source line 180)
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailableQty >= NeededQty
- Source: Codeunit5790.txt:201
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = False -> IF (QtyIsAvailable) = False
    - AvailableQty := AvailableQty + AvailableQtyPeriod (source line 200)
      - Depends on AvailableQty assigned AvailableQty + AvailableQtyPeriod at line 200
      - Upstream AvailableQtyPeriod has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = False -> IF (QtyIsAvailable) = False
    - AvailableQty := AvailableQty + AvailableQtyPeriod (source line 200)
      - Depends on AvailableQty assigned AvailableQty + AvailableQtyPeriod at line 200
      - Upstream AvailableQtyPeriod has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - Incoming path 3: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = False -> IF (QtyIsAvailable) = False
    - AvailableQty := AvailableQty + AvailableQtyPeriod (source line 200)
      - Depends on AvailableQty assigned AvailableQty + AvailableQtyPeriod at line 200
      - Upstream AvailableQtyPeriod has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyIsAvailable
- Source: Codeunit5790.txt:211
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True -> IF (AvailableQty < NeededQty) = True
    - QtyIsAvailable := FALSE (source line 195)
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True -> IF (AvailableQty < NeededQty) = True
    - QtyIsAvailable := FALSE (source line 195)
  - Incoming path 3: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True -> IF (AvailableQty < NeededQty) = True
    - QtyIsAvailable := FALSE (source line 195)
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PeriodType <> PeriodType::Day
- Source: Codeunit5790.txt:212
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True -> IF (AvailableQty < NeededQty) = True -> IF (QtyIsAvailable) = True
    - Unresolved incoming values: PeriodType
  - Incoming path 2: IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True -> IF (AvailableQty < NeededQty) = True -> IF (QtyIsAvailable) = True
    - Unresolved incoming values: PeriodType
  - Incoming path 3: IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True -> IF (AvailableQty < NeededQty) = True -> IF (QtyIsAvailable) = True
    - Unresolved incoming values: PeriodType
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ExcludeOnDate >= PeriodStart) AND (ExcludeOnDate <= PeriodEnd)
- Source: Codeunit5790.txt:215
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True -> IF (AvailableQty < NeededQty) = True -> IF (QtyIsAvailable) = True -> IF (PeriodType <> PeriodType::Day) = True
    - Unresolved incoming values: ExcludeOnDate, PeriodStart, PeriodEnd
  - Incoming path 2: IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True -> IF (AvailableQty < NeededQty) = True -> IF (QtyIsAvailable) = True -> IF (PeriodType <> PeriodType::Day) = True
    - Unresolved incoming values: ExcludeOnDate, PeriodStart, PeriodEnd
  - Incoming path 3: IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True -> IF (AvailableQty < NeededQty) = True -> IF (QtyIsAvailable) = True -> IF (PeriodType <> PeriodType::Day) = True
    - Unresolved incoming values: ExcludeOnDate, PeriodStart, PeriodEnd
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate.FIND('+')
- Source: Codeunit5790.txt:219
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 72 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExactDateFound
- Source: Codeunit5790.txt:227
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (AvailabilityAtDate.FIND('+')) = True -> CASE 
    - Unresolved incoming values: ExactDateFound
  - Incoming path 2: CASE  -> IF (AvailabilityAtDate.FIND('+')) = True -> CASE 
    - Unresolved incoming values: ExactDateFound
  - Incoming path 3: CASE  -> IF (AvailabilityAtDate.FIND('+')) = True -> CASE 
    - Unresolved incoming values: ExactDateFound
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate.FIND
- Source: Codeunit5790.txt:229
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (AvailabilityAtDate.FIND('+')) = True -> CASE  -> IF (NOT ExactDateFound) = True
    - Unresolved incoming values: AvailabilityAtDate.FIND
  - Incoming path 2: CASE  -> IF (AvailabilityAtDate.FIND('+')) = True -> CASE  -> IF (NOT ExactDateFound) = True
    - Unresolved incoming values: AvailabilityAtDate.FIND
  - Incoming path 3: CASE  -> IF (AvailabilityAtDate.FIND('+')) = True -> CASE  -> IF (NOT ExactDateFound) = True
    - Unresolved incoming values: AvailabilityAtDate.FIND
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5790.QtyAvailabletoPromise

IF condition: FORMAT(LookaheadDateFormula) <> ''
- Source: Codeunit5790.txt:27
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LookaheadDateFormula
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

### Codeunit 5790.CalculateAvailabilityByPeriod

IF condition: PeriodType = PeriodType::Day
- Source: Codeunit5790.txt:349
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PeriodType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate.FINDSET
- Source: Codeunit5790.txt:352
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PeriodType = PeriodType::Day) = True
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
  - Incoming path 2: IF (PeriodType = PeriodType::Day) = False
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date.FIND('=<')
- Source: Codeunit5790.txt:357
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PeriodType = PeriodType::Day) = True -> IF (AvailabilityAtDate.FINDSET) = True
  - Incoming path 2: IF (PeriodType = PeriodType::Day) = False -> IF (AvailabilityAtDate.FINDSET) = True
  - Incoming path 3: IF (PeriodType = PeriodType::Day) = True -> IF (AvailabilityAtDate.FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5790.CalculateLookahead

IF condition: AvailabilityAtDate.FINDSET
- Source: Codeunit5790.txt:251
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate.FINDSET
- Source: Codeunit5790.txt:257
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityAtDate.FINDSET) = True
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
  - Incoming path 2: IF (AvailabilityAtDate.FINDSET) = False
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate."Gross Requirement" < AvailabilityAtDate."Scheduled Receipt"
- Source: Codeunit5790.txt:262
- Table field references:
  - AvailabilityAtDate -> Table 390 (Availability at Date).Gross Requirement [Field 3, Decimal]
  - AvailabilityAtDate -> Table 390 (Availability at Date).Scheduled Receipt [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailabilityAtDate.FINDSET) = False
    - Unresolved incoming values: AvailabilityAtDate."Gross Requirement", AvailabilityAtDate."Scheduled Receipt"
  - Incoming path 2: IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailabilityAtDate.FINDSET) = False
    - Unresolved incoming values: AvailabilityAtDate."Gross Requirement", AvailabilityAtDate."Scheduled Receipt"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LookaheadQty < 0
- Source: Codeunit5790.txt:266
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailabilityAtDate.FINDSET) = True
    - Unresolved incoming values: LookaheadQty
  - Incoming path 2: IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailabilityAtDate.FINDSET) = True
    - Unresolved incoming values: LookaheadQty
  - Incoming path 3: IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailabilityAtDate."Gross Requirement" < AvailabilityAtDate."Scheduled Receipt") = True
    - Unresolved incoming values: LookaheadQty
  - 3 additional incoming paths omitted.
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

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: Table37.txt:4901
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetItem

IF condition: "No." <> Item."No."
- Source: Table37.txt:3001
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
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

### Codeunit 5790.UpdateAvailability

IF condition: (ScheduledReceipt = 0) AND (GrossRequirement = 0)
- Source: Codeunit5790.txt:318
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ScheduledReceipt, GrossRequirement
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldRecordExists AND (Date = AvailabilityAtDate."Period Start")
- Source: Codeunit5790.txt:321
- Table field references:
  - AvailabilityAtDate -> Table 390 (Availability at Date).Period Start [Field 1, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ScheduledReceipt = 0) AND (GrossRequirement = 0)) = True
    - Unresolved incoming values: OldRecordExists, Date, AvailabilityAtDate."Period Start"
  - Incoming path 2: IF ((ScheduledReceipt = 0) AND (GrossRequirement = 0)) = False
    - Unresolved incoming values: OldRecordExists, Date, AvailabilityAtDate."Period Start"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate.FIND
- Source: Codeunit5790.txt:325
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ScheduledReceipt = 0) AND (GrossRequirement = 0)) = True -> IF (OldRecordExists AND (Date = AvailabilityAtDate."Period Start")) = False
    - Unresolved incoming values: AvailabilityAtDate.FIND
  - Incoming path 2: IF ((ScheduledReceipt = 0) AND (GrossRequirement = 0)) = False -> IF (OldRecordExists AND (Date = AvailabilityAtDate."Period Start")) = False
    - Unresolved incoming values: AvailabilityAtDate.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecordExists
- Source: Codeunit5790.txt:336
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ScheduledReceipt = 0) AND (GrossRequirement = 0)) = True -> IF (OldRecordExists AND (Date = AvailabilityAtDate."Period Start")) = True
    - RecordExists := TRUE (source line 322)
  - Incoming path 2: IF ((ScheduledReceipt = 0) AND (GrossRequirement = 0)) = False -> IF (OldRecordExists AND (Date = AvailabilityAtDate."Period Start")) = True
    - RecordExists := TRUE (source line 322)
  - Incoming path 3: IF ((ScheduledReceipt = 0) AND (GrossRequirement = 0)) = True -> IF (OldRecordExists AND (Date = AvailabilityAtDate."Period Start")) = False -> IF (AvailabilityAtDate.FIND) = True
    - RecordExists := TRUE (source line 326)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5790.UpdatePurchOrderAvail

IF condition: FindLinesWithItemToPlan(Item,"Document Type"::"Return Order")
- Source: Codeunit5790.txt:441
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5790.UpdateSalesOrderAvail

IF condition: FindLinesWithItemToPlan(Item,"Document Type"::"Return Order")
- Source: Codeunit5790.txt:499
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 905.CalcEarliestDueDate

IF condition: EarliestStartingDate > 0D
- Source: Codeunit905.txt:616
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EarliestStartingDate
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

### Codeunit 5404.PlannedDueDate

IF condition: RefOrderType = RefOrderType::Transfer
- Source: Codeunit5404.txt:205
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RefOrderType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VendorNo <> '') AND (RefOrderType = RefOrderType::Purchase)
- Source: Codeunit5404.txt:210
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RefOrderType = RefOrderType::Transfer) = True
    - Unresolved incoming values: VendorNo, RefOrderType
  - Incoming path 2: IF (RefOrderType = RefOrderType::Transfer) = False
    - Unresolved incoming values: VendorNo, RefOrderType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5404.PlannedEndingDate2

IF condition: RefOrderType = RefOrderType::Transfer
- Source: Codeunit5404.txt:164
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RefOrderType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DateFormulaIsEmpty(LeadTime)
- Source: Codeunit5404.txt:177
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RefOrderType = RefOrderType::Transfer) = True
    - Unresolved incoming values: LeadTime
  - Incoming path 2: IF (RefOrderType = RefOrderType::Transfer) = False
    - Unresolved incoming values: LeadTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VendorNo <> '') AND (RefOrderType = RefOrderType::Purchase)
- Source: Codeunit5404.txt:180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RefOrderType = RefOrderType::Transfer) = True -> IF (DateFormulaIsEmpty(LeadTime)) = True
    - Unresolved incoming values: VendorNo, RefOrderType
  - Incoming path 2: IF (RefOrderType = RefOrderType::Transfer) = False -> IF (DateFormulaIsEmpty(LeadTime)) = True
    - Unresolved incoming values: VendorNo, RefOrderType
  - Incoming path 3: IF (RefOrderType = RefOrderType::Transfer) = True -> IF (DateFormulaIsEmpty(LeadTime)) = False
    - Unresolved incoming values: VendorNo, RefOrderType
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5790.CalcReqShipDate

IF condition: KeepShipmentDates
- Source: Codeunit5790.txt:394
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: KeepShipmentDates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Requested Delivery Date" <> 0D
- Source: Codeunit5790.txt:397
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Requested Delivery Date [Field 5790, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (KeepShipmentDates) = True
    - Unresolved incoming values: SalesLine."Requested Delivery Date"
  - Incoming path 2: IF (KeepShipmentDates) = False
    - Unresolved incoming values: SalesLine."Requested Delivery Date"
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

### Table 901.CalcAvailToAssemble

IF condition: ExpectedInventory < "Remaining Quantity (Base)"
- Source: Table901.txt:1142
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ExpectedInventory
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExpectedInventory < 0
- Source: Table901.txt:1143
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ExpectedInventory < "Remaining Quantity (Base)") = True
    - Unresolved incoming values: ExpectedInventory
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

### Codeunit 5404.DateFormulaIsEmpty

IF condition: DateFormulaText = ''
- Source: Codeunit5404.txt:257
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DateFormulaText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5404.FormatDateFormula

IF condition: FORMAT(DateFormula) = ''
- Source: Codeunit5404.txt:226
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DateFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (COPYSTR(FORMAT(DateFormula),1,1) IN ['+','-'])
- Source: Codeunit5404.txt:229
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(DateFormula) = '') = False
    - Unresolved incoming values: DateFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5404.PlannedEndingDate

IF condition: RefOrderType = RefOrderType::Transfer
- Source: Codeunit5404.txt:91
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RefOrderType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VendorNo <> '') AND (RefOrderType = RefOrderType::Purchase)
- Source: Codeunit5404.txt:103
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RefOrderType = RefOrderType::Transfer) = True
    - Unresolved incoming values: VendorNo, RefOrderType
  - Incoming path 2: IF (RefOrderType = RefOrderType::Transfer) = False
    - Unresolved incoming values: VendorNo, RefOrderType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5404.PlannedStartingDate

IF condition: RefOrderType = RefOrderType::Transfer
- Source: Codeunit5404.txt:125
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RefOrderType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DateFormulaIsEmpty(LeadTime)
- Source: Codeunit5404.txt:139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RefOrderType = RefOrderType::Transfer) = True
    - Unresolved incoming values: LeadTime
  - Incoming path 2: IF (RefOrderType = RefOrderType::Transfer) = False
    - Unresolved incoming values: LeadTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VendorNo <> '') AND (RefOrderType = RefOrderType::Purchase)
- Source: Codeunit5404.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RefOrderType = RefOrderType::Transfer) = True -> IF (DateFormulaIsEmpty(LeadTime)) = True
    - Unresolved incoming values: VendorNo, RefOrderType
  - Incoming path 2: IF (RefOrderType = RefOrderType::Transfer) = False -> IF (DateFormulaIsEmpty(LeadTime)) = True
    - Unresolved incoming values: VendorNo, RefOrderType
  - Incoming path 3: IF (RefOrderType = RefOrderType::Transfer) = True -> IF (DateFormulaIsEmpty(LeadTime)) = False
    - Unresolved incoming values: VendorNo, RefOrderType
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5404.WhseInBoundHandlingTime

IF condition: LocationCode = ''
- Source: Codeunit5404.txt:64
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetDefaultBin

IF condition: BinContent.FINDFIRST
- Source: Codeunit7302.txt:839
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7600.CalcDateBOC

IF condition: (FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (FirstAddCode = ''))
- Source: Codeunit7600.txt:328
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FirstSourceType, FirstSourceCode, FirstAddCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (SecondAddCode = ''))
- Source: Codeunit7600.txt:335
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = True
    - Unresolved incoming values: SecondSourceType, SecondSourceCode, SecondAddCode
  - Incoming path 2: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = False
    - Unresolved incoming values: SecondSourceType, SecondSourceCode, SecondAddCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')
- Source: Codeunit7600.txt:342
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = True -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = True
    - FirstSourceType := FirstSourceType::Company (source line 331)
      - Depends on FirstSourceType assigned FirstSourceType::Company at line 331
    - FirstSourceCode := '' (source line 332)
  - Incoming path 2: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = False -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = True
    - Unresolved incoming values: FirstSourceType, FirstSourceCode
  - Incoming path 3: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = True -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = False
    - FirstSourceType := FirstSourceType::Company (source line 331)
      - Depends on FirstSourceType assigned FirstSourceType::Company at line 331
    - FirstSourceCode := '' (source line 332)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')
- Source: Codeunit7600.txt:348
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = True -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = True -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True
    - SecondSourceType := SecondSourceType::Company (source line 338)
      - Depends on SecondSourceType assigned SecondSourceType::Company at line 338
    - SecondSourceCode := '' (source line 339)
  - Incoming path 2: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = False -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = True -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True
    - SecondSourceType := SecondSourceType::Company (source line 338)
      - Depends on SecondSourceType assigned SecondSourceType::Company at line 338
    - SecondSourceCode := '' (source line 339)
  - Incoming path 3: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = True -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = False -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True
    - Unresolved incoming values: SecondSourceType, SecondSourceCode
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompanyInfo.GET
- Source: Codeunit7600.txt:354
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = True -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = True -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True -> IF ((SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')) = True
    - Unresolved incoming values: CompanyInfo.GET
  - Incoming path 2: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = False -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = True -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True -> IF ((SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')) = True
    - Unresolved incoming values: CompanyInfo.GET
  - Incoming path 3: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = True -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = False -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True -> IF ((SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')) = True
    - Unresolved incoming values: CompanyInfo.GET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OrgDate = 0D
- Source: Codeunit7600.txt:362
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = True -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = True -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True -> IF ((SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')) = True -> IF (CompanyInfo.GET) = True
    - Unresolved incoming values: OrgDate
  - Incoming path 2: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = False -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = True -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True -> IF ((SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')) = True -> IF (CompanyInfo.GET) = True
    - Unresolved incoming values: OrgDate
  - Incoming path 3: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = True -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = False -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True -> IF ((SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')) = True -> IF (CompanyInfo.GET) = True
    - Unresolved incoming values: OrgDate
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CALCDATE(DateFormula,OrgDate) >= OrgDate) AND (DateFormula <> NegDateFormula)
- Source: Codeunit7600.txt:364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = True -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = True -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True -> IF ((SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')) = True -> IF (CompanyInfo.GET) = True -> IF (OrgDate = 0D) = True
    - OrgDate := WORKDATE (source line 363)
      - Upstream WORKDATE has no tracked assignment on this path
    - Unresolved incoming values: DateFormula, NegDateFormula
  - Incoming path 2: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = False -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = True -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True -> IF ((SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')) = True -> IF (CompanyInfo.GET) = True -> IF (OrgDate = 0D) = True
    - OrgDate := WORKDATE (source line 363)
      - Upstream WORKDATE has no tracked assignment on this path
    - Unresolved incoming values: DateFormula, NegDateFormula
  - Incoming path 3: IF ((FirstSourceType = FirstSourceType::"Shipping Agent") AND          ((FirstSourceCode = '') OR (Firs…) = True -> IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = False -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True -> IF ((SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')) = True -> IF (CompanyInfo.GET) = True -> IF (OrgDate = 0D) = True
    - OrgDate := WORKDATE (source line 363)
      - Upstream WORKDATE has no tracked assignment on this path
    - Unresolved incoming values: DateFormula, NegDateFormula
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CALCDATE(DateFormula,OrgDate) <> OrgDate
- Source: Codeunit7600.txt:370
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = True -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True -> IF ((SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')) = True -> IF (CompanyInfo.GET) = True -> IF (OrgDate = 0D) = True -> IF ((CALCDATE(DateFormula,OrgDate) >= OrgDate) AND (DateFormula <> NegDateFormula)) = True
    - OrgDate := WORKDATE (source line 363)
      - Upstream WORKDATE has no tracked assignment on this path
    - Unresolved incoming values: DateFormula
  - Incoming path 2: IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = True -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True -> IF ((SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')) = True -> IF (CompanyInfo.GET) = True -> IF (OrgDate = 0D) = True -> IF ((CALCDATE(DateFormula,OrgDate) >= OrgDate) AND (DateFormula <> NegDateFormula)) = True
    - OrgDate := WORKDATE (source line 363)
      - Upstream WORKDATE has no tracked assignment on this path
    - Unresolved incoming values: DateFormula
  - Incoming path 3: IF ((SecondSourceType = SecondSourceType::"Shipping Agent") AND          ((SecondSourceCode = '') OR (S…) = False -> IF ((FirstSourceType = FirstSourceType::Location) AND          (FirstSourceCode = '')) = True -> IF ((SecondSourceType = SecondSourceType::Location) AND          (SecondSourceCode = '')) = True -> IF (CompanyInfo.GET) = True -> IF (OrgDate = 0D) = True -> IF ((CALCDATE(DateFormula,OrgDate) >= OrgDate) AND (DateFormula <> NegDateFormula)) = True
    - OrgDate := WORKDATE (source line 363)
      - Upstream WORKDATE has no tracked assignment on this path
    - Unresolved incoming values: DateFormula
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckBothCalendars AND (FirstCalCode = '') AND (SecondCalCode <> '')
- Source: Codeunit7600.txt:373
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CheckBothCalendars, FirstCalCode, SecondCalCode
  - Incoming path 2: CASE 
    - Unresolved incoming values: CheckBothCalendars, FirstCalCode, SecondCalCode
  - Incoming path 3: CASE 
    - Unresolved incoming values: CheckBothCalendars, FirstCalCode, SecondCalCode
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ok
- Source: Codeunit7600.txt:381
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (CheckBothCalendars AND (FirstCalCode = '') AND (SecondCalCode <> '')) = True -> CASE 
    - Ok := NOT (                        CheckCustomizedDateStatus(                          SecondSourceType,SecondSourceCode,SecondAddCode,SecondCalCode,NewDate,TempDesc)) (source line 374)
      - Upstream SecondSourceType has no tracked assignment on this path
      - Upstream SecondSourceCode has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (CheckBothCalendars AND (FirstCalCode = '') AND (SecondCalCode <> '')) = True -> CASE 
    - Ok := NOT (                        CheckCustomizedDateStatus(                          SecondSourceType,SecondSourceCode,SecondAddCode,SecondCalCode,NewDate,TempDesc)) (source line 374)
      - Upstream SecondSourceType has no tracked assignment on this path
      - Upstream SecondSourceCode has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (CheckBothCalendars AND (FirstCalCode = '') AND (SecondCalCode <> '')) = True -> CASE 
    - Ok := NOT (                        CheckCustomizedDateStatus(                          SecondSourceType,SecondSourceCode,SecondAddCode,SecondCalCode,NewDate,TempDesc)) (source line 374)
      - Upstream SecondSourceType has no tracked assignment on this path
      - Upstream SecondSourceCode has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewDate >= OrgDate + CalConvTimeFrame
- Source: Codeunit7600.txt:383
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (CheckBothCalendars AND (FirstCalCode = '') AND (SecondCalCode <> '')) = True -> CASE  -> IF (Ok) = True -> CASE 
    - Unresolved incoming values: NewDate, OrgDate, CalConvTimeFrame
  - Incoming path 2: CASE  -> IF (CheckBothCalendars AND (FirstCalCode = '') AND (SecondCalCode <> '')) = True -> CASE  -> IF (Ok) = True -> CASE 
    - Unresolved incoming values: NewDate, OrgDate, CalConvTimeFrame
  - Incoming path 3: CASE  -> IF (CheckBothCalendars AND (FirstCalCode = '') AND (SecondCalCode <> '')) = True -> CASE  -> IF (Ok) = True -> CASE 
    - Unresolved incoming values: NewDate, OrgDate, CalConvTimeFrame
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Nonworking
- Source: Codeunit7600.txt:396
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckBothCalendars AND (FirstCalCode = '') AND (SecondCalCode <> '')) = True -> CASE  -> IF (Ok) = True -> CASE  -> IF (NewDate >= OrgDate + CalConvTimeFrame) = True -> CASE 
    - Unresolved incoming values: Nonworking
  - Incoming path 2: IF (CheckBothCalendars AND (FirstCalCode = '') AND (SecondCalCode <> '')) = True -> CASE  -> IF (Ok) = True -> CASE  -> IF (NewDate >= OrgDate + CalConvTimeFrame) = True -> CASE 
    - Unresolved incoming values: Nonworking
  - Incoming path 3: IF (CheckBothCalendars AND (FirstCalCode = '') AND (SecondCalCode <> '')) = True -> CASE  -> IF (Ok) = True -> CASE  -> IF (NewDate >= OrgDate + CalConvTimeFrame) = True -> CASE 
    - Unresolved incoming values: Nonworking
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckBothCalendars
- Source: Codeunit7600.txt:399
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Ok) = True -> CASE  -> IF (NewDate >= OrgDate + CalConvTimeFrame) = True -> CASE  -> IF (Nonworking) = False
    - Unresolved incoming values: CheckBothCalendars
  - Incoming path 2: CASE  -> IF (Ok) = True -> CASE  -> IF (NewDate >= OrgDate + CalConvTimeFrame) = True -> CASE  -> IF (Nonworking) = False
    - Unresolved incoming values: CheckBothCalendars
  - Incoming path 3: CASE  -> IF (Ok) = True -> CASE  -> IF (NewDate >= OrgDate + CalConvTimeFrame) = True -> CASE  -> IF (Nonworking) = False
    - Unresolved incoming values: CheckBothCalendars
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Nonworking = FALSE) AND              (Nonworking2 = FALSE)
- Source: Codeunit7600.txt:402
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NewDate >= OrgDate + CalConvTimeFrame) = True -> CASE  -> IF (Nonworking) = False -> IF (NOT CheckBothCalendars) = True -> CASE 
    - Unresolved incoming values: Nonworking, Nonworking2
  - Incoming path 2: CASE  -> IF (NewDate >= OrgDate + CalConvTimeFrame) = True -> CASE  -> IF (Nonworking) = False -> IF (NOT CheckBothCalendars) = True -> CASE 
    - Unresolved incoming values: Nonworking, Nonworking2
  - Incoming path 3: CASE  -> IF (NewDate >= OrgDate + CalConvTimeFrame) = True -> CASE  -> IF (Nonworking) = False -> IF (NOT CheckBothCalendars) = True -> CASE 
    - Unresolved incoming values: Nonworking, Nonworking2
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LoopCounter >= CalConvTimeFrame
- Source: Codeunit7600.txt:409
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Ok) = True -> CASE  -> IF (NewDate >= OrgDate + CalConvTimeFrame) = True -> CASE  -> IF (Nonworking) = True -> CASE 
    - Unresolved incoming values: LoopCounter, CalConvTimeFrame
  - Incoming path 2: IF (Ok) = True -> CASE  -> IF (NewDate >= OrgDate + CalConvTimeFrame) = True -> CASE  -> IF (Nonworking) = True -> CASE 
    - Unresolved incoming values: LoopCounter, CalConvTimeFrame
  - Incoming path 3: IF (Ok) = True -> CASE  -> IF (NewDate >= OrgDate + CalConvTimeFrame) = True -> CASE  -> IF (Nonworking) = True -> CASE 
    - Unresolved incoming values: LoopCounter, CalConvTimeFrame
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 905.UpdateAssemblyLines

IF condition: (FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than was originally intended.          ((NOT (FieldNum IN [AsmHeader.FIELDNO("Item No."),                              AsmHeader.FIELDNO("Variant C…
- Source: Codeunit905.txt:273
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldNum, CurrentFieldNum, Update, has, been, called, from, OnValidate (+8 more)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReplaceLinesFromBOM
- Source: Codeunit905.txt:286
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = True
    - Unresolved incoming values: ReplaceLinesFromBOM
  - Incoming path 2: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = False
    - Unresolved incoming values: ReplaceLinesFromBOM
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))
- Source: Codeunit905.txt:288
- Table field references:
  - AsmHeader.Quantity (Base) Item No.: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = True -> IF (ReplaceLinesFromBOM) = True
    - Unresolved incoming values: AsmHeader."Quantity (Base)", AsmHeader."Item No."
  - Incoming path 2: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = False -> IF (ReplaceLinesFromBOM) = True
    - Unresolved incoming values: AsmHeader."Quantity (Base)", AsmHeader."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BomComponent.FINDSET
- Source: Codeunit905.txt:291
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = True -> IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True
    - Unresolved incoming values: BomComponent.FINDSET
  - Incoming path 2: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = False -> IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True
    - Unresolved incoming values: BomComponent.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoOfLinesFound = 0
- Source: Codeunit905.txt:298
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = True -> IF (ReplaceLinesFromBOM) = False
    - NoOfLinesFound := CopyAssemblyData(AsmHeader,TempAssemblyHeader,TempAssemblyLine) (source line 285)
      - Upstream AsmHeader has no tracked assignment on this path
      - Upstream TempAssemblyHeader has no tracked assignment on this path
  - Incoming path 2: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = False -> IF (ReplaceLinesFromBOM) = False
    - NoOfLinesFound := CopyAssemblyData(AsmHeader,TempAssemblyHeader,TempAssemblyLine) (source line 285)
      - Upstream AsmHeader has no tracked assignment on this path
      - Upstream TempAssemblyHeader has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,            UpdateDueDate,UpdateLocation,UpdateQuantity,UpdateUOM,UpdateQtyToConsume,UpdateDimension)
- Source: Codeunit905.txt:302
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = True -> IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = True
    - Unresolved incoming values: AsmHeader, OldAsmHeader, FieldNum, ReplaceLinesFromBOM, TempAssemblyLine, UpdateDueDate, UpdateLocation, UpdateQuantity (+3 more)
  - Incoming path 2: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = False -> IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = True
    - Unresolved incoming values: AsmHeader, OldAsmHeader, FieldNum, ReplaceLinesFromBOM, TempAssemblyLine, UpdateDueDate, UpdateLocation, UpdateQuantity (+3 more)
  - Incoming path 3: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = True -> IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = False
    - Unresolved incoming values: AsmHeader, OldAsmHeader, FieldNum, ReplaceLinesFromBOM, TempAssemblyLine, UpdateDueDate, UpdateLocation, UpdateQuantity (+3 more)
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReplaceLinesFromBOM
- Source: Codeunit905.txt:307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = True -> IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = True -> IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,     …) = True
    - Unresolved incoming values: ReplaceLinesFromBOM
  - Incoming path 2: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = False -> IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = True -> IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,     …) = True
    - Unresolved incoming values: ReplaceLinesFromBOM
  - Incoming path 3: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = True -> IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = False -> IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,     …) = True
    - Unresolved incoming values: ReplaceLinesFromBOM
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempAssemblyLine.FIND('-')
- Source: Codeunit905.txt:308
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = True -> IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = True -> IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,     …) = True -> IF (NOT ReplaceLinesFromBOM) = True
  - Incoming path 2: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = False -> IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = True -> IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,     …) = True -> IF (NOT ReplaceLinesFromBOM) = True
  - Incoming path 3: IF ((FieldNum <> CurrentFieldNum) OR // Update has been called from OnValidate of another field than wa…) = True -> IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = False -> IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,     …) = True -> IF (NOT ReplaceLinesFromBOM) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (FieldNum IN [AsmHeader.FIELDNO("Quantity to Assemble"),AsmHeader.FIELDNO("Dimension Set ID")])
- Source: Codeunit905.txt:317
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = True -> IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,     …) = True -> IF (NOT ReplaceLinesFromBOM) = True -> IF (TempAssemblyLine.FIND('-')) = True
    - Unresolved incoming values: FieldNum
  - Incoming path 2: IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = True -> IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,     …) = True -> IF (NOT ReplaceLinesFromBOM) = True -> IF (TempAssemblyLine.FIND('-')) = True
    - Unresolved incoming values: FieldNum
  - Incoming path 3: IF (ReplaceLinesFromBOM) = True -> IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = False -> IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,     …) = True -> IF (NOT ReplaceLinesFromBOM) = True -> IF (TempAssemblyLine.FIND('-')) = True
    - Unresolved incoming values: FieldNum
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowAvailability(FALSE,TempAssemblyHeader,TempAssemblyLine)
- Source: Codeunit905.txt:318
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = True -> IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,     …) = True -> IF (NOT ReplaceLinesFromBOM) = True -> IF (TempAssemblyLine.FIND('-')) = True -> IF (NOT (FieldNum IN [AsmHeader.FIELDNO("Quantity to Assemble"),AsmHeader.FIELDNO("Dimension Set ID")])) = True
    - Unresolved incoming values: TempAssemblyHeader, TempAssemblyLine
  - Incoming path 2: IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = True -> IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,     …) = True -> IF (NOT ReplaceLinesFromBOM) = True -> IF (TempAssemblyLine.FIND('-')) = True -> IF (NOT (FieldNum IN [AsmHeader.FIELDNO("Quantity to Assemble"),AsmHeader.FIELDNO("Dimension Set ID")])) = True
    - Unresolved incoming values: TempAssemblyHeader, TempAssemblyLine
  - Incoming path 3: IF (NOT ((AsmHeader."Quantity (Base)" = 0) OR (AsmHeader."Item No." = ''))) = True -> IF (BomComponent.FINDSET) = False -> IF (PreCheckAndConfirmUpdate(AsmHeader,OldAsmHeader,FieldNum,ReplaceLinesFromBOM,TempAssemblyLine,     …) = True -> IF (NOT ReplaceLinesFromBOM) = True -> IF (TempAssemblyLine.FIND('-')) = True -> IF (NOT (FieldNum IN [AsmHeader.FIELDNO("Quantity to Assemble"),AsmHeader.FIELDNO("Dimension Set ID")])) = True
    - Unresolved incoming values: TempAssemblyHeader, TempAssemblyLine
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReplaceLinesFromBOM
- Source: Codeunit905.txt:326
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ReplaceLinesFromBOM
  - Incoming path 2: CASE 
    - Unresolved incoming values: ReplaceLinesFromBOM
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReplaceLinesFromBOM
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempAssemblyLine.FIND('-')
- Source: Codeunit905.txt:331
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE 
  - Incoming path 2: CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE 
  - Incoming path 3: CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReplaceLinesFromBOM
- Source: Codeunit905.txt:336
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE  -> IF (TempAssemblyLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: ReplaceLinesFromBOM
  - Incoming path 2: CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE  -> IF (TempAssemblyLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: ReplaceLinesFromBOM
  - Incoming path 3: CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE  -> IF (TempAssemblyLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: ReplaceLinesFromBOM
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssemblyLine."Due Date" < WORKDATE
- Source: Codeunit905.txt:341
- Table field references:
  - AssemblyLine -> Table 901 (Assembly Line).Due Date [Field 52, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReplaceLinesFromBOM) = True -> CASE  -> IF (TempAssemblyLine.FIND('-')) = True -> CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE 
    - Unresolved incoming values: AssemblyLine."Due Date", WORKDATE
  - Incoming path 2: IF (ReplaceLinesFromBOM) = True -> CASE  -> IF (TempAssemblyLine.FIND('-')) = True -> CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE 
    - Unresolved incoming values: AssemblyLine."Due Date", WORKDATE
  - Incoming path 3: IF (ReplaceLinesFromBOM) = True -> CASE  -> IF (TempAssemblyLine.FIND('-')) = True -> CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE 
    - Unresolved incoming values: AssemblyLine."Due Date", WORKDATE
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReplaceLinesFromBOM OR UpdateDueDate
- Source: Codeunit905.txt:347
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempAssemblyLine.FIND('-')) = True -> CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE  -> IF (AssemblyLine."Due Date" < WORKDATE) = True -> CASE 
    - Unresolved incoming values: ReplaceLinesFromBOM, UpdateDueDate
  - Incoming path 2: IF (TempAssemblyLine.FIND('-')) = True -> CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE  -> IF (AssemblyLine."Due Date" < WORKDATE) = True -> CASE 
    - Unresolved incoming values: ReplaceLinesFromBOM, UpdateDueDate
  - Incoming path 3: IF (TempAssemblyLine.FIND('-')) = True -> CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE  -> IF (AssemblyLine."Due Date" < WORKDATE) = True -> CASE 
    - Unresolved incoming values: ReplaceLinesFromBOM, UpdateDueDate
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DueDateBeforeWorkDate
- Source: Codeunit905.txt:348
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE  -> IF (AssemblyLine."Due Date" < WORKDATE) = True -> CASE  -> IF (ReplaceLinesFromBOM OR UpdateDueDate) = True
    - DueDateBeforeWorkDate := TRUE (source line 342)
  - Incoming path 2: CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE  -> IF (AssemblyLine."Due Date" < WORKDATE) = True -> CASE  -> IF (ReplaceLinesFromBOM OR UpdateDueDate) = True
    - DueDateBeforeWorkDate := TRUE (source line 342)
  - Incoming path 3: CASE  -> IF (ReplaceLinesFromBOM) = True -> CASE  -> IF (AssemblyLine."Due Date" < WORKDATE) = True -> CASE  -> IF (ReplaceLinesFromBOM OR UpdateDueDate) = True
    - DueDateBeforeWorkDate := TRUE (source line 342)
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000815.AssemblyHeaderCheck

IF condition: NOT AssemblyHeaderReserve.FindReservEntry(AssemblyHeader,ReservEntry)
- Source: Codeunit99000815.txt:117
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AssemblyHeader, ReservEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DateConflict(AssemblyHeader."Due Date",ForceRequest)
- Source: Codeunit99000815.txt:119
- Table field references:
  - AssemblyHeader -> Table 900 (Assembly Header).Due Date [Field 24, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AssemblyHeaderReserve.FindReservEntry(AssemblyHeader,ReservEntry)) = True
    - Unresolved incoming values: AssemblyHeader."Due Date", ForceRequest
  - Incoming path 2: IF (NOT AssemblyHeaderReserve.FindReservEntry(AssemblyHeader,ReservEntry)) = False
    - Unresolved incoming values: AssemblyHeader."Due Date", ForceRequest
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ForceRequest
- Source: Codeunit99000815.txt:120
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AssemblyHeaderReserve.FindReservEntry(AssemblyHeader,ReservEntry)) = True -> IF (DateConflict(AssemblyHeader."Due Date",ForceRequest)) = True
    - Unresolved incoming values: ForceRequest
  - Incoming path 2: IF (NOT AssemblyHeaderReserve.FindReservEntry(AssemblyHeader,ReservEntry)) = False -> IF (DateConflict(AssemblyHeader."Due Date",ForceRequest)) = True
    - Unresolved incoming values: ForceRequest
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

### Table 5742.CalcReceiptDateForward

IF condition: PlannedReceiptDate <> 0D
- Source: Table5742.txt:150
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PlannedReceiptDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT(InboundWhseTime) = ''
- Source: Table5742.txt:151
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PlannedReceiptDate <> 0D) = True
    - Unresolved incoming values: InboundWhseTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 900.ClearCurrentFieldNum

IF condition: CurrentFieldNum = NewCurrentFieldNum
- Source: Table900.txt:1313
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentFieldNum, NewCurrentFieldNum
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 900.SetCurrentFieldNum

IF condition: CurrentFieldNum = 0
- Source: Table900.txt:1304
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentFieldNum
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 900.TestStatusOpen

IF condition: StatusCheckSuspended
- Source: Table900.txt:1205
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StatusCheckSuspended
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 901.CalcAvailQuantities

IF condition: FORMAT(LookaheadDateFormula) <> ''
- Source: Table901.txt:1092
- Assignment provenance: path_specific; symbolic only, not evaluated
    - LookaheadDateFormula := CompanyInfo."Check-Avail. Period Calc." (source line 1091)
      - Upstream CompanyInfo."Check-Avail. Period Calc." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OrderLineExists(OldAssemblyLine)
- Source: Table901.txt:1104
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) <> '') = True
    - Unresolved incoming values: OldAssemblyLine
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) <> '') = False
    - Unresolved incoming values: OldAssemblyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 901.GetLocation

IF condition: LocationCode = ''
- Source: Table901.txt:779
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Table901.txt:782
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 901.MaxValue

IF condition: Value < Value2
- Source: Table901.txt:1155
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Value, Value2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 390 — Availability at Date | DELETE | 1 | 0 |
| Table 900 — Assembly Header | DELETE | 1 | 0 |
| Table 901 — Assembly Line | DELETE | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 2 | 0 |
| Table 37 — Sales Line | DELETEALL | 1 | 0 |
| Table 390 — Availability at Date | DELETEALL | 1 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 2 | 0 |
| Table 7604 — Where Used Base Calendar | DELETEALL | 1 | 0 |
| Table 901 — Assembly Line | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 390 — Availability at Date | INSERT | 2 | 0 |
| Table 7604 — Where Used Base Calendar | INSERT | 6 | 0 |
| Table 900 — Assembly Header | INSERT | 3 | 0 |
| Table 901 — Assembly Line | INSERT | 8 | 0 |
| Table 906 — Assembly Comment Line | INSERT | 1 | 0 |
| Table 290 — VAT Amount Line | MODIFY | 4 | 0 |
| Table 337 — Reservation Entry | MODIFY | 1 | 0 |
| Table 37 — Sales Line | MODIFY | 3 | 0 |
| Table 390 — Availability at Date | MODIFY | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 1 | 0 |
| Table 900 — Assembly Header | MODIFY | 5 | 0 |
| Table 901 — Assembly Line | MODIFY | 5 | 0 |
| Table 1003 — Job Planning Line | READ | 5 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 17 | 0 |
| Table 15 — G/L Account | READ | 3 | 0 |
| Table 156 — Resource | READ | 6 | 0 |
| Table 18 — Customer | READ | 6 | 0 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 2 | 0 |
| Table 23 — Vendor | READ | 5 | 0 |
| Table 242 — Source Code Setup | READ | 4 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 40 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 5 | 0 |
| Table 313 — Inventory Setup | READ | 4 | 0 |
| Table 32 — Item Ledger Entry | READ | 28 | 0 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 336 — Tracking Specification | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 51 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 22 | 1 |
| Table 37 — Sales Line | READ | 53 | 0 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 390 — Availability at Date | READ | 23 | 0 |
| Table 4 — Currency | READ | 6 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 44 — Sales Comment Line | READ | 7 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 2 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 3 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 5 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 3 | 0 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 4 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 3 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 21 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5790 — Shipping Agent Services | READ | 8 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 31 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 3 | 0 |
| Table 5902 — Service Line | READ | 2 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 2 | 0 |
| Table 6502 — Item Tracking Code | READ | 3 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 6661 — Return Receipt Line | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 8 | 0 |
| Table 7302 — Bin Content | READ | 43 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 6 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 3 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 2 | 0 |
| Table 7354 — Bin | READ | 13 | 0 |
| Table 7601 — Base Calendar Change | READ | 6 | 0 |
| Table 7602 — Customized Calendar Change | READ | 11 | 0 |
| Table 79 — Company Information | READ | 9 | 0 |
| Table 90 — BOM Component | READ | 13 | 0 |
| Table 900 — Assembly Header | READ | 13 | 0 |
| Table 901 — Assembly Line | READ | 63 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 905 — Assembly Setup | READ | 10 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 911 — Posted Assembly Line | READ | 4 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 4 | 0 |
| Table 99000754 — Work Center | READ | 1 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 156 — Resource | REF | 3 | 0 |
| Table 167 — Job | REF | 3 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 210 — Job Journal Line | REF | 1 | 0 |
| Table 27 — Item | REF | 4 | 0 |
| Table 37 — Sales Line | REF | 14 | 0 |
| Table 39 — Purchase Line | REF | 3 | 0 |
| Table 5406 — Prod. Order Line | REF | 1 | 0 |
| Table 5407 — Prod. Order Component | REF | 4 | 0 |
| Table 5714 — Responsibility Center | REF | 3 | 0 |
| Table 5741 — Transfer Line | REF | 4 | 0 |
| Table 83 — Item Journal Line | REF | 4 | 0 |
| Table 900 — Assembly Header | REF | 2 | 0 |
| Table 901 — Assembly Line | REF | 6 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 18 | 0 |
| Table 15 — G/L Account | RELATION | 2 | 0 |
| Table 156 — Resource | RELATION | 8 | 0 |
| Table 167 — Job | RELATION | 3 | 0 |
| Table 18 — Customer | RELATION | 2 | 0 |
| Table 200 — Work Type | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 2 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 3 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 33 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 2 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 321 — Tax Group | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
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
| Table 5401 — Item Variant | RELATION | 4 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 4 | 0 |
| Table 560 — VAT Clause | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 2 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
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
| Table 900 — Assembly Header | SOURCE | 1 | 0 |
| Table 37 — Sales Line | VALIDATE | 8 | 0 |
| Table 900 — Assembly Header | VALIDATE | 13 | 0 |
| Table 901 — Assembly Line | VALIDATE | 19 | 0 |
| Table 1003 — Job Planning Line | VAR | 6 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 14 — Location | VAR | 20 | 0 |
| Table 15 — G/L Account | VAR | 3 | 0 |
| Table 156 — Resource | VAR | 6 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 4 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 3 | 0 |
| Table 242 — Source Code Setup | VAR | 4 | 0 |
| Table 246 — Requisition Line | VAR | 7 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 61 | 0 |
| Table 290 — VAT Amount Line | VAR | 3 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 5 | 0 |
| Table 313 — Inventory Setup | VAR | 2 | 0 |
| Table 32 — Item Ledger Entry | VAR | 11 | 0 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 6 | 0 |
| Table 337 — Reservation Entry | VAR | 15 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 20 | 0 |
| Table 37 — Sales Line | VAR | 53 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 3 | 0 |
| Table 390 — Availability at Date | VAR | 18 | 0 |
| Table 4 — Currency | VAR | 7 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 2 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 2 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 3 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 3 | 0 |
| Table 5407 — Prod. Order Component | VAR | 5 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 11 | 0 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 8 | 0 |
| Table 5742 — Transfer Route | VAR | 4 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 13 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 3 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 2 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 5 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 3 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 6661 — Return Receipt Line | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 4 | 0 |
| Table 7302 — Bin Content | VAR | 10 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 8 | 0 |
| Table 7312 — Warehouse Entry | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 9 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 5 | 0 |
| Table 7601 — Base Calendar Change | VAR | 1 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 4 | 0 |
| Table 7604 — Where Used Base Calendar | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 8 | 0 |
| Table 83 — Item Journal Line | VAR | 13 | 0 |
| Table 90 — BOM Component | VAR | 11 | 0 |
| Table 900 — Assembly Header | VAR | 65 | 0 |
| Table 901 — Assembly Line | VAR | 53 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 10 | 0 |
| Table 905 — Assembly Setup | VAR | 5 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 910 — Posted Assembly Header | VAR | 2 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 2 | 0 |
| Table 99 — Item Vendor | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000829 — Planning Component | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 99000880 — Order Promising Line | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 6 | 0 |
| Table 336 — Tracking Specification | WRITE | 3 | 0 |
| Table 337 — Reservation Entry | WRITE | 1 | 0 |
| Table 37 — Sales Line | WRITE | 4 | 0 |
| Table 390 — Availability at Date | WRITE | 5 | 0 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 3 | 0 |
| Table 7604 — Where Used Base Calendar | WRITE | 7 | 0 |
| Table 900 — Assembly Header | WRITE | 9 | 0 |
| Table 901 — Assembly Line | WRITE | 15 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 311.AssemblyLineCheck | MODIFIED_STANDARD | Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED |
| Codeunit 311.Calculate | MODIFIED_STANDARD | Codeunit 5790.SetRecalculateShipmentDates | STANDARD_UNCHANGED |
| Codeunit 311.EarliestAvailabilityDate | MODIFIED_STANDARD | Codeunit 5790.EarliestAvailabilityDate | STANDARD_UNCHANGED |
| Codeunit 311.ItemJnlCheckLine | MODIFIED_STANDARD | Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED |
| Codeunit 311.JobPlanningLineCheck | MODIFIED_STANDARD | Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED |
| Codeunit 311.QtyAvailToPromise | MODIFIED_STANDARD | Codeunit 5790.CalcAvailableInventory | STANDARD_UNCHANGED |
| Codeunit 311.QtyAvailToPromise | MODIFIED_STANDARD | Codeunit 5790.CalcReservedReceipt | STANDARD_UNCHANGED |
| Codeunit 311.QtyAvailToPromise | MODIFIED_STANDARD | Codeunit 5790.CalcReservedRequirement | STANDARD_UNCHANGED |
| Codeunit 311.QtyAvailToPromise | MODIFIED_STANDARD | Codeunit 5790.QtyAvailabletoPromise | STANDARD_UNCHANGED |
| Codeunit 311.SalesLineCheck | MODIFIED_STANDARD | Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED |
| Codeunit 311.SalesLineCheck | MODIFIED_STANDARD | Table 904.SalesLineCheckAvailShowWarning | STANDARD_UNCHANGED |
| Codeunit 311.SalesLineShowWarning | MODIFIED_STANDARD | Codeunit 5790.AdjustedEndingDate | STANDARD_UNCHANGED |
| Codeunit 311.ServiceInvLineCheck | MODIFIED_STANDARD | Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED |
| Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED | Codeunit 311.FetchCalculation | MODIFIED_STANDARD |
| Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED | Page 342.SetValues | STANDARD_UNCHANGED |
| Codeunit 311.ShowAsmWarningYesNo | MODIFIED_STANDARD | Codeunit 905.ShowAvailability | STANDARD_UNCHANGED |
| Codeunit 311.TransferLineCheck | MODIFIED_STANDARD | Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED |
| Codeunit 311.TransferLineCheck | MODIFIED_STANDARD | Codeunit 311.TransferLineShowWarning | CHANGED |
| Codeunit 311.TransferLineShowWarning | CHANGED | Codeunit 311.ShowWarning | MODIFIED_STANDARD |
| Codeunit 311.TransferLineShowWarning | CHANGED | Codeunit 311.ShowWarningForThisItem | MODIFIED_STANDARD |
| Codeunit 5790.CalcReqShipDate | STANDARD_UNCHANGED | Table 37.SetHideValidationDialog | MODIFIED_STANDARD |
| Codeunit 5790.CalcReqShipDate | STANDARD_UNCHANGED | Table 37.SuspendStatusCheck | MODIFIED_STANDARD |
| Codeunit 905.ShowAvailability | STANDARD_UNCHANGED | Codeunit 311.AsmOrderCalculate | MODIFIED_STANDARD |
| Codeunit 905.UpdateAssemblyLines | STANDARD_UNCHANGED | Codeunit 311.RaiseUpdateInterruptedError | MODIFIED_STANDARD |
| Table 37.AsmToOrderExists | MODIFIED_STANDARD | Table 904.AsmExistsForSalesLine | STANDARD_UNCHANGED |
| Table 901.FindBin | STANDARD_UNCHANGED | Codeunit 7302.GetDefaultBin | MODIFIED_STANDARD |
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

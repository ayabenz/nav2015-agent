# NAV Business Process: Codeunit 311

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 311`
- Maximum call depth: `2`
- Procedures discovered: `54`
- CALL edges: `75`
- Procedures with condition analysis: `54`
- Table metadata loaded: `78`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 54 |
| Call edges | 75 |
| Tables referenced | 104 |
| Unresolved call targets | 0 |
| Table usage READ | 365 |
| Table usage REF | 19 |
| Table usage RELATION | 99 |
| Table usage SOURCE | 2 |
| Table usage VAR | 373 |
| Table usage WRITE | 47 |
| Source effect commit | 1 |
| Source effect error | 1 |
| Source effect exit | 54 |
| Source effect record_calculation | 8 |
| Source effect record_filter | 34 |
| Source effect record_lookup | 13 |
| Source effect record_validation | 1 |
| Source effect record_write | 6 |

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
  - Evidence: `AllObjects.txt:2787981` — `CompanyInfo.GET;`
- **record_calculation** — IF (OldAssemblyHeader.FIND) THEN → IF ((OldAssemblyHeader."Document Type" = OldAssemblyHeader."Document Type"::Order) AND
             (OldAssemblyHeader."No." = "No.") AND
             (OldAssemblyHeader."Item No." = "Item No.") AND
             (OldAssemblyHeader."Variant Code" = "Variant Code") AND
             (OldAssemblyHeader."Location Code" = "Location Code") AND
             (OldAssemblyHeader."Bin Code" = "Bin Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787993` — `OldAssemblyHeader.CALCFIELDS("Reserved Qty. (Base)");`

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
  - Evidence: `AllObjects.txt:2787951` — `OldAssemblyLine.CALCFIELDS("Reserved Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787956-2787966` — `EXIT(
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
  - Evidence: `AllObjects.txt:2787761` — `CompanyInfo.GET;`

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
  - Evidence: `AllObjects.txt:2787816` — `EXIT(ROUND(Qty / QtyPerUnitOfMeasure,0.00001));`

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
  - Evidence: `AllObjects.txt:2787823` — `EXIT(ROUND(Qty * QtyPerUnitOfMeasure,0.00001));`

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
  - Evidence: `AllObjects.txt:2787806-2787809` — `EXIT(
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
  - Evidence: `AllObjects.txt:2787649` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787656-2787667` — `EXIT(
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
  - Evidence: `AllObjects.txt:2787902` — `EXIT(FALSE);`
- **record_calculation** — IF (OldJobPlanningLine.FIND) THEN → IF ((OldJobPlanningLine.Type = OldJobPlanningLine.Type::Item) AND
           (OldJobPlanningLine."No." = JobPlanningLine."No.") AND
           (OldJobPlanningLine."Variant Code" = JobPlanningLine."Variant Code") AND
           (OldJobPlanningLine."Location Code" = JobPlanningLine."Location Code") AND
           (OldJobPlanningLine."Bin Code" = JobPlanningLine."Bin Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787916` — `OldJobPlanningLine.CALCFIELDS("Reserved Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787921-2787931` — `EXIT(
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
  - Evidence: `AllObjects.txt:2788023` — `ERROR(Text000);`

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
  - Evidence: `AllObjects.txt:2787865` — `EXIT(FALSE);`
- **record_calculation** — IF (OldServLine.FIND) THEN → IF ((OldServLine."Document Type" = OldServLine."Document Type"::Order) AND
           (OldServLine."No." = ServLine."No.") AND
           (OldServLine."Variant Code" = ServLine."Variant Code") AND
           (OldServLine."Location Code" = ServLine."Location Code") AND
           (OldServLine."Bin Code" = ServLine."Bin Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787879` — `OldServLine.CALCFIELDS("Reserved Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787884-2787894` — `EXIT(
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
  - Evidence: `AllObjects.txt:2787745` — `Item.GET(ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787746` — `Item.SETRANGE("No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787747` — `Item.SETRANGE("Variant Filter",ItemVariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787748` — `Item.SETRANGE("Location Filter",ItemLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787749` — `Item.SETRANGE("Drop Shipment Filter",FALSE);`
- **record_filter** — IF (UseOrderPromise) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787752` — `Item.SETRANGE("Date Filter",0D,ShipmentDate)`
- **record_filter** — IF (UseOrderPromise) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787754` — `Item.SETRANGE("Date Filter",0D,WORKDATE);`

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
  - Evidence: `AllObjects.txt:2788042` — `EXIT(FALSE);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788051` — `COMMIT;`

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
  - Evidence: `AllObjects.txt:2787736` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787740` — `EXIT(InitialQtyAvailable + ItemNetChange - OldItemNetResChange < 0);`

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
  - Evidence: `AllObjects.txt:2788062` — `EXIT(FALSE);`
- **exit** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::No (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788065` — `EXIT(FALSE);`
- **exit** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::Yes (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788067` — `EXIT(TRUE);`
- **record_lookup** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::Default (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788070` — `SalesSetup.GET;`
- **exit** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::Default → IF (SalesSetup."Stockout Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788072` — `EXIT(TRUE);`
- **exit** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::Default (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788073` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2787831` — `EXIT(FALSE);`
- **record_calculation** — IF (OldTransLine.FIND) THEN → IF ((OldTransLine."Item No." = TransLine."Item No.") AND
           (OldTransLine."Variant Code" = TransLine."Variant Code") AND
           (OldTransLine."Transfer-from Code" = TransLine."Transfer-from Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787842` — `OldTransLine.CALCFIELDS("Reserved Qty. Outbnd. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787846-2787857` — `EXIT(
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
  - Evidence: `AllObjects.txt:2892627` — `EXIT(PeriodEnd);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892629` — `Date.SETRANGE("Period Type",PeriodType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892630` — `Date.SETRANGE("Period Start",0D,PeriodEnd);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892631` — `Date.FINDLAST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892632` — `EXIT(NORMALDATE(Date."Period End"));`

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
  - Evidence: `AllObjects.txt:2892291` — `Item.CALCFIELDS(Inventory,"Reserved Qty. on Inventory");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892292` — `EXIT(Item.Inventory - Item."Reserved Qty. on Inventory");`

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
  - Evidence: `AllObjects.txt:2892382-2892387` — `EXIT("Reserved Qty. on Prod. Order" +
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
  - Evidence: `AllObjects.txt:2892334-2892341` — `EXIT(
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
  - Evidence: `AllObjects.txt:2892407` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892410` — `Item.SETRANGE("Date Filter",0D,AdjustedEndingDate(CALCDATE(LookaheadDateFormula,StartDate),PeriodType));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892415` — `Date.SETRANGE("Period Type",PeriodType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892416` — `Date.SETRANGE("Period Start",0D,StartDate);`
- **record_filter** — IF (Date.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892418` — `AvailabilityAtDate.SETRANGE("Period Start",0D,Date."Period Start");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892435` — `AvailabilityAtDate.SETRANGE("Period Start",StartDate + 1,CALCDATE(LookaheadDateFormula,StartDate));`
- **record_lookup** — IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") ELSE → IF (QtyIsAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892446` — `AvailabilityAtDate.FINDLAST`
- **record_lookup** — IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") ELSE → IF (QtyIsAvailable) ELSE → IF (AvailableQty >= NeededQty) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892454` — `AvailabilityAtDate.FINDLAST;`
- **record_filter** — IF (QtyIsAvailable) THEN → IF (PeriodType <> PeriodType::Day) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892461` — `Item.SETRANGE("Date Filter",PeriodStart,PeriodEnd);`
- **record_filter** — IF (QtyIsAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892466` — `AvailabilityAtDate.SETRANGE("Period Start",PeriodStart,PeriodEnd);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892484` — `EXIT(AvailableDate);`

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
  - Evidence: `AllObjects.txt:2892283-2892286` — `EXIT(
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
  - Evidence: `AllObjects.txt:2830615` — `AssemblySetup.GET;`
- **exit** — IF (NOT GUIALLOWED OR
         TempAssemblyLine.ISEMPTY OR
         (NOT AssemblySetup."Stockout Warning" AND NOT ShowPageEvenIfEnoughComponentsAvailable) OR
         NOT GetWarningMode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2830621` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2830622` — `TmpAssemblyHeader.TESTFIELD("Item No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2830623` — `Item.GET(TmpAssemblyHeader."Item No.");`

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
  - Evidence: `AllObjects.txt:19618` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19619` — `EXIT("Quantity (Base)" = "Qty. to Asm. to Order (Base)");`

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
  - Evidence: `AllObjects.txt:19894` — `EXIT(FALSE);`
- **exit** — IF ("No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19896` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19898` — `EXIT(Item.Type = Item.Type::Service);`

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
  - Evidence: `AllObjects.txt:19635` — `EXIT(AsmHeader."Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19636` — `EXIT(0);`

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

### Codeunit 5790.CalcGrossRequirement

- Depth: 2
- Call path: Codeunit 311.QtyAvailToPromise → Codeunit 5790.QtyAvailabletoPromise → Codeunit 5790.CalcGrossRequirement
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892309-2892318` — `EXIT(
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
  - Evidence: `AllObjects.txt:2892359-2892368` — `EXIT(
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
| Table 27 | READ | 4 |
| Table 390 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892526` — `Item.SETRANGE("Bin Filter");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892527` — `Item.SETRANGE("Global Dimension 1 Filter");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892528` — `Item.SETRANGE("Global Dimension 2 Filter");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892530` — `Item.CALCFIELDS(Inventory,"Reserved Qty. on Inventory");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892532` — `AvailabilityAtDate.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892533` — `AvailabilityAtDate.DELETEALL;`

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
| Table 390 | READ | 5 |
| Table 390 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (PeriodType = PeriodType::Day) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892598` — `EXIT;`
- **record_filter** — IF (AvailabilityAtDate.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892601-2892602` — `REPEAT
          Date.SETRANGE("Period Type",PeriodType);`
- **record_filter** — IF (Date.FIND('=<')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892606` — `AvailabilityAtDate.SETRANGE("Period Start",Date."Period Start",Date."Period End");`
- **record_write** — IF (Date.FIND('=<')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892613` — `AvailabilityAtDate.DELETE;`
- **record_filter** — IF (Date.FIND('=<')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892615` — `AvailabilityAtDate.SETRANGE("Period Start");`
- **record_write** — IF (Date.FIND('=<')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892617` — `AvailabilityAtDate.INSERT;`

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
  - Evidence: `AllObjects.txt:2892495` — `Item.SETRANGE("Date Filter",StartDate,EndDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892498` — `AvailabilityAtDate.SETRANGE("Period Start",0D,StartDate - 1);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892504` — `AvailabilityAtDate.SETRANGE("Period Start",StartDate,EndDate);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2892518` — `EXIT(LookaheadQty);`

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
  - Evidence: `AllObjects.txt:2830675` — `AssemblyLine.SETFILTER("No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2830676` — `AssemblyLine.SETFILTER("Quantity per",'<>%1',0);`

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
  - Evidence: `AllObjects.txt:2830748` — `EXIT(NOT WarningModeOff);`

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
  - Evidence: `AllObjects.txt:19611` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19612` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19612` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`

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
  - Evidence: `AllObjects.txt:17711` — `Item.GET("No.");`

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
| Table 901 | READ | 5 |
| Table 901 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97884` — `FromAsmLine.SETRANGE("Document Type",FromAsmHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97885` — `FromAsmLine.SETRANGE("Document No.",FromAsmHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97886` — `FromAsmLine.SETRANGE(Type,FromAsmLine.Type::Item);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97899` — `ToAsmLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97902` — `EXIT(ShowAsmWarning);`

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
| Table 90 | READ | 4 |
| Table 901 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97910` — `BOMComponent.SETRANGE("Parent Item No.",ToAsmHeader."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97911` — `BOMComponent.SETRANGE(Type,BOMComponent.Type::Item);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97922` — `ToAsmLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97925` — `EXIT(ShowAsmWarning);`

---

### Table 904.TransAvailSalesLineToAsmHeader

- Depth: 2
- Call path: Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 311.AsmOrderCalculate

IF condition: "Due Date" = 0D
- Source: AllObjects.txt:2787978
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldAssemblyHeader.FIND
- Source: AllObjects.txt:2787985
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Due Date" = 0D) = True
    - Unresolved incoming values: OldAssemblyHeader.FIND
  - Incoming path 2: IF ("Due Date" = 0D) = False
    - Unresolved incoming values: OldAssemblyHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldAssemblyHeader."Document Type" = OldAssemblyHeader."Document Type"::Order) AND              (OldAssemblyHeader."No." = "No.") AND              (OldAssemblyHeader."Item No." = "Item No.") AND              (OldAssemblyHeader."Variant Cod…
- Source: AllObjects.txt:2787986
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
- Source: AllObjects.txt:2787942
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldAssemblyLine.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldAssemblyLine."Document Type" = OldAssemblyLine."Document Type"::Order) AND            (OldAssemblyLine.Type = OldAssemblyLine.Type::Item) AND            (OldAssemblyLine."No." = AssemblyLine."No.") AND            (OldAssemblyLine."Vari…
- Source: AllObjects.txt:2787943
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
- Source: AllObjects.txt:2787635
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AssemblyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.Calculate

IF condition: NOT UseOrderPromise
- Source: AllObjects.txt:2787766
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseOrderPromise
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."No." = ItemNo
- Source: AllObjects.txt:2787773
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
- Source: AllObjects.txt:2787814
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUnitOfMeasure
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ConvertQtyToBaseQty

IF condition: QtyPerUnitOfMeasure = 0
- Source: AllObjects.txt:2787821
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUnitOfMeasure
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ItemJnlCheckLine

IF condition: ItemJnlLineShowWarning(ItemJnlLine)
- Source: AllObjects.txt:2787597
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ItemJnlLineShowWarning

IF condition: NOT ShowWarningForThisItem(ItemJnlLine."Item No.")
- Source: AllObjects.txt:2787648
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Item No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemJnlLine."Entry Type"
- Source: AllObjects.txt:2787650
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.JobPlanningLineCheck

IF condition: JobPlanningLineShowWarning(JobPlanningLine)
- Source: AllObjects.txt:2787629
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobPlanningLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.JobPlanningLineShowWarning

IF condition: NOT ShowWarningForThisItem(JobPlanningLine."No.")
- Source: AllObjects.txt:2787901
- Table field references:
  - JobPlanningLine -> Table 1003 (Job Planning Line).No. [Field 7, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobPlanningLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldJobPlanningLine.FIND
- Source: AllObjects.txt:2787908
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowWarningForThisItem(JobPlanningLine."No.")) = True
    - Unresolved incoming values: OldJobPlanningLine.FIND
  - Incoming path 2: IF (NOT ShowWarningForThisItem(JobPlanningLine."No.")) = False
    - Unresolved incoming values: OldJobPlanningLine.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldJobPlanningLine.Type = OldJobPlanningLine.Type::Item) AND            (OldJobPlanningLine."No." = JobPlanningLine."No.") AND            (OldJobPlanningLine."Variant Code" = JobPlanningLine."Variant Code") AND            (OldJobPlanningL…
- Source: AllObjects.txt:2787909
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

### Codeunit 311.ServiceInvLineCheck

IF condition: ServiceInvLineShowWarning(ServInvLine)
- Source: AllObjects.txt:2787623
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServInvLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ServiceInvLineShowWarning

IF condition: NOT ShowWarningForThisItem(ServLine."No.")
- Source: AllObjects.txt:2787864
- Table field references:
  - ServLine -> Table 5902 (Service Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldServLine.FIND
- Source: AllObjects.txt:2787871
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowWarningForThisItem(ServLine."No.")) = True
    - Unresolved incoming values: OldServLine.FIND
  - Incoming path 2: IF (NOT ShowWarningForThisItem(ServLine."No.")) = False
    - Unresolved incoming values: OldServLine.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldServLine."Document Type" = OldServLine."Document Type"::Order) AND            (OldServLine."No." = ServLine."No.") AND            (OldServLine."Variant Code" = ServLine."Variant Code") AND            (OldServLine."Location Code" = Serv…
- Source: AllObjects.txt:2787872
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
- Source: AllObjects.txt:2787751
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseOrderPromise
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ShowAndHandleAvailabilityPage

IF condition: NOT GUIALLOWED
- Source: AllObjects.txt:2788041
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ShowWarning

IF condition: NewItemNetChange >= 0
- Source: AllObjects.txt:2787735
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewItemNetChange
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ShowWarningForThisItem

IF condition: NOT Item.GET(ItemNo)
- Source: AllObjects.txt:2788061
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Item."Stockout Warning"
- Source: AllObjects.txt:2788063
- Table field references:
  - Item -> Table 27 (Item).Stockout Warning [Field 120, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Stockout Warning"
- Source: AllObjects.txt:2788071
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Item.GET(ItemNo)) = False -> CASE Item."Stockout Warning" IN (Item."Stockout Warning"::Default)
    - Unresolved incoming values: SalesSetup."Stockout Warning"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.TransferLineCheck

IF condition: TransferLineShowWarning(TransLine)
- Source: AllObjects.txt:2787617
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.TransferLineShowWarning

IF condition: NOT ShowWarningForThisItem(TransLine."Item No.")
- Source: AllObjects.txt:2787830
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldTransLine.FIND
- Source: AllObjects.txt:2787836
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowWarningForThisItem(TransLine."Item No.")) = True
    - Unresolved incoming values: OldTransLine.FIND
  - Incoming path 2: IF (NOT ShowWarningForThisItem(TransLine."Item No.")) = False
    - Unresolved incoming values: OldTransLine.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldTransLine."Item No." = TransLine."Item No.") AND            (OldTransLine."Variant Code" = TransLine."Variant Code") AND            (OldTransLine."Transfer-from Code" = TransLine."Transfer-from Code")
- Source: AllObjects.txt:2787837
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
- Source: AllObjects.txt:2892626
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PeriodType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5790.EarliestAvailabilityDate

IF condition: FORMAT(LookaheadDateFormula) = ''
- Source: AllObjects.txt:2892406
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LookaheadDateFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date.FINDLAST
- Source: AllObjects.txt:2892417
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True
    - Unresolved incoming values: Date.FINDLAST
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False
    - Unresolved incoming values: Date.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate.FINDSET
- Source: AllObjects.txt:2892419
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailableQty >= NeededQty
- Source: AllObjects.txt:2892427
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True
    - AvailableQty := Item.Inventory - Item."Reserved Qty. on Inventory" + ScheduledReceipt - GrossRequirement (source line 2892426)
      - Upstream Item.Inventory has no tracked assignment on this path
      - Upstream Item."Reserved Qty. on Inventory" has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True
    - AvailableQty := Item.Inventory - Item."Reserved Qty. on Inventory" + ScheduledReceipt - GrossRequirement (source line 2892426)
      - Upstream Item.Inventory has no tracked assignment on this path
      - Upstream Item."Reserved Qty. on Inventory" has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - Incoming path 3: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = False
    - AvailableQty := Item.Inventory - Item."Reserved Qty. on Inventory" + ScheduledReceipt - GrossRequirement (source line 2892426)
      - Upstream Item.Inventory has no tracked assignment on this path
      - Upstream Item."Reserved Qty. on Inventory" has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement"
- Source: AllObjects.txt:2892439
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
- Source: AllObjects.txt:2892442
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True
    - AvailableQty := AvailableQty + AvailableQtyPeriod (source line 2892440)
      - Depends on AvailableQty assigned AvailableQty + AvailableQtyPeriod at line 2892440
      - Upstream AvailableQtyPeriod has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True
    - AvailableQty := AvailableQty + AvailableQtyPeriod (source line 2892440)
      - Depends on AvailableQty assigned AvailableQty + AvailableQtyPeriod at line 2892440
      - Upstream AvailableQtyPeriod has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - Incoming path 3: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True
    - AvailableQty := AvailableQty + AvailableQtyPeriod (source line 2892440)
      - Depends on AvailableQty assigned AvailableQty + AvailableQtyPeriod at line 2892440
      - Upstream AvailableQtyPeriod has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyIsAvailable
- Source: AllObjects.txt:2892445
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = False
    - QtyIsAvailable := TRUE (source line 2892428)
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = False
    - QtyIsAvailable := TRUE (source line 2892428)
  - Incoming path 3: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = False
    - QtyIsAvailable := TRUE (source line 2892428)
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailableQty >= NeededQty
- Source: AllObjects.txt:2892449
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = False -> IF (QtyIsAvailable) = False
    - AvailableQty := AvailableQty + AvailableQtyPeriod (source line 2892448)
      - Depends on AvailableQty assigned AvailableQty + AvailableQtyPeriod at line 2892448
      - Upstream AvailableQtyPeriod has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = False -> IF (QtyIsAvailable) = False
    - AvailableQty := AvailableQty + AvailableQtyPeriod (source line 2892448)
      - Depends on AvailableQty assigned AvailableQty + AvailableQtyPeriod at line 2892448
      - Upstream AvailableQtyPeriod has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - Incoming path 3: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = False -> IF (QtyIsAvailable) = False
    - AvailableQty := AvailableQty + AvailableQtyPeriod (source line 2892448)
      - Depends on AvailableQty assigned AvailableQty + AvailableQtyPeriod at line 2892448
      - Upstream AvailableQtyPeriod has no tracked assignment on this path
    - Unresolved incoming values: NeededQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyIsAvailable
- Source: AllObjects.txt:2892459
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True -> IF (AvailableQty < NeededQty) = True
    - QtyIsAvailable := FALSE (source line 2892443)
  - Incoming path 2: IF (FORMAT(LookaheadDateFormula) = '') = False -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = True -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True -> IF (AvailableQty < NeededQty) = True
    - QtyIsAvailable := FALSE (source line 2892443)
  - Incoming path 3: IF (FORMAT(LookaheadDateFormula) = '') = True -> IF (Date.FINDLAST) = True -> IF (AvailabilityAtDate.FINDSET) = False -> IF (AvailableQty >= NeededQty) = True -> IF (AvailabilityAtDate."Scheduled Receipt" <= AvailabilityAtDate."Gross Requirement") = True -> IF (AvailableQty < NeededQty) = True
    - QtyIsAvailable := FALSE (source line 2892443)
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PeriodType <> PeriodType::Day
- Source: AllObjects.txt:2892460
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
- Source: AllObjects.txt:2892463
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
- Source: AllObjects.txt:2892467
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 72 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExactDateFound
- Source: AllObjects.txt:2892475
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
- Source: AllObjects.txt:2892477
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
- Source: AllObjects.txt:2892275
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LookaheadDateFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 905.ShowAvailability

IF condition: NOT GUIALLOWED OR          TempAssemblyLine.ISEMPTY OR          (NOT AssemblySetup."Stockout Warning" AND NOT ShowPageEvenIfEnoughComponentsAvailable) OR          NOT GetWarningMode
- Source: AllObjects.txt:2830616
- Table field references:
  - AssemblySetup -> Table 905 (Assembly Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED, AssemblySetup."Stockout Warning", ShowPageEvenIfEnoughComponentsAvailable, GetWarningMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowPageEvenIfEnoughComponentsAvailable OR QtyAvailTooLow
- Source: AllObjects.txt:2830631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED OR          TempAssemblyLine.ISEMPTY OR          (NOT AssemblySetup."Stockout Warnin…) = True
    - QtyAvailTooLow := QtyAvailToMake < TmpAssemblyHeader."Remaining Quantity" (source line 2830629)
      - Depends on QtyAvailToMake assigned AsmHeader."Remaining Quantity" at line 2830628
      - Upstream TmpAssemblyHeader."Remaining Quantity" has no tracked assignment on this path
    - Unresolved incoming values: ShowPageEvenIfEnoughComponentsAvailable
  - Incoming path 2: IF (NOT GUIALLOWED OR          TempAssemblyLine.ISEMPTY OR          (NOT AssemblySetup."Stockout Warnin…) = False
    - QtyAvailTooLow := QtyAvailToMake < TmpAssemblyHeader."Remaining Quantity" (source line 2830629)
      - Depends on QtyAvailToMake assigned AsmHeader."Remaining Quantity" at line 2830628
      - Upstream TmpAssemblyHeader."Remaining Quantity" has no tracked assignment on this path
    - Unresolved incoming values: ShowPageEvenIfEnoughComponentsAvailable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.FullQtyIsForAsmToOrder

IF condition: "Qty. to Asm. to Order (Base)" = 0
- Source: AllObjects.txt:19617
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.IsServiceItem

IF condition: Type <> Type::Item
- Source: AllObjects.txt:19893
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "No." = ''
- Source: AllObjects.txt:19895
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type <> Type::Item) = True
  - Incoming path 2: IF (Type <> Type::Item) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.QtyBaseOnATO

IF condition: AsmToOrderExists(AsmHeader)
- Source: AllObjects.txt:19634
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader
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

### Codeunit 5790.CalculateAvailabilityByPeriod

IF condition: PeriodType = PeriodType::Day
- Source: AllObjects.txt:2892597
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PeriodType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate.FINDSET
- Source: AllObjects.txt:2892600
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PeriodType = PeriodType::Day) = True
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
  - Incoming path 2: IF (PeriodType = PeriodType::Day) = False
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date.FIND('=<')
- Source: AllObjects.txt:2892605
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PeriodType = PeriodType::Day) = True -> IF (AvailabilityAtDate.FINDSET) = True
  - Incoming path 2: IF (PeriodType = PeriodType::Day) = False -> IF (AvailabilityAtDate.FINDSET) = True
  - Incoming path 3: IF (PeriodType = PeriodType::Day) = True -> IF (AvailabilityAtDate.FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5790.CalculateLookahead

IF condition: AvailabilityAtDate.FINDSET
- Source: AllObjects.txt:2892499
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate.FINDSET
- Source: AllObjects.txt:2892505
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityAtDate.FINDSET) = True
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
  - Incoming path 2: IF (AvailabilityAtDate.FINDSET) = False
    - Unresolved incoming values: AvailabilityAtDate.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityAtDate."Gross Requirement" < AvailabilityAtDate."Scheduled Receipt"
- Source: AllObjects.txt:2892510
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
- Source: AllObjects.txt:2892514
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
- Source: AllObjects.txt:2830678
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AssemblyLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineAbleToAssemble < OrderAbleToAssemble
- Source: AllObjects.txt:2830682
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AssemblyLine.FINDSET) = True
    - Unresolved incoming values: LineAbleToAssemble, OrderAbleToAssemble
  - Incoming path 2: IF (AssemblyLine.FINDSET) = False
    - OrderAbleToAssemble := AsmHeader."Remaining Quantity" (source line 2830677)
      - Upstream AsmHeader."Remaining Quantity" has no tracked assignment on this path
    - Unresolved incoming values: LineAbleToAssemble
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineAvailabilityDate > 0D
- Source: AllObjects.txt:2830685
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
- Source: AllObjects.txt:2830687
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AssemblyLine.FINDSET) = True -> IF (LineAbleToAssemble < OrderAbleToAssemble) = True -> IF (LineAvailabilityDate > 0D) = True
    - LineStartingDate := CALCDATE(AssemblyLine."Lead-Time Offset",LineAvailabilityDate) (source line 2830686)
      - Upstream AssemblyLine."Lead-Time Offset" has no tracked assignment on this path
      - Upstream LineAvailabilityDate has no tracked assignment on this path
    - Unresolved incoming values: EarliestStartingDate
  - Incoming path 2: IF (AssemblyLine.FINDSET) = False -> IF (LineAbleToAssemble < OrderAbleToAssemble) = True -> IF (LineAvailabilityDate > 0D) = True
    - LineStartingDate := CALCDATE(AssemblyLine."Lead-Time Offset",LineAvailabilityDate) (source line 2830686)
      - Upstream AssemblyLine."Lead-Time Offset" has no tracked assignment on this path
      - Upstream LineAvailabilityDate has no tracked assignment on this path
    - Unresolved incoming values: EarliestStartingDate
  - Incoming path 3: IF (AssemblyLine.FINDSET) = True -> IF (LineAbleToAssemble < OrderAbleToAssemble) = False -> IF (LineAvailabilityDate > 0D) = True
    - LineStartingDate := CALCDATE(AssemblyLine."Lead-Time Offset",LineAvailabilityDate) (source line 2830686)
      - Upstream AssemblyLine."Lead-Time Offset" has no tracked assignment on this path
      - Upstream LineAvailabilityDate has no tracked assignment on this path
    - Unresolved incoming values: EarliestStartingDate
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: AllObjects.txt:19610
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetItem

IF condition: "No." <> Item."No."
- Source: AllObjects.txt:17710
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.TransAvailAsmLinesToAsmLines

IF condition: FromAsmLine.FIND('-')
- Source: AllObjects.txt:97887
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InitQtyConsumed
- Source: AllObjects.txt:97890
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromAsmLine.FIND('-')) = True
    - Unresolved incoming values: InitQtyConsumed
  - Incoming path 2: IF (FromAsmLine.FIND('-')) = False
    - Unresolved incoming values: InitQtyConsumed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAsmLine.UpdateAvailWarning
- Source: AllObjects.txt:97897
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
- Source: AllObjects.txt:97912
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAsmLine.UpdateAvailWarning
- Source: AllObjects.txt:97920
- Table field references:
  - ToAsmLine.UpdateAvailWarning: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BOMComponent.FIND('-')) = True
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
  - Incoming path 2: IF (BOMComponent.FIND('-')) = False
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 5 | 0 |
| Table 111 — Sales Shipment Line | READ | 2 | 0 |
| Table 14 — Location | READ | 8 | 0 |
| Table 15 — G/L Account | READ | 3 | 0 |
| Table 156 — Resource | READ | 4 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 25 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 5 | 0 |
| Table 313 — Inventory Setup | READ | 2 | 0 |
| Table 32 — Item Ledger Entry | READ | 18 | 0 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 336 — Tracking Specification | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 4 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 16 | 1 |
| Table 37 — Sales Line | READ | 49 | 0 |
| Table 390 — Availability at Date | READ | 23 | 0 |
| Table 4 — Currency | READ | 6 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 44 — Sales Comment Line | READ | 7 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5741 — Transfer Line | READ | 2 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 8 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5790 — Shipping Agent Services | READ | 2 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 31 | 0 |
| Table 5902 — Service Line | READ | 2 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6661 — Return Receipt Line | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 4 | 1 |
| Table 79 — Company Information | READ | 3 | 0 |
| Table 90 — BOM Component | READ | 11 | 0 |
| Table 900 — Assembly Header | READ | 9 | 0 |
| Table 901 — Assembly Line | READ | 52 | 0 |
| Table 905 — Assembly Setup | READ | 1 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 911 — Posted Assembly Line | READ | 4 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 2 | 0 |
| Table 156 — Resource | REF | 1 | 0 |
| Table 167 — Job | REF | 3 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 27 — Item | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 8 | 0 |
| Table 5714 — Responsibility Center | REF | 3 | 0 |
| Table 900 — Assembly Header | REF | 1 | 0 |
| Table 901 — Assembly Line | REF | 1 | 0 |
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
| Table 27 — Item | SOURCE | 1 | 0 |
| Table 900 — Assembly Header | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 5 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 6 | 0 |
| Table 15 — G/L Account | VAR | 3 | 0 |
| Table 156 — Resource | VAR | 3 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 2 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 41 | 0 |
| Table 290 — VAT Amount Line | VAR | 3 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 5 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 9 | 0 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 4 | 0 |
| Table 337 — Reservation Entry | VAR | 6 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 15 | 0 |
| Table 37 — Sales Line | VAR | 45 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 390 — Availability at Date | VAR | 18 | 0 |
| Table 4 — Currency | VAR | 7 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 2 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5741 — Transfer Line | VAR | 5 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 7 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 4 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6661 — Return Receipt Line | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 6 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 1 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 5 | 0 |
| Table 83 — Item Journal Line | VAR | 2 | 0 |
| Table 90 — BOM Component | VAR | 7 | 0 |
| Table 900 — Assembly Header | VAR | 55 | 0 |
| Table 901 — Assembly Line | VAR | 39 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 6 | 0 |
| Table 905 — Assembly Setup | VAR | 1 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 910 — Posted Assembly Header | VAR | 2 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 1 | 0 |
| Table 99000829 — Planning Component | VAR | 1 | 0 |
| Table 99000880 — Order Promising Line | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 6 | 0 |
| Table 336 — Tracking Specification | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 4 | 0 |
| Table 390 — Availability at Date | WRITE | 5 | 0 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 3 | 0 |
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
| Codeunit 905.ShowAvailability | STANDARD_UNCHANGED | Codeunit 311.AsmOrderCalculate | MODIFIED_STANDARD |
| Table 904.SalesLineCheckAvailShowWarning | STANDARD_UNCHANGED | Table 37.AsmToOrderExists | MODIFIED_STANDARD |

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

# NAV Business Process: Report 5754

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 5754`
- Maximum call depth: `2`
- Procedures discovered: `59`
- CALL edges: `72`
- Procedures with condition analysis: `59`
- Table metadata loaded: `154`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 59 |
| Call edges | 72 |
| Tables referenced | 152 |
| Unresolved call targets | 0 |
| Table usage READ | 1647 |
| Table usage REF | 196 |
| Table usage RELATION | 195 |
| Table usage VAR | 630 |
| Table usage WRITE | 125 |
| Source effect commit | 2 |
| Source effect error | 5 |
| Source effect exit | 42 |
| Source effect message | 2 |
| Source effect object_run | 1 |
| Source effect record_calculation | 6 |
| Source effect record_filter | 118 |
| Source effect record_lookup | 16 |
| Source effect record_validation | 9 |
| Source effect record_write | 31 |

## 3. Procedure call paths

### Report 5754.CheckPickActivity

- Depth: 0
- Call path: Report 5754.CheckPickActivity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (FirstPickNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5754.txt:487` — `ERROR(NothingToHandleErr,CreatePick.GetExpiredItemMessage);`

---

### Report 5754.CreateTempLine

- Depth: 0
- Call path: Report 5754.CreateTempLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 5766 | READ | 4 |
| Table 7326 | READ | 1 |
| Table 5407 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 7334 | REF | 1 |
| Table 901 | REF | 1 |
| Table 7326 | WRITE | 2 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5754.txt:351-362` — `REPEAT
        IF Location."Bin Mandatory" AND
           (NOT Location."Always Create Pick Line")
        THEN
          IF PickWkshLine.CalcAvailableQtyBase(TRUE) < 0 THEN
            ERROR(
              Text003,
              PickWkshLine.TABLECAPTION,PickWkshLine.FIELDCAPTION("Worksheet Template Name"),
              PickWkshLine."Worksheet Template Name",PickWkshLine.FIELDCAPTION(Name),
              PickWkshLine.Name,PickWkshLine.FIELDCAPTION("Location Code"),
              PickWkshLine."Location Code",PickWkshLine.FIELDCAPTION("Line No."),
              PickWkshLine."Line No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5754.txt:364` — `PickWkshLine.TESTFIELD("Qty. per Unit of Measure");`
- **record_validation** — IF ((PickQty > 0) AND
           (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Customer)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5754.txt:394` — `PickWkshLine.TESTFIELD("Destination No.");`
- **record_lookup** — IF ((PickQty > 0) AND
           (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Customer)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5754.txt:395` — `Cust.GET(PickWkshLine."Destination No.");`
- **record_write** — IF (PickWkshLine."Qty. (Base)" =
           PickWkshLine."Qty. Handled (Base)" + TotalQtyPickedBase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5754.txt:412` — `PickWkshLine.DELETE(TRUE)`
- **record_write** — IF (PickWkshLine."Qty. (Base)" =
           PickWkshLine."Qty. Handled (Base)" + TotalQtyPickedBase) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5754.txt:420` — `PickWkshLine.MODIFY;`
- **exit** — IF (FirstSetPickNo = OldFirstSetPickNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5754.txt:427` — `EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5754.txt:433` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5754.txt:436` — `PickWhseActivHeader.SETRANGE(Type,PickWhseActivHeader.Type::Pick);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5754.txt:437` — `PickWhseActivHeader.SETRANGE("No.",FirstSetPickNo,LastPickNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5754.txt:438` — `PickWhseActivHeader.FIND('-');`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5754.txt:442` — `COMMIT;`
- **object_run** — IF (PrintPick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5754.txt:445` — `REPORT.RUN(REPORT::"Form Picking List (Dev)",FALSE,FALSE,PickWhseActivHeader);`

---

### Report 5754.GetResultMessage

- Depth: 0
- Call path: Report 5754.GetResultMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **message** — IF (FirstPickNo <> '') THEN → IF (FirstPickNo = LastPickNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5754.txt:461` — `MESSAGE(Text001,FirstPickNo)`
- **message** — IF (FirstPickNo <> '') THEN → IF (FirstPickNo = LastPickNo) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5754.txt:463` — `MESSAGE(Text002,FirstPickNo,LastPickNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5754.txt:464` — `EXIT(FirstPickNo <> '');`

---

### Report 5754.InitializeReport

- Depth: 0
- Call path: Report 5754.InitializeReport
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5754.SetWkshPickLine

- Depth: 0
- Call path: Report 5754.SetWkshPickLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.UpdateWhseItemTrkgLines

- Depth: 1
- Call path: Report 5754.CreateTempLine → Codeunit 6500.UpdateWhseItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 12 |
| Table 6550 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF (TempWhseItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1670-1671` — `REPEAT
          WhseItemTrkgLine.SETCURRENTKEY("Serial No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1672` — `WhseItemTrkgLine.SETRANGE("Serial No.",TempWhseItemTrkgLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1673` — `WhseItemTrkgLine.SETRANGE("Lot No.",TempWhseItemTrkgLine."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1674` — `WhseItemTrkgLine.SETRANGE("Source Type",TempWhseItemTrkgLine."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1675` — `WhseItemTrkgLine.SETRANGE("Source Subtype",TempWhseItemTrkgLine."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1676` — `WhseItemTrkgLine.SETRANGE("Source ID",TempWhseItemTrkgLine."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1677` — `WhseItemTrkgLine.SETRANGE("Source Batch Name",TempWhseItemTrkgLine."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1678` — `WhseItemTrkgLine.SETRANGE("Source Prod. Order Line",TempWhseItemTrkgLine."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1679` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.",TempWhseItemTrkgLine."Source Ref. No.");`
- **record_write** — IF (WhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1683` — `WhseItemTrkgLine.MODIFY;`

---

### Codeunit 7312.CreateTempLine

- Depth: 1
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 3 |
| Table 6550 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (TotalQtytoPickBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:128` — `TempWhseItemTrkgLine.RESET;`
- **record_filter** — IF (TotalQtytoPickBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:129` — `TempWhseItemTrkgLine.SETFILTER("Qty. to Handle",'<> 0');`
- **record_write** — IF (TotalQtytoPickBase <> 0) THEN → IF (TempWhseItemTrkgLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:135` — `TempWhseItemTrkgLine.MODIFY;`
- **record_write** — IF (TotalQtytoPickBase <> 0) THEN → IF (TempWhseItemTrkgLine."Qty. to Handle" <> NewQtyToHandle) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:140` — `TempWhseItemTrkgLine.MODIFY;`

---

### Codeunit 7312.CreateWhseDocument

- Depth: 1
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateWhseDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 1 |
| Table 5767 | READ | 16 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1043` — `TempWhseActivLine.RESET;`
- **error** — IF (NOT TempWhseActivLine.FIND('-')) THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1046` — `ERROR(Text000,ExpiredItemMessageText);`
- **exit** — IF (NOT TempWhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1047` — `EXIT;`
- **record_filter** — IF (WhseSource = WhseSource::"Movement Worksheet") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1055` — `TempWhseActivLine.SETRANGE("Activity Type",TempWhseActivLine."Activity Type"::Movement)`
- **record_filter** — IF (WhseSource = WhseSource::"Movement Worksheet") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1057` — `TempWhseActivLine.SETRANGE("Activity Type",TempWhseActivLine."Activity Type"::Pick);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1064` — `TempWhseActivLine.SETRANGE("Location Code",TempWhseActivLine."Location Code");`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1066` — `TempWhseActivLine.SETRANGE("Action Type",TempWhseActivLine."Action Type"::Take)`
- **record_filter** — IF (Location."Bin Mandatory") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1068` — `TempWhseActivLine.SETRANGE("Action Type",TempWhseActivLine."Action Type"::" ");`
- **exit** — IF (NOT TempWhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1071` — `EXIT;`
- **record_filter** — IF (PerBin) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1074` — `TempWhseActivLine.SETRANGE("Bin Code",TempWhseActivLine."Bin Code");`
- **record_filter** — IF (PerZone) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1076` — `TempWhseActivLine.SETRANGE("Zone Code",TempWhseActivLine."Zone Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1112` — `TempWhseActivLine.SETRANGE("Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1113` — `TempWhseActivLine.SETRANGE("Zone Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1114` — `TempWhseActivLine.SETRANGE("Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1115` — `TempWhseActivLine.SETRANGE("Action Type");`
- **exit** — IF (NOT TempWhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1117` — `EXIT;`

---

### Codeunit 7312.GetActualQtyPickedBase

- Depth: 1
- Call path: Report 5754.CreateTempLine → Codeunit 7312.GetActualQtyPickedBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2948` — `EXIT(TotalQtyPickedBase);`

---

### Codeunit 7312.GetExpiredItemMessage

- Depth: 1
- Call path: Report 5754.CheckPickActivity → Codeunit 7312.GetExpiredItemMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2853` — `EXIT(ExpiredItemMessageText);`

---

### Codeunit 7312.ReturnTempItemTrkgLines

- Depth: 1
- Call path: Report 5754.CreateTempLine → Codeunit 7312.ReturnTempItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1787` — `TempWhseItemTrkgLine2.INSERT;`

---

### Codeunit 7312.SetCalledFromWksh

- Depth: 1
- Call path: Report 5754.CreateTempLine → Codeunit 7312.SetCalledFromWksh
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.SetTempWhseItemTrkgLine

- Depth: 1
- Call path: Report 5754.CreateTempLine → Codeunit 7312.SetTempWhseItemTrkgLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 9 |
| Table 6550 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1731` — `TempWhseItemTrkgLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1735` — `WhseItemTrkgLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1736-1738` — `WhseItemTrkgLine.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype","Source Batch Name",
        "Source Prod. Order Line","Source Ref. No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1739` — `WhseItemTrkgLine.SETRANGE("Source ID",SourceID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1740` — `WhseItemTrkgLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1741` — `WhseItemTrkgLine.SETRANGE("Source Batch Name",SourceBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1742` — `WhseItemTrkgLine.SETRANGE("Source Prod. Order Line",SourceProdOrderLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1743` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.",SourceRefNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1744` — `WhseItemTrkgLine.SETRANGE("Location Code",LocationCode);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1750` — `TempWhseItemTrkgLine.INSERT;`

---

### Codeunit 7312.SetValues

- Depth: 1
- Call path: Report 5754 → Codeunit 7312.SetValues
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1664` — `WhseSetup.GET;`

---

### Codeunit 7312.SetWhseWkshLine

- Depth: 1
- Call path: Report 5754.CreateTempLine → Codeunit 7312.SetWhseWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 18.CheckBlockedCustOnDocs

- Depth: 1
- Call path: Report 5754.CreateTempLine → Table 18.CheckBlockedCustOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5766.SortWhseDoc

- Depth: 1
- Call path: Report 5754.CreateTempLine → Table 5766.SortWhseDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 53

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 65 |
| Table 5767 | WRITE | 10 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5766.txt:526` — `WhseActivLine2.SETRANGE("Activity Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5766.txt:527` — `WhseActivLine2.SETRANGE("No.","No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:530` — `WhseActivLine2.SETCURRENTKEY("Activity Type","No.","Item No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::Document (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:532-533` — `WhseActivLine2.SETCURRENTKEY(
            "Activity Type","No.","Location Code","Source Document","Source No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:538` — `WhseActivLine2.SETCURRENTKEY("Activity Type","No.","Bin Code");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:543` — `WhseActivLine2.SETRANGE("Action Type",WhseActivLine2."Action Type"::Place);`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:544` — `WhseActivLine2.SETRANGE("Breakbulk No.",0);`
- **record_write** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:549` — `TempWhseActivLine.INSERT;`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:551` — `TempWhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) THEN → IF (TempWhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:553-554` — `REPEAT
                      WhseActivLine2.SETRANGE("Breakbulk No.",0);`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:555-556` — `WhseActivLine2.SETRANGE(
                        "Action Type",WhseActivLine2."Action Type"::Take);`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:557-558` — `WhseActivLine2.SETRANGE(
                        "Whse. Document Type",TempWhseActivLine."Whse. Document Type");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:559-560` — `WhseActivLine2.SETRANGE(
                        "Whse. Document No.",TempWhseActivLine."Whse. Document No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:561-562` — `WhseActivLine2.SETRANGE(
                        "Whse. Document Line No.",TempWhseActivLine."Whse. Document Line No.");`
- **record_lookup** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:566-568` — `WhseActivLine3.GET(
                            TempWhseActivLine."Activity Type",
                            TempWhseActivLine."No.",TempWhseActivLine."Line No.");`
- **record_write** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:570` — `WhseActivLine3.MODIFY;`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:576` — `WhseActivLine2.SETCURRENTKEY("Activity Type","No.","Sorting Sequence No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:580` — `WhseActivLine2.SETCURRENTKEY("Activity Type","No.","Sorting Sequence No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Due Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:584` — `WhseActivLine2.SETCURRENTKEY("Activity Type","No.","Due Date");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Ship-To" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:586-587` — `WhseActivLine2.SETCURRENTKEY(
            "Activity Type","No.","Destination Type","Destination No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:590` — `WhseActivLine2.SETCURRENTKEY("Activity Type","No.","Bin Ranking");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:591` — `WhseActivLine2.SETRANGE("Breakbulk No.",0);`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:594` — `WhseActivLine2.SETRANGE("Action Type",WhseActivLine2."Action Type"::Take);`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:598` — `WhseActivLine3.SETRANGE("Bin Code",WhseActivLine2."Bin Code");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:599` — `WhseActivLine3.SETFILTER("Breakbulk No.",'<>0');`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:600-601` — `WhseActivLine3.SETRANGE(
                    "Whse. Document Type",WhseActivLine2."Whse. Document Type");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:602-603` — `WhseActivLine3.SETRANGE(
                    "Whse. Document No.",WhseActivLine2."Whse. Document No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:604-605` — `WhseActivLine3.SETRANGE(
                    "Whse. Document Line No.",WhseActivLine2."Whse. Document Line No.");`
- **record_write** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:609` — `WhseActivLine3.MODIFY;`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:612` — `BreakBulkWhseActivLine.SETRANGE("Action Type",WhseActivLine3."Action Type"::Place);`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:613` — `BreakBulkWhseActivLine.SETRANGE("Breakbulk No.",WhseActivLine3."Breakbulk No.");`
- **record_write** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:617` — `BreakBulkWhseActivLine.MODIFY;`
- **record_write** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:622` — `WhseActivLine2.MODIFY;`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:625` — `WhseActivLine2.SETRANGE("Action Type",WhseActivLine2."Action Type"::Place);`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:626` — `WhseActivLine2.SETRANGE("Breakbulk No.",0);`
- **record_write** — CASE ("Sorting Method") = "Sorting Method"::"Bin Ranking" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:630` — `WhseActivLine2.MODIFY;`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Action Type" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:637` — `WhseActivLine2.SETCURRENTKEY("Activity Type","No.","Action Type","Bin Code");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Action Type" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:638` — `WhseActivLine2.SETRANGE("Action Type",WhseActivLine2."Action Type"::Take);`
- **record_write** — CASE ("Sorting Method") = "Sorting Method"::"Action Type" → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:643` — `WhseActivLine2.MODIFY;`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Action Type" → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Breakbulk No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:647` — `WhseActivLine3.SETRANGE("Action Type",WhseActivLine2."Action Type"::Place);`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Action Type" → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Breakbulk No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:648` — `WhseActivLine3.SETRANGE("Breakbulk No.",WhseActivLine2."Breakbulk No.");`
- **record_write** — CASE ("Sorting Method") = "Sorting Method"::"Action Type" → IF (WhseActivLine2.FIND('-')) THEN → IF (WhseActivLine2."Breakbulk No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:652` — `WhseActivLine3.MODIFY;`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Action Type" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:658` — `WhseActivLine2.SETRANGE("Action Type",WhseActivLine2."Action Type"::Place);`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Action Type" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:659` — `WhseActivLine2.SETRANGE("Breakbulk No.",0);`
- **record_write** — CASE ("Sorting Method") = "Sorting Method"::"Action Type" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:663` — `WhseActivLine2.MODIFY;`
- **record_filter** — IF (SequenceNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:670` — `WhseActivLine2.SETRANGE("Breakbulk No.",0);`
- **record_filter** — IF (SequenceNo = 0) THEN → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:675` — `WhseActivLine3.SETRANGE("Bin Code",WhseActivLine2."Bin Code");`
- **record_filter** — IF (SequenceNo = 0) THEN → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:676` — `WhseActivLine3.SETFILTER("Breakbulk No.",'<>0');`
- **record_filter** — IF (SequenceNo = 0) THEN → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:677-678` — `WhseActivLine3.SETRANGE(
              "Whse. Document Type",WhseActivLine2."Whse. Document Type");`
- **record_filter** — IF (SequenceNo = 0) THEN → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:679-680` — `WhseActivLine3.SETRANGE(
              "Whse. Document No.",WhseActivLine2."Whse. Document No.");`
- **record_filter** — IF (SequenceNo = 0) THEN → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:681-682` — `WhseActivLine3.SETRANGE(
              "Whse. Document Line No.",WhseActivLine2."Whse. Document Line No.");`
- **record_write** — IF (SequenceNo = 0) THEN → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:686` — `WhseActivLine3.MODIFY;`
- **record_write** — IF (SequenceNo = 0) THEN → IF (WhseActivLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:691` — `WhseActivLine2.MODIFY;`

---

### Table 7326.CalcAvailableQtyBase

- Depth: 1
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:535` — `Item2.SETRANGE("Location Filter","Location Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:536` — `Item2.SETRANGE("Variant Filter","Variant Code");`
- **record_calculation** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:537` — `Item2.CALCFIELDS("Reserved Qty. on Inventory");`

---

### Table 7326.CalcBaseQty

- Depth: 1
- Call path: Report 5754.CreateTempLine → Table 7326.CalcBaseQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:427` — `EXIT(ROUND(Qty * "Qty. per Unit of Measure",0.00001));`

---

### Table 7326.CalcQty

- Depth: 1
- Call path: Report 5754.CreateTempLine → Table 7326.CalcQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:433` — `EXIT(ROUND(QtyBase / "Qty. per Unit of Measure",0.00001));`

---

### Table 7326.CheckBin

- Depth: 1
- Call path: Report 5754 → Table 7326.CheckBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 2 |
| Table 7328 | READ | 1 |
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:740` — `EXIT;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:743` — `Bin.CALCFIELDS("Adjustment Bin");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:744` — `Bin.TESTFIELD("Adjustment Bin",FALSE);`
- **record_lookup** — IF ((BinCode <> '') AND ("Item No." <> '')) THEN → IF (Bin."Bin Type Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:747` — `WhseWkshTemplate.GET("Worksheet Template Name");`
- **record_validation** — IF ((BinCode <> '') AND ("Item No." <> '')) THEN → IF (Bin."Bin Type Code" <> '') THEN → IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Movement) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:750` — `BinType.TESTFIELD(Receive,FALSE);`
- **record_lookup** — IF ((BinCode <> '') AND ("Item No." <> '')) THEN → IF (Inbound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:765-766` — `BinContent.GET(
            "Location Code",BinCode,"Item No.","Variant Code","From Unit of Measure Code");`
- **record_validation** — IF ((BinCode <> '') AND ("Item No." <> '')) THEN → IF (Inbound) ELSE → IF (BinContent."Block Movement" IN [
                                             BinContent."Block Movement"::Outbound,BinContent."Block Movement"::All]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:770` — `BinContent.FIELDERROR("Block Movement");`

---

### Codeunit 6500.CalcWhseItemTrkgLine

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 6500.UpdateWhseItemTrkgLines → Codeunit 6500.CalcWhseItemTrkgLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 1 |
| Table 5407 | REF | 1 |
| Table 7319 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 7326 | REF | 1 |
| Table 7332 | REF | 1 |
| Table 7334 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1624` — `WhseItemTrkgLine.CALCFIELDS("Put-away Qty. (Base)","Pick Qty. (Base)");`
- **record_validation** — IF (NOT Registering) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1632-1633` — `WhseItemTrkgLine.VALIDATE("Quantity Handled (Base)",
          WhseActivQtyBase + WhseItemTrkgLine."Qty. Registered (Base)")`
- **record_validation** — IF (NOT Registering) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1635-1636` — `WhseItemTrkgLine.VALIDATE("Quantity Handled (Base)",
          WhseItemTrkgLine."Qty. Registered (Base)");`
- **record_validation** — IF (WhseItemTrkgLine."Quantity (Base)" >= WhseItemTrkgLine."Quantity Handled (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1639-1640` — `WhseItemTrkgLine.VALIDATE("Qty. to Handle (Base)",
          WhseItemTrkgLine."Quantity (Base)" - WhseItemTrkgLine."Quantity Handled (Base)");`

---

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 6500.CheckWhseItemTrkgSetup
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

### Codeunit 7302.CalcCubageAndWeight

- Depth: 2
- Call path: Report 5754 → Table 7326.CheckBin → Codeunit 7302.CalcCubageAndWeight
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.CalcAvailableQty

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CalcAvailableQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1506` — `EXIT(AvailableQtyBase + LineReservedQty + QtyReservedOnPickShip);`

---

### Codeunit 7312.CalcPickQtyAssigned

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CalcPickQtyAssigned
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1546` — `EXIT(PickQtyAssigned);`

---

### Codeunit 7312.CalcTotalQtyAssgndOnWhse

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CalcTotalQtyAssgndOnWhse
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2751` — `EXIT(QtyAssgndToWhseAct + QtyAssgndToShipment + QtyAssgndToProdComp + QtyAssgndToAsmLine);`

---

### Codeunit 7312.CalcTotalQtyAssgndOnWhseAct

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CalcTotalQtyAssgndOnWhseAct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2769` — `EXIT("Qty. Outstanding (Base)");`

---

### Codeunit 7312.CalcTotalQtyOnBinType

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CalcTotalQtyOnBinType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2785` — `EXIT("Qty. (Base)");`

---

### Codeunit 7312.CheckReservation

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CheckReservation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

---

### Codeunit 7312.CreateNewWhseDoc

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateWhseDocument → Codeunit 7312.CreateNewWhseDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.CreateTempItemTrkgLines

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NOT HasExpiryDate) THEN → IF (TotalQtytoPickBase <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1804` — `EXIT;`

---

### Codeunit 7312.CreateTempLine2

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Location."Bin Mandatory") THEN → IF (NOT Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:201` — `EXIT;`
- **exit** — IF (Location."Bin Mandatory") THEN → IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:208` — `EXIT;`
- **exit** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:235` — `EXIT;`

---

### Codeunit 7312.CreateWhseActivHeader

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateWhseDocument → Codeunit 7312.CreateWhseActivHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — IF (AssignedID <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1159` — `WhseActivHeader.VALIDATE("Assigned User ID",AssignedID);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1162` — `WhseActivHeader.INSERT(TRUE);`

---

### Codeunit 7312.CreateWhseDocLine

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateWhseDocument → Codeunit 7312.CreateWhseDocLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 5 |
| Table 5767 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1179` — `TempWhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1180` — `TempWhseActivLine.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1186` — `WhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1187` — `WhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- **record_write** — IF (Location."Bin Mandatory" AND (NOT SNRequired)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1209` — `TempWhseActivLine.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1218` — `WhseActivLine.INSERT;`

---

### Codeunit 7312.GetBinTypeFilter

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.GetBinTypeFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2286` — `EXIT(Filter);`

---

### Codeunit 7312.GetLocation

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.GetLocation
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
  - Evidence: `Codeunit7312.txt:1609` — `Location.GET(LocationCode);`

---

### Codeunit 7312.Minimum

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.Minimum
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (a < b) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2912` — `EXIT(a);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2914` — `EXIT(b);`

---

### Codeunit 7312.PickAccordingToFEFO

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.PickAccordingToFEFO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2446` — `EXIT(Location."Pick According to FEFO" AND (SNRequired OR LNRequired));`

---

### Codeunit 7312.PickStrictExpirationPosting

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.PickStrictExpirationPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2858` — `EXIT(ItemTrackingMgt.StrictExpirationPosting(ItemNo) AND (SNRequired OR LNRequired));`

---

### Codeunit 7312.SaveTempItemTrkgLines

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.SaveTempItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (WhseItemTrkgLineCount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1770` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1773` — `TempWhseItemTrkgLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1777` — `TotalTempItemTrkgLine.INSERT;`

---

### Codeunit 7312.SetSource

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.SetWhseWkshLine → Codeunit 7312.SetSource
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.UndefinedItemTrkg

- Depth: 2
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.UndefinedItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2452` — `EXIT(QtyToTrackBase > 0);`

---

### Codeunit 7314.CalcInvtAvailQty

- Depth: 2
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Codeunit 7314.CalcInvtAvailQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((Inventory - QtyReceivedNotAvail - QtyAssgndtoPick - "Qty. Picked" + QtyShipped - QtyOnDedicatedBins) <
           (ABS("Reserved Qty. on Inventory") - QtyReservedOnPickShip)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:190` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:196` — `EXIT(SubTotal);`

---

### Codeunit 7314.CalcQtyAssgndOnWksh

- Depth: 2
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Codeunit 7314.CalcQtyAssgndOnWksh
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:268` — `EXIT("Qty. to Handle (Base)");`

---

### Codeunit 7314.CalcReservQtyOnPicksShips

- Depth: 2
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Codeunit 7314.CalcReservQtyOnPicksShips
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

### Table 14.GetLocationSetup

- Depth: 2
- Call path: Report 5754 → Codeunit 7312.SetValues → Table 14.GetLocationSetup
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
  - Evidence: `Table14.txt:522` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:531` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:535` — `EXIT(TRUE);`

---

### Table 18.CustBlockedErrorMessage

- Depth: 2
- Call path: Report 5754.CreateTempLine → Table 18.CheckBlockedCustOnDocs → Table 18.CustBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table18.txt:1489` — `ERROR(Text006,Action,Cust2."No.",Cust2.Blocked);`

---

### Table 5766.GetLocation

- Depth: 2
- Call path: Report 5754.CreateTempLine → Table 5766.SortWhseDoc → Table 5766.GetLocation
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
  - Evidence: `Table5766.txt:810` — `Location.GET(LocationCode);`

---

### Table 5766.SortLinesBinShelf

- Depth: 2
- Call path: Report 5754.CreateTempLine → Table 5766.SortWhseDoc → Table 5766.SortLinesBinShelf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 5 |
| Table 5767 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5766.txt:727` — `TempWarehouseActivityLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5766.txt:730` — `WarehouseActivityLineLocal.SETCURRENTKEY("Activity Type","No.","Line No.");`
- **exit** — IF (NOT WarehouseActivityLineLocal.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:732` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5766.txt:736` — `TempWarehouseActivityLine.INSERT;`
- **record_filter** — CASE (SortOrder) = SortOrder::Bin (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:741` — `TempWarehouseActivityLine.SETCURRENTKEY("Activity Type","No.","Bin Code");`
- **record_filter** — CASE (SortOrder) = SortOrder::Shelf (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:743` — `TempWarehouseActivityLine.SETCURRENTKEY("Activity Type","No.","Shelf No.");`
- **exit** — IF (NOT TempWarehouseActivityLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:746` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5766.txt:750-751` — `WarehouseActivityLineLocal.GET(
          TempWarehouseActivityLine."Activity Type",TempWarehouseActivityLine."No.",TempWarehouseActivityLine."Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5766.txt:753` — `WarehouseActivityLineLocal.MODIFY;`
- **record_write** — IF (WarehouseActivityLineLocal.NEXT <> 0) THEN → IF (WarehouseActivityLineLocal."Action Type" = WarehouseActivityLineLocal."Action Type"::Place) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:758` — `WarehouseActivityLineLocal.MODIFY;`

---

### Table 5766.SortTakeLines

- Depth: 2
- Call path: Report 5754.CreateTempLine → Table 5766.SortWhseDoc → Table 5766.SortTakeLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 5 |
| Table 5767 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (NOT NewWhseActivLine2.MARK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:704` — `WhseActivLine3.SETRANGE("Bin Code",NewWhseActivLine2."Bin Code");`
- **record_filter** — IF (NOT NewWhseActivLine2.MARK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:705` — `WhseActivLine3.SETFILTER("Breakbulk No.",'<>0');`
- **record_filter** — IF (NOT NewWhseActivLine2.MARK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:706` — `WhseActivLine3.SETRANGE("Action Type");`
- **record_write** — IF (NOT NewWhseActivLine2.MARK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:710` — `WhseActivLine3.MODIFY;`
- **record_write** — IF (NOT NewWhseActivLine2.MARK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5766.txt:716` — `NewWhseActivLine2.MODIFY;`

---

### Table 7302.CheckIncreaseBinContent

- Depth: 2
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF ("Bin Code" = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:655` — `EXIT;`
- **exit** — IF (NOT CheckWhseClass(IgnoreError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:658` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:693` — `EXIT(TRUE);`

---

### Table 7326.AssignedQtyOnReservedLines

- Depth: 2
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Table 7326.AssignedQtyOnReservedLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7326 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:496-497` — `WhseWkshLine.SETCURRENTKEY(
        "Item No.","Location Code","Worksheet Template Name","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:498` — `WhseWkshLine.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:499` — `WhseWkshLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:500` — `WhseWkshLine.SETRANGE("Worksheet Template Name","Worksheet Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:501` — `WhseWkshLine.SETRANGE("Variant Code","Variant Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:519` — `EXIT(TotalReservedAndAssignedBase);`

---

### Table 7326.CalcAvailWhseQtyBase

- Depth: 2
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Table 7326.CalcAvailWhseQtyBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 25

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 9 |
| Table 7311 | READ | 8 |
| Table 7312 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:570` — `WhseEntry.SETCURRENTKEY("Item No.","Location Code","Variant Code","Bin Type Code","Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:571` — `WhseEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:572` — `WhseEntry.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:573` — `WhseEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — IF (NOT Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:575` — `WhseEntry.SETRANGE("Unit of Measure Code",UOMCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:576` — `WhseEntry.SETFILTER("Bin Type Code",BinTypeFilter);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:577` — `WhseEntry.CALCSUMS("Qty. (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:579-581` — `WhseActivLine.SETCURRENTKEY(
        "Item No.","Location Code","Activity Type","Bin Type Code",
        "Unit of Measure Code","Variant Code","Breakbulk No.","Action Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:582` — `WhseActivLine.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:583` — `WhseActivLine.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:584` — `WhseActivLine.SETFILTER("Bin Type Code",BinTypeFilter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:585` — `WhseActivLine.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — IF (NOT Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:587` — `WhseActivLine.SETRANGE("Unit of Measure Code",UOMCode)`
- **record_filter** — IF (NOT Location."Allow Breakbulk") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:589` — `WhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:590` — `WhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Take);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:591` — `WhseActivLine.CALCSUMS("Qty. Outstanding (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:593-594` — `WhseJnlLine.SETCURRENTKEY(
        "Item No.","Location Code","Entry Type","From Bin Type Code","Variant Code","Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:595` — `WhseJnlLine.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:596` — `WhseJnlLine.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:597` — `WhseJnlLine.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:598` — `WhseJnlLine.SETRANGE("Entry Type",WhseJnlLine."Entry Type"::"Negative Adjmt.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:599` — `WhseJnlLine.SETFILTER("From Bin Type Code",BinTypeFilter);`
- **record_filter** — IF (NOT Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:601` — `WhseJnlLine.SETRANGE("Unit of Measure Code",UOMCode);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:602` — `WhseJnlLine.CALCSUMS("Qty. (Absolute, Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7326.txt:604-607` — `EXIT(
        WhseEntry."Qty. (Base)" - WhseActivLine."Qty. Outstanding (Base)" -
        CreatePick.CalcBreakbulkOutstdQty(WhseActivLine,LNRequired,SNRequired) -
        WhseJnlLine."Qty. (Absolute, Base)");`

---

### Table 7326.GetBin

- Depth: 2
- Call path: Report 5754 → Table 7326.CheckBin → Table 7326.GetBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((LocationCode = '') OR (BinCode = '')) ELSE → IF ((Bin."Location Code" <> LocationCode) OR
           (Bin.Code <> BinCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:727` — `Bin.GET(LocationCode,BinCode);`

---

### Table 7326.GetBinType

- Depth: 2
- Call path: Report 5754 → Table 7326.CheckBin → Table 7326.GetBinType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7303 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (BinTypeCode = '') ELSE → IF (BinType.Code <> BinTypeCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:781` — `BinType.GET(BinTypeCode);`

---

### Table 7326.GetItem

- Depth: 2
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Table 7326.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

---

### Table 7326.GetLocation

- Depth: 2
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Table 7326.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Location.Code <> LocationCode) THEN → IF (LocationCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7326.txt:692` — `Location.GET(LocationCode);`

---

### Table 7354.CheckIncreaseBin

- Depth: 2
- Call path: Report 5754 → Table 7326.CheckBin → Table 7354.CheckIncreaseBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Code = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7354.txt:504` — `EXIT;`
- **exit** — IF (ItemNo <> '') THEN → IF (NOT CheckWhseClass(ItemNo,IgnoreError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7354.txt:508` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:533` — `EXIT(TRUE);`

---

## 4. Condition-to-data lineage

### Report 5754.CheckPickActivity

IF condition: FirstPickNo = ''
- Source: Report5754.txt:486
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FirstPickNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5754.CreateTempLine

CASE condition: PickWkshLine."Whse. Document Type"
- Source: Report5754.txt:366
- Table field references:
  - PickWkshLine -> Table 7326 (Whse. Worksheet Line).Whse. Document Type [Field 46, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Customer)
- Source: Report5754.txt:391
- Table field references:
  - PickWkshLine -> Table 7326 (Whse. Worksheet Line).Destination Type [Field 39, Option]
- Option member: Destination Type::Customer - resolved; allowed values: [, Customer, Vendor, Location]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::Shipment)
    - Unresolved incoming values: PickQty, PickWkshLine."Destination Type"
  - Incoming path 2: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::Assembly)
    - Unresolved incoming values: PickQty, PickWkshLine."Destination Type"
  - Incoming path 3: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::"Internal Pick")
    - Unresolved incoming values: PickQty, PickWkshLine."Destination Type"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PickWkshLine."Qty. (Base)" =            PickWkshLine."Qty. Handled (Base)" + TotalQtyPickedBase
- Source: Report5754.txt:409
- Table field references:
  - PickWkshLine.Qty. (Base) Qty. Handled (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::Shipment) -> IF ((PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Cu…) = True
    - Unresolved incoming values: PickWkshLine."Qty. (Base)", PickWkshLine."Qty. Handled (Base)", TotalQtyPickedBase
  - Incoming path 2: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::Assembly) -> IF ((PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Cu…) = True
    - Unresolved incoming values: PickWkshLine."Qty. (Base)", PickWkshLine."Qty. Handled (Base)", TotalQtyPickedBase
  - Incoming path 3: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::"Internal Pick") -> IF ((PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Cu…) = True
    - Unresolved incoming values: PickWkshLine."Qty. (Base)", PickWkshLine."Qty. Handled (Base)", TotalQtyPickedBase
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstSetPickNo = OldFirstSetPickNo
- Source: Report5754.txt:426
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::Shipment) -> IF ((PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Cu…) = True -> IF (PickWkshLine."Qty. (Base)" =            PickWkshLine."Qty. Handled (Base)" + TotalQtyPickedBase) = True
    - Unresolved incoming values: FirstSetPickNo, OldFirstSetPickNo
  - Incoming path 2: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::Assembly) -> IF ((PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Cu…) = True -> IF (PickWkshLine."Qty. (Base)" =            PickWkshLine."Qty. Handled (Base)" + TotalQtyPickedBase) = True
    - Unresolved incoming values: FirstSetPickNo, OldFirstSetPickNo
  - Incoming path 3: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::"Internal Pick") -> IF ((PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Cu…) = True -> IF (PickWkshLine."Qty. (Base)" =            PickWkshLine."Qty. Handled (Base)" + TotalQtyPickedBase) = True
    - Unresolved incoming values: FirstSetPickNo, OldFirstSetPickNo
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstPickNo = ''
- Source: Report5754.txt:429
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::Shipment) -> IF ((PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Cu…) = True -> IF (PickWkshLine."Qty. (Base)" =            PickWkshLine."Qty. Handled (Base)" + TotalQtyPickedBase) = True -> IF (FirstSetPickNo = OldFirstSetPickNo) = True
    - Unresolved incoming values: FirstPickNo
  - Incoming path 2: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::Assembly) -> IF ((PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Cu…) = True -> IF (PickWkshLine."Qty. (Base)" =            PickWkshLine."Qty. Handled (Base)" + TotalQtyPickedBase) = True -> IF (FirstSetPickNo = OldFirstSetPickNo) = True
    - Unresolved incoming values: FirstPickNo
  - Incoming path 3: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::"Internal Pick") -> IF ((PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Cu…) = True -> IF (PickWkshLine."Qty. (Base)" =            PickWkshLine."Qty. Handled (Base)" + TotalQtyPickedBase) = True -> IF (FirstSetPickNo = OldFirstSetPickNo) = True
    - Unresolved incoming values: FirstPickNo
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrintPick
- Source: Report5754.txt:443
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::Shipment) -> IF ((PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Cu…) = True -> IF (PickWkshLine."Qty. (Base)" =            PickWkshLine."Qty. Handled (Base)" + TotalQtyPickedBase) = True -> IF (FirstSetPickNo = OldFirstSetPickNo) = True -> IF (FirstPickNo = '') = True
    - Unresolved incoming values: PrintPick
  - Incoming path 2: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::Assembly) -> IF ((PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Cu…) = True -> IF (PickWkshLine."Qty. (Base)" =            PickWkshLine."Qty. Handled (Base)" + TotalQtyPickedBase) = True -> IF (FirstSetPickNo = OldFirstSetPickNo) = True -> IF (FirstPickNo = '') = True
    - Unresolved incoming values: PrintPick
  - Incoming path 3: CASE PickWkshLine."Whse. Document Type" IN (PickWkshLine."Whse. Document Type"::"Internal Pick") -> IF ((PickQty > 0) AND            (PickWkshLine."Destination Type" = PickWkshLine."Destination Type"::Cu…) = True -> IF (PickWkshLine."Qty. (Base)" =            PickWkshLine."Qty. Handled (Base)" + TotalQtyPickedBase) = True -> IF (FirstSetPickNo = OldFirstSetPickNo) = True -> IF (FirstPickNo = '') = True
    - Unresolved incoming values: PrintPick
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5754.GetResultMessage

IF condition: FirstPickNo <> ''
- Source: Report5754.txt:459
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FirstPickNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstPickNo = LastPickNo
- Source: Report5754.txt:460
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FirstPickNo <> '') = True
    - Unresolved incoming values: FirstPickNo, LastPickNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.UpdateWhseItemTrkgLines

IF condition: TempWhseItemTrkgLine.FINDSET
- Source: Codeunit6500.txt:1669
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine.FINDFIRST
- Source: Codeunit6500.txt:1681
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
  - Incoming path 2: IF (TempWhseItemTrkgLine.FINDSET) = False
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CreateTempLine

IF condition: NOT Location."Always Create Pick Line"
- Source: Codeunit7312.txt:95
- Table field references:
  - Location -> Table 14 (Location).Always Create Pick Line [Field 7320, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Always Create Pick Line"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7312.txt:96
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Always Create Pick Line") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)
- Source: Codeunit7312.txt:118
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Always Create Pick Line") = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: LocationCode, ItemNo
  - Incoming path 2: IF (NOT Location."Always Create Pick Line") = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: LocationCode, ItemNo
  - Incoming path 3: IF (NOT Location."Always Create Pick Line") = False
    - Unresolved incoming values: LocationCode, ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UndefinedItemTrkg(QtyToTrackBase)
- Source: Codeunit7312.txt:122
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Always Create Pick Line") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True
    - QtyToTrackBase := RemQtyToPickBase (source line 121)
      - Upstream RemQtyToPickBase has no tracked assignment on this path
  - Incoming path 2: IF (NOT Location."Always Create Pick Line") = True -> IF (Location."Directed Put-away and Pick") = False -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True
    - QtyToTrackBase := RemQtyToPickBase (source line 121)
      - Upstream RemQtyToPickBase has no tracked assignment on this path
  - Incoming path 3: IF (NOT Location."Always Create Pick Line") = False -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True
    - QtyToTrackBase := RemQtyToPickBase (source line 121)
      - Upstream RemQtyToPickBase has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase <> 0
- Source: Codeunit7312.txt:127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Always Create Pick Line") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 2: IF (NOT Location."Always Create Pick Line") = True -> IF (Location."Directed Put-away and Pick") = False -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 3: IF (NOT Location."Always Create Pick Line") = False -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True
    - Unresolved incoming values: TotalQtytoPickBase
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine.FIND('-')
- Source: Codeunit7312.txt:130
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Always Create Pick Line") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True
  - Incoming path 2: IF (NOT Location."Always Create Pick Line") = True -> IF (Location."Directed Put-away and Pick") = False -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True
  - Incoming path 3: IF (NOT Location."Always Create Pick Line") = False -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine."Qty. to Handle" <> NewQtyToHandle
- Source: Codeunit7312.txt:138
- Table field references:
  - TempWhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Qty. to Handle [Field 60, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Always Create Pick Line") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (TempWhseItemTrkgLine.FIND('-')) = True
    - NewQtyToHandle := ROUND(RemQtyToPick / RemQtyToPickBase * TempWhseItemTrkgLine."Qty. to Handle (Base)",0.00001) (source line 137)
      - Upstream RemQtyToPick has no tracked assignment on this path
      - Upstream RemQtyToPickBase has no tracked assignment on this path
    - Unresolved incoming values: TempWhseItemTrkgLine."Qty. to Handle"
  - Incoming path 2: IF (NOT Location."Always Create Pick Line") = True -> IF (Location."Directed Put-away and Pick") = False -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (TempWhseItemTrkgLine.FIND('-')) = True
    - NewQtyToHandle := ROUND(RemQtyToPick / RemQtyToPickBase * TempWhseItemTrkgLine."Qty. to Handle (Base)",0.00001) (source line 137)
      - Upstream RemQtyToPick has no tracked assignment on this path
      - Upstream RemQtyToPickBase has no tracked assignment on this path
    - Unresolved incoming values: TempWhseItemTrkgLine."Qty. to Handle"
  - Incoming path 3: IF (NOT Location."Always Create Pick Line") = False -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (TempWhseItemTrkgLine.FIND('-')) = True
    - NewQtyToHandle := ROUND(RemQtyToPick / RemQtyToPickBase * TempWhseItemTrkgLine."Qty. to Handle (Base)",0.00001) (source line 137)
      - Upstream RemQtyToPick has no tracked assignment on this path
      - Upstream RemQtyToPickBase has no tracked assignment on this path
    - Unresolved incoming values: TempWhseItemTrkgLine."Qty. to Handle"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase <> 0
- Source: Codeunit7312.txt:163
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (TempWhseItemTrkgLine.FIND('-')) = True -> IF (TempWhseItemTrkgLine."Qty. to Handle" <> NewQtyToHandle) = True
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (TempWhseItemTrkgLine.FIND('-')) = True -> IF (TempWhseItemTrkgLine."Qty. to Handle" <> NewQtyToHandle) = True
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 3: IF (NOT Location."Always Create Pick Line") = False -> IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (TempWhseItemTrkgLine.FIND('-')) = True -> IF (TempWhseItemTrkgLine."Qty. to Handle" <> NewQtyToHandle) = True
    - Unresolved incoming values: TotalQtytoPickBase
  - 42 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HasExpiredItems
- Source: Codeunit7312.txt:164
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (TempWhseItemTrkgLine.FIND('-')) = True -> IF (TempWhseItemTrkgLine."Qty. to Handle" <> NewQtyToHandle) = True -> IF (TotalQtytoPickBase <> 0) = True
    - Unresolved incoming values: HasExpiredItems
  - Incoming path 2: IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (TempWhseItemTrkgLine.FIND('-')) = True -> IF (TempWhseItemTrkgLine."Qty. to Handle" <> NewQtyToHandle) = True -> IF (TotalQtytoPickBase <> 0) = True
    - Unresolved incoming values: HasExpiredItems
  - Incoming path 3: IF (PickAccordingToFEFO(LocationCode,ItemNo) OR          PickStrictExpirationPosting(ItemNo)) = True -> IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (TempWhseItemTrkgLine.FIND('-')) = True -> IF (TempWhseItemTrkgLine."Qty. to Handle" <> NewQtyToHandle) = True -> IF (TotalQtytoPickBase <> 0) = True
    - Unresolved incoming values: HasExpiredItems
  - 42 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:165
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (TempWhseItemTrkgLine.FIND('-')) = True -> IF (TempWhseItemTrkgLine."Qty. to Handle" <> NewQtyToHandle) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (NOT HasExpiredItems) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (TempWhseItemTrkgLine.FIND('-')) = True -> IF (TempWhseItemTrkgLine."Qty. to Handle" <> NewQtyToHandle) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (NOT HasExpiredItems) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF (UndefinedItemTrkg(QtyToTrackBase)) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (TempWhseItemTrkgLine.FIND('-')) = True -> IF (TempWhseItemTrkgLine."Qty. to Handle" <> NewQtyToHandle) = True -> IF (TotalQtytoPickBase <> 0) = True -> IF (NOT HasExpiredItems) = True
    - Unresolved incoming values: SNRequired
  - 42 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CreateWhseDocument

IF condition: NOT TempWhseActivLine.FIND('-')
- Source: Codeunit7312.txt:1044
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: Codeunit7312.txt:1045
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempWhseActivLine.FIND('-')) = True
    - Unresolved incoming values: ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivHeader.FINDLAST
- Source: Codeunit7312.txt:1050
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempWhseActivLine.FIND('-')) = True -> IF (ShowError) = True
    - Unresolved incoming values: WhseActivHeader.FINDLAST
  - Incoming path 2: IF (NOT TempWhseActivLine.FIND('-')) = True -> IF (ShowError) = False
    - Unresolved incoming values: WhseActivHeader.FINDLAST
  - Incoming path 3: IF (NOT TempWhseActivLine.FIND('-')) = False
    - Unresolved incoming values: WhseActivHeader.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FINDLAST
- Source: Codeunit7312.txt:1052
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempWhseActivLine.FIND('-')) = True -> IF (ShowError) = True -> IF (WhseActivHeader.FINDLAST) = True
    - Unresolved incoming values: WhseActivLine.FINDLAST
  - Incoming path 2: IF (NOT TempWhseActivLine.FIND('-')) = True -> IF (ShowError) = False -> IF (WhseActivHeader.FINDLAST) = True
    - Unresolved incoming values: WhseActivLine.FINDLAST
  - Incoming path 3: IF (NOT TempWhseActivLine.FIND('-')) = False -> IF (WhseActivHeader.FINDLAST) = True
    - Unresolved incoming values: WhseActivLine.FINDLAST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSource = WhseSource::"Movement Worksheet"
- Source: Codeunit7312.txt:1054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempWhseActivLine.FIND('-')) = True -> IF (ShowError) = True -> IF (WhseActivHeader.FINDLAST) = True -> IF (WhseActivLine.FINDLAST) = True
    - Unresolved incoming values: WhseSource
  - Incoming path 2: IF (NOT TempWhseActivLine.FIND('-')) = True -> IF (ShowError) = False -> IF (WhseActivHeader.FINDLAST) = True -> IF (WhseActivLine.FINDLAST) = True
    - Unresolved incoming values: WhseSource
  - Incoming path 3: IF (NOT TempWhseActivLine.FIND('-')) = False -> IF (WhseActivHeader.FINDLAST) = True -> IF (WhseActivLine.FINDLAST) = True
    - Unresolved incoming values: WhseSource
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit7312.txt:1065
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempWhseActivLine.FIND('-')) = True -> IF (ShowError) = True -> IF (WhseActivHeader.FINDLAST) = True -> IF (WhseActivLine.FINDLAST) = True -> IF (WhseSource = WhseSource::"Movement Worksheet") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (NOT TempWhseActivLine.FIND('-')) = True -> IF (ShowError) = False -> IF (WhseActivHeader.FINDLAST) = True -> IF (WhseActivLine.FINDLAST) = True -> IF (WhseSource = WhseSource::"Movement Worksheet") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (NOT TempWhseActivLine.FIND('-')) = False -> IF (WhseActivHeader.FINDLAST) = True -> IF (WhseActivLine.FINDLAST) = True -> IF (WhseSource = WhseSource::"Movement Worksheet") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempWhseActivLine.FIND('-')
- Source: Codeunit7312.txt:1070
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempWhseActivLine.FIND('-')) = True -> IF (ShowError) = True -> IF (WhseActivHeader.FINDLAST) = True -> IF (WhseActivLine.FINDLAST) = True -> IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: IF (NOT TempWhseActivLine.FIND('-')) = True -> IF (ShowError) = False -> IF (WhseActivHeader.FINDLAST) = True -> IF (WhseActivLine.FINDLAST) = True -> IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: IF (NOT TempWhseActivLine.FIND('-')) = False -> IF (WhseActivHeader.FINDLAST) = True -> IF (WhseActivLine.FINDLAST) = True -> IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (Location."Bin Mandatory") = True
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PerBin
- Source: Codeunit7312.txt:1073
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowError) = True -> IF (WhseActivHeader.FINDLAST) = True -> IF (WhseActivLine.FINDLAST) = True -> IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (Location."Bin Mandatory") = True -> IF (NOT TempWhseActivLine.FIND('-')) = True
    - Unresolved incoming values: PerBin
  - Incoming path 2: IF (ShowError) = False -> IF (WhseActivHeader.FINDLAST) = True -> IF (WhseActivLine.FINDLAST) = True -> IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (Location."Bin Mandatory") = True -> IF (NOT TempWhseActivLine.FIND('-')) = True
    - Unresolved incoming values: PerBin
  - Incoming path 3: IF (NOT TempWhseActivLine.FIND('-')) = False -> IF (WhseActivHeader.FINDLAST) = True -> IF (WhseActivLine.FINDLAST) = True -> IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (Location."Bin Mandatory") = True -> IF (NOT TempWhseActivLine.FIND('-')) = True
    - Unresolved incoming values: PerBin
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PerZone
- Source: Codeunit7312.txt:1075
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempWhseActivLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: PerZone
  - Incoming path 2: CASE 
    - Unresolved incoming values: PerZone
  - Incoming path 3: CASE 
    - Unresolved incoming values: PerZone
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PerZone
- Source: Codeunit7312.txt:1090
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PerZone
  - Incoming path 2: CASE 
    - Unresolved incoming values: PerZone
  - Incoming path 3: CASE  -> IF (PerZone) = True -> CASE 
    - Unresolved incoming values: PerZone
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine."Zone Code" <> OldZoneCode
- Source: Codeunit7312.txt:1091
- Table field references:
  - TempWhseActivLine -> Table 5767 (Warehouse Activity Line).Zone Code [Field 7301, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PerZone) = True
    - Unresolved incoming values: TempWhseActivLine."Zone Code", OldZoneCode
  - Incoming path 2: CASE  -> IF (PerZone) = True
    - Unresolved incoming values: TempWhseActivLine."Zone Code", OldZoneCode
  - Incoming path 3: CASE  -> IF (PerZone) = True -> CASE  -> IF (PerZone) = True
    - Unresolved incoming values: TempWhseActivLine."Zone Code", OldZoneCode
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempWhseActivLine.FIND('-')
- Source: Codeunit7312.txt:1116
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.ReturnTempItemTrkgLines

IF condition: TotalTempItemTrkgLine.FIND('-')
- Source: Codeunit7312.txt:1784
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.SetTempWhseItemTrkgLine

IF condition: WhseItemTrkgLine.FIND('-')
- Source: Codeunit7312.txt:1745
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.SetValues

IF condition: PerBin
- Source: Codeunit7312.txt:1656
- Assignment provenance: path_specific; symbolic only, not evaluated
    - PerBin := PerBin2 (source line 1655)
      - Upstream PerBin2 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5766.SortWhseDoc

CASE condition: "Sorting Method"
- Source: Table5766.txt:528
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Table5766.txt:537
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin")
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2.FIND('-')
- Source: Table5766.txt:539
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin") -> IF (Location."Bin Mandatory") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick
- Source: Table5766.txt:540
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin") -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine2.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine2."Activity Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2.FIND('-')
- Source: Table5766.txt:545
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin") -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine.FIND('-')
- Source: Table5766.txt:552
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin") -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) = True -> IF (WhseActivLine2.FIND('-')) = True
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin") -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) = True -> IF (WhseActivLine2.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2.FIND('-')
- Source: Table5766.txt:563
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin") -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (TempWhseActivLine.FIND('-')) = True
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin") -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) = True -> IF (WhseActivLine2.FIND('-')) = False -> IF (TempWhseActivLine.FIND('-')) = True
  - Incoming path 3: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin") -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (TempWhseActivLine.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2.FIND('-')
- Source: Table5766.txt:592
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Bin Ranking")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2.FIND('-')
- Source: Table5766.txt:595
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Bin Ranking") -> IF (WhseActivLine2.FIND('-')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine3.FIND('-')
- Source: Table5766.txt:606
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Bin Ranking") -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2.FIND('-')) = True
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::"Bin Ranking") -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BreakBulkWhseActivLine.FIND('-')
- Source: Table5766.txt:614
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Bin Ranking") -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine3.FIND('-')) = True
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::"Bin Ranking") -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2.FIND('-')) = False -> IF (WhseActivLine3.FIND('-')) = True
  - Incoming path 3: CASE "Sorting Method" IN ("Sorting Method"::"Bin Ranking") -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine3.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2.FIND('-')
- Source: Table5766.txt:627
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Bin Ranking") -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine3.FIND('-')) = True -> IF (BreakBulkWhseActivLine.FIND('-')) = True
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::"Bin Ranking") -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2.FIND('-')) = False -> IF (WhseActivLine3.FIND('-')) = True -> IF (BreakBulkWhseActivLine.FIND('-')) = True
  - Incoming path 3: CASE "Sorting Method" IN ("Sorting Method"::"Bin Ranking") -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine3.FIND('-')) = False -> IF (BreakBulkWhseActivLine.FIND('-')) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2.FIND('-')
- Source: Table5766.txt:639
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Action Type")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2."Breakbulk No." <> 0
- Source: Table5766.txt:645
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Breakbulk No. [Field 7314, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Action Type") -> IF (WhseActivLine2.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine2."Breakbulk No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine3.FIND('-')
- Source: Table5766.txt:649
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Action Type") -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2."Breakbulk No." <> 0) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2.FIND('-')
- Source: Table5766.txt:660
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Action Type") -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2."Breakbulk No." <> 0) = True -> IF (WhseActivLine3.FIND('-')) = True
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::"Action Type") -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2."Breakbulk No." <> 0) = True -> IF (WhseActivLine3.FIND('-')) = False
  - Incoming path 3: CASE "Sorting Method" IN ("Sorting Method"::"Action Type") -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2."Breakbulk No." <> 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SequenceNo = 0
- Source: Table5766.txt:669
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::Item)
    - Unresolved incoming values: SequenceNo
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::Document)
    - Unresolved incoming values: SequenceNo
  - Incoming path 3: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseActivLine2.FIND('-')) = True
    - SequenceNo := SequenceNo + 10000 (source line 571)
      - Depends on SequenceNo assigned SequenceNo + 10000 at line 571
  - 38 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2.FIND('-')
- Source: Table5766.txt:671
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::Item) -> IF (SequenceNo = 0) = True
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::Document) -> IF (SequenceNo = 0) = True
  - Incoming path 3: IF (WhseActivLine2.FIND('-')) = True -> IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (SequenceNo = 0) = True
  - 38 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine3.FIND('-')
- Source: Table5766.txt:683
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::Item) -> IF (SequenceNo = 0) = True -> IF (WhseActivLine2.FIND('-')) = True
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::Document) -> IF (SequenceNo = 0) = True -> IF (WhseActivLine2.FIND('-')) = True
  - Incoming path 3: IF (WhseActivLine2."Activity Type" <> WhseActivLine2."Activity Type"::Pick) = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseActivLine2.FIND('-')) = True -> IF (SequenceNo = 0) = True -> IF (WhseActivLine2.FIND('-')) = True
  - 38 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7326.CalcAvailableQtyBase

IF condition: Location."Directed Put-away and Pick"
- Source: Table7326.txt:534
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Pick"
- Source: Table7326.txt:545
- Table field references:
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: Location."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7326.CheckBin

IF condition: NOT Location."Directed Put-away and Pick"
- Source: Table7326.txt:739
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BinCode <> '') AND ("Item No." <> '')
- Source: Table7326.txt:745
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: BinCode
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Bin."Bin Type Code" <> ''
- Source: Table7326.txt:746
- Table field references:
  - Bin -> Table 7354 (Bin).Bin Type Code [Field 10, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((BinCode <> '') AND ("Item No." <> '')) = True
    - Unresolved incoming values: Bin."Bin Type Code"
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False -> IF ((BinCode <> '') AND ("Item No." <> '')) = True
    - Unresolved incoming values: Bin."Bin Type Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseWkshTemplate.Type = WhseWkshTemplate.Type::Movement
- Source: Table7326.txt:748
- Table field references:
  - WhseWkshTemplate -> Table 7328 (Whse. Worksheet Template).Type [Field 3, Option]
- Option member: Type::Movement - unverified; allowed values: Put-away, Pick, Movemen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((BinCode <> '') AND ("Item No." <> '')) = True -> IF (Bin."Bin Type Code" <> '') = True
    - Unresolved incoming values: WhseWkshTemplate.Type
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False -> IF ((BinCode <> '') AND ("Item No." <> '')) = True -> IF (Bin."Bin Type Code" <> '') = True
    - Unresolved incoming values: WhseWkshTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Table7326.txt:754
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((BinCode <> '') AND ("Item No." <> '')) = True -> IF (Bin."Bin Type Code" <> '') = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Movement) = True
    - Unresolved incoming values: Inbound
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False -> IF ((BinCode <> '') AND ("Item No." <> '')) = True -> IF (Bin."Bin Type Code" <> '') = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Movement) = True
    - Unresolved incoming values: Inbound
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((BinCode <> '') AND ("Item No." <> '')) = True -> IF (Bin."Bin Type Code" <> '') = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Movement) = False
    - Unresolved incoming values: Inbound
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(                "Location Code",BinCode,"Item No.","Variant Code","Unit of Measure Code")
- Source: Table7326.txt:757
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((BinCode <> '') AND ("Item No." <> '')) = True -> IF (Bin."Bin Type Code" <> '') = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Movement) = True -> IF (Inbound) = True
    - Unresolved incoming values: BinCode
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False -> IF ((BinCode <> '') AND ("Item No." <> '')) = True -> IF (Bin."Bin Type Code" <> '') = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Movement) = True -> IF (Inbound) = True
    - Unresolved incoming values: BinCode
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((BinCode <> '') AND ("Item No." <> '')) = True -> IF (Bin."Bin Type Code" <> '') = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Movement) = False -> IF (Inbound) = True
    - Unresolved incoming values: BinCode
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent."Block Movement" IN [                                              BinContent."Block Movement"::Outbound,BinContent."Block Movement"::All]
- Source: Table7326.txt:767
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Block Movement [Field 12, Option]
- Option member: Block Movement::Outbound - resolved; allowed values: [, Inbound, Outbound, All]
- Option member: Block Movement::All - unverified; allowed values: [, Inbound, Outbound, All]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((BinCode <> '') AND ("Item No." <> '')) = True -> IF (Bin."Bin Type Code" <> '') = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Movement) = True -> IF (Inbound) = False
    - Unresolved incoming values: BinContent."Block Movement"
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False -> IF ((BinCode <> '') AND ("Item No." <> '')) = True -> IF (Bin."Bin Type Code" <> '') = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Movement) = True -> IF (Inbound) = False
    - Unresolved incoming values: BinContent."Block Movement"
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((BinCode <> '') AND ("Item No." <> '')) = True -> IF (Bin."Bin Type Code" <> '') = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Movement) = False -> IF (Inbound) = False
    - Unresolved incoming values: BinContent."Block Movement"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CalcWhseItemTrkgLine

CASE condition: WhseItemTrkgLine."Source Type"
- Source: Codeunit6500.txt:1608
- Table field references:
  - WhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine."Put-away Qty. (Base)" > 0
- Source: Codeunit6500.txt:1626
- Table field references:
  - WhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Put-away Qty. (Base) [Field 92, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Posted Whse. Receipt Line")
    - Unresolved incoming values: WhseItemTrkgLine."Put-away Qty. (Base)"
  - Incoming path 2: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Whse. Internal Put-away Line")
    - Unresolved incoming values: WhseItemTrkgLine."Put-away Qty. (Base)"
  - Incoming path 3: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Warehouse Shipment Line")
    - Unresolved incoming values: WhseItemTrkgLine."Put-away Qty. (Base)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine."Pick Qty. (Base)" > 0
- Source: Codeunit6500.txt:1628
- Table field references:
  - WhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Pick Qty. (Base) [Field 93, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Posted Whse. Receipt Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True
    - Unresolved incoming values: WhseItemTrkgLine."Pick Qty. (Base)"
  - Incoming path 2: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Whse. Internal Put-away Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True
    - Unresolved incoming values: WhseItemTrkgLine."Pick Qty. (Base)"
  - Incoming path 3: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Warehouse Shipment Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True
    - Unresolved incoming values: WhseItemTrkgLine."Pick Qty. (Base)"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Registering
- Source: Codeunit6500.txt:1631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Posted Whse. Receipt Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True
    - Unresolved incoming values: Registering
  - Incoming path 2: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Whse. Internal Put-away Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True
    - Unresolved incoming values: Registering
  - Incoming path 3: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Warehouse Shipment Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True
    - Unresolved incoming values: Registering
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine."Quantity (Base)" >= WhseItemTrkgLine."Quantity Handled (Base)"
- Source: Codeunit6500.txt:1638
- Table field references:
  - WhseItemTrkgLine.Quantity (Base) Quantity Handled (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Posted Whse. Receipt Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True -> IF (NOT Registering) = True
    - Unresolved incoming values: WhseItemTrkgLine."Quantity (Base)", WhseItemTrkgLine."Quantity Handled (Base)"
  - Incoming path 2: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Whse. Internal Put-away Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True -> IF (NOT Registering) = True
    - Unresolved incoming values: WhseItemTrkgLine."Quantity (Base)", WhseItemTrkgLine."Quantity Handled (Base)"
  - Incoming path 3: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Warehouse Shipment Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True -> IF (NOT Registering) = True
    - Unresolved incoming values: WhseItemTrkgLine."Quantity (Base)", WhseItemTrkgLine."Quantity Handled (Base)"
  - 61 additional incoming paths omitted.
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

### Codeunit 7302.CalcCubageAndWeight

IF condition: ItemNo <> ''
- Source: Codeunit7302.txt:806
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcAvailableQty

IF condition: (WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order"
- Source: Codeunit7312.txt:1461
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Assemble to Order [Field 900, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseSource, WhseShptLine."Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSource2
- Source: Codeunit7312.txt:1465
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcPickQtyAssigned

IF condition: Location."Bin Mandatory"
- Source: Codeunit7312.txt:1521
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinCode <> ''
- Source: Codeunit7312.txt:1523
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UOMCode <> ''
- Source: Codeunit7312.txt:1532
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (BinCode <> '') = True
    - Unresolved incoming values: UOMCode
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (BinCode <> '') = False
    - Unresolved incoming values: UOMCode
  - Incoming path 3: IF (Location."Bin Mandatory") = False
    - Unresolved incoming values: UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgExists
- Source: Codeunit7312.txt:1536
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (BinCode <> '') = True -> IF (UOMCode <> '') = True
    - Unresolved incoming values: WhseItemTrkgExists
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (BinCode <> '') = False -> IF (UOMCode <> '') = True
    - Unresolved incoming values: WhseItemTrkgExists
  - Incoming path 3: IF (Location."Bin Mandatory") = False -> IF (UOMCode <> '') = True
    - Unresolved incoming values: WhseItemTrkgExists
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine."Lot No." <> ''
- Source: Codeunit7312.txt:1537
- Table field references:
  - TempWhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (BinCode <> '') = True -> IF (UOMCode <> '') = True -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: TempWhseItemTrkgLine."Lot No."
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (BinCode <> '') = False -> IF (UOMCode <> '') = True -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: TempWhseItemTrkgLine."Lot No."
  - Incoming path 3: IF (Location."Bin Mandatory") = False -> IF (UOMCode <> '') = True -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: TempWhseItemTrkgLine."Lot No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine."Serial No." <> ''
- Source: Codeunit7312.txt:1539
- Table field references:
  - TempWhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (BinCode <> '') = True -> IF (UOMCode <> '') = True -> IF (WhseItemTrkgExists) = True -> IF (TempWhseItemTrkgLine."Lot No." <> '') = True
    - Unresolved incoming values: TempWhseItemTrkgLine."Serial No."
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (BinCode <> '') = False -> IF (UOMCode <> '') = True -> IF (WhseItemTrkgExists) = True -> IF (TempWhseItemTrkgLine."Lot No." <> '') = True
    - Unresolved incoming values: TempWhseItemTrkgLine."Serial No."
  - Incoming path 3: IF (Location."Bin Mandatory") = False -> IF (UOMCode <> '') = True -> IF (WhseItemTrkgExists) = True -> IF (TempWhseItemTrkgLine."Lot No." <> '') = True
    - Unresolved incoming values: TempWhseItemTrkgLine."Serial No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcTotalQtyOnBinType

IF condition: BinTypeFilter <> ''
- Source: Codeunit7312.txt:2782
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinTypeFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CheckReservation

IF condition: ReservEntry.FIND('-')
- Source: Codeunit7312.txt:1974
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QuantityBase > SrcDocQtyBaseToBeFilledByInvt
- Source: Codeunit7312.txt:1987
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FIND('-')) = True
    - SrcDocQtyBaseToBeFilledByInvt := SrcDocQtyBaseToBeFilledByInvt - QtyBaseResvdNotOnILE (source line 1984)
      - Depends on SrcDocQtyBaseToBeFilledByInvt assigned SrcDocQtyBaseToBeFilledByInvt - QtyBaseResvdNotOnILE at line 1984
      - Upstream QtyBaseResvdNotOnILE has no tracked assignment on this path
    - Unresolved incoming values: QuantityBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QuantityBase <= SrcDocQtyBaseToBeFilledByInvt
- Source: Codeunit7312.txt:1992
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FIND('-')) = True -> IF (QuantityBase > SrcDocQtyBaseToBeFilledByInvt) = True
    - QuantityBase := SrcDocQtyBaseToBeFilledByInvt (source line 1988)
      - Depends on SrcDocQtyBaseToBeFilledByInvt assigned SrcDocQtyBaseToBeFilledByInvt - QtyBaseResvdNotOnILE at line 1984
    - SrcDocQtyBaseToBeFilledByInvt := SrcDocQtyBaseToBeFilledByInvt - QtyBaseResvdNotOnILE (source line 1984)
      - Depends on SrcDocQtyBaseToBeFilledByInvt assigned SrcDocQtyBaseToBeFilledByInvt - QtyBaseResvdNotOnILE at line 1984
      - Upstream QtyBaseResvdNotOnILE has no tracked assignment on this path
  - Incoming path 2: IF (ReservEntry.FIND('-')) = True -> IF (QuantityBase > SrcDocQtyBaseToBeFilledByInvt) = False
    - SrcDocQtyBaseToBeFilledByInvt := SrcDocQtyBaseToBeFilledByInvt - QtyBaseResvdNotOnILE (source line 1984)
      - Depends on SrcDocQtyBaseToBeFilledByInvt assigned SrcDocQtyBaseToBeFilledByInvt - QtyBaseResvdNotOnILE at line 1984
      - Upstream QtyBaseResvdNotOnILE has no tracked assignment on this path
    - Unresolved incoming values: QuantityBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QuantityBase > QtyBaseAvailToPick
- Source: Codeunit7312.txt:1993
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FIND('-')) = True -> IF (QuantityBase > SrcDocQtyBaseToBeFilledByInvt) = True -> IF (QuantityBase <= SrcDocQtyBaseToBeFilledByInvt) = True
    - QuantityBase := SrcDocQtyBaseToBeFilledByInvt (source line 1988)
      - Depends on SrcDocQtyBaseToBeFilledByInvt assigned SrcDocQtyBaseToBeFilledByInvt - QtyBaseResvdNotOnILE at line 1984
    - Unresolved incoming values: QtyBaseAvailToPick
  - Incoming path 2: IF (ReservEntry.FIND('-')) = True -> IF (QuantityBase > SrcDocQtyBaseToBeFilledByInvt) = False -> IF (QuantityBase <= SrcDocQtyBaseToBeFilledByInvt) = True
    - Unresolved incoming values: QuantityBase, QtyBaseAvailToPick
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QuantityBase = 0
- Source: Codeunit7312.txt:1998
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FIND('-')) = True -> IF (QuantityBase > SrcDocQtyBaseToBeFilledByInvt) = True -> IF (QuantityBase <= SrcDocQtyBaseToBeFilledByInvt) = True -> IF (QuantityBase > QtyBaseAvailToPick) = True
    - Unresolved incoming values: QuantityBase
  - Incoming path 2: IF (ReservEntry.FIND('-')) = True -> IF (QuantityBase > SrcDocQtyBaseToBeFilledByInvt) = False -> IF (QuantityBase <= SrcDocQtyBaseToBeFilledByInvt) = True -> IF (QuantityBase > QtyBaseAvailToPick) = True
    - Unresolved incoming values: QuantityBase
  - Incoming path 3: IF (ReservEntry.FIND('-')) = True -> IF (QuantityBase > SrcDocQtyBaseToBeFilledByInvt) = True -> IF (QuantityBase <= SrcDocQtyBaseToBeFilledByInvt) = True -> IF (QuantityBase > QtyBaseAvailToPick) = False
    - QuantityBase := SrcDocQtyBaseToBeFilledByInvt (source line 1988)
      - Depends on SrcDocQtyBaseToBeFilledByInvt assigned SrcDocQtyBaseToBeFilledByInvt - QtyBaseResvdNotOnILE at line 1984
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Always Create Pick Line"
- Source: Codeunit7312.txt:2000
- Table field references:
  - Location -> Table 14 (Location).Always Create Pick Line [Field 7320, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FIND('-')) = True -> IF (QuantityBase > SrcDocQtyBaseToBeFilledByInvt) = True -> IF (QuantityBase <= SrcDocQtyBaseToBeFilledByInvt) = True -> IF (QuantityBase > QtyBaseAvailToPick) = True -> IF (QuantityBase = 0) = True
    - Unresolved incoming values: Location."Always Create Pick Line"
  - Incoming path 2: IF (ReservEntry.FIND('-')) = True -> IF (QuantityBase > SrcDocQtyBaseToBeFilledByInvt) = False -> IF (QuantityBase <= SrcDocQtyBaseToBeFilledByInvt) = True -> IF (QuantityBase > QtyBaseAvailToPick) = True -> IF (QuantityBase = 0) = True
    - Unresolved incoming values: Location."Always Create Pick Line"
  - Incoming path 3: IF (ReservEntry.FIND('-')) = True -> IF (QuantityBase > SrcDocQtyBaseToBeFilledByInvt) = True -> IF (QuantityBase <= SrcDocQtyBaseToBeFilledByInvt) = True -> IF (QuantityBase > QtyBaseAvailToPick) = False -> IF (QuantityBase = 0) = True
    - Unresolved incoming values: Location."Always Create Pick Line"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CreateNewWhseDoc

IF condition: (TempWhseActivLine."No." <> OldNo) OR          (TempWhseActivLine."Location Code" <> OldLocationCode)
- Source: Codeunit7312.txt:1124
- Table field references:
  - TempWhseActivLine -> Table 5767 (Warehouse Activity Line).No. [Field 2, Code20]
  - TempWhseActivLine -> Table 5767 (Warehouse Activity Line).Location Code [Field 11, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempWhseActivLine."No.", OldNo, TempWhseActivLine."Location Code", OldLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine."Source No." <> OldSourceNo
- Source: Codeunit7312.txt:1133
- Table field references:
  - TempWhseActivLine -> Table 5767 (Warehouse Activity Line).Source No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((TempWhseActivLine."No." <> OldNo) OR          (TempWhseActivLine."Location Code" <> OldLocationCod…) = False
    - Unresolved incoming values: TempWhseActivLine."Source No.", OldSourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MaxNoOfSourceDoc > 0) AND (NoOfSourceDoc > MaxNoOfSourceDoc)
- Source: Codeunit7312.txt:1135
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TempWhseActivLine."No." <> OldNo) OR          (TempWhseActivLine."Location Code" <> OldLocationCod…) = False -> IF (TempWhseActivLine."Source No." <> OldSourceNo) = True
    - NoOfSourceDoc := NoOfSourceDoc + 1 (source line 1134)
      - Depends on NoOfSourceDoc assigned NoOfSourceDoc + 1 at line 1134
    - Unresolved incoming values: MaxNoOfSourceDoc
  - Incoming path 2: IF ((TempWhseActivLine."No." <> OldNo) OR          (TempWhseActivLine."Location Code" <> OldLocationCod…) = False -> IF (TempWhseActivLine."Source No." <> OldSourceNo) = False
    - Unresolved incoming values: MaxNoOfSourceDoc, NoOfSourceDoc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MaxNoOfLines > 0) AND (NoOfLines > MaxNoOfLines)
- Source: Codeunit7312.txt:1139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TempWhseActivLine."No." <> OldNo) OR          (TempWhseActivLine."Location Code" <> OldLocationCod…) = False -> IF (TempWhseActivLine."Source No." <> OldSourceNo) = True -> IF ((MaxNoOfSourceDoc > 0) AND (NoOfSourceDoc > MaxNoOfSourceDoc)) = True
    - Unresolved incoming values: MaxNoOfLines, NoOfLines
  - Incoming path 2: IF ((TempWhseActivLine."No." <> OldNo) OR          (TempWhseActivLine."Location Code" <> OldLocationCod…) = False -> IF (TempWhseActivLine."Source No." <> OldSourceNo) = False -> IF ((MaxNoOfSourceDoc > 0) AND (NoOfSourceDoc > MaxNoOfSourceDoc)) = True
    - Unresolved incoming values: MaxNoOfLines, NoOfLines
  - Incoming path 3: IF ((TempWhseActivLine."No." <> OldNo) OR          (TempWhseActivLine."Location Code" <> OldLocationCod…) = False -> IF (TempWhseActivLine."Source No." <> OldSourceNo) = True -> IF ((MaxNoOfSourceDoc > 0) AND (NoOfSourceDoc > MaxNoOfSourceDoc)) = False
    - NoOfLines := NoOfLines + 1 (source line 1132)
      - Depends on NoOfLines assigned NoOfLines + 1 at line 1132
    - Unresolved incoming values: MaxNoOfLines
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CreateTempItemTrkgLines

IF condition: NOT HasExpiryDate
- Source: Codeunit7312.txt:1802
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasExpiryDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase <= 0
- Source: Codeunit7312.txt:1803
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasExpiryDate) = True
    - Unresolved incoming values: TotalQtytoPickBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasExpiryDate
- Source: Codeunit7312.txt:1810
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasExpiryDate) = True -> IF (TotalQtytoPickBase <= 0) = True
    - Unresolved incoming values: HasExpiryDate
  - Incoming path 2: IF (NOT HasExpiryDate) = True -> IF (TotalQtytoPickBase <= 0) = False
    - Unresolved incoming values: HasExpiryDate
  - Incoming path 3: IF (NOT HasExpiryDate) = False
    - Unresolved incoming values: HasExpiryDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)
- Source: Codeunit7312.txt:1812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasExpiryDate) = True -> IF (TotalQtytoPickBase <= 0) = True -> IF (HasExpiryDate) = True
    - Unresolved incoming values: EntrySummary
  - Incoming path 2: IF (NOT HasExpiryDate) = True -> IF (TotalQtytoPickBase <= 0) = False -> IF (HasExpiryDate) = True
    - Unresolved incoming values: EntrySummary
  - Incoming path 3: IF (NOT HasExpiryDate) = False -> IF (HasExpiryDate) = True
    - Unresolved incoming values: EntrySummary
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))
- Source: Codeunit7312.txt:1820
- Table field references:
  - EntrySummary -> Table 338 (Entry Summary).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasExpiryDate) = True -> IF (TotalQtytoPickBase <= 0) = True -> IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True
    - Unresolved incoming values: EntrySummary."Serial No.", QtyTracked
  - Incoming path 2: IF (NOT HasExpiryDate) = True -> IF (TotalQtytoPickBase <= 0) = False -> IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True
    - Unresolved incoming values: EntrySummary."Serial No.", QtyTracked
  - Incoming path 3: IF (NOT HasExpiryDate) = False -> IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True
    - Unresolved incoming values: EntrySummary."Serial No.", QtyTracked
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')
- Source: Codeunit7312.txt:1827
- Table field references:
  - WhseWkshLine -> Table 7326 (Whse. Worksheet Line).From Bin Code [Field 13, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasExpiryDate) = True -> IF (TotalQtytoPickBase <= 0) = True -> IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True
    - Unresolved incoming values: CalledFromWksh, WhseWkshLine."From Bin Code"
  - Incoming path 2: IF (NOT HasExpiryDate) = True -> IF (TotalQtytoPickBase <= 0) = False -> IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True
    - Unresolved incoming values: CalledFromWksh, WhseWkshLine."From Bin Code"
  - Incoming path 3: IF (NOT HasExpiryDate) = False -> IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True
    - Unresolved incoming values: CalledFromWksh, WhseWkshLine."From Bin Code"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAvailQtyToPickBase > FromBinContentQty
- Source: Codeunit7312.txt:1834
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasExpiryDate) = True -> IF (TotalQtytoPickBase <= 0) = True -> IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True
    - FromBinContentQty := GetFromBinContentQty(                     WhseWkshLine."Location Code",WhseWkshLine."From Bin Code",WhseWkshLine."Item No.",                     WhseWkshLine."Variant Code",WhseWkshLine."Unit of Measure Code",                     EntrySumm… (source line 1829)
      - Upstream WhseWkshLine."Location Code" has no tracked assignment on this path
      - Upstream WhseWkshLine."From Bin Code" has no tracked assignment on this path
    - Unresolved incoming values: TotalAvailQtyToPickBase
  - Incoming path 2: IF (NOT HasExpiryDate) = True -> IF (TotalQtytoPickBase <= 0) = False -> IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True
    - FromBinContentQty := GetFromBinContentQty(                     WhseWkshLine."Location Code",WhseWkshLine."From Bin Code",WhseWkshLine."Item No.",                     WhseWkshLine."Variant Code",WhseWkshLine."Unit of Measure Code",                     EntrySumm… (source line 1829)
      - Upstream WhseWkshLine."Location Code" has no tracked assignment on this path
      - Upstream WhseWkshLine."From Bin Code" has no tracked assignment on this path
    - Unresolved incoming values: TotalAvailQtyToPickBase
  - Incoming path 3: IF (NOT HasExpiryDate) = False -> IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True
    - FromBinContentQty := GetFromBinContentQty(                     WhseWkshLine."Location Code",WhseWkshLine."From Bin Code",WhseWkshLine."Item No.",                     WhseWkshLine."Variant Code",WhseWkshLine."Unit of Measure Code",                     EntrySumm… (source line 1829)
      - Upstream WhseWkshLine."Location Code" has no tracked assignment on this path
      - Upstream WhseWkshLine."From Bin Code" has no tracked assignment on this path
    - Unresolved incoming values: TotalAvailQtyToPickBase
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAvailQtyToPickBase > 0
- Source: Codeunit7312.txt:1841
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalQtytoPickBase <= 0) = True -> IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True -> IF (TotalAvailQtyToPickBase > FromBinContentQty) = True
    - TotalAvailQtyToPickBase := TotalAvailQtyToPickBase - QtyTracked (source line 1838)
      - Depends on TotalAvailQtyToPickBase assigned TotalAvailQtyToPickBase - QtyTracked at line 1838
      - Upstream QtyTracked has no tracked assignment on this path
  - Incoming path 2: IF (TotalQtytoPickBase <= 0) = False -> IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True -> IF (TotalAvailQtyToPickBase > FromBinContentQty) = True
    - TotalAvailQtyToPickBase := TotalAvailQtyToPickBase - QtyTracked (source line 1838)
      - Depends on TotalAvailQtyToPickBase assigned TotalAvailQtyToPickBase - QtyTracked at line 1838
      - Upstream QtyTracked has no tracked assignment on this path
  - Incoming path 3: IF (NOT HasExpiryDate) = False -> IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True -> IF (TotalAvailQtyToPickBase > FromBinContentQty) = True
    - TotalAvailQtyToPickBase := TotalAvailQtyToPickBase - QtyTracked (source line 1838)
      - Depends on TotalAvailQtyToPickBase assigned TotalAvailQtyToPickBase - QtyTracked at line 1838
      - Upstream QtyTracked has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAvailQtyToPickBase >= RemQtyToPickBase
- Source: Codeunit7312.txt:1842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True -> IF (TotalAvailQtyToPickBase > FromBinContentQty) = True -> IF (TotalAvailQtyToPickBase > 0) = True
    - TotalAvailQtyToPickBase := TotalAvailQtyToPickBase - QtyTracked (source line 1838)
      - Depends on TotalAvailQtyToPickBase assigned TotalAvailQtyToPickBase - QtyTracked at line 1838
      - Upstream QtyTracked has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPickBase
  - Incoming path 2: IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True -> IF (TotalAvailQtyToPickBase > FromBinContentQty) = True -> IF (TotalAvailQtyToPickBase > 0) = True
    - TotalAvailQtyToPickBase := TotalAvailQtyToPickBase - QtyTracked (source line 1838)
      - Depends on TotalAvailQtyToPickBase assigned TotalAvailQtyToPickBase - QtyTracked at line 1838
      - Upstream QtyTracked has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPickBase
  - Incoming path 3: IF (HasExpiryDate) = True -> IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True -> IF (TotalAvailQtyToPickBase > FromBinContentQty) = True -> IF (TotalAvailQtyToPickBase > 0) = True
    - TotalAvailQtyToPickBase := TotalAvailQtyToPickBase - QtyTracked (source line 1838)
      - Depends on TotalAvailQtyToPickBase assigned TotalAvailQtyToPickBase - QtyTracked at line 1838
      - Upstream QtyTracked has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPickBase
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPickBase > 0
- Source: Codeunit7312.txt:1850
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True -> IF (TotalAvailQtyToPickBase > FromBinContentQty) = True -> IF (TotalAvailQtyToPickBase > 0) = True -> IF (TotalAvailQtyToPickBase >= RemQtyToPickBase) = True
    - QtyToPickBase := RemQtyToPickBase (source line 1843)
      - Depends on RemQtyToPickBase assigned 0 at line 1844
  - Incoming path 2: IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True -> IF (TotalAvailQtyToPickBase > FromBinContentQty) = True -> IF (TotalAvailQtyToPickBase > 0) = True -> IF (TotalAvailQtyToPickBase >= RemQtyToPickBase) = True
    - QtyToPickBase := RemQtyToPickBase (source line 1843)
      - Depends on RemQtyToPickBase assigned 0 at line 1844
  - Incoming path 3: IF (ItemTrackingDataCollection.FindFirstEntrySummaryFEFO(EntrySummary)) = True -> IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True -> IF (TotalAvailQtyToPickBase > FromBinContentQty) = True -> IF (TotalAvailQtyToPickBase > 0) = True -> IF (TotalAvailQtyToPickBase >= RemQtyToPickBase) = True
    - QtyToPickBase := RemQtyToPickBase (source line 1843)
      - Depends on RemQtyToPickBase assigned 0 at line 1844
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasExpiryDate
- Source: Codeunit7312.txt:1855
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True -> IF (TotalAvailQtyToPickBase > FromBinContentQty) = True -> IF (TotalAvailQtyToPickBase > 0) = True -> IF (TotalAvailQtyToPickBase >= RemQtyToPickBase) = True -> IF (QtyToPickBase > 0) = True
    - Unresolved incoming values: HasExpiryDate
  - Incoming path 2: IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True -> IF (TotalAvailQtyToPickBase > FromBinContentQty) = True -> IF (TotalAvailQtyToPickBase > 0) = True -> IF (TotalAvailQtyToPickBase >= RemQtyToPickBase) = True -> IF (QtyToPickBase > 0) = True
    - Unresolved incoming values: HasExpiryDate
  - Incoming path 3: IF (NOT ((EntrySummary."Serial No." <> '') AND (QtyTracked > 0))) = True -> IF (CalledFromWksh AND (WhseWkshLine."From Bin Code" <> '')) = True -> IF (TotalAvailQtyToPickBase > FromBinContentQty) = True -> IF (TotalAvailQtyToPickBase > 0) = True -> IF (TotalAvailQtyToPickBase >= RemQtyToPickBase) = True -> IF (QtyToPickBase > 0) = True
    - Unresolved incoming values: HasExpiryDate
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HasExpiryDate
- Source: Codeunit7312.txt:1858
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasExpiryDate) = True -> CASE 
    - Unresolved incoming values: HasExpiryDate
  - Incoming path 2: CASE 
    - Unresolved incoming values: HasExpiryDate
  - Incoming path 3: CASE 
    - Unresolved incoming values: HasExpiryDate
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToPickBase > 0
- Source: Codeunit7312.txt:1859
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasExpiryDate) = True -> CASE  -> IF (NOT HasExpiryDate) = True
    - Unresolved incoming values: RemQtyToPickBase
  - Incoming path 2: CASE  -> IF (NOT HasExpiryDate) = True
    - Unresolved incoming values: RemQtyToPickBase
  - Incoming path 3: CASE  -> IF (NOT HasExpiryDate) = True
    - Unresolved incoming values: RemQtyToPickBase
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Always Create Pick Line"
- Source: Codeunit7312.txt:1860
- Table field references:
  - Location -> Table 14 (Location).Always Create Pick Line [Field 7320, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasExpiryDate) = True -> CASE  -> IF (NOT HasExpiryDate) = True -> IF (RemQtyToPickBase > 0) = True
    - Unresolved incoming values: Location."Always Create Pick Line"
  - Incoming path 2: CASE  -> IF (NOT HasExpiryDate) = True -> IF (RemQtyToPickBase > 0) = True
    - Unresolved incoming values: Location."Always Create Pick Line"
  - Incoming path 3: CASE  -> IF (NOT HasExpiryDate) = True -> IF (RemQtyToPickBase > 0) = True
    - Unresolved incoming values: Location."Always Create Pick Line"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HasExpiredItems
- Source: Codeunit7312.txt:1864
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: HasExpiredItems
  - Incoming path 2: CASE 
    - Unresolved incoming values: HasExpiredItems
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: HasExpiredItems
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CreateTempLine2

IF condition: Location."Bin Mandatory"
- Source: Codeunit7312.txt:188
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Directed Put-away and Pick"
- Source: Codeunit7312.txt:189
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailableBase > 0
- Source: Codeunit7312.txt:194
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (NOT Location."Directed Put-away and Pick") = True
    - QtyAvailableBase := CalcAvailableQty(ItemNo,VariantCode) -             CalcPickQtyAssigned(LocationCode,ItemNo,VariantCode,UnitofMeasureCode,'',TempWhseItemTrkgLine) (source line 190)
      - Upstream ItemNo has no tracked assignment on this path
      - Upstream VariantCode has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase > QtyAvailableBase
- Source: Codeunit7312.txt:195
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = True
    - QtyAvailableBase := CalcAvailableQty(ItemNo,VariantCode) -             CalcPickQtyAssigned(LocationCode,ItemNo,VariantCode,UnitofMeasureCode,'',TempWhseItemTrkgLine) (source line 190)
      - Upstream ItemNo has no tracked assignment on this path
      - Upstream VariantCode has no tracked assignment on this path
    - Unresolved incoming values: TotalQtytoPickBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')
- Source: Codeunit7312.txt:204
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > QtyAvailableBase) = True
    - Unresolved incoming values: WhseSource, FromBinCode
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > QtyAvailableBase) = False
    - Unresolved incoming values: WhseSource, FromBinCode
  - Incoming path 3: IF (Location."Bin Mandatory") = True -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = False
    - Unresolved incoming values: WhseSource, FromBinCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists
- Source: Codeunit7312.txt:211
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > QtyAvailableBase) = True -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True
    - Unresolved incoming values: ReservationExists, ReservedForItemLedgEntry
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > QtyAvailableBase) = False -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True
    - Unresolved incoming values: ReservationExists, ReservedForItemLedgEntry
  - Incoming path 3: IF (Location."Bin Mandatory") = True -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = False -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True
    - Unresolved incoming values: ReservationExists, ReservedForItemLedgEntry
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Use Cross-Docking"
- Source: Codeunit7312.txt:212
- Table field references:
  - Location -> Table 14 (Location).Use Cross-Docking [Field 5729, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > QtyAvailableBase) = True -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True -> IF ((ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists) = True
    - Unresolved incoming values: Location."Use Cross-Docking"
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > QtyAvailableBase) = False -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True -> IF ((ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists) = True
    - Unresolved incoming values: Location."Use Cross-Docking"
  - Incoming path 3: IF (Location."Bin Mandatory") = True -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = False -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True -> IF ((ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists) = True
    - Unresolved incoming values: Location."Use Cross-Docking"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase > 0
- Source: Codeunit7312.txt:217
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > QtyAvailableBase) = True -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True -> IF ((ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists) = True -> IF (Location."Use Cross-Docking") = True
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > QtyAvailableBase) = False -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True -> IF ((ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists) = True -> IF (Location."Use Cross-Docking") = True
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 3: IF (Location."Bin Mandatory") = True -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = False -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True -> IF ((ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists) = True -> IF (Location."Use Cross-Docking") = True
    - Unresolved incoming values: TotalQtytoPickBase
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TotalQtytoPickBase > 0) AND Location."Always Create Pick Line"
- Source: Codeunit7312.txt:223
- Table field references:
  - Location -> Table 14 (Location).Always Create Pick Line [Field 7320, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > QtyAvailableBase) = True -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True -> IF ((ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists) = True -> IF (Location."Use Cross-Docking") = True -> IF (TotalQtytoPickBase > 0) = True
    - Unresolved incoming values: TotalQtytoPickBase, Location."Always Create Pick Line"
  - Incoming path 2: IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > QtyAvailableBase) = False -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True -> IF ((ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists) = True -> IF (Location."Use Cross-Docking") = True -> IF (TotalQtytoPickBase > 0) = True
    - Unresolved incoming values: TotalQtytoPickBase, Location."Always Create Pick Line"
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF (QtyAvailableBase > 0) = False -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True -> IF ((ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists) = True -> IF (Location."Use Cross-Docking") = True -> IF (TotalQtytoPickBase > 0) = True
    - Unresolved incoming values: TotalQtytoPickBase, Location."Always Create Pick Line"
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailableBase > 0
- Source: Codeunit7312.txt:242
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalQtytoPickBase > QtyAvailableBase) = True -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True -> IF ((ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists) = True -> IF (Location."Use Cross-Docking") = True -> IF (TotalQtytoPickBase > 0) = True -> IF ((TotalQtytoPickBase > 0) AND Location."Always Create Pick Line") = True
    - QtyAvailableBase := CalcAvailableQty(ItemNo,VariantCode) -         CalcPickQtyAssigned(LocationCode,ItemNo,VariantCode,UnitofMeasureCode,'',TempWhseItemTrkgLine) (source line 238)
      - Upstream ItemNo has no tracked assignment on this path
      - Upstream VariantCode has no tracked assignment on this path
  - Incoming path 2: IF (TotalQtytoPickBase > QtyAvailableBase) = False -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True -> IF ((ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists) = True -> IF (Location."Use Cross-Docking") = True -> IF (TotalQtytoPickBase > 0) = True -> IF ((TotalQtytoPickBase > 0) AND Location."Always Create Pick Line") = True
    - QtyAvailableBase := CalcAvailableQty(ItemNo,VariantCode) -         CalcPickQtyAssigned(LocationCode,ItemNo,VariantCode,UnitofMeasureCode,'',TempWhseItemTrkgLine) (source line 238)
      - Upstream ItemNo has no tracked assignment on this path
      - Upstream VariantCode has no tracked assignment on this path
  - Incoming path 3: IF (QtyAvailableBase > 0) = False -> IF ((WhseSource = WhseSource::"Movement Worksheet") AND (FromBinCode <> '')) = True -> IF ((ReservationExists AND ReservedForItemLedgEntry) OR NOT ReservationExists) = True -> IF (Location."Use Cross-Docking") = True -> IF (TotalQtytoPickBase > 0) = True -> IF ((TotalQtytoPickBase > 0) AND Location."Always Create Pick Line") = True
    - QtyAvailableBase := CalcAvailableQty(ItemNo,VariantCode) -         CalcPickQtyAssigned(LocationCode,ItemNo,VariantCode,UnitofMeasureCode,'',TempWhseItemTrkgLine) (source line 238)
      - Upstream ItemNo has no tracked assignment on this path
      - Upstream VariantCode has no tracked assignment on this path
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CreateWhseActivHeader

IF condition: WhseDocType = WhseDocType::Movement
- Source: Codeunit7312.txt:1152
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseDocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssignedID <> ''
- Source: Codeunit7312.txt:1158
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseDocType = WhseDocType::Movement) = True
    - Unresolved incoming values: AssignedID
  - Incoming path 2: IF (WhseDocType = WhseDocType::Movement) = False
    - Unresolved incoming values: AssignedID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseDocCreated
- Source: Codeunit7312.txt:1167
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseDocType = WhseDocType::Movement) = True -> IF (AssignedID <> '') = True
    - Unresolved incoming values: WhseDocCreated
  - Incoming path 2: IF (WhseDocType = WhseDocType::Movement) = False -> IF (AssignedID <> '') = True
    - Unresolved incoming values: WhseDocCreated
  - Incoming path 3: IF (WhseDocType = WhseDocType::Movement) = True -> IF (AssignedID <> '') = False
    - Unresolved incoming values: WhseDocCreated
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CreateWhseDocLine

IF condition: (WhseActivHeader."Shipment/Receipt No." = '')
- Source: Codeunit7312.txt:1182
- Table field references:
  - WhseActivHeader -> Table 5766 (Warehouse Activity Header).Shipment/Receipt No. [Field 50004, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivHeader."Shipment/Receipt No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FINDLAST
- Source: Codeunit7312.txt:1188
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = True
    - Unresolved incoming values: WhseActivLine.FINDLAST
  - Incoming path 2: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = False
    - Unresolved incoming values: WhseActivLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (WhseActivLine."Whse. Document Type" IN [                                                       WhseActivLine."Whse. Document Type"::"Internal Pick",                                                       WhseActivLine."Whse. Document T…
- Source: Codeunit7312.txt:1200
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
- Option member: Whse. Document Type::Internal Pick - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Option member: Whse. Document Type::Movement Worksheet - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = True -> IF (WhseActivLine.FINDLAST) = True
    - Unresolved incoming values: WhseActivLine."Whse. Document Type"
  - Incoming path 2: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = False -> IF (WhseActivLine.FINDLAST) = True
    - Unresolved incoming values: WhseActivLine."Whse. Document Type"
  - Incoming path 3: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = True -> IF (WhseActivLine.FINDLAST) = False
    - Unresolved incoming values: WhseActivLine."Whse. Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory" AND (NOT SNRequired)
- Source: Codeunit7312.txt:1206
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = True -> IF (WhseActivLine.FINDLAST) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True
    - Unresolved incoming values: Location."Bin Mandatory", SNRequired
  - Incoming path 2: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = False -> IF (WhseActivLine.FINDLAST) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True
    - Unresolved incoming values: Location."Bin Mandatory", SNRequired
  - Incoming path 3: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = True -> IF (WhseActivLine.FINDLAST) = False -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True
    - Unresolved incoming values: Location."Bin Mandatory", SNRequired
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DoNotFillQtytoHandle
- Source: Codeunit7312.txt:1212
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = True -> IF (WhseActivLine.FINDLAST) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (Location."Bin Mandatory" AND (NOT SNRequired)) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
  - Incoming path 2: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = False -> IF (WhseActivLine.FINDLAST) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (Location."Bin Mandatory" AND (NOT SNRequired)) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
  - Incoming path 3: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = True -> IF (WhseActivLine.FINDLAST) = False -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (Location."Bin Mandatory" AND (NOT SNRequired)) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit7312.txt:1220
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = True -> IF (WhseActivLine.FINDLAST) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (Location."Bin Mandatory" AND (NOT SNRequired)) = True -> IF (DoNotFillQtytoHandle) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = False -> IF (WhseActivLine.FINDLAST) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (Location."Bin Mandatory" AND (NOT SNRequired)) = True -> IF (DoNotFillQtytoHandle) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF ((WhseActivHeader."Shipment/Receipt No." = '')) = True -> IF (WhseActivLine.FINDLAST) = False -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (Location."Bin Mandatory" AND (NOT SNRequired)) = True -> IF (DoNotFillQtytoHandle) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.GetBinTypeFilter

IF condition: FIND('-')
- Source: Codeunit7312.txt:2279
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Filter <> ''
- Source: Codeunit7312.txt:2283
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: Filter
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: Filter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.GetLocation

IF condition: LocationCode = ''
- Source: Codeunit7312.txt:1605
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Codeunit7312.txt:1608
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.Minimum

IF condition: a < b
- Source: Codeunit7312.txt:2911
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: a, b
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.SaveTempItemTrkgLines

IF condition: WhseItemTrkgLineCount = 0
- Source: Codeunit7312.txt:1769
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgLineCount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine.FIND('-')
- Source: Codeunit7312.txt:1774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLineCount = 0) = True
  - Incoming path 2: IF (WhseItemTrkgLineCount = 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcInvtAvailQty

IF condition: Location."Require Shipment"
- Source: Codeunit7314.txt:172
- Table field references:
  - Location -> Table 14 (Location).Require Shipment [Field 5731, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Require Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Receive" AND Location."Require Put-away"
- Source: Codeunit7314.txt:177
- Table field references:
  - Location -> Table 14 (Location).Require Receive [Field 5730, Boolean]
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Require Shipment") = True
    - Unresolved incoming values: Location."Require Receive", Location."Require Put-away"
  - Incoming path 2: IF (Location."Require Shipment") = False
    - Unresolved incoming values: Location."Require Receive", Location."Require Put-away"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Inventory - QtyReceivedNotAvail - QtyAssgndtoPick - "Qty. Picked" + QtyShipped - QtyOnDedicatedBins) <            (ABS("Reserved Qty. on Inventory") - QtyReservedOnPickShip)
- Source: Codeunit7314.txt:187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Require Shipment") = True -> IF (Location."Require Receive" AND Location."Require Put-away") = True
    - QtyOnDedicatedBins := CalcQtyOnDedicatedBins(Location.Code,"No.",VariantCode,'','') (source line 183)
      - Upstream Location.Code has no tracked assignment on this path
      - Upstream VariantCode has no tracked assignment on this path
    - Unresolved incoming values: Inventory, QtyReceivedNotAvail, QtyAssgndtoPick, QtyShipped, QtyReservedOnPickShip
  - Incoming path 2: IF (Location."Require Shipment") = False -> IF (Location."Require Receive" AND Location."Require Put-away") = True
    - QtyOnDedicatedBins := CalcQtyOnDedicatedBins(Location.Code,"No.",VariantCode,'','') (source line 183)
      - Upstream Location.Code has no tracked assignment on this path
      - Upstream VariantCode has no tracked assignment on this path
    - Unresolved incoming values: Inventory, QtyReceivedNotAvail, QtyAssgndtoPick, QtyShipped, QtyReservedOnPickShip
  - Incoming path 3: IF (Location."Require Shipment") = True -> IF (Location."Require Receive" AND Location."Require Put-away") = False
    - QtyOnDedicatedBins := CalcQtyOnDedicatedBins(Location.Code,"No.",VariantCode,'','') (source line 183)
      - Upstream Location.Code has no tracked assignment on this path
      - Upstream VariantCode has no tracked assignment on this path
    - Unresolved incoming values: Inventory, QtyReceivedNotAvail, QtyAssgndtoPick, QtyShipped, QtyReservedOnPickShip
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcQtyAssgndOnWksh

IF condition: RespectUOMCode
- Source: Codeunit7314.txt:261
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RespectUOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExcludeLine
- Source: Codeunit7314.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RespectUOMCode) = True
    - Unresolved incoming values: ExcludeLine
  - Incoming path 2: IF (RespectUOMCode) = False
    - Unresolved incoming values: ExcludeLine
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

### Table 14.GetLocationSetup

IF condition: NOT GET(LocationCode)
- Source: Table14.txt:519
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 18.CustBlockedErrorMessage

IF condition: Transaction
- Source: Table18.txt:1485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5766.GetLocation

IF condition: LocationCode = ''
- Source: Table5766.txt:806
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Table5766.txt:809
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5766.SortLinesBinShelf

IF condition: NOT WarehouseActivityLineLocal.FINDSET
- Source: Table5766.txt:731
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WarehouseActivityLineLocal.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SortOrder
- Source: Table5766.txt:739
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempWarehouseActivityLine.FIND('-')
- Source: Table5766.txt:745
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WarehouseActivityLineLocal.FINDSET) = True -> CASE SortOrder IN (SortOrder::Bin)
  - Incoming path 2: IF (NOT WarehouseActivityLineLocal.FINDSET) = True -> CASE SortOrder IN (SortOrder::Shelf)
  - Incoming path 3: IF (NOT WarehouseActivityLineLocal.FINDSET) = True -> CASE SortOrder unmatched
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WarehouseActivityLineLocal.NEXT <> 0
- Source: Table5766.txt:755
- Table field references:
  - WarehouseActivityLineLocal.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WarehouseActivityLineLocal.FINDSET) = True -> CASE SortOrder IN (SortOrder::Bin) -> IF (NOT TempWarehouseActivityLine.FIND('-')) = True
    - Unresolved incoming values: WarehouseActivityLineLocal.NEXT
  - Incoming path 2: IF (NOT WarehouseActivityLineLocal.FINDSET) = True -> CASE SortOrder IN (SortOrder::Shelf) -> IF (NOT TempWarehouseActivityLine.FIND('-')) = True
    - Unresolved incoming values: WarehouseActivityLineLocal.NEXT
  - Incoming path 3: IF (NOT WarehouseActivityLineLocal.FINDSET) = True -> CASE SortOrder unmatched -> IF (NOT TempWarehouseActivityLine.FIND('-')) = True
    - Unresolved incoming values: WarehouseActivityLineLocal.NEXT
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WarehouseActivityLineLocal."Action Type" = WarehouseActivityLineLocal."Action Type"::Place
- Source: Table5766.txt:756
- Table field references:
  - WarehouseActivityLineLocal -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Action Type::Place - unverified; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WarehouseActivityLineLocal.FINDSET) = True -> CASE SortOrder IN (SortOrder::Bin) -> IF (NOT TempWarehouseActivityLine.FIND('-')) = True -> IF (WarehouseActivityLineLocal.NEXT <> 0) = True
    - Unresolved incoming values: WarehouseActivityLineLocal."Action Type"
  - Incoming path 2: IF (NOT WarehouseActivityLineLocal.FINDSET) = True -> CASE SortOrder IN (SortOrder::Shelf) -> IF (NOT TempWarehouseActivityLine.FIND('-')) = True -> IF (WarehouseActivityLineLocal.NEXT <> 0) = True
    - Unresolved incoming values: WarehouseActivityLineLocal."Action Type"
  - Incoming path 3: IF (NOT WarehouseActivityLineLocal.FINDSET) = True -> CASE SortOrder unmatched -> IF (NOT TempWarehouseActivityLine.FIND('-')) = True -> IF (WarehouseActivityLineLocal.NEXT <> 0) = True
    - Unresolved incoming values: WarehouseActivityLineLocal."Action Type"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5766.SortTakeLines

IF condition: NOT NewWhseActivLine2.MARK
- Source: Table5766.txt:702
- Table field references:
  - NewWhseActivLine2.MARK: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewWhseActivLine2.MARK
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine3.FIND('-')
- Source: Table5766.txt:707
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NewWhseActivLine2.MARK) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.CheckIncreaseBinContent

IF condition: "Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]
- Source: Table7302.txt:649
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT StockProposal
- Source: Table7302.txt:650
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True
    - Unresolved incoming values: StockProposal
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = Location."Adjustment Bin Code"
- Source: Table7302.txt:654
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckWhseClass(IgnoreError)
- Source: Table7302.txt:657
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: IgnoreError
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyBase <> 0
- Source: Table7302.txt:660
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True
    - Unresolved incoming values: QtyBase
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True
    - Unresolved incoming values: QtyBase
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True
    - Unresolved incoming values: QtyBase
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max. Capacity",             Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap."]
- Source: Table7302.txt:661
- Table field references:
  - Location -> Table 14 (Location).Bin Capacity Policy [Field 7309, Option]
- Option member: Bin Capacity Policy::Allow More Than Max. Capacity - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Option member: Bin Capacity Policy::Prohibit More Than Max. Cap. - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Max. Qty." <> 0
- Source: Table7302.txt:665
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)
- Source: Table7302.txt:673
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Cubage [Field 22, Decimal]
  - Bin -> Table 7354 (Bin).Maximum Weight [Field 23, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False
    - Unresolved incoming values: Bin."Maximum Cubage", Bin."Maximum Weight"
  - Incoming path 2: IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False
    - Unresolved incoming values: Bin."Maximum Cubage", Bin."Maximum Weight"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False
    - Unresolved incoming values: Bin."Maximum Cubage", Bin."Maximum Weight"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledbyPosting
- Source: Table7302.txt:675
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 2: IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 3: IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)
- Source: Table7302.txt:680
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Cubage [Field 22, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 676)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 676
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - Incoming path 2: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 676)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 676
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - Incoming path 3: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 676)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 676
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Weight" <> 0) AND (PutawayWeight > AvailableWeight)
- Source: Table7302.txt:686
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Weight [Field 23, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ((Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: Bin."Maximum Weight", PutawayWeight, AvailableWeight
  - Incoming path 2: IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ((Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: Bin."Maximum Weight", PutawayWeight, AvailableWeight
  - Incoming path 3: IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ((Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: Bin."Maximum Weight", PutawayWeight, AvailableWeight
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7326.AssignedQtyOnReservedLines

IF condition: WhseWkshLine.FIND('-')
- Source: Table7326.txt:502
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineReservedQtyBase > 0
- Source: Table7326.txt:511
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseWkshLine.FIND('-')) = True
    - Unresolved incoming values: LineReservedQtyBase
  - Incoming path 2: IF (WhseWkshLine.FIND('-')) = False
    - Unresolved incoming values: LineReservedQtyBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineReservedQtyBase <= WhseWkshLine."Qty. to Handle (Base)"
- Source: Table7326.txt:512
- Table field references:
  - WhseWkshLine -> Table 7326 (Whse. Worksheet Line).Qty. to Handle (Base) [Field 22, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseWkshLine.FIND('-')) = True -> IF (LineReservedQtyBase > 0) = True
    - Unresolved incoming values: LineReservedQtyBase, WhseWkshLine."Qty. to Handle (Base)"
  - Incoming path 2: IF (WhseWkshLine.FIND('-')) = False -> IF (LineReservedQtyBase > 0) = True
    - Unresolved incoming values: LineReservedQtyBase, WhseWkshLine."Qty. to Handle (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7326.CalcAvailWhseQtyBase

IF condition: NOT Location."Allow Breakbulk"
- Source: Table7326.txt:574
- Table field references:
  - Location -> Table 14 (Location).Allow Breakbulk [Field 7308, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Allow Breakbulk"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Allow Breakbulk"
- Source: Table7326.txt:586
- Table field references:
  - Location -> Table 14 (Location).Allow Breakbulk [Field 7308, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Allow Breakbulk") = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 2: IF (NOT Location."Allow Breakbulk") = False
    - Unresolved incoming values: Location."Allow Breakbulk"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Allow Breakbulk"
- Source: Table7326.txt:600
- Table field references:
  - Location -> Table 14 (Location).Allow Breakbulk [Field 7308, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Allow Breakbulk") = True -> IF (NOT Location."Allow Breakbulk") = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 2: IF (NOT Location."Allow Breakbulk") = False -> IF (NOT Location."Allow Breakbulk") = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 3: IF (NOT Location."Allow Breakbulk") = True -> IF (NOT Location."Allow Breakbulk") = False
    - Unresolved incoming values: Location."Allow Breakbulk"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7326.GetBin

IF condition: (LocationCode = '') OR (BinCode = '')
- Source: Table7326.txt:721
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Location Code" <> LocationCode) OR            (Bin.Code <> BinCode)
- Source: Table7326.txt:724
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((LocationCode = '') OR (BinCode = '')) = False
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7326.GetBinType

IF condition: BinTypeCode = ''
- Source: Table7326.txt:777
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinTypeCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinType.Code <> BinTypeCode
- Source: Table7326.txt:780
- Table field references:
  - BinType -> Table 7303 (Bin Type).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (BinTypeCode = '') = False
    - Unresolved incoming values: BinType.Code, BinTypeCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7326.GetItem

IF condition: ItemNo = ''
- Source: Table7326.txt:698
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> Item."No."
- Source: Table7326.txt:701
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo = '') = False
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(ItemNo)
- Source: Table7326.txt:703
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo = '') = False -> IF (ItemNo <> Item."No.") = True
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7326.GetLocation

IF condition: Location.Code <> LocationCode
- Source: Table7326.txt:688
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode = ''
- Source: Table7326.txt:689
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.Code <> LocationCode) = True
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CheckIncreaseBin

IF condition: "Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]
- Source: Table7354.txt:499
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Code = Location."Adjustment Bin Code"
- Source: Table7354.txt:503
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True
    - Unresolved incoming values: Code, Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Code, Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> ''
- Source: Table7354.txt:506
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: ItemNo
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: ItemNo
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False
    - Unresolved incoming values: ItemNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckWhseClass(ItemNo,IgnoreError)
- Source: Table7354.txt:507
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo, IgnoreError
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo, IgnoreError
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo, IgnoreError
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))
- Source: Table7354.txt:510
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True
    - Unresolved incoming values: Qty
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True
    - Unresolved incoming values: Qty
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True
    - Unresolved incoming values: Qty
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max. Capacity",             Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap."]
- Source: Table7354.txt:511
- Table field references:
  - Location -> Table 14 (Location).Bin Capacity Policy [Field 7309, Option]
- Option member: Bin Capacity Policy::Allow More Than Max. Capacity - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Option member: Bin Capacity Policy::Prohibit More Than Max. Cap. - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledbyPosting
- Source: Table7354.txt:516
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
    - Unresolved incoming values: CalledbyPosting
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)
- Source: Table7354.txt:521
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 517)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 517
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - Incoming path 2: IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 517)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 517
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - Incoming path 3: IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 517)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 517
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Maximum Weight" <> 0) AND (PutawayWeight > AvailableWeight)
- Source: Table7354.txt:527
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - Incoming path 2: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - Incoming path 3: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 18 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 37 | 1 |
| Table 21 — Cust. Ledger Entry | READ | 9 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 28 | 1 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 3 | 0 |
| Table 313 — Inventory Setup | READ | 7 | 0 |
| Table 32 — Item Ledger Entry | READ | 64 | 0 |
| Table 336 — Tracking Specification | READ | 35 | 0 |
| Table 337 — Reservation Entry | READ | 165 | 1 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 36 — Sales Header | READ | 9 | 1 |
| Table 37 — Sales Line | READ | 26 | 1 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 8 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50023 — All_Purpose_Table | READ | 2 | 1 |
| Table 5050 — Contact | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 16 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 2 | 0 |
| Table 5404 — Item Unit of Measure | READ | 19 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 12 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5717 — Item Cross Reference | READ | 3 | 0 |
| Table 5723 — Product Group | READ | 2 | 0 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 4 | 0 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 3 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 23 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 286 | 0 |
| Table 5769 — Warehouse Setup | READ | 15 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 12 | 1 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5790 — Shipping Agent Services | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 5 | 0 |
| Table 5902 — Service Line | READ | 5 | 0 |
| Table 5940 — Service Item | READ | 2 | 0 |
| Table 5965 — Service Contract Header | READ | 8 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 6 | 1 |
| Table 6504 — Serial No. Information | READ | 10 | 0 |
| Table 6505 — Lot No. Information | READ | 10 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 86 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7300 — Zone | READ | 3 | 0 |
| Table 7301 — Warehouse Employee | READ | 33 | 0 |
| Table 7302 — Bin Content | READ | 99 | 0 |
| Table 7303 — Bin Type | READ | 3 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 4 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 39 | 0 |
| Table 7312 — Warehouse Entry | READ | 64 | 1 |
| Table 7316 — Warehouse Receipt Header | READ | 12 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 10 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 5 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 15 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 35 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 87 | 0 |
| Table 7327 — Whse. Worksheet Name | READ | 12 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 17 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 7 | 0 |
| Table 7354 — Bin | READ | 16 | 0 |
| Table 800 — Online Map Setup | READ | 2 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 83 — Item Journal Line | READ | 4 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 900 — Assembly Header | READ | 2 | 0 |
| Table 901 — Assembly Line | READ | 9 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 97 — Comment Line | READ | 9 | 0 |
| Table 99000754 — Work Center | READ | 4 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 14 — Location | REF | 8 | 0 |
| Table 18 — Customer | REF | 5 | 0 |
| Table 210 — Job Journal Line | REF | 2 | 0 |
| Table 27 — Item | REF | 1 | 0 |
| Table 32 — Item Ledger Entry | REF | 3 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 16 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 10 | 0 |
| Table 5401 — Item Variant | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 8 | 0 |
| Table 5407 — Prod. Order Component | REF | 33 | 0 |
| Table 5741 — Transfer Line | REF | 14 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 4 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 9 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 8 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 6 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 4 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 4 | 0 |
| Table 7345 — Registered Invt. Movement Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 6 | 0 |
| Table 900 — Assembly Header | REF | 4 | 0 |
| Table 901 — Assembly Line | REF | 17 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 41 | 0 |
| Table 167 — Job | RELATION | 2 | 1 |
| Table 18 — Customer | RELATION | 9 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 11 | 1 |
| Table 23 — Vendor | RELATION | 4 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 21 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 3 | 0 |
| Table 318 — Tax Area | RELATION | 1 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 5 | 1 |
| Table 349 — Dimension Value | RELATION | 5 | 1 |
| Table 36 — Sales Header | RELATION | 1 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 4 | 0 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5700 — Stockkeeping Unit | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 1 |
| Table 5723 — Product Group | RELATION | 1 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | RELATION | 3 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
| Table 5957 — Service Zone | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 7300 — Zone | RELATION | 12 | 0 |
| Table 7301 — Warehouse Employee | RELATION | 2 | 0 |
| Table 7303 — Bin Type | RELATION | 2 | 0 |
| Table 7304 — Warehouse Class | RELATION | 2 | 0 |
| Table 7305 — Special Equipment | RELATION | 1 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | RELATION | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | RELATION | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | RELATION | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | RELATION | 1 | 0 |
| Table 7328 — Whse. Worksheet Template | RELATION | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | RELATION | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | RELATION | 1 | 0 |
| Table 7333 — Whse. Internal Pick Header | RELATION | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 17 | 0 |
| Table 7600 — Base Calendar | RELATION | 2 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 901 — Assembly Line | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 99000773 — Family | RELATION | 2 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 14 — Location | VAR | 24 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 14 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 27 — Item | VAR | 21 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 3 | 0 |
| Table 32 — Item Ledger Entry | VAR | 21 | 0 |
| Table 336 — Tracking Specification | VAR | 20 | 0 |
| Table 337 — Reservation Entry | VAR | 43 | 0 |
| Table 338 — Entry Summary | VAR | 3 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 8 | 1 |
| Table 37 — Sales Line | VAR | 18 | 0 |
| Table 377 — Object Translation | VAR | 2 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 5 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 50023 — All_Purpose_Table | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 3 | 0 |
| Table 5054 — Contact Business Relation | VAR | 4 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 2 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 6 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 7 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 2 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5717 — Item Cross Reference | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 2 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 4 | 0 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 15 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 58 | 0 |
| Table 5769 — Warehouse Setup | VAR | 3 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 3 | 1 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 4 | 0 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 6 | 0 |
| Table 6504 — Serial No. Information | VAR | 4 | 0 |
| Table 6505 — Lot No. Information | VAR | 4 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 23 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 3 | 0 |
| Table 7301 — Warehouse Employee | VAR | 13 | 0 |
| Table 7302 — Bin Content | VAR | 33 | 0 |
| Table 7303 — Bin Type | VAR | 5 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 2 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 16 | 0 |
| Table 7312 — Warehouse Entry | VAR | 21 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 3 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 7 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 6 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 15 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 34 | 0 |
| Table 7327 — Whse. Worksheet Name | VAR | 5 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 8 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 4 | 0 |
| Table 7354 — Bin | VAR | 8 | 0 |
| Table 800 — Online Map Setup | VAR | 2 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 14 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 900 — Assembly Header | VAR | 2 | 0 |
| Table 901 — Assembly Line | VAR | 8 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 2 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 14 | 1 |
| Table 36 — Sales Header | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 50023 — All_Purpose_Table | WRITE | 1 | 1 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5766 — Warehouse Activity Header | WRITE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | WRITE | 32 | 1 |
| Table 5770 — Warehouse Comment Line | WRITE | 3 | 1 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5965 — Service Contract Header | WRITE | 2 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 16 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 9 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 1 | 1 |
| Table 7326 — Whse. Worksheet Line | WRITE | 3 | 0 |
| Table 7327 — Whse. Worksheet Name | WRITE | 1 | 0 |
| Table 7328 — Whse. Worksheet Template | WRITE | 1 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 2 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 7312.CalcAvailableQty | MODIFIED_STANDARD | Codeunit 7314.CalcInvtAvailQty | STANDARD_UNCHANGED |
| Codeunit 7312.CalcAvailableQty | MODIFIED_STANDARD | Codeunit 7314.CalcReservQtyOnPicksShips | STANDARD_UNCHANGED |
| Codeunit 7312.CreateNewWhseDoc | MODIFIED_STANDARD | Codeunit 7312.CreateWhseDocLine | CHANGED |
| Codeunit 7312.CreateWhseDocLine | CHANGED | Codeunit 6500.CheckWhseItemTrkgSetup | MODIFIED_STANDARD |
| Codeunit 7312.CreateWhseDocument | MODIFIED_STANDARD | Codeunit 7312.CreateWhseDocLine | CHANGED |
| Report 5754.CreateTempLine | CHANGED | Codeunit 6500.UpdateWhseItemTrkgLines | MODIFIED_STANDARD |
| Report 5754.CreateTempLine | CHANGED | Codeunit 7312.CreateTempLine | MODIFIED_STANDARD |
| Report 5754.CreateTempLine | CHANGED | Codeunit 7312.CreateWhseDocument | MODIFIED_STANDARD |
| Report 5754.CreateTempLine | CHANGED | Codeunit 7312.GetActualQtyPickedBase | MODIFIED_STANDARD |
| Report 5754.CreateTempLine | CHANGED | Codeunit 7312.ReturnTempItemTrkgLines | MODIFIED_STANDARD |
| Report 5754.CreateTempLine | CHANGED | Codeunit 7312.SetCalledFromWksh | MODIFIED_STANDARD |
| Report 5754.CreateTempLine | CHANGED | Codeunit 7312.SetTempWhseItemTrkgLine | MODIFIED_STANDARD |
| Report 5754.CreateTempLine | CHANGED | Codeunit 7312.SetWhseWkshLine | MODIFIED_STANDARD |
| Report 5754.CreateTempLine | CHANGED | Table 18.CheckBlockedCustOnDocs | MODIFIED_STANDARD |
| Report 5754.CreateTempLine | CHANGED | Table 5766.SortWhseDoc | MODIFIED_STANDARD |
| Report 5754.CreateTempLine | CHANGED | Table 7326.CalcAvailableQtyBase | MODIFIED_STANDARD |
| Report 5754.CreateTempLine | CHANGED | Table 7326.CalcBaseQty | MODIFIED_STANDARD |
| Report 5754.CreateTempLine | CHANGED | Table 7326.CalcQty | MODIFIED_STANDARD |
| Table 7326.CalcAvailableQtyBase | MODIFIED_STANDARD | Codeunit 7314.CalcInvtAvailQty | STANDARD_UNCHANGED |
| Table 7326.CalcAvailableQtyBase | MODIFIED_STANDARD | Codeunit 7314.CalcQtyAssgndOnWksh | STANDARD_UNCHANGED |
| Table 7326.CalcAvailableQtyBase | MODIFIED_STANDARD | Codeunit 7314.CalcReservQtyOnPicksShips | STANDARD_UNCHANGED |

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

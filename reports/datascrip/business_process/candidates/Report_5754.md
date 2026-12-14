# NAV Business Process: Report 5754

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 5754`
- Maximum call depth: `5`
- Procedures discovered: `153`
- CALL edges: `218`
- Procedures with condition analysis: `153`
- Table metadata loaded: `196`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 153 |
| Call edges | 218 |
| Tables referenced | 195 |
| Unresolved call targets | 0 |
| Table usage DELETE | 16 |
| Table usage DELETEALL | 53 |
| Table usage INSERT | 37 |
| Table usage MODIFY | 54 |
| Table usage MODIFYALL | 15 |
| Table usage READ | 1974 |
| Table usage REF | 241 |
| Table usage RELATION | 249 |
| Table usage VALIDATE | 37 |
| Table usage VAR | 777 |
| Table usage WRITE | 175 |
| Source effect commit | 2 |
| Source effect error | 10 |
| Source effect exit | 137 |
| Source effect message | 2 |
| Source effect object_run | 1 |
| Source effect record_calculation | 32 |
| Source effect record_filter | 305 |
| Source effect record_lookup | 31 |
| Source effect record_validation | 15 |
| Source effect record_write | 48 |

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
| Table 7326 | DELETE | 1 |
| Table 7326 | MODIFY | 1 |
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
| Table 6550 | MODIFY | 1 |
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
| Table 6550 | MODIFY | 2 |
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
| Table 6550 | INSERT | 1 |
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
| Table 6550 | DELETEALL | 1 |
| Table 6550 | INSERT | 1 |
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
| Table 5767 | MODIFY | 10 |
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
| Table 6550 | VALIDATE | 3 |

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
| Table 5766 | INSERT | 1 |
| Table 5766 | VALIDATE | 1 |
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
| Table 5767 | DELETE | 1 |
| Table 5767 | INSERT | 1 |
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
| Table 5767 | MODIFY | 2 |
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
| Table 5767 | MODIFY | 2 |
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

### Codeunit 5775.GetOutboundDocLineQtyOtsdg

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CheckReservation → Codeunit 5775.GetOutboundDocLineQtyOtsdg
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5775.GetSourceDocument

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateWhseDocument → Codeunit 7312.CreateWhseDocLine → Codeunit 5775.GetSourceDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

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

**Source-level effects by branch**

- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:28` — `EXIT(SourceDocument::"S. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:30` — `EXIT(SourceDocument::"S. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:32` — `EXIT(SourceDocument::"S. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:34` — `EXIT(SourceDocument::"S. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:39` — `EXIT(SourceDocument::"P. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:41` — `EXIT(SourceDocument::"P. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:43` — `EXIT(SourceDocument::"P. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:45` — `EXIT(SourceDocument::"P. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:48` — `EXIT(SourceDocument::"Serv. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:50` — `EXIT(SourceDocument::"Prod. Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:52` — `EXIT(SourceDocument::"Assembly Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:54` — `EXIT(SourceDocument::"Assembly Order");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:58` — `EXIT(SourceDocument::"Outb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:60` — `EXIT(SourceDocument::"Inb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:65` — `EXIT(SourceDocument::"Item Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:67` — `EXIT(SourceDocument::"Reclass. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:69` — `EXIT(SourceDocument::"Phys. Invt. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:71` — `EXIT(SourceDocument::"Consumption Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:73` — `EXIT(SourceDocument::"Output Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:76` — `EXIT(SourceDocument::"Job Jnl.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:78` — `ERROR(Text000);`

---

### Codeunit 6500.StrictExpirationPosting

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.PickStrictExpirationPosting → Codeunit 6500.StrictExpirationPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3599` — `Item.GET(ItemNo);`
- **exit** — IF (Item."Item Tracking Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3601` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3602` — `ItemTrackingCode.GET(Item."Item Tracking Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3603` — `EXIT(ItemTrackingCode."Strict Expiration Posting");`

---

### Codeunit 6501.CreateEntrySummaryFEFO

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.CreateEntrySummaryFEFO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6501.FindFirstEntrySummaryFEFO

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.FindFirstEntrySummaryFEFO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:980` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:983` — `EXIT(TRUE);`

---

### Codeunit 6501.FindNextEntrySummaryFEFO

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.FindNextEntrySummaryFEFO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:989-991` — `WITH TempGlobalEntrySummaryFEFO DO BEGIN
        IF NEXT = 0 THEN
          EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:994` — `EXIT(TRUE);`

---

### Codeunit 6501.GetHasExpiredItems

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.GetHasExpiredItems
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1227` — `EXIT(HasExpiredItems);`

---

### Codeunit 6501.GetResultMessageForExpiredItem

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.GetResultMessageForExpiredItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (HasExpiredItems) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1233` — `EXIT(Text012);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1234` — `EXIT('');`

---

### Codeunit 6501.SetSource

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.SetSource
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1271` — `SourceReservationEntry.RESET;`

---

### Codeunit 7302.CheckPutAwayAvailability

- Depth: 3
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Codeunit 7302.CheckPutAwayAvailability
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (ValueToPutAway <= ValueAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:939` — `EXIT;`
- **error** — IF (Prohibit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:941-944` — `ERROR(
          STRSUBSTNO(
            Text004,CheckFieldCaption,ValueToPutAway,ValueAvailable,
            CheckTableCaption,BinCode));`
- **error** — IF (NOT CONFIRM(
           STRSUBSTNO(
             Text004,CheckFieldCaption,ValueToPutAway,ValueAvailable,
             CheckTableCaption,BinCode) + STRSUBSTNO(Text002,CheckTableCaption),FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:951` — `ERROR(Text007);`

---

### Codeunit 7302.GetItemUnitOfMeasure

- Depth: 3
- Call path: Report 5754 → Table 7326.CheckBin → Codeunit 7302.CalcCubageAndWeight → Codeunit 7302.GetItemUnitOfMeasure
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

---

### Codeunit 7312.CalcBreakbulkOutstdQty

- Depth: 3
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Table 7326.CalcAvailWhseQtyBase → Codeunit 7312.CalcBreakbulkOutstdQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 3 |
| Table 7302 | READ | 13 |

**Source-level effects by branch**

- **record_filter** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2802-2803` — `BinContent.SETCURRENTKEY(
            "Location Code","Item No.","Variant Code","Cross-Dock Bin","Qty. per Unit of Measure","Bin Ranking");`
- **record_filter** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2804` — `BinContent.SETRANGE("Location Code","Location Code");`
- **record_filter** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2805` — `BinContent.SETRANGE("Item No.","Item No.");`
- **record_filter** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2806` — `BinContent.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2807` — `BinContent.SETRANGE("Cross-Dock Bin",CrossDock);`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2809-2811` — `REPEAT
            IF NOT TempUOM.GET("Unit of Measure Code") THEN BEGIN
              TempUOM.INIT;`
- **record_write** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2813` — `TempUOM.INSERT;`
- **record_filter** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2819` — `BinContent.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_filter** — IF (FINDSET) THEN → IF (LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2821` — `BinContent.SETRANGE("Lot No. Filter","Lot No.")`
- **record_filter** — IF (FINDSET) THEN → IF (LNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2823` — `BinContent.SETFILTER("Lot No. Filter",'%1|%2',"Lot No.",'');`
- **record_filter** — IF (FINDSET) THEN → IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2825` — `BinContent.SETRANGE("Serial No. Filter","Serial No.")`
- **record_filter** — IF (FINDSET) THEN → IF (SNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2827` — `BinContent.SETFILTER("Serial No. Filter",'%1|%2',"Serial No.",'');`
- **record_calculation** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2832` — `BinContent.CALCFIELDS("Quantity (Base)","Pick Quantity (Base)");`
- **record_filter** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2838` — `WhseActivLine2.SETFILTER("Action Type",'%1|%2',"Action Type"::" ","Action Type"::Take);`
- **record_filter** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2839` — `WhseActivLine2.SETRANGE("Breakbulk No.",0);`
- **record_calculation** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2840` — `WhseActivLine2.CALCSUMS("Qty. Outstanding (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2847` — `EXIT(QtyOnBreakbulk);`

---

### Codeunit 7312.CalcBWPickBin

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcBWPickBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.CalcPickBin

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.CalcQtyResvdNotOnILE

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CheckReservation → Codeunit 7312.CalcQtyResvdNotOnILE
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 32 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2925` — `EXIT(QtyResvdNotOnILE);`

---

### Codeunit 7312.CalcTotalAvailQtyToPick

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.CalcTotalAvailQtyToPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 13 |

**Source-level effects by branch**

- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2126` — `WhseActivLine.RESET;`
- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2127-2129` — `WhseActivLine.SETCURRENTKEY(
          "Item No.","Bin Code","Location Code","Action Type","Variant Code",
          "Unit of Measure Code","Breakbulk No.","Activity Type");`
- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2131` — `WhseActivLine.SETRANGE("Item No.",ItemNo);`
- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2132` — `WhseActivLine.SETRANGE("Bin Code",'');`
- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2133` — `WhseActivLine.SETRANGE("Location Code",LocationCode);`
- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2134` — `WhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Take);`
- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2135` — `WhseActivLine.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN → IF (LotNo <> '') THEN → IF (LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2138` — `WhseActivLine.SETRANGE("Lot No.",LotNo)`
- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN → IF (LotNo <> '') THEN → IF (LNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2140` — `WhseActivLine.SETFILTER("Lot No.",'%1|%2',LotNo,'');`
- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN → IF (SerialNo <> '') THEN → IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2143` — `WhseActivLine.SETRANGE("Serial No.",SerialNo)`
- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN → IF (SerialNo <> '') THEN → IF (SNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2145` — `WhseActivLine.SETFILTER("Serial No.",'%1|%2',SerialNo,'');`
- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2146` — `WhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_filter** — IF (Location."Always Create Pick Line" OR CrossDock) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2147` — `WhseActivLine.SETRANGE("Activity Type",WhseActivLine."Activity Type"::Pick);`
- **record_calculation** — IF (Location."Always Create Pick Line" OR CrossDock) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2148` — `WhseActivLine.CALCSUMS("Qty. Outstanding (Base)");`
- **exit** — IF ((NeededQtyBase <> 0) AND (NeededQtyBase > TotalAvailQtyBase)) THEN → IF (ReleaseNonSpecificReservations(
             LocationCode,ItemNo,VariantCode,LotNo,SerialNo,NeededQtyBase - TotalAvailQtyBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2206` — `EXIT(AvailableAfterReshuffle);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2209` — `EXIT(TotalAvailQtyBase - QtyOnToBinsBase);`

---

### Codeunit 7312.CreateTempActivityLine

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CreateTempActivityLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | MODIFY | 1 |
| Table 5407 | READ | 1 |
| Table 7321 | READ | 1 |
| Table 7334 | READ | 1 |
| Table 901 | READ | 1 |
| Table 7326 | REF | 1 |
| Table 5767 | WRITE | 1 |

**Source-level effects by branch**

- **record_calculation** — IF ((BreakBulkNo = 0) AND ("Action Type" = "Action Type"::Place)) THEN → CASE (WhseSource2) = WhseSource::Shipment (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2540` — `WhseShptLine.CALCFIELDS("Pick Qty.","Pick Qty. (Base)");`
- **record_calculation** — IF ((BreakBulkNo = 0) AND ("Action Type" = "Action Type"::Place)) THEN → CASE (WhseSource2) = WhseSource::"Internal Pick" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2553` — `WhseInternalPickLine.CALCFIELDS("Pick Qty.","Pick Qty. (Base)");`
- **record_calculation** — IF ((BreakBulkNo = 0) AND ("Action Type" = "Action Type"::Place)) THEN → CASE (WhseSource2) = WhseSource::Production (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2566` — `ProdOrderCompLine.CALCFIELDS("Pick Qty.","Pick Qty. (Base)");`
- **record_calculation** — IF ((BreakBulkNo = 0) AND ("Action Type" = "Action Type"::Place)) THEN → CASE (WhseSource2) = WhseSource::Assembly (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2579` — `AssemblyLine.CALCFIELDS("Pick Qty.","Pick Qty. (Base)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2643` — `TempWhseActivLine.MODIFY;`

---

### Codeunit 7312.CreateWhseDocPlaceLine

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateWhseDocument → Codeunit 7312.CreateWhseDocLine → Codeunit 7312.CreateWhseDocPlaceLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 26

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | DELETE | 3 |
| Table 5767 | INSERT | 1 |
| Table 5767 | MODIFY | 1 |
| Table 5767 | READ | 24 |
| Table 5767 | VALIDATE | 2 |
| Table 5767 | WRITE | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1332-1333` — `TempWhseActivLine.SETCURRENTKEY(
        "Whse. Document No.","Whse. Document Type","Activity Type","Whse. Document Line No.","Action Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1334` — `TempWhseActivLine.SETRANGE("Whse. Document No.",TempWhseActivLine2."Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1335` — `TempWhseActivLine.SETRANGE("Whse. Document Type",TempWhseActivLine2."Whse. Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1336` — `TempWhseActivLine.SETRANGE("Activity Type",TempWhseActivLine2."Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1337` — `TempWhseActivLine.SETRANGE("Whse. Document Line No.",TempWhseActivLine2."Whse. Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1338` — `TempWhseActivLine.SETRANGE("Source Subline No.",TempWhseActivLine2."Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1339` — `TempWhseActivLine.SETRANGE("No.",TempWhseActivLine2."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1340` — `TempWhseActivLine.SETRANGE("Action Type",TempWhseActivLine2."Action Type"::Place);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1341` — `TempWhseActivLine.SETFILTER("Line No.",'>%1',TempWhseActivLine2."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1342` — `TempWhseActivLine.SETRANGE("Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1343` — `TempWhseActivLine.SETRANGE("Zone Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1344` — `TempWhseActivLine.SETRANGE("Item No.",TempWhseActivLine2."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1345` — `TempWhseActivLine.SETRANGE("Variant Code",TempWhseActivLine2."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1346` — `TempWhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1347` — `TempWhseActivLine.SETRANGE("Serial No.",TempWhseActivLine2."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1348` — `TempWhseActivLine.SETRANGE("Lot No.",TempWhseActivLine2."Lot No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1372` — `TempWhseActivLine.DELETE;`
- **record_filter** — IF (PickQtyBase > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1375-1376` — `TempWhseActivLine.SETRANGE(
              "Unit of Measure Code",WhseActivLine."Unit of Measure Code");`
- **record_filter** — IF (PickQtyBase > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1377` — `TempWhseActivLine.SETFILTER("Line No.",'>%1',TempWhseActivLine."Line No.");`
- **record_filter** — IF (PickQtyBase > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1378` — `TempWhseActivLine.SETRANGE("No.",TempWhseActivLine2."No.");`
- **record_filter** — IF (PickQtyBase > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1379` — `TempWhseActivLine.SETRANGE("Bin Code",WhseActivLine."Bin Code");`
- **record_validation** — IF (PickQtyBase > 0) THEN → IF (TempWhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1385` — `TempWhseActivLine.VALIDATE(Quantity,TempWhseActivLine.Quantity - PickQty);`
- **record_write** — IF (PickQtyBase > 0) THEN → IF (TempWhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1386` — `TempWhseActivLine.MODIFY;`
- **record_write** — IF (PickQtyBase > 0) THEN → IF (TempWhseActivLine.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1394` — `TempWhseActivLine.DELETE;`
- **record_validation** — IF (WhseActivLine.Quantity > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1404` — `WhseActivLine.VALIDATE(Quantity);`
- **record_write** — IF (WhseActivLine.Quantity > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1414` — `WhseActivLine.INSERT;`

---

### Codeunit 7312.CreateWhseDocTakeLine

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateWhseDocument → Codeunit 7312.CreateWhseDocLine → Codeunit 7312.CreateWhseDocTakeLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 34

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | DELETE | 3 |
| Table 5767 | DELETEALL | 1 |
| Table 5767 | INSERT | 2 |
| Table 5767 | READ | 31 |
| Table 5767 | VALIDATE | 1 |
| Table 5767 | WRITE | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1231-1232` — `TempWhseActivLine.SETCURRENTKEY(
        "Whse. Document No.","Whse. Document Type","Activity Type","Whse. Document Line No.","Action Type");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1233` — `TempWhseActivLine.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1235` — `TempWhseActivLine.SETRANGE("Whse. Document Type",TempWhseActivLine2."Whse. Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1236` — `TempWhseActivLine.SETRANGE("Whse. Document No.",TempWhseActivLine2."Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1237` — `TempWhseActivLine.SETRANGE("Activity Type",TempWhseActivLine2."Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1238` — `TempWhseActivLine.SETRANGE("Whse. Document Line No.",TempWhseActivLine2."Whse. Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1239` — `TempWhseActivLine.SETRANGE("Action Type",TempWhseActivLine2."Action Type"::Take);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1240` — `TempWhseActivLine.SETRANGE("Source Type",TempWhseActivLine2."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1241` — `TempWhseActivLine.SETRANGE("Source Subtype",TempWhseActivLine2."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1242` — `TempWhseActivLine.SETRANGE("Source No.",TempWhseActivLine2."Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1243` — `TempWhseActivLine.SETRANGE("Source Line No.",TempWhseActivLine2."Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1244` — `TempWhseActivLine.SETRANGE("Source Subline No.",TempWhseActivLine2."Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1245` — `TempWhseActivLine.SETRANGE("No.",TempWhseActivLine2."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1246` — `TempWhseActivLine.SETFILTER("Line No.",'>%1',TempWhseActivLine2."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1247` — `TempWhseActivLine.SETRANGE("Bin Code",TempWhseActivLine2."Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1248` — `TempWhseActivLine.SETRANGE("Unit of Measure Code",WhseActivLine."Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1249` — `TempWhseActivLine.SETRANGE("Zone Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1250` — `TempWhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1251` — `TempWhseActivLine.SETRANGE("Serial No.",TempWhseActivLine2."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1252` — `TempWhseActivLine.SETRANGE("Lot No.",TempWhseActivLine2."Lot No.");`
- **record_write** — IF (TempWhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1258` — `TempWhseActivLine.DELETEALL;`
- **record_validation** — IF (TempWhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1259` — `WhseActivLine.VALIDATE(Quantity);`
- **record_filter** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1264` — `TempWhseActivLine.SETRANGE("Line No.");`
- **record_filter** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1265` — `TempWhseActivLine.SETRANGE("Unit of Measure Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1266` — `TempWhseActivLine.SETFILTER("Breakbulk No.",'<>0');`
- **record_write** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1281` — `WhseActivLine2.INSERT;`
- **record_write** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1283` — `TempWhseActivLine.DELETE;`
- **record_filter** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1287` — `TempWhseActivLine.SETRANGE("Action Type",TempWhseActivLine."Action Type"::Place);`
- **record_filter** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1288` — `TempWhseActivLine.SETRANGE("Line No.");`
- **record_filter** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1289` — `TempWhseActivLine.SETRANGE("Unit of Measure Code",WhseActivLine."Unit of Measure Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1290` — `TempWhseActivLine.SETRANGE("Breakbulk No.",TempWhseActivLine."Breakbulk No.");`
- **record_lookup** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1291` — `TempWhseActivLine.FIND('-');`
- **record_write** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1310` — `WhseActivLine2.INSERT;`
- **record_write** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1312` — `TempWhseActivLine.DELETE;`

---

### Codeunit 7312.GetFromBinContentQty

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.GetFromBinContentQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 4 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2482` — `BinContent.GET(LocCode,FromBinCode,ItemNo,Variant,UoMCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2483` — `BinContent.SETRANGE("Lot No. Filter",LotNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2484` — `BinContent.SETRANGE("Serial No. Filter",SerialNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2485` — `BinContent.CALCFIELDS("Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2486` — `EXIT(BinContent."Quantity (Base)");`

---

### Codeunit 7312.GetItem

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CalcAvailableQty → Codeunit 7312.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1633` — `Item.GET(ItemNo);`

---

### Codeunit 7312.InsertTempItemTrkgLine

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.InsertTempItemTrkgLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.InsertTmpActLnFromMovWkshLine

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.InsertTmpActLnFromMovWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |
| Table 7302 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (WhseWkshLine."From Unit of Measure Code" <> WhseWkshLine."Unit of Measure Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:266-267` — `FromBinContent.GET(
          LocationCode,FromBinCode,ItemNo,VariantCode,WhseWkshLine."From Unit of Measure Code");`
- **record_calculation** — IF (WhseWkshLine."From Unit of Measure Code" <> WhseWkshLine."Unit of Measure Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:269` — `FromBinContent.CALCFIELDS("Quantity (Base)","Pick Quantity (Base)","Negative Adjmt. Qty. (Base)");`
- **record_lookup** — IF (WhseWkshLine."From Unit of Measure Code" <> WhseWkshLine."Unit of Measure Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:279` — `FromItemUOM.GET(ItemNo,FromBinContent."Unit of Measure Code");`

---

### Codeunit 7312.ItemTrackedQuantity

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.ItemTrackedQuantity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF ((LotNo = '') AND (SerialNo = '')) THEN → IF (ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1876` — `EXIT(0);`
- **exit** — IF (SerialNo <> '') THEN → IF (ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1882` — `EXIT(0);`
- **exit** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1884` — `EXIT(1);`
- **exit** — IF (LotNo <> '') THEN → IF (ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1891` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1900` — `EXIT("Qty. to Handle (Base)");`

---

### Codeunit 7312.ModifyOtherInfo

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateWhseDocument → Codeunit 7312.CreateWhseDocLine → Codeunit 7312.ModifyOtherInfo
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5770 | DELETEALL | 1 |
| Table 5770 | INSERT | 1 |
| Table 7320 | MODIFY | 1 |
| Table 5770 | READ | 9 |
| Table 7320 | READ | 2 |
| Table 5770 | WRITE | 2 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3036-3038` — `WITH par_WhseActHeader DO
      BEGIN
        lRec_WhseShipmHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3039` — `lRec_WhseShipmHeader.SETRANGE("No.", par_WhseDocNo);`
- **record_write** — IF (lRec_WhseShipmHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3044` — `lRec_WhseShipmHeader.MODIFY;`
- **record_filter** — IF (lRec_WhseShipmHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3078` — `lRec_WhseCommentLine2.RESET;`
- **record_filter** — IF (lRec_WhseShipmHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3079` — `lRec_WhseCommentLine2.SETRANGE("Table Name", lRec_WhseCommentLine2."Table Name"::"Whse. Activity Header");`
- **record_filter** — IF (lRec_WhseShipmHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3080` — `lRec_WhseCommentLine2.SETRANGE(Type, Type);`
- **record_filter** — IF (lRec_WhseShipmHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3081` — `lRec_WhseCommentLine2.SETRANGE("No.", "No.");`
- **record_write** — IF (lRec_WhseShipmHeader.FINDFIRST) THEN → IF (NOT lRec_WhseCommentLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3082` — `lRec_WhseCommentLine2.DELETEALL();`
- **record_filter** — IF (lRec_WhseShipmHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3085` — `lRec_WhseCommentLine.RESET;`
- **record_filter** — IF (lRec_WhseShipmHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3086` — `lRec_WhseCommentLine.SETRANGE("Table Name", lRec_WhseCommentLine."Table Name"::"Whse. Shipment");`
- **record_filter** — IF (lRec_WhseShipmHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3087` — `lRec_WhseCommentLine.SETRANGE(Type, lRec_WhseCommentLine.Type::" ");`
- **record_filter** — IF (lRec_WhseShipmHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3088` — `lRec_WhseCommentLine.SETRANGE("No.", lRec_WhseShipmHeader."No.");`
- **record_write** — IF (lRec_WhseShipmHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:3099` — `lRec_WhseCommentLine2.INSERT;`

---

### Codeunit 7312.SetFiltersOnReservEntry

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CheckReservation → Codeunit 7312.SetFiltersOnReservEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | REF | 1 |

---

### Codeunit 7312.UpdateQuantitiesToPick

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.UpdateQuantitiesToPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7314.CalcLineReservedQtyOnInvt

- Depth: 3
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CalcAvailableQty → Codeunit 7314.CalcLineReservedQtyOnInvt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 20 |
| Table 32 | REF | 1 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:25-27` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:28` — `ReservEntry.SETRANGE("Source ID",SourceNo);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:30` — `ReservEntry.SETRANGE("Source Ref. No.",SourceSubLineNo);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:31` — `ReservEntry.SETRANGE("Source Prod. Order Line",SourceLineNo);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:33` — `ReservEntry.SETRANGE("Source Ref. No.",SourceLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:34` — `ReservEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:35` — `ReservEntry.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:36` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- **record_filter** — IF (ReservEntry."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:38` — `ReservEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — IF (ReservEntry."Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:40` — `ReservEntry.SETRANGE("Lot No.",LotNo);`
- **record_filter** — IF (ReservEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:42-43` — `REPEAT
          ReservEntry2.SETRANGE("Entry No.",ReservEntry."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:44` — `ReservEntry2.SETRANGE(Positive,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:45` — `ReservEntry2.SETRANGE("Source Type",DATABASE::"Item Ledger Entry");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:46-47` — `ReservEntry2.SETRANGE(
            "Reservation Status",ReservEntry2."Reservation Status"::Reservation);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:49` — `ReservEntry2.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:51` — `ReservEntry2.SETRANGE("Lot No.",LotNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:64` — `EXIT(ReservQtyonInvt);`

---

### Codeunit 7314.CalcLineReservQtyOnPicksShips

- Depth: 3
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Codeunit 7314.CalcReservQtyOnPicksShips → Codeunit 7314.CalcLineReservQtyOnPicksShips
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 24

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 16 |
| Table 7321 | READ | 6 |
| Table 5407 | REF | 3 |

**Source-level effects by branch**

- **record_filter** — IF (SourceType <> DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:114` — `WhseShipmentLine.SETCURRENTKEY("Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — IF (SourceType <> DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:115` — `WhseShipmentLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (SourceType <> DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:116` — `WhseShipmentLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — IF (SourceType <> DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:117` — `WhseShipmentLine.SETRANGE("Source No.",SourceID);`
- **record_filter** — IF (SourceType <> DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:118` — `WhseShipmentLine.SETRANGE("Source Line No.",SourceRefNo);`
- **record_calculation** — IF (SourceType <> DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:119` — `WhseShipmentLine.CALCSUMS("Qty. Picked (Base)","Qty. Shipped (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:123` — `WhseActivityLine.SETCURRENTKEY("Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:124` — `WhseActivityLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:125` — `WhseActivityLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:126` — `WhseActivityLine.SETRANGE("Source No.",SourceID);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:129` — `WhseActivityLine.SETRANGE("Source Line No.",SourceProdOrderLine);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:131` — `WhseActivityLine.SETRANGE("Source Line No.",SourceRefNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:133` — `WhseActivityLine.SETFILTER("Action Type",'%1|%2',WhseActivityLine."Action Type"::Take,WhseActivityLine."Action Type"::" ");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:134` — `WhseActivityLine.CALCSUMS("Qty. Outstanding (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:138` — `WarehouseActivityLine.SETCURRENTKEY("Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:139` — `WarehouseActivityLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:140` — `WarehouseActivityLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:141` — `WarehouseActivityLine.SETRANGE("Source No.",SourceID);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:144` — `WarehouseActivityLine.SETRANGE("Source Line No.",SourceProdOrderLine);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:146` — `WarehouseActivityLine.SETRANGE("Source Line No.",SourceRefNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:148` — `WarehouseActivityLine.SETFILTER("Action Type",'%1|%2',WhseActivityLine."Action Type"::Take,WhseActivityLine."Action Type"::" ");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:149` — `WarehouseActivityLine.CALCSUMS("Qty. Outstanding (Base)");`
- **exit** — IF (-ReservedQtyBase > (PickedNotYetShippedQty + OutstandingQtyOnPickLines)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:153` — `EXIT(PickedNotYetShippedQty + OutstandingQtyOnPickLines);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:155` — `EXIT(-ReservedQtyBase)`

---

### Codeunit 7314.CalcQtyAssgndtoPick

- Depth: 3
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Codeunit 7314.CalcInvtAvailQty → Codeunit 7314.CalcQtyAssgndtoPick
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:246` — `EXIT("Qty. Outstanding (Base)");`

---

### Codeunit 7314.CalcQtyOnDedicatedBins

- Depth: 3
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Codeunit 7314.CalcInvtAvailQty → Codeunit 7314.CalcQtyOnDedicatedBins
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7312 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:291-292` — `WhseEntry.SETCURRENTKEY("Item No.","Bin Code","Location Code","Variant Code",
        "Unit of Measure Code","Lot No.","Serial No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:293` — `WhseEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:294` — `WhseEntry.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:295` — `WhseEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:296` — `WhseEntry.SETRANGE(Dedicated,TRUE);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:298` — `WhseEntry.SETRANGE("Lot No.",LotNo);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:300` — `WhseEntry.SETRANGE("Serial No.",SerialNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:301` — `WhseEntry.CALCSUMS(WhseEntry."Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:302` — `EXIT(WhseEntry."Qty. (Base)");`

---

### Codeunit 7314.CalcQtyRcvdNotAvailable

- Depth: 3
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Codeunit 7314.CalcInvtAvailQty → Codeunit 7314.CalcQtyRcvdNotAvailable
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:212` — `EXIT("Qty. (Base)" - "Qty. Put Away (Base)");`

---

### Codeunit 7314.CalcQtyShipped

- Depth: 3
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Codeunit 7314.CalcInvtAvailQty → Codeunit 7314.CalcQtyShipped
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:283` — `EXIT("Qty. Shipped (Base)");`

---

### Table 7302.CalcQtyAvailToPutAway

- Depth: 3
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Table 7302.CalcQtyAvailToPutAway
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:529-531` — `EXIT(
        ROUND("Max. Qty." * "Qty. per Unit of Measure",0.00001) -
        ("Quantity (Base)" + "Put-away Quantity (Base)" - ExcludeQtyBase + "Positive Adjmt. Qty. (Base)"));`

---

### Table 7302.CheckWhseClass

- Depth: 3
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Table 7302.CheckWhseClass
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5723 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (IgnoreError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:703` — `EXIT("Warehouse Class Code" = ProductGroup."Warehouse Class Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:705` — `EXIT(TRUE);`

---

### Table 7302.GetBin

- Depth: 3
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Table 7302.GetBin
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
  - Evidence: `Table7302.txt:739` — `Bin.GET(LocationCode,BinCode);`

---

### Table 7302.GetLocation

- Depth: 3
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Table 7302.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:728` — `Location.GET(LocationCode);`

---

### Table 7303.CreateBinTypeFilter

- Depth: 3
- Call path: Report 5754.CreateTempLine → Table 7326.CalcAvailableQtyBase → Table 7326.CalcAvailWhseQtyBase → Table 7303.CreateBinTypeFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7303 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — CASE (Type) = Type::Receive (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7303.txt:137` — `BinType.SETRANGE(Receive,TRUE);`
- **record_filter** — CASE (Type) = Type::Ship (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7303.txt:139` — `BinType.SETRANGE(Ship,TRUE);`
- **record_filter** — CASE (Type) = Type::"Put-away" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7303.txt:141` — `BinType.SETRANGE("Put Away",TRUE);`
- **record_filter** — CASE (Type) = Type::Pick (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7303.txt:143` — `BinType.SETRANGE(Pick,TRUE);`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7303.txt:155` — `ERROR(Text003,BinType.TABLECAPTION);`

---

### Table 7354.CalcCubageAndWeight

- Depth: 3
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 7354.CheckWhseClass

- Depth: 3
- Call path: Report 5754 → Table 7326.CheckBin → Table 7354.CheckIncreaseBin → Table 7354.CheckWhseClass
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5723 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (IgnoreError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7354.txt:422` — `EXIT("Warehouse Class Code" = ProductGroup."Warehouse Class Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:424` — `EXIT(TRUE);`

---

### Table 7354.GetLocation

- Depth: 3
- Call path: Report 5754 → Table 7326.CheckBin → Table 7354.CheckIncreaseBin → Table 7354.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7354.txt:539` — `Location.GET(LocationCode);`

---

### Codeunit 5775.GetSrcDocLineQtyOutstanding

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CheckReservation → Codeunit 5775.GetOutboundDocLineQtyOtsdg → Codeunit 5775.GetSrcDocLineQtyOutstanding
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 39 | READ | 1 |
| Table 5406 | READ | 1 |
| Table 5407 | READ | 1 |
| Table 5741 | READ | 1 |
| Table 5902 | READ | 1 |
| Table 901 | READ | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 901 | REF | 1 |

---

### Codeunit 6501.InitEntrySummaryFEFO

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.CreateEntrySummaryFEFO → Codeunit 6501.InitEntrySummaryFEFO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6501.SummarizeAdjustmentBinFEFO

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.CreateEntrySummaryFEFO → Codeunit 6501.SummarizeAdjustmentBinFEFO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Location."Adjustment Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:911` — `EXIT;`
- **exit** — IF (ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:921` — `EXIT;`

---

### Codeunit 6501.SummarizeInventoryFEFO

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.CreateEntrySummaryFEFO → Codeunit 6501.SummarizeInventoryFEFO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:891` — `EXIT;`

---

### Codeunit 7312.AssignSpecEquipment

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CreateTempActivityLine → Codeunit 7312.AssignSpecEquipment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — IF ((BinCode <> '') AND
         (Location."Special Equipment" =
          Location."Special Equipment"::"According to Bin")) THEN → IF (Bin."Special Equipment Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1429` — `EXIT(Bin."Special Equipment Code");`
- **exit** — IF ((BinCode <> '') AND
         (Location."Special Equipment" =
          Location."Special Equipment"::"According to Bin")) THEN → IF (SKU."Special Equipment Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1433` — `EXIT(SKU."Special Equipment Code");`
- **exit** — IF ((BinCode <> '') AND
         (Location."Special Equipment" =
          Location."Special Equipment"::"According to Bin")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1436` — `EXIT(Item."Special Equipment Code");`
- **exit** — IF (SKU."Special Equipment Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1440` — `EXIT(SKU."Special Equipment Code");`
- **exit** — IF (Item."Special Equipment Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1444` — `EXIT(Item."Special Equipment Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1447` — `EXIT(Bin."Special Equipment Code");`

---

### Codeunit 7312.CalcMaxQtytoPlace

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CreateTempActivityLine → Codeunit 7312.CalcMaxQtytoPlace
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.CalcQtyAssignedToPick

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.CalcTotalAvailQtyToPick → Codeunit 7312.CalcQtyAssignedToPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1577` — `EXIT("Qty. Outstanding (Base)" + CalcBreakbulkOutstdQty(WhseActivLine,LNRequired,SNRequired));`

---

### Codeunit 7312.CalcQtyOnOutboundBins

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.CalcTotalAvailQtyToPick → Codeunit 7312.CalcQtyOnOutboundBins
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.CalcReservedQtyOnInventory

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.CalcTotalAvailQtyToPick → Codeunit 7312.CalcReservedQtyOnInventory
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2972` — `EXIT("Reserved Qty. on Inventory");`

---

### Codeunit 7312.CreateBreakBulkTempLines

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.InsertTmpActLnFromMovWkshLine → Codeunit 7312.CreateBreakBulkTempLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.FindBreakBulkBin

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin → Codeunit 7312.FindBreakBulkBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 7 |

**Source-level effects by branch**

- **exit** — IF (NOT Location."Always Create Pick Line") THEN → IF (TotalAvailQtyToPickBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:676` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:684` — `FromItemUOM.SETCURRENTKEY("Item No.","Qty. per Unit of Measure");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:685` — `FromItemUOM.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:686` — `FromItemUOM.SETFILTER("Qty. per Unit of Measure",'>=%1',ToQtyPerUOM);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:687` — `FromItemUOM.SETFILTER(Code,'<>%1',ToUOMCode);`
- **exit** — IF (TotalQtytoPickBase <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:715` — `EXIT;`
- **record_lookup** — IF (QtyAvailableBase > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:720` — `FromItemUOM.GET(ItemNo,"Unit of Measure Code");`
- **exit** — IF (TotalQtytoPickBase <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:734` — `EXIT;`

---

### Codeunit 7312.FindBWPickBin

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcBWPickBin → Codeunit 7312.FindBWPickBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.FindPickBin

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin → Codeunit 7312.FindPickBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.FindSmallerUOMBin

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin → Codeunit 7312.FindSmallerUOMBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 7 |

**Source-level effects by branch**

- **exit** — IF (NOT Location."Always Create Pick Line") THEN → IF (TotalAvailQtyToPickBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:764` — `EXIT;`
- **record_lookup** — IF (NOT Location."Always Create Pick Line") THEN → IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:768` — `ItemUOM.GET(ItemNo,UnitofMeasureCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:775` — `ItemUOM.SETCURRENTKEY("Item No.","Qty. per Unit of Measure");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:776` — `ItemUOM.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:777` — `ItemUOM.SETFILTER("Qty. per Unit of Measure",'<%1',QtyPerUnitOfMeasure);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:778` — `ItemUOM.SETFILTER(Code,'<>%1',UnitofMeasureCode);`

---

### Codeunit 7312.GetBin

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CreateTempActivityLine → Codeunit 7312.GetBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 1 |

---

### Codeunit 7312.IsShipZone

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.CalcTotalAvailQtyToPick → Codeunit 7312.IsShipZone
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7300 | READ | 1 |
| Table 7303 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT Zone.GET(LocationCode,ZoneCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2903` — `EXIT(FALSE);`
- **exit** — IF (NOT BinType.GET(Zone."Bin Type Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2905` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2906` — `EXIT(BinType.Ship);`

---

### Codeunit 7312.MovementFromShipZone

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.CalcTotalAvailQtyToPick → Codeunit 7312.MovementFromShipZone
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.ReleaseNonSpecificReservations

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.CalcTotalAvailQtyToPick → Codeunit 7312.ReleaseNonSpecificReservations
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (QtyToRelease <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2461` — `EXIT;`
- **record_calculation** — IF (LNRequired OR SNRequired) THEN → IF (Item."Reserved Qty. on Inventory" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2467` — `Item.CALCFIELDS("Reserved Qty. on Inventory");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2470` — `EXIT(xReservedQty > Item."Reserved Qty. on Inventory");`

---

### Codeunit 7312.TransferItemTrkgFields

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CreateTempActivityLine → Codeunit 7312.TransferItemTrkgFields
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_validation** — IF (WhseItemTrkgExists) THEN → IF (TempWhseItemTrkgLine."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1933` — `TempWhseItemTrkgLine.TESTFIELD("Qty. per Unit of Measure",1);`
- **record_validation** — IF (WhseItemTrkgExists) ELSE → IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1945` — `WhseActivLine2.TESTFIELD("Qty. per Unit of Measure",1);`

---

### Codeunit 7312.UpdateFromQtyToPick

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.UpdateQuantitiesToPick → Codeunit 7312.UpdateFromQtyToPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.UpdateToQtyToPick

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.UpdateQuantitiesToPick → Codeunit 7312.UpdateToQtyToPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.UpdateTotalQtyToPick

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.UpdateQuantitiesToPick → Codeunit 7312.UpdateTotalQtyToPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7314.CalcQtyOnBlockedITOrOnBlockedOutbndBins

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.CalcTotalAvailQtyToPick → Codeunit 7314.CalcQtyOnBlockedITOrOnBlockedOutbndBins
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 27.ItemSKUGet

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CreateTempActivityLine → Table 27.ItemSKUGet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5700 | READ | 1 |

---

### Table 7302.GetItem

- Depth: 4
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Table 7302.CheckWhseClass → Table 7302.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Item."No." = ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:745` — `EXIT;`
- **record_lookup** — IF (ItemNo = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:750` — `Item.GET(ItemNo);`

---

### Table 7302.SetFilterOnUnitOfMeasure

- Depth: 4
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.InsertTmpActLnFromMovWkshLine → Table 7302.SetFilterOnUnitOfMeasure
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

---

### Table 7354.CalcPostedCubageAndWeight

- Depth: 4
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight → Table 7354.CalcPostedCubageAndWeight
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7312 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:299` — `WhseEntry.SETCURRENTKEY("Bin Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:300` — `WhseEntry.SETRANGE("Bin Code",Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:301` — `WhseEntry.SETRANGE("Location Code","Location Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:302` — `WhseEntry.CALCSUMS(Cubage,Weight);`

---

### Table 7354.CalcPutAwayOnWhseActivity

- Depth: 4
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight → Table 7354.CalcPutAwayOnWhseActivity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:311` — `WhseActivLine.SETCURRENTKEY("Bin Code","Location Code","Action Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:312` — `WhseActivLine.SETRANGE("Bin Code",Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:313` — `WhseActivLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:314` — `WhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Place);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:315` — `WhseActivLine.CALCSUMS(Cubage,Weight);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:319` — `WhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Take);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:320` — `WhseActivLine.SETFILTER("Breakbulk No.",'<>0');`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:321` — `WhseActivLine.CALCSUMS(Cubage,Weight);`

---

### Table 7354.CalcPutAwayOnWhseIntPick

- Depth: 4
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight → Table 7354.CalcPutAwayOnWhseIntPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7334 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:366` — `WhseIntPickLine.SETCURRENTKEY("To Bin Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:367` — `WhseIntPickLine.SETRANGE("To Bin Code",Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:368` — `WhseIntPickLine.SETRANGE("Location Code","Location Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:369` — `WhseIntPickLine.CALCSUMS(Cubage,Weight);`

---

### Table 7354.CalcPutAwayOnWhseJnl

- Depth: 4
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight → Table 7354.CalcPutAwayOnWhseJnl
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7311 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:330` — `WhseJnlLine.SETCURRENTKEY("To Bin Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:331` — `WhseJnlLine.SETRANGE("To Bin Code",Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:332` — `WhseJnlLine.SETRANGE("Location Code","Location Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:333` — `WhseJnlLine.CALCSUMS(Cubage,Weight);`

---

### Table 7354.CalcPutAwayOnWhseRcpt

- Depth: 4
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight → Table 7354.CalcPutAwayOnWhseRcpt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7317 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:342` — `WhseRcptLine.SETCURRENTKEY("Bin Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:343` — `WhseRcptLine.SETRANGE("Bin Code",Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:344` — `WhseRcptLine.SETRANGE("Location Code","Location Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:345` — `WhseRcptLine.CALCSUMS(Cubage,Weight);`

---

### Table 7354.CalcPutAwayOnWhseShpt

- Depth: 4
- Call path: Report 5754 → Table 7326.CheckBin → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight → Table 7354.CalcPutAwayOnWhseShpt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:354` — `WhseShptLine.SETCURRENTKEY("Bin Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:355` — `WhseShptLine.SETRANGE("Bin Code",Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:356` — `WhseShptLine.SETRANGE("Location Code","Location Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:357` — `WhseShptLine.CALCSUMS(Cubage,Weight);`

---

### Table 7354.GetItem

- Depth: 4
- Call path: Report 5754 → Table 7326.CheckBin → Table 7354.CheckIncreaseBin → Table 7354.CheckWhseClass → Table 7354.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ItemNo <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7354.txt:377` — `Item.GET(ItemNo);`

---

### Codeunit 6500.ExistingExpirationDate

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CreateTempActivityLine → Codeunit 7312.TransferItemTrkgFields → Codeunit 6500.ExistingExpirationDate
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

### Codeunit 6500.WhseExistingExpirationDate

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.CreateEntrySummaryFEFO → Codeunit 6501.SummarizeAdjustmentBinFEFO → Codeunit 6500.WhseExistingExpirationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Location."Adjustment Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2418` — `EXIT;`
- **exit** — IF (ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2433` — `EXIT;`

---

### Codeunit 6501.CalcReservedToSource

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.CreateEntrySummaryFEFO → Codeunit 6501.SummarizeInventoryFEFO → Codeunit 6501.CalcReservedToSource
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT SourceSet) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1281` — `EXIT(Result);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1291` — `EXIT(Result);`

---

### Codeunit 6501.EntrySummaryFEFOExists

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.CreateEntrySummaryFEFO → Codeunit 6501.SummarizeAdjustmentBinFEFO → Codeunit 6501.EntrySummaryFEFOExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:969` — `EXIT(FINDSET);`

---

### Codeunit 6501.InsertEntrySummaryFEFO

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 6501.CreateEntrySummaryFEFO → Codeunit 6501.SummarizeAdjustmentBinFEFO → Codeunit 6501.InsertEntrySummaryFEFO
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6502.ReleaseForReservation

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.CalcTotalAvailQtyToPick → Codeunit 7312.ReleaseNonSpecificReservations → Codeunit 6502.ReleaseForReservation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6502.txt:565` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 7312.AddToFilterText

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcBWPickBin → Codeunit 7312.FindBWPickBin → Codeunit 7312.AddToFilterText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.BinContentExists

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin → Codeunit 7312.FindBreakBulkBin → Codeunit 7312.BinContentExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:525` — `EXIT(FIND('-'));`

---

### Codeunit 7312.BreakBulkPlacingExists

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin → Codeunit 7312.FindSmallerUOMBin → Codeunit 7312.BreakBulkPlacingExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:534` — `TempBinContent.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:535` — `TempBinContent.DELETEALL;`
- **record_filter** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:577-578` — `REPEAT
            BinContent2.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:579` — `BinContent2.SETRANGE("Unit of Measure Code",UOMCode);`
- **record_filter** — IF (BinContent2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:581` — `BinContent2.SETRANGE("Unit of Measure Code");`
- **record_validation** — IF (BinContent2.ISEMPTY) THEN → IF (BinContent2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:584` — `TempBinContent.VALIDATE("Unit of Measure Code",UOMCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:591` — `EXIT(NOT TempBinContent.ISEMPTY);`

---

### Codeunit 7312.CalcBinAvailQtyFromSmallerUOM

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin → Codeunit 7312.FindSmallerUOMBin → Codeunit 7312.CalcBinAvailQtyFromSmallerUOM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((AvailableQtyBase < 0) OR ((AvailableQtyBase = 0) AND (NOT AllowInitialZero))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:975` — `EXIT;`

---

### Codeunit 7312.CalcBinAvailQtyInBreakbulk

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin → Codeunit 7312.FindBreakBulkBin → Codeunit 7312.CalcBinAvailQtyInBreakbulk
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:923-925` — `WITH TempWhseActivLine2 DO BEGIN
        IF (MaxNoOfSourceDoc > 1) OR (MaxNoOfLines <> 0) THEN
          EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:963` — `EXIT(QtyToPickBase);`

---

### Codeunit 7312.CalcBinAvailQtyToBreakbulk

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin → Codeunit 7312.FindBreakBulkBin → Codeunit 7312.CalcBinAvailQtyToBreakbulk
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (QtyToPickBase <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:885` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:917` — `EXIT(QtyToPickBase);`

---

### Codeunit 7312.CalcBinAvailQtyToPick

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin → Codeunit 7312.FindPickBin → Codeunit 7312.CalcBinAvailQtyToPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.CalcQtyToPickBase

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin → Codeunit 7312.FindPickBin → Codeunit 7312.CalcQtyToPickBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 27

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 11 |
| Table 7311 | READ | 7 |
| Table 7312 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2392-2394` — `WITH BinContent DO BEGIN
        WhseEntry.SETCURRENTKEY(
          "Item No.","Bin Code","Location Code","Variant Code","Unit of Measure Code","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2395` — `WhseEntry.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2396` — `WhseEntry.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2397` — `WhseEntry.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2398` — `WhseEntry.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2399` — `WhseEntry.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2402` — `WhseEntry.CALCSUMS("Qty. (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2404-2406` — `WhseActivLine.SETCURRENTKEY(
          "Item No.","Bin Code","Location Code",
          "Action Type","Variant Code","Unit of Measure Code","Breakbulk No.","Activity Type","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2407` — `WhseActivLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2408` — `WhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Take);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2409` — `WhseActivLine.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2410` — `WhseActivLine.SETRANGE("Item No.","Item No." );`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2411` — `WhseActivLine.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2412` — `WhseActivLine.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2415` — `WhseActivLine.CALCSUMS("Qty. Outstanding (Base)");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2419` — `TempWhseActivLine.CALCSUMS("Qty. Outstanding (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2422` — `TempWhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Place);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2423` — `TempWhseActivLine.CALCSUMS("Qty. Outstanding (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2426` — `TempWhseActivLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2428-2429` — `WhseJrnl.SETCURRENTKEY(
          "Item No.","From Bin Code","Location Code","Entry Type","Variant Code","Unit of Measure Code","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2430` — `WhseJrnl.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2431` — `WhseJrnl.SETRANGE("From Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2432` — `WhseJrnl.SETRANGE("Item No.","Item No." );`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2433` — `WhseJrnl.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2434` — `WhseJrnl.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2437` — `WhseJrnl.CALCSUMS("Qty. (Absolute, Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2439` — `EXIT(WhseEntry."Qty. (Base)" + WhseJrnl."Qty. (Absolute, Base)" + QtyPlaced - QtyTaken);`

---

### Codeunit 7312.CalcResidualPickedQty

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.CalcTotalAvailQtyToPick → Codeunit 7312.CalcQtyOnOutboundBins → Codeunit 7312.CalcResidualPickedQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7312 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2995` — `WhseEntry.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **exit** — IF (NOT WhseEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2997` — `EXIT;`

---

### Codeunit 7312.FilterWhseEntry

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.CalcTotalAvailQtyToPick → Codeunit 7312.CalcQtyOnOutboundBins → Codeunit 7312.FilterWhseEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.GetSKU

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CreateTempActivityLine → Codeunit 7312.AssignSpecEquipment → Codeunit 7312.GetSKU
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ((SKU."Location Code" <> LocationCode) OR
         (SKU."Item No." <> ItemNo) OR
         (SKU."Variant Code" <> VariantCode)) THEN → IF (NOT SKU.GET(LocationCode,ItemNo,VariantCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1644` — `EXIT(FALSE)`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1646` — `EXIT(TRUE);`

---

### Codeunit 7312.SetOutBoundFilter

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempItemTrkgLines → Codeunit 7312.CalcTotalAvailQtyToPick → Codeunit 7312.CalcQtyOnOutboundBins → Codeunit 7312.SetOutBoundFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2300` — `EXIT(Filter);`

---

### Codeunit 7312.UseForPick

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin → Codeunit 7312.FindBreakBulkBin → Codeunit 7312.UseForPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1583-1585` — `WITH FromBinContent DO BEGIN
        IF "Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All] THEN
          EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1588` — `EXIT(BinType.Pick);`

---

### Codeunit 7312.UseForReplenishment

- Depth: 5
- Call path: Report 5754.CreateTempLine → Codeunit 7312.CreateTempLine → Codeunit 7312.CreateTempLine2 → Codeunit 7312.CalcPickBin → Codeunit 7312.FindBreakBulkBin → Codeunit 7312.UseForReplenishment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1594-1596` — `WITH FromBinContent DO BEGIN
        IF "Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All] THEN
          EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:1599` — `EXIT(NOT (BinType.Receive OR BinType.Ship));`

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

### Codeunit 5775.GetOutboundDocLineQtyOtsdg

IF condition: FINDFIRST
- Source: Codeunit5775.txt:110
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5775.GetSourceDocument

CASE condition: SourceType
- Source: Codeunit5775.txt:24
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:26
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:37
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:56
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:63
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.StrictExpirationPosting

IF condition: Item."Item Tracking Code" = ''
- Source: Codeunit6500.txt:3600
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.CreateEntrySummaryFEFO

IF condition: UseExpDates
- Source: Codeunit6501.txt:870
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseExpDates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.FindFirstEntrySummaryFEFO

IF condition: NOT FIND('-')
- Source: Codeunit6501.txt:979
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.GetResultMessageForExpiredItem

IF condition: HasExpiredItems
- Source: Codeunit6501.txt:1232
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasExpiredItems
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckPutAwayAvailability

IF condition: ValueToPutAway <= ValueAvailable
- Source: Codeunit7302.txt:938
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueToPutAway, ValueAvailable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Prohibit
- Source: Codeunit7302.txt:940
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueToPutAway <= ValueAvailable) = True
    - Unresolved incoming values: Prohibit
  - Incoming path 2: IF (ValueToPutAway <= ValueAvailable) = False
    - Unresolved incoming values: Prohibit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(            STRSUBSTNO(              Text004,CheckFieldCaption,ValueToPutAway,ValueAvailable,              CheckTableCaption,BinCode) + STRSUBSTNO(Text002,CheckTableCaption),FALSE)
- Source: Codeunit7302.txt:946
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueToPutAway <= ValueAvailable) = True -> IF (Prohibit) = True
    - Unresolved incoming values: Text004, CheckFieldCaption, ValueToPutAway, ValueAvailable, CheckTableCaption, BinCode, Text002
  - Incoming path 2: IF (ValueToPutAway <= ValueAvailable) = False -> IF (Prohibit) = True
    - Unresolved incoming values: Text004, CheckFieldCaption, ValueToPutAway, ValueAvailable, CheckTableCaption, BinCode, Text002
  - Incoming path 3: IF (ValueToPutAway <= ValueAvailable) = True -> IF (Prohibit) = False
    - Unresolved incoming values: Text004, CheckFieldCaption, ValueToPutAway, ValueAvailable, CheckTableCaption, BinCode, Text002
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetItemUnitOfMeasure

IF condition: (ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)
- Source: Codeunit7302.txt:1045
- Table field references:
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemUnitOfMeasure."Item No.", ItemNo, ItemUnitOfMeasure.Code, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode)
- Source: Codeunit7302.txt:1048
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)) = True
    - Unresolved incoming values: ItemNo, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcBreakbulkOutstdQty

IF condition: FINDSET
- Source: Codeunit7312.txt:2801
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7312.txt:2820
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:2824
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (FINDSET) = True -> IF (LNRequired) = False
    - Unresolved incoming values: SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.FINDSET
- Source: Codeunit7312.txt:2829
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (LNRequired) = True -> IF (SNRequired) = True
    - Unresolved incoming values: BinContent.FINDSET
  - Incoming path 2: IF (FINDSET) = True -> IF (LNRequired) = False -> IF (SNRequired) = True
    - Unresolved incoming values: BinContent.FINDSET
  - Incoming path 3: IF (FINDSET) = True -> IF (LNRequired) = True -> IF (SNRequired) = False
    - Unresolved incoming values: BinContent.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent."Pick Quantity (Base)" > BinContent."Quantity (Base)"
- Source: Codeunit7312.txt:2833
- Table field references:
  - BinContent.Pick Quantity (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (BinContent.FINDSET) = True
    - Unresolved incoming values: BinContent."Pick Quantity (Base)", BinContent."Quantity (Base)"
  - Incoming path 2: IF (FINDSET) = True -> IF (LNRequired) = False -> IF (SNRequired) = True -> IF (BinContent.FINDSET) = True
    - Unresolved incoming values: BinContent."Pick Quantity (Base)", BinContent."Quantity (Base)"
  - Incoming path 3: IF (FINDSET) = True -> IF (LNRequired) = True -> IF (SNRequired) = False -> IF (BinContent.FINDSET) = True
    - Unresolved incoming values: BinContent."Pick Quantity (Base)", BinContent."Quantity (Base)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcBWPickBin

IF condition: (WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order"
- Source: Codeunit7312.txt:347
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Assemble to Order [Field 900, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseSource, WhseShptLine."Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase > 0
- Source: Codeunit7312.txt:353
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 2: IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = False
    - Unresolved incoming values: TotalQtytoPickBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSource2
- Source: Codeunit7312.txt:354
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase > 0
- Source: Codeunit7312.txt:378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF (TotalQtytoPickBase > 0) = True -> CASE WhseSource2 IN (WhseSource::"Pick Worksheet")
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 2: IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF (TotalQtytoPickBase > 0) = True -> CASE WhseSource2 IN (WhseSource::Shipment)
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 3: IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF (TotalQtytoPickBase > 0) = True -> CASE WhseSource2 IN (WhseSource::Production)
    - Unresolved incoming values: TotalQtytoPickBase
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSource2
- Source: Codeunit7312.txt:379
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase > 0
- Source: Codeunit7312.txt:403
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF (TotalQtytoPickBase > 0) = True -> CASE WhseSource2 IN (WhseSource::"Pick Worksheet") -> IF (TotalQtytoPickBase > 0) = True -> CASE WhseSource2 IN (WhseSource::"Pick Worksheet")
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 2: IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF (TotalQtytoPickBase > 0) = True -> CASE WhseSource2 IN (WhseSource::"Pick Worksheet") -> IF (TotalQtytoPickBase > 0) = True -> CASE WhseSource2 IN (WhseSource::Shipment)
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 3: IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF (TotalQtytoPickBase > 0) = True -> CASE WhseSource2 IN (WhseSource::"Pick Worksheet") -> IF (TotalQtytoPickBase > 0) = True -> CASE WhseSource2 IN (WhseSource::Production)
    - Unresolved incoming values: TotalQtytoPickBase
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSource2
- Source: Codeunit7312.txt:404
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcPickBin

IF condition: (TotalQtytoPickBase > 0) AND Location."Allow Breakbulk"
- Source: Codeunit7312.txt:492
- Table field references:
  - Location -> Table 14 (Location).Allow Breakbulk [Field 7308, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalQtytoPickBase, Location."Allow Breakbulk"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase > 0
- Source: Codeunit7312.txt:496
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((TotalQtytoPickBase > 0) AND Location."Allow Breakbulk") = True
    - Unresolved incoming values: TotalQtytoPickBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcQtyResvdNotOnILE

IF condition: ReservEntry.GET(ReservEntryNo,NOT ReservEntryPositive)
- Source: Codeunit7312.txt:2921
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntryNo, ReservEntryPositive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Type" <> DATABASE::"Item Ledger Entry"
- Source: Codeunit7312.txt:2922
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.GET(ReservEntryNo,NOT ReservEntryPositive)) = True
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcTotalAvailQtyToPick

IF condition: LotNo <> ''
- Source: Codeunit7312.txt:2048
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7312.txt:2049
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit7312.txt:2053
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (LNRequired) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = True -> IF (LNRequired) = False
    - Unresolved incoming values: SerialNo
  - Incoming path 3: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:2054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (LNRequired) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (LotNo <> '') = True -> IF (LNRequired) = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinTypeFilter <> ''
- Source: Codeunit7312.txt:2062
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (LNRequired) = True -> IF (SerialNo <> '') = True -> IF (SNRequired) = True
    - BinTypeFilter := GetBinTypeFilter(0) (source line 2061)
  - Incoming path 2: IF (LotNo <> '') = True -> IF (LNRequired) = False -> IF (SerialNo <> '') = True -> IF (SNRequired) = True
    - BinTypeFilter := GetBinTypeFilter(0) (source line 2061)
  - Incoming path 3: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True -> IF (SNRequired) = True
    - BinTypeFilter := GetBinTypeFilter(0) (source line 2061)
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespectLocationBins AND (Location."Receipt Bin Code" <> '')
- Source: Codeunit7312.txt:2063
- Table field references:
  - Location -> Table 14 (Location).Receipt Bin Code [Field 7323, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (LNRequired) = True -> IF (SerialNo <> '') = True -> IF (SNRequired) = True -> IF (BinTypeFilter <> '') = True
    - Unresolved incoming values: RespectLocationBins, Location."Receipt Bin Code"
  - Incoming path 2: IF (LotNo <> '') = True -> IF (LNRequired) = False -> IF (SerialNo <> '') = True -> IF (SNRequired) = True -> IF (BinTypeFilter <> '') = True
    - Unresolved incoming values: RespectLocationBins, Location."Receipt Bin Code"
  - Incoming path 3: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True -> IF (SNRequired) = True -> IF (BinTypeFilter <> '') = True
    - Unresolved incoming values: RespectLocationBins, Location."Receipt Bin Code"
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFromMoveWksh
- Source: Codeunit7312.txt:2079
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (LNRequired) = True -> IF (SerialNo <> '') = True -> IF (SNRequired) = True -> IF (BinTypeFilter <> '') = True -> IF (RespectLocationBins AND (Location."Receipt Bin Code" <> '')) = True
    - Unresolved incoming values: CalledFromMoveWksh
  - Incoming path 2: IF (LotNo <> '') = True -> IF (LNRequired) = False -> IF (SerialNo <> '') = True -> IF (SNRequired) = True -> IF (BinTypeFilter <> '') = True -> IF (RespectLocationBins AND (Location."Receipt Bin Code" <> '')) = True
    - Unresolved incoming values: CalledFromMoveWksh
  - Incoming path 3: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True -> IF (SNRequired) = True -> IF (BinTypeFilter <> '') = True -> IF (RespectLocationBins AND (Location."Receipt Bin Code" <> '')) = True
    - Unresolved incoming values: CalledFromMoveWksh
  - 24 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinTypeFilter <> ''
- Source: Codeunit7312.txt:2081
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LNRequired) = True -> IF (SerialNo <> '') = True -> IF (SNRequired) = True -> IF (BinTypeFilter <> '') = True -> IF (RespectLocationBins AND (Location."Receipt Bin Code" <> '')) = True -> IF (CalledFromMoveWksh) = True
    - BinTypeFilter := GetBinTypeFilter(4) (source line 2080)
  - Incoming path 2: IF (LNRequired) = False -> IF (SerialNo <> '') = True -> IF (SNRequired) = True -> IF (BinTypeFilter <> '') = True -> IF (RespectLocationBins AND (Location."Receipt Bin Code" <> '')) = True -> IF (CalledFromMoveWksh) = True
    - BinTypeFilter := GetBinTypeFilter(4) (source line 2080)
  - Incoming path 3: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True -> IF (SNRequired) = True -> IF (BinTypeFilter <> '') = True -> IF (RespectLocationBins AND (Location."Receipt Bin Code" <> '')) = True -> IF (CalledFromMoveWksh) = True
    - BinTypeFilter := GetBinTypeFilter(4) (source line 2080)
  - 24 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsShipZone(WhseWkshLine."Location Code",WhseWkshLine."To Zone Code")
- Source: Codeunit7312.txt:2094
- Table field references:
  - WhseWkshLine -> Table 7326 (Whse. Worksheet Line).Location Code [Field 10, Code20]
  - WhseWkshLine -> Table 7326 (Whse. Worksheet Line).To Zone Code [Field 15, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SerialNo <> '') = True -> IF (SNRequired) = True -> IF (BinTypeFilter <> '') = True -> IF (RespectLocationBins AND (Location."Receipt Bin Code" <> '')) = True -> IF (CalledFromMoveWksh) = True -> IF (BinTypeFilter <> '') = True
    - Unresolved incoming values: WhseWkshLine."Location Code", WhseWkshLine."To Zone Code"
  - Incoming path 2: IF (SerialNo <> '') = True -> IF (SNRequired) = True -> IF (BinTypeFilter <> '') = True -> IF (RespectLocationBins AND (Location."Receipt Bin Code" <> '')) = True -> IF (CalledFromMoveWksh) = True -> IF (BinTypeFilter <> '') = True
    - Unresolved incoming values: WhseWkshLine."Location Code", WhseWkshLine."To Zone Code"
  - Incoming path 3: IF (SerialNo <> '') = True -> IF (SNRequired) = True -> IF (BinTypeFilter <> '') = True -> IF (RespectLocationBins AND (Location."Receipt Bin Code" <> '')) = True -> IF (CalledFromMoveWksh) = True -> IF (BinTypeFilter <> '') = True
    - Unresolved incoming values: WhseWkshLine."Location Code", WhseWkshLine."To Zone Code"
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReqFEFOPick
- Source: Codeunit7312.txt:2108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> CASE 
    - Unresolved incoming values: ReqFEFOPick
  - Incoming path 2: CASE 
    - Unresolved incoming values: ReqFEFOPick
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReqFEFOPick
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseItemTrkgExists
- Source: Codeunit7312.txt:2112
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> CASE  -> IF (ReqFEFOPick) = True
    - Unresolved incoming values: WhseItemTrkgExists
  - Incoming path 2: CASE  -> IF (ReqFEFOPick) = True
    - Unresolved incoming values: WhseItemTrkgExists
  - Incoming path 3: CASE  -> IF (ReqFEFOPick) = True
    - Unresolved incoming values: WhseItemTrkgExists
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResetWhseItemTrkgExists
- Source: Codeunit7312.txt:2120
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ResetWhseItemTrkgExists
  - Incoming path 2: CASE 
    - Unresolved incoming values: ResetWhseItemTrkgExists
  - Incoming path 3: CASE 
    - Unresolved incoming values: ResetWhseItemTrkgExists
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Always Create Pick Line" OR CrossDock
- Source: Codeunit7312.txt:2125
- Table field references:
  - Location -> Table 14 (Location).Always Create Pick Line [Field 7320, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Location."Always Create Pick Line", CrossDock
  - Incoming path 2: CASE 
    - Unresolved incoming values: Location."Always Create Pick Line", CrossDock
  - Incoming path 3: CASE  -> IF (ResetWhseItemTrkgExists) = True -> CASE 
    - Unresolved incoming values: Location."Always Create Pick Line", CrossDock
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit7312.txt:2136
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Location."Always Create Pick Line" OR CrossDock) = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: CASE  -> IF (Location."Always Create Pick Line" OR CrossDock) = True
    - Unresolved incoming values: LotNo
  - Incoming path 3: CASE  -> IF (ResetWhseItemTrkgExists) = True -> CASE  -> IF (Location."Always Create Pick Line" OR CrossDock) = True
    - Unresolved incoming values: LotNo
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7312.txt:2137
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Location."Always Create Pick Line" OR CrossDock) = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: LNRequired
  - Incoming path 2: CASE  -> IF (Location."Always Create Pick Line" OR CrossDock) = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: LNRequired
  - Incoming path 3: CASE  -> IF (ResetWhseItemTrkgExists) = True -> CASE  -> IF (Location."Always Create Pick Line" OR CrossDock) = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: LNRequired
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit7312.txt:2141
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: SerialNo
  - Incoming path 2: CASE 
    - Unresolved incoming values: SerialNo
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: SerialNo
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:2142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: CASE  -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: CASE  -> CASE  -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SubTotal < 0) OR CalledFromPickWksh OR CalledFromMoveWksh
- Source: Codeunit7312.txt:2156
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - SubTotal := QtyInWhse - QtyOnPickBins - QtyOnPutAwayBins - QtyOnOutboundBins - QtyOnDedicatedBins - QtyBlocked -         QtyOnReceiveBins - ABS(ReservedQtyOnInventory) (source line 2152)
      - Upstream QtyInWhse has no tracked assignment on this path
      - Upstream QtyOnPickBins has no tracked assignment on this path
    - Unresolved incoming values: CalledFromPickWksh, CalledFromMoveWksh
  - Incoming path 2: CASE 
    - SubTotal := QtyInWhse - QtyOnPickBins - QtyOnPutAwayBins - QtyOnOutboundBins - QtyOnDedicatedBins - QtyBlocked -         QtyOnReceiveBins - ABS(ReservedQtyOnInventory) (source line 2152)
      - Upstream QtyInWhse has no tracked assignment on this path
      - Upstream QtyOnPickBins has no tracked assignment on this path
    - Unresolved incoming values: CalledFromPickWksh, CalledFromMoveWksh
  - Incoming path 3: CASE 
    - SubTotal := QtyInWhse - QtyOnPickBins - QtyOnPutAwayBins - QtyOnOutboundBins - QtyOnDedicatedBins - QtyBlocked -         QtyOnReceiveBins - ABS(ReservedQtyOnInventory) (source line 2152)
      - Upstream QtyInWhse has no tracked assignment on this path
      - Upstream QtyOnPickBins has no tracked assignment on this path
    - Unresolved incoming values: CalledFromPickWksh, CalledFromMoveWksh
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SubTotal < 0
- Source: Codeunit7312.txt:2165
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((SubTotal < 0) OR CalledFromPickWksh OR CalledFromMoveWksh) = True
    - Unresolved incoming values: SubTotal
  - Incoming path 2: CASE  -> IF ((SubTotal < 0) OR CalledFromPickWksh OR CalledFromMoveWksh) = True
    - Unresolved incoming values: SubTotal
  - Incoming path 3: CASE  -> IF ((SubTotal < 0) OR CalledFromPickWksh OR CalledFromMoveWksh) = True
    - Unresolved incoming values: SubTotal
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SubTotal) < QtyReservedOnPickShip + LineReservedQty
- Source: Codeunit7312.txt:2166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((SubTotal < 0) OR CalledFromPickWksh OR CalledFromMoveWksh) = True -> IF (SubTotal < 0) = True
    - LineReservedQty := WhseAvailMgt.CalcLineReservedQtyOnInvt(             SourceType,SourceSubType,SourceNo,SourceLineNo,SourceSubLineNo,TRUE,'','',TempWhseActivLine) (source line 2161)
      - Upstream SourceType has no tracked assignment on this path
      - Upstream SourceSubType has no tracked assignment on this path
    - Unresolved incoming values: SubTotal, QtyReservedOnPickShip
  - Incoming path 2: CASE  -> IF ((SubTotal < 0) OR CalledFromPickWksh OR CalledFromMoveWksh) = True -> IF (SubTotal < 0) = True
    - LineReservedQty := WhseAvailMgt.CalcLineReservedQtyOnInvt(             SourceType,SourceSubType,SourceNo,SourceLineNo,SourceSubLineNo,TRUE,'','',TempWhseActivLine) (source line 2161)
      - Upstream SourceType has no tracked assignment on this path
      - Upstream SourceSubType has no tracked assignment on this path
    - Unresolved incoming values: SubTotal, QtyReservedOnPickShip
  - Incoming path 3: CASE  -> IF ((SubTotal < 0) OR CalledFromPickWksh OR CalledFromMoveWksh) = True -> IF (SubTotal < 0) = True
    - LineReservedQty := WhseAvailMgt.CalcLineReservedQtyOnInvt(             SourceType,SourceSubType,SourceNo,SourceLineNo,SourceSubLineNo,TRUE,'','',TempWhseActivLine) (source line 2161)
      - Upstream SourceType has no tracked assignment on this path
      - Upstream SourceSubType has no tracked assignment on this path
    - Unresolved incoming values: SubTotal, QtyReservedOnPickShip
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit7312.txt:2169
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFromWksh
- Source: Codeunit7312.txt:2182
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE TRUE IN (CalledFromMoveWksh)
    - Unresolved incoming values: CalledFromWksh
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NeededQtyBase <> 0) AND (NeededQtyBase > TotalAvailQtyBase)
- Source: Codeunit7312.txt:2197
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: NeededQtyBase, TotalAvailQtyBase
  - Incoming path 2: CASE 
    - Unresolved incoming values: NeededQtyBase, TotalAvailQtyBase
  - Incoming path 3: CASE 
    - Unresolved incoming values: NeededQtyBase, TotalAvailQtyBase
  - 92 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReleaseNonSpecificReservations(              LocationCode,ItemNo,VariantCode,LotNo,SerialNo,NeededQtyBase - TotalAvailQtyBase)
- Source: Codeunit7312.txt:2198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((NeededQtyBase <> 0) AND (NeededQtyBase > TotalAvailQtyBase)) = True
    - Unresolved incoming values: LocationCode, ItemNo, VariantCode, LotNo, SerialNo, NeededQtyBase, TotalAvailQtyBase
  - Incoming path 2: CASE  -> IF ((NeededQtyBase <> 0) AND (NeededQtyBase > TotalAvailQtyBase)) = True
    - Unresolved incoming values: LocationCode, ItemNo, VariantCode, LotNo, SerialNo, NeededQtyBase, TotalAvailQtyBase
  - Incoming path 3: CASE  -> IF ((NeededQtyBase <> 0) AND (NeededQtyBase > TotalAvailQtyBase)) = True
    - Unresolved incoming values: LocationCode, ItemNo, VariantCode, LotNo, SerialNo, NeededQtyBase, TotalAvailQtyBase
  - 92 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CreateTempActivityLine

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7312.txt:2493
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSource
- Source: Codeunit7312.txt:2511
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine."Assemble to Order"
- Source: Codeunit7312.txt:2515
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Assemble to Order [Field 900, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = False -> CASE WhseSource IN (WhseSource::Shipment)
    - Unresolved incoming values: WhseShptLine."Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order"
- Source: Codeunit7312.txt:2529
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Assemble to Order [Field 900, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> CASE WhseSource IN (WhseSource::"Pick Worksheet")
    - Unresolved incoming values: WhseSource, WhseShptLine."Assemble to Order"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> CASE WhseSource IN (WhseSource::Shipment) -> IF (WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: WhseSource, WhseShptLine."Assemble to Order"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> CASE WhseSource IN (WhseSource::Shipment) -> IF (WhseShptLine."Assemble to Order") = False
    - Unresolved incoming values: WhseSource, WhseShptLine."Assemble to Order"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BreakBulkNo = 0) AND ("Action Type" = "Action Type"::Place)
- Source: Codeunit7312.txt:2533
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> CASE WhseSource IN (WhseSource::"Pick Worksheet") -> IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: BreakBulkNo
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> CASE WhseSource IN (WhseSource::Shipment) -> IF (WhseShptLine."Assemble to Order") = True -> IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: BreakBulkNo
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> CASE WhseSource IN (WhseSource::Shipment) -> IF (WhseShptLine."Assemble to Order") = False -> IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: BreakBulkNo
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSource2
- Source: Codeunit7312.txt:2534
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LocationCode <> '') AND (BinCode <> '')
- Source: Codeunit7312.txt:2592
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> CASE WhseSource IN (WhseSource::"Pick Worksheet") -> IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF ((BreakBulkNo = 0) AND ("Action Type" = "Action Type"::Place)) = True -> CASE 
    - Unresolved incoming values: LocationCode, BinCode
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> CASE WhseSource IN (WhseSource::"Pick Worksheet") -> IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF ((BreakBulkNo = 0) AND ("Action Type" = "Action Type"::Place)) = True -> CASE 
    - Unresolved incoming values: LocationCode, BinCode
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> CASE WhseSource IN (WhseSource::"Pick Worksheet") -> IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF ((BreakBulkNo = 0) AND ("Action Type" = "Action Type"::Place)) = True -> CASE 
    - Unresolved incoming values: LocationCode, BinCode
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7312.txt:2596
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseSource IN (WhseSource::"Pick Worksheet") -> IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF ((BreakBulkNo = 0) AND ("Action Type" = "Action Type"::Place)) = True -> CASE  -> IF ((LocationCode <> '') AND (BinCode <> '')) = True -> CASE 
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> CASE 
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (WhseShptLine."Assemble to Order") = True -> IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF ((BreakBulkNo = 0) AND ("Action Type" = "Action Type"::Place)) = True -> CASE  -> IF ((LocationCode <> '') AND (BinCode <> '')) = True -> CASE 
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Special Equipment" <> Location."Special Equipment"::" "
- Source: Codeunit7312.txt:2600
- Table field references:
  - Location -> Table 14 (Location).Special Equipment [Field 7321, Option]
- Option member: Special Equipment:: - unverified; allowed values: [, According to Bin, According to SKU/Item]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF ((BreakBulkNo = 0) AND ("Action Type" = "Action Type"::Place)) = True -> CASE  -> IF ((LocationCode <> '') AND (BinCode <> '')) = True -> CASE  -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Special Equipment"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> CASE  -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Special Equipment"
  - Incoming path 3: IF ((WhseSource = WhseSource::Shipment) AND WhseShptLine."Assemble to Order") = True -> IF ((BreakBulkNo = 0) AND ("Action Type" = "Action Type"::Place)) = True -> CASE  -> IF ((LocationCode <> '') AND (BinCode <> '')) = True -> CASE  -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Special Equipment"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPickBase <> 0
- Source: Codeunit7312.txt:2606
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> CASE 
    - Unresolved incoming values: QtyToPickBase
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> CASE  -> CASE 
    - Unresolved incoming values: QtyToPickBase
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> CASE  -> CASE 
    - Unresolved incoming values: QtyToPickBase
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSource
- Source: Codeunit7312.txt:2612
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shelf No." = ''
- Source: Codeunit7312.txt:2621
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Location."Directed Put-away and Pick") = False -> CASE  -> IF (QtyToPickBase <> 0) = False -> CASE  -> CASE WhseSource IN (WhseSource::Production,WhseSource::Assembly)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseWkshLine."Qty. Outstanding" <> QtyToPick) AND (BreakBulkNo = 0)
- Source: Codeunit7312.txt:2627
- Table field references:
  - WhseWkshLine -> Table 7326 (Whse. Worksheet Line).Qty. Outstanding [Field 19, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Location."Directed Put-away and Pick") = False -> CASE  -> IF (QtyToPickBase <> 0) = False -> CASE  -> CASE WhseSource IN (WhseSource::"Movement Worksheet")
    - Unresolved incoming values: WhseWkshLine."Qty. Outstanding", QtyToPick, BreakBulkNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BreakBulkNo = 0) AND (ActionType <> 2)
- Source: Codeunit7312.txt:2636
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> CASE  -> CASE 
    - Unresolved incoming values: BreakBulkNo, ActionType
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: BreakBulkNo, ActionType
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = False -> CASE  -> CASE  -> IF (QtyToPickBase <> 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: BreakBulkNo, ActionType
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CreateWhseDocPlaceLine

IF condition: TempWhseActivLine.FIND('-')
- Source: Codeunit7312.txt:1350
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (WhseActivLine."Whse. Document Type" IN [                                                           WhseActivLine."Whse. Document Type"::"Internal Pick",                                                           WhseActivLine."Whse. Do…
- Source: Codeunit7312.txt:1366
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
- Option member: Whse. Document Type::Internal Pick - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Option member: Whse. Document Type::Movement Worksheet - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine."Whse. Document Type"
  - Incoming path 2: IF (TempWhseActivLine.FIND('-')) = False
    - Unresolved incoming values: WhseActivLine."Whse. Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PickQtyBase > 0
- Source: Codeunit7312.txt:1373
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseActivLine.FIND('-')) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True
    - Unresolved incoming values: PickQtyBase
  - Incoming path 2: IF (TempWhseActivLine.FIND('-')) = False -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True
    - Unresolved incoming values: PickQtyBase
  - Incoming path 3: IF (TempWhseActivLine.FIND('-')) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = False
    - PickQtyBase := PickQtyBase - WhseActivLine."Qty. (Base)" (source line 1360)
      - Depends on PickQtyBase assigned PickQtyBase - WhseActivLine."Qty. (Base)" at line 1360
      - Upstream WhseActivLine."Qty. (Base)" has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine.FIND('-')
- Source: Codeunit7312.txt:1380
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseActivLine.FIND('-')) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (PickQtyBase > 0) = True
  - Incoming path 2: IF (TempWhseActivLine.FIND('-')) = False -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (PickQtyBase > 0) = True
  - Incoming path 3: IF (TempWhseActivLine.FIND('-')) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = False -> IF (PickQtyBase > 0) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine.DELETE
- Source: Codeunit7312.txt:1398
- Table field references:
  - TempWhseActivLine.DELETE: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseActivLine.FIND('-')) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (PickQtyBase > 0) = False
    - Unresolved incoming values: TempWhseActivLine.DELETE
  - Incoming path 2: IF (TempWhseActivLine.FIND('-')) = False -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (PickQtyBase > 0) = False
    - Unresolved incoming values: TempWhseActivLine.DELETE
  - Incoming path 3: IF (TempWhseActivLine.FIND('-')) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = False -> IF (PickQtyBase > 0) = False
    - Unresolved incoming values: TempWhseActivLine.DELETE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.Quantity > 0
- Source: Codeunit7312.txt:1402
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Quantity [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseActivLine.FIND('-')) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (PickQtyBase > 0) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine.Quantity
  - Incoming path 2: IF (TempWhseActivLine.FIND('-')) = False -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (PickQtyBase > 0) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine.Quantity
  - Incoming path 3: IF (TempWhseActivLine.FIND('-')) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = False -> IF (PickQtyBase > 0) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine.Quantity
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DoNotFillQtytoHandle
- Source: Codeunit7312.txt:1408
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseActivLine.FIND('-')) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (PickQtyBase > 0) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseActivLine.Quantity > 0) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
  - Incoming path 2: IF (TempWhseActivLine.FIND('-')) = False -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = True -> IF (PickQtyBase > 0) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseActivLine.Quantity > 0) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
  - Incoming path 3: IF (TempWhseActivLine.FIND('-')) = True -> IF (NOT (WhseActivLine."Whse. Document Type" IN [                                                      …) = False -> IF (PickQtyBase > 0) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseActivLine.Quantity > 0) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CreateWhseDocTakeLine

IF condition: TempWhseActivLine.FIND('-')
- Source: Codeunit7312.txt:1254
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7312.txt:1263
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseActivLine.FIND('-')) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (TempWhseActivLine.FIND('-')) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine.FIND('-')
- Source: Codeunit7312.txt:1267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseActivLine.FIND('-')) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (TempWhseActivLine.FIND('-')) = False -> IF (Location."Directed Put-away and Pick") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DoNotFillQtytoHandle
- Source: Codeunit7312.txt:1275
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseActivLine.FIND('-')) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (TempWhseActivLine.FIND('-')) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
  - Incoming path 2: IF (TempWhseActivLine.FIND('-')) = False -> IF (Location."Directed Put-away and Pick") = True -> IF (TempWhseActivLine.FIND('-')) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
  - Incoming path 3: IF (TempWhseActivLine.FIND('-')) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (TempWhseActivLine.FIND('-')) = False
    - Unresolved incoming values: DoNotFillQtytoHandle
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DoNotFillQtytoHandle
- Source: Codeunit7312.txt:1299
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseActivLine.FIND('-')) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (DoNotFillQtytoHandle) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
  - Incoming path 2: IF (TempWhseActivLine.FIND('-')) = False -> IF (Location."Directed Put-away and Pick") = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (DoNotFillQtytoHandle) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
  - Incoming path 3: IF (TempWhseActivLine.FIND('-')) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (TempWhseActivLine.FIND('-')) = False -> IF (DoNotFillQtytoHandle) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BreakbulkFilter
- Source: Codeunit7312.txt:1308
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseActivLine.FIND('-')) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (DoNotFillQtytoHandle) = True -> IF (DoNotFillQtytoHandle) = True
    - Unresolved incoming values: BreakbulkFilter
  - Incoming path 2: IF (TempWhseActivLine.FIND('-')) = False -> IF (Location."Directed Put-away and Pick") = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (DoNotFillQtytoHandle) = True -> IF (DoNotFillQtytoHandle) = True
    - Unresolved incoming values: BreakbulkFilter
  - Incoming path 3: IF (TempWhseActivLine.FIND('-')) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (TempWhseActivLine.FIND('-')) = False -> IF (DoNotFillQtytoHandle) = True -> IF (DoNotFillQtytoHandle) = True
    - Unresolved incoming values: BreakbulkFilter
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BreakbulkFilter
- Source: Codeunit7312.txt:1317
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseActivLine.FIND('-')) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (DoNotFillQtytoHandle) = True -> IF (DoNotFillQtytoHandle) = True -> IF (BreakbulkFilter) = True
    - Unresolved incoming values: BreakbulkFilter
  - Incoming path 2: IF (TempWhseActivLine.FIND('-')) = False -> IF (Location."Directed Put-away and Pick") = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (DoNotFillQtytoHandle) = True -> IF (DoNotFillQtytoHandle) = True -> IF (BreakbulkFilter) = True
    - Unresolved incoming values: BreakbulkFilter
  - Incoming path 3: IF (TempWhseActivLine.FIND('-')) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (TempWhseActivLine.FIND('-')) = False -> IF (DoNotFillQtytoHandle) = True -> IF (DoNotFillQtytoHandle) = True -> IF (BreakbulkFilter) = True
    - Unresolved incoming values: BreakbulkFilter
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit7312.txt:1632
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.InsertTmpActLnFromMovWkshLine

IF condition: WhseWkshLine."From Unit of Measure Code" <> WhseWkshLine."Unit of Measure Code"
- Source: Codeunit7312.txt:265
- Table field references:
  - WhseWkshLine -> Table 7326 (Whse. Worksheet Line).From Unit of Measure Code [Field 27, Code10]
  - WhseWkshLine -> Table 7326 (Whse. Worksheet Line).Unit of Measure Code [Field 29, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseWkshLine."From Unit of Measure Code", WhseWkshLine."Unit of Measure Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.ItemTrackedQuantity

IF condition: (LotNo = '') AND (SerialNo = '')
- Source: Codeunit7312.txt:1874
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo, SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISEMPTY
- Source: Codeunit7312.txt:1875
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((LotNo = '') AND (SerialNo = '')) = True
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit7312.txt:1878
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LotNo = '') AND (SerialNo = '')) = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF ((LotNo = '') AND (SerialNo = '')) = True -> IF (ISEMPTY) = False
    - Unresolved incoming values: SerialNo
  - Incoming path 3: IF ((LotNo = '') AND (SerialNo = '')) = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISEMPTY
- Source: Codeunit7312.txt:1881
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LotNo = '') AND (SerialNo = '')) = True -> IF (ISEMPTY) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: IF ((LotNo = '') AND (SerialNo = '')) = True -> IF (ISEMPTY) = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 3: IF ((LotNo = '') AND (SerialNo = '')) = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit7312.txt:1887
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LotNo = '') AND (SerialNo = '')) = True -> IF (ISEMPTY) = True -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF ((LotNo = '') AND (SerialNo = '')) = True -> IF (ISEMPTY) = False -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: LotNo
  - Incoming path 3: IF ((LotNo = '') AND (SerialNo = '')) = False -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: LotNo
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISEMPTY
- Source: Codeunit7312.txt:1890
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LotNo = '') AND (SerialNo = '')) = True -> IF (ISEMPTY) = True -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: IF ((LotNo = '') AND (SerialNo = '')) = True -> IF (ISEMPTY) = False -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 3: IF ((LotNo = '') AND (SerialNo = '')) = False -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit7312.txt:1897
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LotNo = '') AND (SerialNo = '')) = True -> IF (ISEMPTY) = True -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF ((LotNo = '') AND (SerialNo = '')) = True -> IF (ISEMPTY) = False -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: LotNo
  - Incoming path 3: IF ((LotNo = '') AND (SerialNo = '')) = False -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: LotNo
  - 24 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.ModifyOtherInfo

IF condition: lRec_WhseShipmHeader.FINDFIRST
- Source: Codeunit7312.txt:3040
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseShipmHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT lRec_WhseCommentLine2.ISEMPTY
- Source: Codeunit7312.txt:3082
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseShipmHeader.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseCommentLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseCommentLine.FINDSET(FALSE, FALSE)
- Source: Codeunit7312.txt:3089
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseShipmHeader.FINDFIRST) = True -> IF (NOT lRec_WhseCommentLine2.ISEMPTY) = True
  - Incoming path 2: IF (lRec_WhseShipmHeader.FINDFIRST) = True -> IF (NOT lRec_WhseCommentLine2.ISEMPTY) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.SetFiltersOnReservEntry

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: Codeunit7312.txt:2935
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcLineReservedQtyOnInvt

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: Codeunit7314.txt:29
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Serial No." <> ''
- Source: Codeunit7314.txt:37
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservEntry."Serial No."
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: ReservEntry."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Lot No." <> ''
- Source: Codeunit7314.txt:39
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True
    - Unresolved incoming values: ReservEntry."Lot No."
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True
    - Unresolved incoming values: ReservEntry."Lot No."
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False
    - Unresolved incoming values: ReservEntry."Lot No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FIND('-')
- Source: Codeunit7314.txt:41
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit7314.txt:48
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SerialNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit7314.txt:50
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.FIND('-')
- Source: Codeunit7314.txt:52
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HandleResPickAndShipQty
- Source: Codeunit7314.txt:58
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True -> IF (ReservEntry2.FIND('-')) = True
    - Unresolved incoming values: HandleResPickAndShipQty
  - Incoming path 2: IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True -> IF (ReservEntry2.FIND('-')) = True
    - Unresolved incoming values: HandleResPickAndShipQty
  - Incoming path 3: IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True -> IF (ReservEntry2.FIND('-')) = True
    - Unresolved incoming values: HandleResPickAndShipQty
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcLineReservQtyOnPicksShips

IF condition: SourceType <> DATABASE::"Prod. Order Component"
- Source: Codeunit7314.txt:113
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: Codeunit7314.txt:128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType <> DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (SourceType <> DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: SourceType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: Codeunit7314.txt:143
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType <> DATABASE::"Prod. Order Component") = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (SourceType <> DATABASE::"Prod. Order Component") = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 3: IF (SourceType <> DATABASE::"Prod. Order Component") = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: SourceType, DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: -ReservedQtyBase > (PickedNotYetShippedQty + OutstandingQtyOnPickLines)
- Source: Codeunit7314.txt:152
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType <> DATABASE::"Prod. Order Component") = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservedQtyBase, PickedNotYetShippedQty, OutstandingQtyOnPickLines
  - Incoming path 2: IF (SourceType <> DATABASE::"Prod. Order Component") = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservedQtyBase, PickedNotYetShippedQty, OutstandingQtyOnPickLines
  - Incoming path 3: IF (SourceType <> DATABASE::"Prod. Order Component") = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservedQtyBase, PickedNotYetShippedQty, OutstandingQtyOnPickLines
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcQtyAssgndtoPick

IF condition: Location."Bin Mandatory"
- Source: Codeunit7314.txt:231
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Shipment"
- Source: Codeunit7314.txt:238
- Table field references:
  - Location -> Table 14 (Location).Require Shipment [Field 5731, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: Location."Require Shipment"
  - Incoming path 2: IF (Location."Bin Mandatory") = False
    - Unresolved incoming values: Location."Require Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcQtyOnDedicatedBins

IF condition: LotNo <> ''
- Source: Codeunit7314.txt:297
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit7314.txt:299
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.CheckWhseClass

IF condition: ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")
- Source: Table7302.txt:701
- Table field references:
  - Item -> Table 27 (Item).Item Category Code [Field 5702, Code10]
  - Item -> Table 27 (Item).Product Group Code [Field 5704, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Category Code", Item."Product Group Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IgnoreError
- Source: Table7302.txt:702
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 2: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = False
    - Unresolved incoming values: IgnoreError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.GetBin

IF condition: (LocationCode = '') OR (BinCode = '')
- Source: Table7302.txt:733
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Location Code" <> LocationCode) OR            (Bin.Code <> BinCode)
- Source: Table7302.txt:736
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((LocationCode = '') OR (BinCode = '')) = False
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.GetLocation

IF condition: Location.Code <> LocationCode
- Source: Table7302.txt:727
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7303.CreateBinTypeFilter

CASE condition: Type
- Source: Table7303.txt:135
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinType.FIND('-')
- Source: Table7303.txt:145
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Type IN (Type::Receive)
  - Incoming path 2: CASE Type IN (Type::Ship)
  - Incoming path 3: CASE Type IN (Type::"Put-away")
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CalcCubageAndWeight

IF condition: ("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)
- Source: Table7354.txt:272
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledbyPosting
- Source: Table7354.txt:274
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Maximum Cubage" <> 0
- Source: Table7354.txt:281
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
  - Incoming path 2: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Maximum Weight" <> 0
- Source: Table7354.txt:287
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ("Maximum Cubage" <> 0) = True
  - Incoming path 2: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = False -> IF ("Maximum Cubage" <> 0) = True
  - Incoming path 3: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ("Maximum Cubage" <> 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CheckWhseClass

IF condition: ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")
- Source: Table7354.txt:420
- Table field references:
  - Item -> Table 27 (Item).Item Category Code [Field 5702, Code10]
  - Item -> Table 27 (Item).Product Group Code [Field 5704, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Category Code", Item."Product Group Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IgnoreError
- Source: Table7354.txt:421
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 2: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = False
    - Unresolved incoming values: IgnoreError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.GetLocation

IF condition: Location.Code <> LocationCode
- Source: Table7354.txt:538
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5775.GetSrcDocLineQtyOutstanding

CASE condition: SourceType
- Source: Codeunit5775.txt:131
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.GET(SourceSubType,SourceNo,SourceLineNo)
- Source: Codeunit5775.txt:133
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Sales Line")
    - Unresolved incoming values: SourceSubType, SourceNo, SourceLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseLine.GET(SourceSubType,SourceNo,SourceLineNo)
- Source: Codeunit5775.txt:138
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Purchase Line")
    - Unresolved incoming values: SourceSubType, SourceNo, SourceLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferLine.GET(SourceNo,SourceLineNo)
- Source: Codeunit5775.txt:143
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: SourceNo, SourceLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubType
- Source: Codeunit5775.txt:144
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceLine.GET(SourceSubType,SourceNo,SourceLineNo)
- Source: Codeunit5775.txt:159
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Service Line")
    - Unresolved incoming values: SourceSubType, SourceNo, SourceLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderComp.GET(SourceSubType,SourceNo,SourceLineNo,SourceSubLineNo)
- Source: Codeunit5775.txt:164
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Prod. Order Component")
    - Unresolved incoming values: SourceSubType, SourceNo, SourceLineNo, SourceSubLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssemblyLine.GET(SourceSubType,SourceNo,SourceLineNo)
- Source: Codeunit5775.txt:169
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Assembly Line")
    - Unresolved incoming values: SourceSubType, SourceNo, SourceLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderLine.GET(SourceSubType,SourceNo,SourceLineNo)
- Source: Codeunit5775.txt:174
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Prod. Order Line")
    - Unresolved incoming values: SourceSubType, SourceNo, SourceLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.SummarizeAdjustmentBinFEFO

IF condition: Location."Adjustment Bin Code" = ''
- Source: Codeunit6501.txt:910
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISEMPTY
- Source: Codeunit6501.txt:920
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6501.txt:923
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (Location."Adjustment Bin Code" = '') = True -> IF (ISEMPTY) = False
    - Unresolved incoming values: FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT EntriesExist
- Source: Codeunit6501.txt:930
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (ISEMPTY) = True -> IF (FINDSET) = True
    - Unresolved incoming values: EntriesExist
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (ISEMPTY) = True -> IF (FINDSET) = True
    - Unresolved incoming values: EntriesExist
  - Incoming path 3: IF (Location."Adjustment Bin Code" = '') = True -> IF (ISEMPTY) = False -> IF (FINDSET) = True
    - Unresolved incoming values: EntriesExist
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.SummarizeInventoryFEFO

IF condition: HasExpirationDate
- Source: Codeunit6501.txt:885
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasExpirationDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISEMPTY
- Source: Codeunit6501.txt:890
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HasExpirationDate) = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: IF (HasExpirationDate) = False
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Quantity" - ("Reserved Quantity" - CalcReservedToSource("Entry No.")) > 0
- Source: Codeunit6501.txt:896
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HasExpirationDate) = True -> IF (ISEMPTY) = True
  - Incoming path 2: IF (HasExpirationDate) = False -> IF (ISEMPTY) = True
  - Incoming path 3: IF (HasExpirationDate) = True -> IF (ISEMPTY) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT EntrySummaryFEFOExists("Lot No.","Serial No.")
- Source: Codeunit6501.txt:897
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HasExpirationDate) = True -> IF (ISEMPTY) = True -> IF ("Remaining Quantity" - ("Reserved Quantity" - CalcReservedToSource("Entry No.")) > 0) = True
  - Incoming path 2: IF (HasExpirationDate) = False -> IF (ISEMPTY) = True -> IF ("Remaining Quantity" - ("Reserved Quantity" - CalcReservedToSource("Entry No.")) > 0) = True
  - Incoming path 3: IF (HasExpirationDate) = True -> IF (ISEMPTY) = False -> IF ("Remaining Quantity" - ("Reserved Quantity" - CalcReservedToSource("Entry No.")) > 0) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.AssignSpecEquipment

IF condition: (BinCode <> '') AND          (Location."Special Equipment" =           Location."Special Equipment"::"According to Bin")
- Source: Codeunit7312.txt:1423
- Table field references:
  - Location -> Table 14 (Location).Special Equipment [Field 7321, Option]
- Option member: Special Equipment::According to Bin - resolved; allowed values: [, According to Bin, According to SKU/Item]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinCode, Location."Special Equipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Bin."Special Equipment Code" <> ''
- Source: Codeunit7312.txt:1428
- Table field references:
  - Bin -> Table 7354 (Bin).Special Equipment Code [Field 20, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((BinCode <> '') AND          (Location."Special Equipment" =           Location."Special Equipment"…) = True
    - Unresolved incoming values: Bin."Special Equipment Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SKU."Special Equipment Code" <> ''
- Source: Codeunit7312.txt:1432
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Special Equipment Code [Field 7301, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((BinCode <> '') AND          (Location."Special Equipment" =           Location."Special Equipment"…) = True -> IF (Bin."Special Equipment Code" <> '') = True
    - Unresolved incoming values: SKU."Special Equipment Code"
  - Incoming path 2: IF ((BinCode <> '') AND          (Location."Special Equipment" =           Location."Special Equipment"…) = True -> IF (Bin."Special Equipment Code" <> '') = False
    - Unresolved incoming values: SKU."Special Equipment Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SKU."Special Equipment Code" <> ''
- Source: Codeunit7312.txt:1439
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Special Equipment Code [Field 7301, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((BinCode <> '') AND          (Location."Special Equipment" =           Location."Special Equipment"…) = True -> IF (Bin."Special Equipment Code" <> '') = True -> IF (SKU."Special Equipment Code" <> '') = True
    - Unresolved incoming values: SKU."Special Equipment Code"
  - Incoming path 2: IF ((BinCode <> '') AND          (Location."Special Equipment" =           Location."Special Equipment"…) = True -> IF (Bin."Special Equipment Code" <> '') = False -> IF (SKU."Special Equipment Code" <> '') = True
    - Unresolved incoming values: SKU."Special Equipment Code"
  - Incoming path 3: IF ((BinCode <> '') AND          (Location."Special Equipment" =           Location."Special Equipment"…) = True -> IF (Bin."Special Equipment Code" <> '') = True -> IF (SKU."Special Equipment Code" <> '') = False
    - Unresolved incoming values: SKU."Special Equipment Code"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Special Equipment Code" <> ''
- Source: Codeunit7312.txt:1443
- Table field references:
  - Item -> Table 27 (Item).Special Equipment Code [Field 7301, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((BinCode <> '') AND          (Location."Special Equipment" =           Location."Special Equipment"…) = True -> IF (Bin."Special Equipment Code" <> '') = True -> IF (SKU."Special Equipment Code" <> '') = True -> IF (SKU."Special Equipment Code" <> '') = True
    - Unresolved incoming values: Item."Special Equipment Code"
  - Incoming path 2: IF ((BinCode <> '') AND          (Location."Special Equipment" =           Location."Special Equipment"…) = True -> IF (Bin."Special Equipment Code" <> '') = False -> IF (SKU."Special Equipment Code" <> '') = True -> IF (SKU."Special Equipment Code" <> '') = True
    - Unresolved incoming values: Item."Special Equipment Code"
  - Incoming path 3: IF ((BinCode <> '') AND          (Location."Special Equipment" =           Location."Special Equipment"…) = True -> IF (Bin."Special Equipment Code" <> '') = True -> IF (SKU."Special Equipment Code" <> '') = False -> IF (SKU."Special Equipment Code" <> '') = True
    - Unresolved incoming values: Item."Special Equipment Code"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcMaxQtytoPlace

IF condition: FIND('-')
- Source: Codeunit7312.txt:325
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyOutstanding < Quantity + QtytoHandle
- Source: Codeunit7312.txt:327
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: QtyOutstanding, Quantity, QtytoHandle
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtytoHandle < 0
- Source: Codeunit7312.txt:329
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (QtyOutstanding < Quantity + QtytoHandle) = True
    - QtytoHandle := QtyOutstanding - Quantity (source line 328)
      - Upstream QtyOutstanding has no tracked assignment on this path
      - Upstream Quantity has no tracked assignment on this path
  - Incoming path 2: IF (FIND('-')) = True -> IF (QtyOutstanding < Quantity + QtytoHandle) = False
    - Unresolved incoming values: QtytoHandle
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyOutstandingBase < "Qty. (Base)" + QtytoHandleBase
- Source: Codeunit7312.txt:332
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (QtyOutstanding < Quantity + QtytoHandle) = True -> IF (QtytoHandle < 0) = True
    - Unresolved incoming values: QtyOutstandingBase, QtytoHandleBase
  - Incoming path 2: IF (FIND('-')) = True -> IF (QtyOutstanding < Quantity + QtytoHandle) = False -> IF (QtytoHandle < 0) = True
    - Unresolved incoming values: QtyOutstandingBase, QtytoHandleBase
  - Incoming path 3: IF (FIND('-')) = True -> IF (QtyOutstanding < Quantity + QtytoHandle) = True -> IF (QtytoHandle < 0) = False
    - Unresolved incoming values: QtyOutstandingBase, QtytoHandleBase
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtytoHandleBase < 0
- Source: Codeunit7312.txt:334
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (QtyOutstanding < Quantity + QtytoHandle) = True -> IF (QtytoHandle < 0) = True -> IF (QtyOutstandingBase < "Qty. (Base)" + QtytoHandleBase) = True
    - QtytoHandleBase := QtyOutstandingBase - "Qty. (Base)" (source line 333)
      - Upstream QtyOutstandingBase has no tracked assignment on this path
  - Incoming path 2: IF (FIND('-')) = True -> IF (QtyOutstanding < Quantity + QtytoHandle) = False -> IF (QtytoHandle < 0) = True -> IF (QtyOutstandingBase < "Qty. (Base)" + QtytoHandleBase) = True
    - QtytoHandleBase := QtyOutstandingBase - "Qty. (Base)" (source line 333)
      - Upstream QtyOutstandingBase has no tracked assignment on this path
  - Incoming path 3: IF (FIND('-')) = True -> IF (QtyOutstanding < Quantity + QtytoHandle) = True -> IF (QtytoHandle < 0) = False -> IF (QtyOutstandingBase < "Qty. (Base)" + QtytoHandleBase) = True
    - QtytoHandleBase := QtyOutstandingBase - "Qty. (Base)" (source line 333)
      - Upstream QtyOutstandingBase has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcQtyAssignedToPick

IF condition: LotNo <> ''
- Source: Codeunit7312.txt:1565
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7312.txt:1566
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit7312.txt:1570
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (LNRequired) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = True -> IF (LNRequired) = False
    - Unresolved incoming values: SerialNo
  - Incoming path 3: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:1571
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (LNRequired) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (LotNo <> '') = True -> IF (LNRequired) = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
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

### Codeunit 7312.CalcReservedQtyOnInventory

IF condition: LotNo <> ''
- Source: Codeunit7312.txt:2957
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7312.txt:2958
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit7312.txt:2964
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (LNRequired) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = True -> IF (LNRequired) = False
    - Unresolved incoming values: SerialNo
  - Incoming path 3: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:2965
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (LNRequired) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (LotNo <> '') = True -> IF (LNRequired) = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CreateBreakBulkTempLines

IF condition: FromUOMCode <> ToUOMCode
- Source: Codeunit7312.txt:1016
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromUOMCode, ToUOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromQtyToPickBase = ToQtyToPickBase
- Source: Codeunit7312.txt:1020
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromUOMCode <> ToUOMCode) = True
    - Unresolved incoming values: FromQtyToPickBase, ToQtyToPickBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.FindBreakBulkBin

IF condition: TotalAvailQtyToPickBase < 0
- Source: Codeunit7312.txt:671
- Assignment provenance: path_specific; symbolic only, not evaluated
    - TotalAvailQtyToPickBase := CalcTotalAvailQtyToPick(           LocationCode,ItemNo,VariantCode,TempWhseItemTrkgLine."Lot No.",TempWhseItemTrkgLine."Serial No.",           SourceType,SourceSubType,SourceNo,SourceLineNo,SourceSubLineNo,0,FALSE) (source line 666)
      - Upstream LocationCode has no tracked assignment on this path
      - Upstream ItemNo has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Always Create Pick Line"
- Source: Codeunit7312.txt:674
- Table field references:
  - Location -> Table 14 (Location).Always Create Pick Line [Field 7320, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True
    - Unresolved incoming values: Location."Always Create Pick Line"
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False
    - Unresolved incoming values: Location."Always Create Pick Line"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAvailQtyToPickBase = 0
- Source: Codeunit7312.txt:675
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True
    - TotalAvailQtyToPickBase := 0 (source line 672)
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (NOT Location."Always Create Pick Line") = True
    - TotalAvailQtyToPickBase := CalcTotalAvailQtyToPick(           LocationCode,ItemNo,VariantCode,TempWhseItemTrkgLine."Lot No.",TempWhseItemTrkgLine."Serial No.",           SourceType,SourceSubType,SourceNo,SourceLineNo,SourceSubLineNo,0,FALSE) (source line 666)
      - Upstream LocationCode has no tracked assignment on this path
      - Upstream ItemNo has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAvailQtyToPickBase < TotalQtytoPickBase
- Source: Codeunit7312.txt:678
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True
    - TotalAvailQtyToPickBase := 0 (source line 672)
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True
    - TotalAvailQtyToPickBase := CalcTotalAvailQtyToPick(           LocationCode,ItemNo,VariantCode,TempWhseItemTrkgLine."Lot No.",TempWhseItemTrkgLine."Serial No.",           SourceType,SourceSubType,SourceNo,SourceLineNo,SourceSubLineNo,0,FALSE) (source line 666)
      - Upstream LocationCode has no tracked assignment on this path
      - Upstream ItemNo has no tracked assignment on this path
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 3: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = False
    - TotalAvailQtyToPickBase := 0 (source line 672)
    - Unresolved incoming values: TotalQtytoPickBase
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromItemUOM.FIND('-')
- Source: Codeunit7312.txt:688
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True
  - Incoming path 3: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = False -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailableBase > 0
- Source: Codeunit7312.txt:701
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (FromItemUOM.FIND('-')) = True
    - Unresolved incoming values: QtyAvailableBase
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (FromItemUOM.FIND('-')) = True
    - Unresolved incoming values: QtyAvailableBase
  - Incoming path 3: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = False -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (FromItemUOM.FIND('-')) = True
    - Unresolved incoming values: QtyAvailableBase
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase <= 0
- Source: Codeunit7312.txt:714
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (FromItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (FromItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 3: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = False -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (FromItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True
    - Unresolved incoming values: TotalQtytoPickBase
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailableBase > 0
- Source: Codeunit7312.txt:719
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (FromItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase <= 0) = True
    - QtyAvailableBase := CalcBinAvailQtyToBreakbulk(TempWhseActivLine2,FromBinContent) (source line 718)
      - Upstream TempWhseActivLine2 has no tracked assignment on this path
      - Upstream FromBinContent has no tracked assignment on this path
  - Incoming path 2: IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (FromItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase <= 0) = True
    - QtyAvailableBase := CalcBinAvailQtyToBreakbulk(TempWhseActivLine2,FromBinContent) (source line 718)
      - Upstream TempWhseActivLine2 has no tracked assignment on this path
      - Upstream FromBinContent has no tracked assignment on this path
  - Incoming path 3: IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = False -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (FromItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase <= 0) = True
    - QtyAvailableBase := CalcBinAvailQtyToBreakbulk(TempWhseActivLine2,FromBinContent) (source line 718)
      - Upstream TempWhseActivLine2 has no tracked assignment on this path
      - Upstream FromBinContent has no tracked assignment on this path
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase <= 0
- Source: Codeunit7312.txt:733
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 2: CASE 
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 3: CASE 
    - Unresolved incoming values: TotalQtytoPickBase
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.FindBWPickBin

IF condition: Location."Require Pick" AND (Location."Shipment Bin Code" <> '')
- Source: Codeunit7312.txt:448
- Table field references:
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
  - Location -> Table 14 (Location).Shipment Bin Code [Field 7325, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Require Pick", Location."Shipment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')
- Source: Codeunit7312.txt:450
- Table field references:
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
  - Location -> Table 14 (Location).Receipt Bin Code [Field 7323, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = True
    - Unresolved incoming values: Location."Require Put-away", Location."Receipt Bin Code"
  - Incoming path 2: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = False
    - Unresolved incoming values: Location."Require Put-away", Location."Receipt Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToBinCode <> ''
- Source: Codeunit7312.txt:452
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = True -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = True
    - Unresolved incoming values: ToBinCode
  - Incoming path 2: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = False -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = True
    - Unresolved incoming values: ToBinCode
  - Incoming path 3: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = True -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = False
    - Unresolved incoming values: ToBinCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinCodeFilterText <> ''
- Source: Codeunit7312.txt:454
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = True -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = True -> IF (ToBinCode <> '') = True
    - Unresolved incoming values: BinCodeFilterText
  - Incoming path 2: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = False -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = True -> IF (ToBinCode <> '') = True
    - Unresolved incoming values: BinCodeFilterText
  - Incoming path 3: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = True -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = False -> IF (ToBinCode <> '') = True
    - Unresolved incoming values: BinCodeFilterText
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgExists
- Source: Codeunit7312.txt:456
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = True -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = True -> IF (ToBinCode <> '') = True -> IF (BinCodeFilterText <> '') = True
    - Unresolved incoming values: WhseItemTrkgExists
  - Incoming path 2: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = False -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = True -> IF (ToBinCode <> '') = True -> IF (BinCodeFilterText <> '') = True
    - Unresolved incoming values: WhseItemTrkgExists
  - Incoming path 3: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = True -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = False -> IF (ToBinCode <> '') = True -> IF (BinCodeFilterText <> '') = True
    - Unresolved incoming values: WhseItemTrkgExists
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit7312.txt:460
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = True -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = True -> IF (ToBinCode <> '') = True -> IF (BinCodeFilterText <> '') = True -> IF (WhseItemTrkgExists) = True
  - Incoming path 2: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = False -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = True -> IF (ToBinCode <> '') = True -> IF (BinCodeFilterText <> '') = True -> IF (WhseItemTrkgExists) = True
  - Incoming path 3: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = True -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = False -> IF (ToBinCode <> '') = True -> IF (BinCodeFilterText <> '') = True -> IF (WhseItemTrkgExists) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailableBase > 0
- Source: Codeunit7312.txt:466
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = True -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = True -> IF (ToBinCode <> '') = True -> IF (BinCodeFilterText <> '') = True -> IF (WhseItemTrkgExists) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: QtyAvailableBase
  - Incoming path 2: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = False -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = True -> IF (ToBinCode <> '') = True -> IF (BinCodeFilterText <> '') = True -> IF (WhseItemTrkgExists) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: QtyAvailableBase
  - Incoming path 3: IF (Location."Require Pick" AND (Location."Shipment Bin Code" <> '')) = True -> IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = False -> IF (ToBinCode <> '') = True -> IF (BinCodeFilterText <> '') = True -> IF (WhseItemTrkgExists) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: QtyAvailableBase
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:467
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = True -> IF (ToBinCode <> '') = True -> IF (BinCodeFilterText <> '') = True -> IF (WhseItemTrkgExists) = True -> IF (FIND('-')) = True -> IF (QtyAvailableBase > 0) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = True -> IF (ToBinCode <> '') = True -> IF (BinCodeFilterText <> '') = True -> IF (WhseItemTrkgExists) = True -> IF (FIND('-')) = True -> IF (QtyAvailableBase > 0) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF (Location."Require Put-away" AND (Location."Receipt Bin Code" <> '')) = False -> IF (ToBinCode <> '') = True -> IF (BinCodeFilterText <> '') = True -> IF (WhseItemTrkgExists) = True -> IF (FIND('-')) = True -> IF (QtyAvailableBase > 0) = True
    - Unresolved incoming values: SNRequired
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.FindPickBin

IF condition: TotalAvailQtyToPickBase < 0
- Source: Codeunit7312.txt:614
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalAvailQtyToPickBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAvailQtyToPickBase < AvailableQtyBase
- Source: Codeunit7312.txt:623
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True
    - Unresolved incoming values: TotalAvailQtyToPickBase, AvailableQtyBase
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False
    - Unresolved incoming values: TotalAvailQtyToPickBase, AvailableQtyBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase < AvailableQtyBase
- Source: Codeunit7312.txt:626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (TotalAvailQtyToPickBase < AvailableQtyBase) = True
    - AvailableQtyBase := TotalAvailQtyToPickBase (source line 624)
      - Upstream TotalAvailQtyToPickBase has no tracked assignment on this path
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (TotalAvailQtyToPickBase < AvailableQtyBase) = True
    - AvailableQtyBase := TotalAvailQtyToPickBase (source line 624)
      - Upstream TotalAvailQtyToPickBase has no tracked assignment on this path
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 3: IF (TotalAvailQtyToPickBase < 0) = True -> IF (TotalAvailQtyToPickBase < AvailableQtyBase) = False
    - Unresolved incoming values: TotalQtytoPickBase, AvailableQtyBase
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailableQtyBase > 0
- Source: Codeunit7312.txt:629
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (TotalAvailQtyToPickBase < AvailableQtyBase) = True -> IF (TotalQtytoPickBase < AvailableQtyBase) = True
    - AvailableQtyBase := TotalQtytoPickBase (source line 627)
      - Upstream TotalQtytoPickBase has no tracked assignment on this path
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (TotalAvailQtyToPickBase < AvailableQtyBase) = True -> IF (TotalQtytoPickBase < AvailableQtyBase) = True
    - AvailableQtyBase := TotalQtytoPickBase (source line 627)
      - Upstream TotalQtytoPickBase has no tracked assignment on this path
  - Incoming path 3: IF (TotalAvailQtyToPickBase < 0) = True -> IF (TotalAvailQtyToPickBase < AvailableQtyBase) = False -> IF (TotalQtytoPickBase < AvailableQtyBase) = True
    - AvailableQtyBase := TotalQtytoPickBase (source line 627)
      - Upstream TotalQtytoPickBase has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailableQtyBase > ToQtyToPickBase
- Source: Codeunit7312.txt:631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (TotalAvailQtyToPickBase < AvailableQtyBase) = True -> IF (TotalQtytoPickBase < AvailableQtyBase) = True -> IF (AvailableQtyBase > 0) = True
    - ToQtyToPickBase := CalcQtyToPickBase(FromBinContent) (source line 630)
      - Upstream FromBinContent has no tracked assignment on this path
    - Unresolved incoming values: AvailableQtyBase
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (TotalAvailQtyToPickBase < AvailableQtyBase) = True -> IF (TotalQtytoPickBase < AvailableQtyBase) = True -> IF (AvailableQtyBase > 0) = True
    - ToQtyToPickBase := CalcQtyToPickBase(FromBinContent) (source line 630)
      - Upstream FromBinContent has no tracked assignment on this path
    - Unresolved incoming values: AvailableQtyBase
  - Incoming path 3: IF (TotalAvailQtyToPickBase < 0) = True -> IF (TotalAvailQtyToPickBase < AvailableQtyBase) = False -> IF (TotalQtytoPickBase < AvailableQtyBase) = True -> IF (AvailableQtyBase > 0) = True
    - ToQtyToPickBase := CalcQtyToPickBase(FromBinContent) (source line 630)
      - Upstream FromBinContent has no tracked assignment on this path
    - Unresolved incoming values: AvailableQtyBase
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.FindSmallerUOMBin

IF condition: TotalAvailQtyToPickBase < 0
- Source: Codeunit7312.txt:759
- Assignment provenance: path_specific; symbolic only, not evaluated
    - TotalAvailQtyToPickBase := CalcTotalAvailQtyToPick(           LocationCode,ItemNo,VariantCode,           TempWhseItemTrkgLine."Lot No.",TempWhseItemTrkgLine."Serial No.",           SourceType,SourceSubType,SourceNo,SourceLineNo,SourceSubLineNo,0,FALSE) (source line 753)
      - Upstream LocationCode has no tracked assignment on this path
      - Upstream ItemNo has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Always Create Pick Line"
- Source: Codeunit7312.txt:762
- Table field references:
  - Location -> Table 14 (Location).Always Create Pick Line [Field 7320, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True
    - Unresolved incoming values: Location."Always Create Pick Line"
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False
    - Unresolved incoming values: Location."Always Create Pick Line"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAvailQtyToPickBase = 0
- Source: Codeunit7312.txt:763
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True
    - TotalAvailQtyToPickBase := 0 (source line 760)
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (NOT Location."Always Create Pick Line") = True
    - TotalAvailQtyToPickBase := CalcTotalAvailQtyToPick(           LocationCode,ItemNo,VariantCode,           TempWhseItemTrkgLine."Lot No.",TempWhseItemTrkgLine."Serial No.",           SourceType,SourceSubType,SourceNo,SourceLineNo,SourceSubLineNo,0,FALSE) (source line 753)
      - Upstream LocationCode has no tracked assignment on this path
      - Upstream ItemNo has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAvailQtyToPickBase < TotalQtytoPickBase
- Source: Codeunit7312.txt:766
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True
    - TotalAvailQtyToPickBase := 0 (source line 760)
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True
    - TotalAvailQtyToPickBase := CalcTotalAvailQtyToPick(           LocationCode,ItemNo,VariantCode,           TempWhseItemTrkgLine."Lot No.",TempWhseItemTrkgLine."Serial No.",           SourceType,SourceSubType,SourceNo,SourceLineNo,SourceSubLineNo,0,FALSE) (source line 753)
      - Upstream LocationCode has no tracked assignment on this path
      - Upstream ItemNo has no tracked assignment on this path
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 3: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = False
    - TotalAvailQtyToPickBase := 0 (source line 760)
    - Unresolved incoming values: TotalQtytoPickBase
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemUOM.FIND('-')
- Source: Codeunit7312.txt:780
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True
  - Incoming path 3: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = False -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailableBase > 0
- Source: Codeunit7312.txt:790
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (ItemUOM.FIND('-')) = True
    - Unresolved incoming values: QtyAvailableBase
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (ItemUOM.FIND('-')) = True
    - Unresolved incoming values: QtyAvailableBase
  - Incoming path 3: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = False -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (ItemUOM.FIND('-')) = True
    - Unresolved incoming values: QtyAvailableBase
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtytoPickBase > 0
- Source: Codeunit7312.txt:808
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (ItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 2: IF (TotalAvailQtyToPickBase < 0) = False -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (ItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True
    - Unresolved incoming values: TotalQtytoPickBase
  - Incoming path 3: IF (TotalAvailQtyToPickBase < 0) = True -> IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = False -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (ItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True
    - Unresolved incoming values: TotalQtytoPickBase
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BreakBulkPlacingExists(TempFromBinContent,ItemNo,LocationCode,ItemUOM.Code,VariantCode,CrossDock,LNRequired,SNRequired)
- Source: Codeunit7312.txt:809
- Table field references:
  - ItemUOM -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (ItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > 0) = True
    - Unresolved incoming values: TempFromBinContent, ItemNo, LocationCode, ItemUOM.Code, VariantCode, CrossDock, LNRequired, SNRequired
  - Incoming path 2: IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (ItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > 0) = True
    - Unresolved incoming values: TempFromBinContent, ItemNo, LocationCode, ItemUOM.Code, VariantCode, CrossDock, LNRequired, SNRequired
  - Incoming path 3: IF (NOT Location."Always Create Pick Line") = True -> IF (TotalAvailQtyToPickBase = 0) = False -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (ItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > 0) = True
    - Unresolved incoming values: TempFromBinContent, ItemNo, LocationCode, ItemUOM.Code, VariantCode, CrossDock, LNRequired, SNRequired
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailableBase > 0
- Source: Codeunit7312.txt:817
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (ItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > 0) = True -> IF (BreakBulkPlacingExists(TempFromBinContent,ItemNo,LocationCode,ItemUOM.Code,VariantCode,CrossDock,LN…) = True
    - Unresolved incoming values: QtyAvailableBase
  - Incoming path 2: IF (TotalAvailQtyToPickBase = 0) = True -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (ItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > 0) = True -> IF (BreakBulkPlacingExists(TempFromBinContent,ItemNo,LocationCode,ItemUOM.Code,VariantCode,CrossDock,LN…) = True
    - Unresolved incoming values: QtyAvailableBase
  - Incoming path 3: IF (TotalAvailQtyToPickBase = 0) = False -> IF (TotalAvailQtyToPickBase < TotalQtytoPickBase) = True -> IF (ItemUOM.FIND('-')) = True -> IF (QtyAvailableBase > 0) = True -> IF (TotalQtytoPickBase > 0) = True -> IF (BreakBulkPlacingExists(TempFromBinContent,ItemNo,LocationCode,ItemUOM.Code,VariantCode,CrossDock,LN…) = True
    - Unresolved incoming values: QtyAvailableBase
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.GetBin

IF condition: (Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)
- Source: Codeunit7312.txt:1623
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Bin.GET(LocationCode,BinCode)
- Source: Codeunit7312.txt:1626
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = True
    - Unresolved incoming values: LocationCode, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.IsShipZone

IF condition: NOT Zone.GET(LocationCode,ZoneCode)
- Source: Codeunit7312.txt:2902
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode, ZoneCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT BinType.GET(Zone."Bin Type Code")
- Source: Codeunit7312.txt:2904
- Table field references:
  - Zone -> Table 7300 (Zone).Bin Type Code [Field 10, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Zone.GET(LocationCode,ZoneCode)) = True
    - Unresolved incoming values: Zone."Bin Type Code"
  - Incoming path 2: IF (NOT Zone.GET(LocationCode,ZoneCode)) = False
    - Unresolved incoming values: Zone."Bin Type Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.MovementFromShipZone

IF condition: NOT IsShipZone(WhseWkshLine."Location Code",WhseWkshLine."To Zone Code")
- Source: Codeunit7312.txt:2893
- Table field references:
  - WhseWkshLine -> Table 7326 (Whse. Worksheet Line).Location Code [Field 10, Code20]
  - WhseWkshLine -> Table 7326 (Whse. Worksheet Line).To Zone Code [Field 15, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseWkshLine."Location Code", WhseWkshLine."To Zone Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.ReleaseNonSpecificReservations

IF condition: QtyToRelease <= 0
- Source: Codeunit7312.txt:2460
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToRelease
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired OR SNRequired
- Source: Codeunit7312.txt:2463
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToRelease <= 0) = True
    - Unresolved incoming values: LNRequired, SNRequired
  - Incoming path 2: IF (QtyToRelease <= 0) = False
    - Unresolved incoming values: LNRequired, SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Reserved Qty. on Inventory" > 0
- Source: Codeunit7312.txt:2464
- Table field references:
  - Item -> Table 27 (Item).Reserved Qty. on Inventory [Field 101, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToRelease <= 0) = True -> IF (LNRequired OR SNRequired) = True
    - Unresolved incoming values: Item."Reserved Qty. on Inventory"
  - Incoming path 2: IF (QtyToRelease <= 0) = False -> IF (LNRequired OR SNRequired) = True
    - Unresolved incoming values: Item."Reserved Qty. on Inventory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.TransferItemTrkgFields

IF condition: WhseItemTrkgExists
- Source: Codeunit7312.txt:1931
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine."Serial No." <> ''
- Source: Codeunit7312.txt:1932
- Table field references:
  - TempWhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Serial No. [Field 24, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: TempWhseItemTrkgLine."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempWhseItemTrkgLine."Lot No." <> '') OR (TempWhseItemTrkgLine."Serial No." <> '')
- Source: Codeunit7312.txt:1937
- Table field references:
  - TempWhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Lot No. [Field 5400, Code20]
  - TempWhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgExists) = True -> IF (TempWhseItemTrkgLine."Serial No." <> '') = True
    - Unresolved incoming values: TempWhseItemTrkgLine."Lot No.", TempWhseItemTrkgLine."Serial No."
  - Incoming path 2: IF (WhseItemTrkgExists) = True -> IF (TempWhseItemTrkgLine."Serial No." <> '') = False
    - Unresolved incoming values: TempWhseItemTrkgLine."Lot No.", TempWhseItemTrkgLine."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:1944
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgExists) = False
    - Unresolved incoming values: SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.UpdateFromQtyToPick

CASE condition: FromQtyPerUOM
- Source: Codeunit7312.txt:2657
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.UpdateToQtyToPick

IF condition: ToQtyToPickBase > TotalQtyToPickBase
- Source: Codeunit7312.txt:2681
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ToQtyToPickBase := QtyAvailableBase (source line 2680)
      - Upstream QtyAvailableBase has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToPickBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToQtyToPick > TotalQtyToPick
- Source: Codeunit7312.txt:2685
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToQtyToPickBase > TotalQtyToPickBase) = True
    - ToQtyToPick := ROUND(ToQtyToPickBase / ToQtyPerUOM,0.00001) (source line 2684)
      - Upstream ToQtyToPickBase has no tracked assignment on this path
      - Upstream ToQtyPerUOM has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToPick
  - Incoming path 2: IF (ToQtyToPickBase > TotalQtyToPickBase) = False
    - ToQtyToPick := ROUND(ToQtyToPickBase / ToQtyPerUOM,0.00001) (source line 2684)
      - Upstream ToQtyToPickBase has no tracked assignment on this path
      - Upstream ToQtyPerUOM has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToPick
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToQtyToPick <> TotalQtyToPick) AND (ToQtyToPickBase = TotalQtyToPickBase)
- Source: Codeunit7312.txt:2687
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToQtyToPickBase > TotalQtyToPickBase) = True -> IF (ToQtyToPick > TotalQtyToPick) = True
    - ToQtyToPick := TotalQtyToPick (source line 2686)
      - Upstream TotalQtyToPick has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToPick, ToQtyToPickBase, TotalQtyToPickBase
  - Incoming path 2: IF (ToQtyToPickBase > TotalQtyToPickBase) = False -> IF (ToQtyToPick > TotalQtyToPick) = True
    - ToQtyToPick := TotalQtyToPick (source line 2686)
      - Upstream TotalQtyToPick has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToPick, ToQtyToPickBase, TotalQtyToPickBase
  - Incoming path 3: IF (ToQtyToPickBase > TotalQtyToPickBase) = True -> IF (ToQtyToPick > TotalQtyToPick) = False
    - ToQtyToPick := ROUND(ToQtyToPickBase / ToQtyPerUOM,0.00001) (source line 2684)
      - Upstream ToQtyToPickBase has no tracked assignment on this path
      - Upstream ToQtyPerUOM has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToPick, ToQtyToPickBase, TotalQtyToPickBase
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(1 - ToQtyToPick / TotalQtyToPick) <= 0.00001
- Source: Codeunit7312.txt:2688
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToQtyToPickBase > TotalQtyToPickBase) = True -> IF (ToQtyToPick > TotalQtyToPick) = True -> IF ((ToQtyToPick <> TotalQtyToPick) AND (ToQtyToPickBase = TotalQtyToPickBase)) = True
    - ToQtyToPick := TotalQtyToPick (source line 2686)
      - Upstream TotalQtyToPick has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToPick
  - Incoming path 2: IF (ToQtyToPickBase > TotalQtyToPickBase) = False -> IF (ToQtyToPick > TotalQtyToPick) = True -> IF ((ToQtyToPick <> TotalQtyToPick) AND (ToQtyToPickBase = TotalQtyToPickBase)) = True
    - ToQtyToPick := TotalQtyToPick (source line 2686)
      - Upstream TotalQtyToPick has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToPick
  - Incoming path 3: IF (ToQtyToPickBase > TotalQtyToPickBase) = True -> IF (ToQtyToPick > TotalQtyToPick) = False -> IF ((ToQtyToPick <> TotalQtyToPick) AND (ToQtyToPickBase = TotalQtyToPickBase)) = True
    - ToQtyToPick := ROUND(ToQtyToPickBase / ToQtyPerUOM,0.00001) (source line 2684)
      - Upstream ToQtyToPickBase has no tracked assignment on this path
      - Upstream ToQtyPerUOM has no tracked assignment on this path
    - Unresolved incoming values: TotalQtyToPick
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcQtyOnBlockedITOrOnBlockedOutbndBins

IF condition: LotNo <> ''
- Source: Codeunit7314.txt:314
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7314.txt:315
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit7314.txt:317
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (LNRequired) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = True -> IF (LNRequired) = False
    - Unresolved incoming values: SerialNo
  - Incoming path 3: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7314.txt:318
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (LNRequired) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (LotNo <> '') = True -> IF (LNRequired) = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit7314.txt:320
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (LNRequired) = True -> IF (SerialNo <> '') = True -> IF (SNRequired) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (LotNo <> '') = True -> IF (LNRequired) = False -> IF (SerialNo <> '') = True -> IF (SNRequired) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True -> IF (SNRequired) = True
    - Unresolved incoming values: FINDSET
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 27.ItemSKUGet

IF condition: Item.GET("No.")
- Source: Table27.txt:2194
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SKU.GET(LocationCode,Item."No.",VariantCode)
- Source: Table27.txt:2195
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET("No.")) = True
    - Unresolved incoming values: LocationCode, Item."No.", VariantCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.GetItem

IF condition: Item."No." = ItemNo
- Source: Table7302.txt:744
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo = ''
- Source: Table7302.txt:747
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." = ItemNo) = True
    - Unresolved incoming values: ItemNo
  - Incoming path 2: IF (Item."No." = ItemNo) = False
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.SetFilterOnUnitOfMeasure

IF condition: Location.GET("Location Code")
- Source: Table7302.txt:957
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Table7302.txt:958
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GET("Location Code")) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.GetItem

IF condition: ItemNo <> Item."No."
- Source: Table7354.txt:376
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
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

### Codeunit 6500.WhseExistingExpirationDate

IF condition: Location."Adjustment Bin Code" = ''
- Source: Codeunit6500.txt:2417
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2427
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit6500.txt:2430
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISEMPTY
- Source: Codeunit6500.txt:2432
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 3: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6500.txt:2435
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Expiration Date" <> 0D) AND (("Expiration Date" < ExpDate) OR (ExpDate = 0D))
- Source: Codeunit6500.txt:2438
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True -> IF (FINDSET) = True
    - Unresolved incoming values: ExpDate
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True -> IF (FINDSET) = True
    - Unresolved incoming values: ExpDate
  - Incoming path 3: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True -> IF (FINDSET) = True
    - Unresolved incoming values: ExpDate
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.CalcReservedToSource

IF condition: NOT SourceSet
- Source: Codeunit6501.txt:1280
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.AddToFilterText

IF condition: TextVar = ''
- Source: Codeunit7312.txt:2863
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TextVar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.BinContentExists

IF condition: WhseSource = WhseSource::"Movement Worksheet"
- Source: Codeunit7312.txt:512
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseSource
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgExists
- Source: Codeunit7312.txt:514
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseSource = WhseSource::"Movement Worksheet") = True
    - Unresolved incoming values: WhseItemTrkgExists
  - Incoming path 2: IF (WhseSource = WhseSource::"Movement Worksheet") = False
    - Unresolved incoming values: WhseItemTrkgExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7312.txt:515
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
  - Incoming path 2: IF (WhseSource = WhseSource::"Movement Worksheet") = False -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (WhseSource = WhseSource::"Movement Worksheet") = False -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = False
    - Unresolved incoming values: SNRequired
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.BreakBulkPlacingExists

IF condition: WhseSource = WhseSource::"Movement Worksheet"
- Source: Codeunit7312.txt:542
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseSource
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgExists
- Source: Codeunit7312.txt:544
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseSource = WhseSource::"Movement Worksheet") = True
    - Unresolved incoming values: WhseItemTrkgExists
  - Incoming path 2: IF (WhseSource = WhseSource::"Movement Worksheet") = False
    - Unresolved incoming values: WhseItemTrkgExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7312.txt:545
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
  - Incoming path 2: IF (WhseSource = WhseSource::"Movement Worksheet") = False -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:549
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (WhseSource = WhseSource::"Movement Worksheet") = False -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = False
    - Unresolved incoming values: SNRequired
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgExists
- Source: Codeunit7312.txt:566
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True
    - Unresolved incoming values: WhseItemTrkgExists
  - Incoming path 2: IF (WhseSource = WhseSource::"Movement Worksheet") = False -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True
    - Unresolved incoming values: WhseItemTrkgExists
  - Incoming path 3: IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = False -> IF (SNRequired) = True
    - Unresolved incoming values: WhseItemTrkgExists
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7312.txt:567
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
  - Incoming path 2: IF (WhseSource = WhseSource::"Movement Worksheet") = False -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
  - Incoming path 3: IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = False -> IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:571
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (WhseSource = WhseSource::"Movement Worksheet") = False -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF (WhseSource = WhseSource::"Movement Worksheet") = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = False -> IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Codeunit7312.txt:576
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = False -> IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True
    - Unresolved incoming values: FINDFIRST
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent2.ISEMPTY
- Source: Codeunit7312.txt:580
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LNRequired) = True -> IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: BinContent2.ISEMPTY
  - Incoming path 2: IF (LNRequired) = True -> IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: BinContent2.ISEMPTY
  - Incoming path 3: IF (LNRequired) = False -> IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: BinContent2.ISEMPTY
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent2.FINDFIRST
- Source: Codeunit7312.txt:582
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (FINDFIRST) = True -> IF (BinContent2.ISEMPTY) = True
    - Unresolved incoming values: BinContent2.FINDFIRST
  - Incoming path 2: IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (FINDFIRST) = True -> IF (BinContent2.ISEMPTY) = True
    - Unresolved incoming values: BinContent2.FINDFIRST
  - Incoming path 3: IF (SNRequired) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (FINDFIRST) = True -> IF (BinContent2.ISEMPTY) = True
    - Unresolved incoming values: BinContent2.FINDFIRST
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempBinContent.INSERT
- Source: Codeunit7312.txt:585
- Table field references:
  - TempBinContent.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (FINDFIRST) = True -> IF (BinContent2.ISEMPTY) = True -> IF (BinContent2.FINDFIRST) = True
    - Unresolved incoming values: TempBinContent.INSERT
  - Incoming path 2: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (FINDFIRST) = True -> IF (BinContent2.ISEMPTY) = True -> IF (BinContent2.FINDFIRST) = True
    - Unresolved incoming values: TempBinContent.INSERT
  - Incoming path 3: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True -> IF (FINDFIRST) = True -> IF (BinContent2.ISEMPTY) = True -> IF (BinContent2.FINDFIRST) = True
    - Unresolved incoming values: TempBinContent.INSERT
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcBinAvailQtyFromSmallerUOM

IF condition: (AvailableQtyBase < 0) OR ((AvailableQtyBase = 0) AND (NOT AllowInitialZero))
- Source: Codeunit7312.txt:974
- Assignment provenance: path_specific; symbolic only, not evaluated
    - AvailableQtyBase := "Quantity (Base)" - "Pick Quantity (Base)" - "Negative Adjmt. Qty. (Base)" (source line 972)
    - Unresolved incoming values: AllowInitialZero
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgExists
- Source: Codeunit7312.txt:988
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AvailableQtyBase < 0) OR ((AvailableQtyBase = 0) AND (NOT AllowInitialZero))) = True
    - Unresolved incoming values: WhseItemTrkgExists
  - Incoming path 2: IF ((AvailableQtyBase < 0) OR ((AvailableQtyBase = 0) AND (NOT AllowInitialZero))) = False
    - Unresolved incoming values: WhseItemTrkgExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7312.txt:989
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AvailableQtyBase < 0) OR ((AvailableQtyBase = 0) AND (NOT AllowInitialZero))) = True -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
  - Incoming path 2: IF ((AvailableQtyBase < 0) OR ((AvailableQtyBase = 0) AND (NOT AllowInitialZero))) = False -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:993
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AvailableQtyBase < 0) OR ((AvailableQtyBase = 0) AND (NOT AllowInitialZero))) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF ((AvailableQtyBase < 0) OR ((AvailableQtyBase = 0) AND (NOT AllowInitialZero))) = False -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF ((AvailableQtyBase < 0) OR ((AvailableQtyBase = 0) AND (NOT AllowInitialZero))) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = False
    - Unresolved incoming values: SNRequired
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcBinAvailQtyInBreakbulk

IF condition: WhseItemTrkgExists
- Source: Codeunit7312.txt:936
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7312.txt:937
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:941
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = False
    - Unresolved incoming values: SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MaxNoOfSourceDoc = 1
- Source: Codeunit7312.txt:956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True
    - Unresolved incoming values: MaxNoOfSourceDoc
  - Incoming path 2: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = False -> IF (SNRequired) = True
    - Unresolved incoming values: MaxNoOfSourceDoc
  - Incoming path 3: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = False
    - Unresolved incoming values: MaxNoOfSourceDoc
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcBinAvailQtyToBreakbulk

IF condition: QtyToPickBase <= 0
- Source: Codeunit7312.txt:884
- Assignment provenance: path_specific; symbolic only, not evaluated
    - QtyToPickBase := "Quantity (Base)" - "Pick Quantity (Base)" - "Negative Adjmt. Qty. (Base)" (source line 882)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgExists
- Source: Codeunit7312.txt:897
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToPickBase <= 0) = True
    - Unresolved incoming values: WhseItemTrkgExists
  - Incoming path 2: IF (QtyToPickBase <= 0) = False
    - Unresolved incoming values: WhseItemTrkgExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7312.txt:898
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToPickBase <= 0) = True -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
  - Incoming path 2: IF (QtyToPickBase <= 0) = False -> IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:902
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToPickBase <= 0) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (QtyToPickBase <= 0) = False -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF (QtyToPickBase <= 0) = True -> IF (WhseItemTrkgExists) = True -> IF (LNRequired) = False
    - Unresolved incoming values: SNRequired
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcBinAvailQtyToPick

IF condition: WhseItemTrkgExists
- Source: Codeunit7312.txt:851
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7312.txt:852
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgExists) = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7312.txt:856
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = False
    - Unresolved incoming values: SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Allow Breakbulk"
- Source: Codeunit7312.txt:862
- Table field references:
  - Location -> Table 14 (Location).Allow Breakbulk [Field 7308, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 2: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = False -> IF (SNRequired) = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 3: IF (WhseItemTrkgExists) = True -> IF (LNRequired) = True -> IF (SNRequired) = False
    - Unresolved incoming values: Location."Allow Breakbulk"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcResidualPickedQty

IF condition: NOT WhseEntry.FINDSET
- Source: Codeunit7312.txt:2996
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.FilterWhseEntry

IF condition: LotNo <> ''
- Source: Codeunit7312.txt:2982
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit7312.txt:2984
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExcludeDedicatedBinContent
- Source: Codeunit7312.txt:2986
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ExcludeDedicatedBinContent
  - Incoming path 2: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ExcludeDedicatedBinContent
  - Incoming path 3: IF (LotNo <> '') = True -> IF (SerialNo <> '') = False
    - Unresolved incoming values: ExcludeDedicatedBinContent
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.GetSKU

IF condition: (SKU."Location Code" <> LocationCode) OR          (SKU."Item No." <> ItemNo) OR          (SKU."Variant Code" <> VariantCode)
- Source: Codeunit7312.txt:1638
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Location Code [Field 3, Code10]
  - SKU -> Table 5700 (Stockkeeping Unit).Item No. [Field 1, Code20]
  - SKU -> Table 5700 (Stockkeeping Unit).Variant Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SKU."Location Code", LocationCode, SKU."Item No.", ItemNo, SKU."Variant Code", VariantCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SKU.GET(LocationCode,ItemNo,VariantCode)
- Source: Codeunit7312.txt:1642
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SKU."Location Code" <> LocationCode) OR          (SKU."Item No." <> ItemNo) OR          (SKU."Vari…) = True
    - Unresolved incoming values: LocationCode, ItemNo, VariantCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 337 — Reservation Entry | DELETE | 2 | 0 |
| Table 352 — Default Dimension | DELETE | 1 | 1 |
| Table 50017 — P2B Item | DELETE | 2 | 1 |
| Table 5767 — Warehouse Activity Line | DELETE | 7 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
| Table 7326 — Whse. Worksheet Line | DELETE | 1 | 0 |
| Table 97 — Comment Line | DELETE | 1 | 1 |
| Table 172 — Standard Customer Sales Code | DELETEALL | 1 | 0 |
| Table 222 — Ship-to Address | DELETEALL | 1 | 0 |
| Table 279 — Extended Text Header | DELETEALL | 1 | 0 |
| Table 287 — Customer Bank Account | DELETEALL | 1 | 0 |
| Table 30 — Item Translation | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 1 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 2 | 0 |
| Table 459 — Sales Prepayment % | DELETEALL | 2 | 0 |
| Table 460 — Purchase Prepayment % | DELETEALL | 1 | 0 |
| Table 5401 — Item Variant | DELETEALL | 1 | 0 |
| Table 5404 — Item Unit of Measure | DELETEALL | 1 | 0 |
| Table 5700 — Stockkeeping Unit | DELETEALL | 1 | 0 |
| Table 5715 — Item Substitution | DELETEALL | 2 | 0 |
| Table 5717 — Item Cross Reference | DELETEALL | 2 | 0 |
| Table 5742 — Transfer Route | DELETEALL | 2 | 0 |
| Table 5767 — Warehouse Activity Line | DELETEALL | 1 | 0 |
| Table 5770 — Warehouse Comment Line | DELETEALL | 2 | 1 |
| Table 5945 — Troubleshooting Setup | DELETEALL | 1 | 0 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 2 | 0 |
| Table 7002 — Sales Price | DELETEALL | 2 | 0 |
| Table 7004 — Sales Line Discount | DELETEALL | 2 | 0 |
| Table 7012 — Purchase Price | DELETEALL | 1 | 0 |
| Table 7014 — Purchase Line Discount | DELETEALL | 1 | 0 |
| Table 7134 — Item Budget Entry | DELETEALL | 1 | 0 |
| Table 7154 — Item Analysis View Entry | DELETEALL | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | DELETEALL | 1 | 0 |
| Table 7300 — Zone | DELETEALL | 1 | 0 |
| Table 7301 — Warehouse Employee | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 3 | 0 |
| Table 7354 — Bin | DELETEALL | 1 | 0 |
| Table 7704 — Item Identifier | DELETEALL | 1 | 0 |
| Table 871 — Social Listening Search Topic | DELETEALL | 2 | 0 |
| Table 90 — BOM Component | DELETEALL | 1 | 0 |
| Table 97 — Comment Line | DELETEALL | 2 | 0 |
| Table 99 — Item Vendor | DELETEALL | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETEALL | 1 | 0 |
| Table 99000850 — Planning Assignment | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 2 | 0 |
| Table 337 — Reservation Entry | INSERT | 7 | 0 |
| Table 352 — Default Dimension | INSERT | 3 | 1 |
| Table 36 — Sales Header | INSERT | 3 | 0 |
| Table 50017 — P2B Item | INSERT | 2 | 1 |
| Table 50023 — All_Purpose_Table | INSERT | 1 | 1 |
| Table 5404 — Item Unit of Measure | INSERT | 1 | 0 |
| Table 5766 — Warehouse Activity Header | INSERT | 1 | 0 |
| Table 5767 — Warehouse Activity Line | INSERT | 4 | 0 |
| Table 5770 — Warehouse Comment Line | INSERT | 1 | 1 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 7 | 0 |
| Table 7327 — Whse. Worksheet Name | INSERT | 1 | 0 |
| Table 7328 — Whse. Worksheet Template | INSERT | 1 | 0 |
| Table 18 — Customer | MODIFY | 5 | 1 |
| Table 336 — Tracking Specification | MODIFY | 1 | 0 |
| Table 337 — Reservation Entry | MODIFY | 10 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 1 |
| Table 37 — Sales Line | MODIFY | 3 | 1 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 413 — IC Partner | MODIFY | 2 | 0 |
| Table 50017 — P2B Item | MODIFY | 1 | 1 |
| Table 5718 — Nonstock Item | MODIFY | 1 | 0 |
| Table 5767 — Warehouse Activity Line | MODIFY | 17 | 1 |
| Table 5940 — Service Item | MODIFY | 1 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 5 | 0 |
| Table 7320 — Warehouse Shipment Header | MODIFY | 1 | 1 |
| Table 7326 — Whse. Worksheet Line | MODIFY | 2 | 0 |
| Table 99000754 — Work Center | MODIFY | 1 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 1 | 1 |
| Table 5767 — Warehouse Activity Line | MODIFYALL | 3 | 0 |
| Table 5940 — Service Item | MODIFYALL | 1 | 0 |
| Table 5941 — Service Item Component | MODIFYALL | 1 | 0 |
| Table 5965 — Service Contract Header | MODIFYALL | 2 | 0 |
| Table 7302 — Bin Content | MODIFYALL | 7 | 0 |
| Table 1003 — Job Planning Line | READ | 4 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 18 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 37 | 1 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 9 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 23 — Vendor | READ | 3 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 246 — Requisition Line | READ | 4 | 0 |
| Table 27 — Item | READ | 34 | 1 |
| Table 279 — Extended Text Header | READ | 2 | 0 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 1 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 4 | 0 |
| Table 313 — Inventory Setup | READ | 9 | 0 |
| Table 32 — Item Ledger Entry | READ | 110 | 0 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 336 — Tracking Specification | READ | 47 | 0 |
| Table 337 — Reservation Entry | READ | 238 | 1 |
| Table 338 — Entry Summary | READ | 2 | 0 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 348 — Dimension | READ | 3 | 1 |
| Table 352 — Default Dimension | READ | 4 | 1 |
| Table 36 — Sales Header | READ | 9 | 1 |
| Table 37 — Sales Line | READ | 31 | 1 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 22 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 459 — Sales Prepayment % | READ | 4 | 0 |
| Table 460 — Purchase Prepayment % | READ | 1 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50017 — P2B Item | READ | 3 | 1 |
| Table 50023 — All_Purpose_Table | READ | 2 | 1 |
| Table 50076 — Brand | READ | 1 | 1 |
| Table 5050 — Contact | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 16 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 22 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 8 | 0 |
| Table 5407 — Prod. Order Component | READ | 17 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 4 | 0 |
| Table 5715 — Item Substitution | READ | 4 | 0 |
| Table 5717 — Item Cross Reference | READ | 4 | 0 |
| Table 5718 — Nonstock Item | READ | 3 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 3 | 0 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 8 | 0 |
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
| Table 5841 — Standard Cost Worksheet | READ | 3 | 0 |
| Table 5900 — Service Header | READ | 5 | 0 |
| Table 5902 — Service Line | READ | 10 | 0 |
| Table 5940 — Service Item | READ | 5 | 0 |
| Table 5941 — Service Item Component | READ | 2 | 0 |
| Table 5945 — Troubleshooting Setup | READ | 2 | 0 |
| Table 5964 — Service Contract Line | READ | 2 | 0 |
| Table 5965 — Service Contract Header | READ | 8 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 11 | 1 |
| Table 6504 — Serial No. Information | READ | 10 | 0 |
| Table 6505 — Lot No. Information | READ | 10 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 86 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7002 — Sales Price | READ | 3 | 0 |
| Table 7004 — Sales Line Discount | READ | 4 | 0 |
| Table 7012 — Purchase Price | READ | 1 | 0 |
| Table 7014 — Purchase Line Discount | READ | 1 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7134 — Item Budget Entry | READ | 2 | 0 |
| Table 7154 — Item Analysis View Entry | READ | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | READ | 1 | 0 |
| Table 7300 — Zone | READ | 5 | 0 |
| Table 7301 — Warehouse Employee | READ | 33 | 0 |
| Table 7302 — Bin Content | READ | 104 | 0 |
| Table 7303 — Bin Type | READ | 15 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 4 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 39 | 0 |
| Table 7312 — Warehouse Entry | READ | 72 | 1 |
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
| Table 7354 — Bin | READ | 19 | 0 |
| Table 7381 — Phys. Invt. Counting Period | READ | 1 | 0 |
| Table 7704 — Item Identifier | READ | 2 | 0 |
| Table 800 — Online Map Setup | READ | 2 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 83 — Item Journal Line | READ | 8 | 0 |
| Table 871 — Social Listening Search Topic | READ | 2 | 0 |
| Table 90 — BOM Component | READ | 5 | 0 |
| Table 900 — Assembly Header | READ | 5 | 0 |
| Table 901 — Assembly Line | READ | 14 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 97 — Comment Line | READ | 11 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 1 |
| Table 99 — Item Vendor | READ | 6 | 0 |
| Table 99000754 — Work Center | READ | 4 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 99000771 — Production BOM Header | READ | 2 | 0 |
| Table 99000772 — Production BOM Line | READ | 5 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 3 | 0 |
| Table 99000849 — Action Message Entry | READ | 2 | 0 |
| Table 99000850 — Planning Assignment | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 14 — Location | REF | 8 | 0 |
| Table 18 — Customer | REF | 5 | 0 |
| Table 210 — Job Journal Line | REF | 3 | 0 |
| Table 27 — Item | REF | 6 | 0 |
| Table 32 — Item Ledger Entry | REF | 10 | 0 |
| Table 336 — Tracking Specification | REF | 2 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 18 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 13 | 0 |
| Table 5401 — Item Variant | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 11 | 0 |
| Table 5407 — Prod. Order Component | REF | 38 | 0 |
| Table 5741 — Transfer Line | REF | 16 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 6 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 10 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 9 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 6 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 5 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 5 | 0 |
| Table 7345 — Registered Invt. Movement Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 11 | 0 |
| Table 900 — Assembly Header | REF | 5 | 0 |
| Table 901 — Assembly Line | REF | 20 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 44 | 0 |
| Table 167 — Job | RELATION | 2 | 1 |
| Table 18 — Customer | RELATION | 9 | 0 |
| Table 204 — Unit of Measure | RELATION | 4 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 11 | 1 |
| Table 23 — Vendor | RELATION | 5 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 260 — Tariff Number | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 29 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 6 | 0 |
| Table 318 — Tax Area | RELATION | 1 | 0 |
| Table 321 — Tax Group | RELATION | 1 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 341 — Item Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 10 | 1 |
| Table 349 — Dimension Value | RELATION | 10 | 1 |
| Table 36 — Sales Header | RELATION | 1 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 50073 — Reffcode DJP Mapping | RELATION | 1 | 1 |
| Table 50076 — Brand | RELATION | 1 | 1 |
| Table 5050 — Contact | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 3 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 7 | 0 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5700 — Stockkeeping Unit | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 5720 — Manufacturer | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 2 | 1 |
| Table 5723 — Product Group | RELATION | 2 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | RELATION | 3 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
| Table 5904 — Service Item Group | RELATION | 1 | 0 |
| Table 5957 — Service Zone | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 6502 — Item Tracking Code | RELATION | 1 | 0 |
| Table 7300 — Zone | RELATION | 12 | 0 |
| Table 7301 — Warehouse Employee | RELATION | 2 | 0 |
| Table 7303 — Bin Type | RELATION | 2 | 0 |
| Table 7304 — Warehouse Class | RELATION | 2 | 0 |
| Table 7305 — Special Equipment | RELATION | 2 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 2 | 0 |
| Table 7318 — Posted Whse. Receipt Header | RELATION | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | RELATION | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | RELATION | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | RELATION | 1 | 0 |
| Table 7328 — Whse. Worksheet Template | RELATION | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | RELATION | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | RELATION | 1 | 0 |
| Table 7333 — Whse. Internal Pick Header | RELATION | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 18 | 0 |
| Table 7381 — Phys. Invt. Counting Period | RELATION | 1 | 0 |
| Table 7600 — Base Calendar | RELATION | 2 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 901 — Assembly Line | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 99000771 — Production BOM Header | RELATION | 1 | 0 |
| Table 99000773 — Family | RELATION | 2 | 0 |
| Table 99000851 — Production Forecast Name | RELATION | 1 | 0 |
| Table 336 — Tracking Specification | VALIDATE | 5 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 15 | 0 |
| Table 37 — Sales Line | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 1 | 0 |
| Table 5404 — Item Unit of Measure | VALIDATE | 2 | 0 |
| Table 5766 — Warehouse Activity Header | VALIDATE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VALIDATE | 3 | 0 |
| Table 5940 — Service Item | VALIDATE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 7328 — Whse. Worksheet Template | VALIDATE | 2 | 0 |
| Table 99000754 — Work Center | VALIDATE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 14 — Location | VAR | 27 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 14 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 3 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 1 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 27 — Item | VAR | 25 | 0 |
| Table 279 — Extended Text Header | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 1 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 0 |
| Table 313 — Inventory Setup | VAR | 5 | 0 |
| Table 32 — Item Ledger Entry | VAR | 33 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 27 | 0 |
| Table 337 — Reservation Entry | VAR | 66 | 0 |
| Table 338 — Entry Summary | VAR | 7 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 348 — Dimension | VAR | 1 | 1 |
| Table 352 — Default Dimension | VAR | 3 | 1 |
| Table 36 — Sales Header | VAR | 8 | 1 |
| Table 37 — Sales Line | VAR | 20 | 0 |
| Table 377 — Object Translation | VAR | 2 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 8 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 2 | 0 |
| Table 460 — Purchase Prepayment % | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 50017 — P2B Item | VAR | 1 | 1 |
| Table 50023 — All_Purpose_Table | VAR | 1 | 1 |
| Table 50076 — Brand | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 3 | 0 |
| Table 5054 — Contact Business Relation | VAR | 4 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 3 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 8 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 3 | 0 |
| Table 5407 — Prod. Order Component | VAR | 9 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 2 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 3 | 0 |
| Table 5715 — Item Substitution | VAR | 1 | 0 |
| Table 5717 — Item Cross Reference | VAR | 2 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 3 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 6 | 0 |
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
| Table 5841 — Standard Cost Worksheet | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 6 | 0 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5945 — Troubleshooting Setup | VAR | 1 | 0 |
| Table 5956 — Resource Skill | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 11 | 0 |
| Table 6504 — Serial No. Information | VAR | 4 | 0 |
| Table 6505 — Lot No. Information | VAR | 4 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 23 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7002 — Sales Price | VAR | 2 | 0 |
| Table 7004 — Sales Line Discount | VAR | 2 | 0 |
| Table 7012 — Purchase Price | VAR | 1 | 0 |
| Table 7014 — Purchase Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7134 — Item Budget Entry | VAR | 1 | 0 |
| Table 7154 — Item Analysis View Entry | VAR | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 4 | 0 |
| Table 7301 — Warehouse Employee | VAR | 13 | 0 |
| Table 7302 — Bin Content | VAR | 35 | 0 |
| Table 7303 — Bin Type | VAR | 7 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 2 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 16 | 0 |
| Table 7312 — Warehouse Entry | VAR | 23 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 3 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 7 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 6 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 16 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 35 | 0 |
| Table 7327 — Whse. Worksheet Name | VAR | 5 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 8 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 4 | 0 |
| Table 7354 — Bin | VAR | 9 | 0 |
| Table 7381 — Phys. Invt. Counting Period | VAR | 1 | 0 |
| Table 7704 — Item Identifier | VAR | 1 | 0 |
| Table 800 — Online Map Setup | VAR | 2 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 18 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 2 | 0 |
| Table 90 — BOM Component | VAR | 1 | 0 |
| Table 900 — Assembly Header | VAR | 3 | 0 |
| Table 901 — Assembly Line | VAR | 10 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 3 | 0 |
| Table 98 — General Ledger Setup | VAR | 2 | 0 |
| Table 99 — Item Vendor | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 2 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 99000771 — Production BOM Header | VAR | 2 | 0 |
| Table 99000772 — Production BOM Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000829 — Planning Component | VAR | 1 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 99000849 — Action Message Entry | VAR | 1 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 279 — Extended Text Header | WRITE | 1 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 30 — Item Translation | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 4 | 0 |
| Table 337 — Reservation Entry | WRITE | 22 | 1 |
| Table 352 — Default Dimension | WRITE | 5 | 1 |
| Table 36 — Sales Header | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 2 | 0 |
| Table 460 — Purchase Prepayment % | WRITE | 1 | 0 |
| Table 50017 — P2B Item | WRITE | 5 | 1 |
| Table 50023 — All_Purpose_Table | WRITE | 1 | 1 |
| Table 5401 — Item Variant | WRITE | 1 | 0 |
| Table 5404 — Item Unit of Measure | WRITE | 2 | 0 |
| Table 5700 — Stockkeeping Unit | WRITE | 1 | 0 |
| Table 5715 — Item Substitution | WRITE | 2 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 2 | 0 |
| Table 5718 — Nonstock Item | WRITE | 1 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5766 — Warehouse Activity Header | WRITE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | WRITE | 32 | 1 |
| Table 5770 — Warehouse Comment Line | WRITE | 3 | 1 |
| Table 5940 — Service Item | WRITE | 2 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 5945 — Troubleshooting Setup | WRITE | 1 | 0 |
| Table 5965 — Service Contract Header | WRITE | 2 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 16 | 0 |
| Table 7002 — Sales Price | WRITE | 2 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 2 | 0 |
| Table 7012 — Purchase Price | WRITE | 1 | 0 |
| Table 7014 — Purchase Line Discount | WRITE | 1 | 0 |
| Table 7134 — Item Budget Entry | WRITE | 1 | 0 |
| Table 7154 — Item Analysis View Entry | WRITE | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | WRITE | 1 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 10 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 1 | 1 |
| Table 7326 — Whse. Worksheet Line | WRITE | 3 | 0 |
| Table 7327 — Whse. Worksheet Name | WRITE | 1 | 0 |
| Table 7328 — Whse. Worksheet Template | WRITE | 1 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 7704 — Item Identifier | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 2 | 0 |
| Table 90 — BOM Component | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 3 | 0 |
| Table 99 — Item Vendor | WRITE | 1 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 1 | 0 |
| Table 99000850 — Planning Assignment | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 6501.CreateEntrySummaryFEFO | STANDARD_UNCHANGED | Codeunit 6500.StrictExpirationPosting | MODIFIED_STANDARD |
| Codeunit 6501.SetSource | STANDARD_UNCHANGED | Codeunit 7312.SetFiltersOnReservEntry | MODIFIED_STANDARD |
| Codeunit 6501.SummarizeAdjustmentBinFEFO | STANDARD_UNCHANGED | Codeunit 6500.WhseExistingExpirationDate | MODIFIED_STANDARD |
| Codeunit 7312.CalcAvailableQty | MODIFIED_STANDARD | Codeunit 7314.CalcInvtAvailQty | STANDARD_UNCHANGED |
| Codeunit 7312.CalcAvailableQty | MODIFIED_STANDARD | Codeunit 7314.CalcLineReservedQtyOnInvt | STANDARD_UNCHANGED |
| Codeunit 7312.CalcAvailableQty | MODIFIED_STANDARD | Codeunit 7314.CalcReservQtyOnPicksShips | STANDARD_UNCHANGED |
| Codeunit 7312.CalcTotalAvailQtyToPick | MODIFIED_STANDARD | Codeunit 7314.CalcLineReservedQtyOnInvt | STANDARD_UNCHANGED |
| Codeunit 7312.CalcTotalAvailQtyToPick | MODIFIED_STANDARD | Codeunit 7314.CalcQtyOnBlockedITOrOnBlockedOutbndBins | STANDARD_UNCHANGED |
| Codeunit 7312.CalcTotalAvailQtyToPick | MODIFIED_STANDARD | Codeunit 7314.CalcQtyOnDedicatedBins | STANDARD_UNCHANGED |
| Codeunit 7312.CalcTotalAvailQtyToPick | MODIFIED_STANDARD | Codeunit 7314.CalcReservQtyOnPicksShips | STANDARD_UNCHANGED |
| Codeunit 7312.CheckReservation | MODIFIED_STANDARD | Codeunit 5775.GetOutboundDocLineQtyOtsdg | STANDARD_UNCHANGED |
| Codeunit 7312.CreateBreakBulkTempLines | MODIFIED_STANDARD | Codeunit 7312.CreateTempActivityLine | CHANGED |
| Codeunit 7312.CreateNewWhseDoc | MODIFIED_STANDARD | Codeunit 7312.CreateWhseDocLine | CHANGED |
| Codeunit 7312.CreateTempActivityLine | CHANGED | Codeunit 7312.AssignSpecEquipment | MODIFIED_STANDARD |
| Codeunit 7312.CreateTempActivityLine | CHANGED | Codeunit 7312.CalcMaxQtytoPlace | MODIFIED_STANDARD |
| Codeunit 7312.CreateTempActivityLine | CHANGED | Codeunit 7312.GetBin | MODIFIED_STANDARD |
| Codeunit 7312.CreateTempActivityLine | CHANGED | Codeunit 7312.TransferItemTrkgFields | MODIFIED_STANDARD |
| Codeunit 7312.CreateTempActivityLine | CHANGED | Table 27.ItemSKUGet | MODIFIED_STANDARD |
| Codeunit 7312.CreateTempItemTrkgLines | MODIFIED_STANDARD | Codeunit 6501.CreateEntrySummaryFEFO | STANDARD_UNCHANGED |
| Codeunit 7312.CreateTempItemTrkgLines | MODIFIED_STANDARD | Codeunit 6501.FindFirstEntrySummaryFEFO | STANDARD_UNCHANGED |
| Codeunit 7312.CreateTempItemTrkgLines | MODIFIED_STANDARD | Codeunit 6501.FindNextEntrySummaryFEFO | STANDARD_UNCHANGED |
| Codeunit 7312.CreateTempItemTrkgLines | MODIFIED_STANDARD | Codeunit 6501.GetHasExpiredItems | STANDARD_UNCHANGED |
| Codeunit 7312.CreateTempItemTrkgLines | MODIFIED_STANDARD | Codeunit 6501.GetResultMessageForExpiredItem | STANDARD_UNCHANGED |
| Codeunit 7312.CreateTempItemTrkgLines | MODIFIED_STANDARD | Codeunit 6501.SetSource | STANDARD_UNCHANGED |
| Codeunit 7312.CreateTempLine2 | MODIFIED_STANDARD | Codeunit 7312.CreateTempActivityLine | CHANGED |
| Codeunit 7312.CreateWhseDocLine | CHANGED | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 7312.CreateWhseDocLine | CHANGED | Codeunit 6500.CheckWhseItemTrkgSetup | MODIFIED_STANDARD |
| Codeunit 7312.CreateWhseDocLine | CHANGED | Codeunit 7312.CreateWhseDocPlaceLine | MODIFIED_STANDARD |
| Codeunit 7312.CreateWhseDocLine | CHANGED | Codeunit 7312.CreateWhseDocTakeLine | MODIFIED_STANDARD |
| Codeunit 7312.CreateWhseDocLine | CHANGED | Codeunit 7312.ModifyOtherInfo | ADDED |
| Codeunit 7312.CreateWhseDocPlaceLine | MODIFIED_STANDARD | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 7312.CreateWhseDocument | MODIFIED_STANDARD | Codeunit 7312.CreateWhseDocLine | CHANGED |
| Codeunit 7312.FindBWPickBin | MODIFIED_STANDARD | Codeunit 7312.CreateTempActivityLine | CHANGED |
| Codeunit 7312.FindPickBin | MODIFIED_STANDARD | Codeunit 7312.CreateTempActivityLine | CHANGED |
| Codeunit 7312.FindSmallerUOMBin | MODIFIED_STANDARD | Codeunit 7312.CreateTempActivityLine | CHANGED |
| Codeunit 7312.ReleaseNonSpecificReservations | MODIFIED_STANDARD | Codeunit 6502.ReleaseForReservation | STANDARD_UNCHANGED |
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
| Table 7326.AssignedQtyOnReservedLines | MODIFIED_STANDARD | Codeunit 7314.CalcLineReservedQtyOnInvt | STANDARD_UNCHANGED |
| Table 7326.CalcAvailWhseQtyBase | MODIFIED_STANDARD | Table 7303.CreateBinTypeFilter | STANDARD_UNCHANGED |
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

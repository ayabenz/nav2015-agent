# NAV Business Process: Report 5753

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 5753`
- Maximum call depth: `2`
- Procedures discovered: `49`
- CALL edges: `68`
- Procedures with condition analysis: `49`
- Table metadata loaded: `114`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 49 |
| Call edges | 68 |
| Tables referenced | 174 |
| Unresolved call targets | 0 |
| Table usage READ | 851 |
| Table usage REF | 94 |
| Table usage RELATION | 373 |
| Table usage SOURCE | 9 |
| Table usage VAR | 454 |
| Table usage WRITE | 87 |
| Source effect commit | 1 |
| Source effect error | 2 |
| Source effect exit | 57 |
| Source effect record_calculation | 7 |
| Source effect record_filter | 35 |
| Source effect record_lookup | 11 |
| Source effect record_validation | 8 |
| Source effect record_write | 14 |

## 3. Procedure call paths

### Report 5753.CreateReceiptHeader

- Depth: 0
- Call path: Report 5753.CreateReceiptHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7316 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1468768` — `WhseReceiptHeader.INSERT(TRUE);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1468771` — `COMMIT;`

---

### Report 5753.CreateShptHeader

- Depth: 0
- Call path: Report 5753.CreateShptHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1468752` — `WhseShptHeader.INSERT(TRUE);`

---

### Report 5753.GetLastReceiptHeader

- Depth: 0
- Call path: Report 5753.GetLastReceiptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5753.GetLastShptHeader

- Depth: 0
- Call path: Report 5753.GetLastShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5753.NotCancelled

- Depth: 0
- Call path: Report 5753.NotCancelled
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1468741` — `EXIT(Completed);`

---

### Report 5753.SetDoNotFillQtytoHandle

- Depth: 0
- Call path: Report 5753.SetDoNotFillQtytoHandle
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5753.SetHideDialog

- Depth: 0
- Call path: Report 5753.SetHideDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5753.SetOneCreatedReceiptHeader

- Depth: 0
- Call path: Report 5753.SetOneCreatedReceiptHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7316 | READ | 1 |

---

### Report 5753.SetOneCreatedShptHeader

- Depth: 0
- Call path: Report 5753.SetOneCreatedShptHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7320 | READ | 1 |

---

### Report 5753.SetSkipBlocked

- Depth: 0
- Call path: Report 5753.SetSkipBlocked
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5753.SetSkipBlockedItem

- Depth: 0
- Call path: Report 5753.SetSkipBlockedItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5753.TransferReceiptSourceInfo

- Depth: 0
- Call path: Report 5753.TransferReceiptSourceInfo
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 7316 | WRITE | 3 |

**Source-level effects by branch**

- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469083` — `WhseReceiptHeader.MODIFY;`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469098` — `WhseReceiptHeader.MODIFY;`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469113` — `WhseReceiptHeader.MODIFY;`

---

### Report 5753.TransferShipmentSourceInfo

- Depth: 0
- Call path: Report 5753.TransferShipmentSourceInfo
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 43 | READ | 5 |
| Table 44 | READ | 5 |
| Table 5748 | READ | 4 |
| Table 5770 | READ | 4 |
| Table 37 | REF | 2 |
| Table 39 | REF | 2 |
| Table 5741 | REF | 2 |
| Table 5770 | WRITE | 4 |
| Table 7320 | WRITE | 3 |

**Source-level effects by branch**

- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1468895` — `WhseShptHeader.MODIFY;`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1468946` — `WhseShptHeader.MODIFY;`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1468995` — `WhseShptHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469001` — `tWCL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469002` — `tWCL.SETRANGE("Table Name", tWCL."Table Name"::"Whse. Shipment");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469003` — `tWCL.SETRANGE(Type, tWCL.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469004` — `tWCL.SETRANGE("No.", WhseShptHeader."No.");`
- **record_write** — IF (tWCL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469005` — `tWCL.DELETEALL();`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469010` — `tSCL.RESET;`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469011` — `tSCL.SETRANGE("Document Type","Sales Header"."Document Type");`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469012` — `tSCL.SETRANGE("No.", "Sales Header"."No.");`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469013` — `tSCL.SETRANGE("Document Line No.", 0);`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469024` — `tWCL.INSERT;`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469030` — `tPCL.RESET;`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469031` — `tPCL.SETRANGE("Document Type","Purchase Header"."Document Type");`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469032` — `tPCL.SETRANGE("No.", "Purchase Header"."No.");`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469033` — `tPCL.SETRANGE("Document Line No.", 0);`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469044` — `tWCL.INSERT;`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469050` — `tICL.RESET;`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469051` — `tICL.SETRANGE("Document Type", tICL."Document Type"::"Transfer Order");`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469052` — `tICL.SETRANGE("No.", "Transfer Header"."No.");`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1469063` — `tWCL.INSERT;`

---

### Report 5753.VerifyItemNotBlocked

- Depth: 0
- Call path: Report 5753.VerifyItemNotBlocked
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
  - Evidence: `AllObjects.txt:1468791` — `Item.GET(ItemNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1468795` — `Item.TESTFIELD(Blocked,FALSE);`

---

### Codeunit 5750.CheckIfFromPurchLine2ShptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.CheckIfFromPurchLine2ShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (ABS(PurchLine."Outstanding Qty. (Base)") <= "Qty. Outstanding (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886411` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886412` — `EXIT(TRUE);`

---

### Codeunit 5750.CheckIfFromSalesLine2ShptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.CheckIfFromSalesLine2ShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886370` — `SalesLine.CALCFIELDS("Whse. Outstanding Qty. (Base)");`
- **exit** — IF (ABS(SalesLine."Outstanding Qty. (Base)") <= ABS(SalesLine."Whse. Outstanding Qty. (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886372` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886373` — `EXIT(TRUE);`

---

### Codeunit 5750.CheckIfFromServiceLine2ShptLin

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.CheckIfFromServiceLine2ShptLin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886378` — `ServiceLine.CALCFIELDS("Whse. Outstanding Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886379` — `EXIT(ABS(ServiceLine."Outstanding Qty. (Base)") > ABS(ServiceLine."Whse. Outstanding Qty. (Base)"));`

---

### Codeunit 5750.CheckIfFromTransLine2ShptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.CheckIfFromTransLine2ShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886428` — `TransLine.CALCFIELDS("Whse Outbnd. Otsdg. Qty (Base)");`
- **exit** — IF (Location.GetLocationSetup(TransLine."Transfer-from Code",Location)) THEN → IF (Location."Use As In-Transit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886432` — `EXIT;`
- **exit** — IF (TransLine."Outstanding Qty. (Base)" <= TransLine."Whse Outbnd. Otsdg. Qty (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886434` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886435` — `EXIT(TRUE);`

---

### Codeunit 5750.CheckIfPurchLine2ReceiptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.CheckIfPurchLine2ReceiptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886418` — `PurchLine.CALCFIELDS("Whse. Outstanding Qty. (Base)");`
- **exit** — IF (ABS(PurchLine."Outstanding Qty. (Base)") <= ABS(PurchLine."Whse. Outstanding Qty. (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886420` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886421` — `EXIT(TRUE);`

---

### Codeunit 5750.CheckIfSalesLine2ReceiptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.CheckIfSalesLine2ReceiptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (ABS(SalesLine."Outstanding Qty. (Base)") <= ABS("Qty. Outstanding (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886394` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886395` — `EXIT(TRUE);`

---

### Codeunit 5750.CheckIfTransLine2ReceiptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.CheckIfTransLine2ReceiptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886442` — `TransLine.CALCFIELDS("Whse. Inbnd. Otsdg. Qty (Base)");`
- **exit** — IF (Location.GetLocationSetup(TransLine."Transfer-to Code",Location)) THEN → IF (Location."Use As In-Transit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886446` — `EXIT;`
- **exit** — IF (TransLine."Qty. in Transit (Base)" <= TransLine."Whse. Inbnd. Otsdg. Qty (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886448` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886450` — `EXIT(TRUE);`

---

### Codeunit 5750.FromPurchLine2ShptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886066` — `PurchLine.TESTFIELD("Unit of Measure Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886088` — `EXIT(NOT HasErrorOccured);`

---

### Codeunit 5750.FromSalesLine2ShptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.FromSalesLine2ShptLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 2 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2885848-2885849` — `SalesLine.CALCFIELDS("Whse. Outstanding Qty.","ATO Whse. Outstanding Qty.",
        "Whse. Outstanding Qty. (Base)","ATO Whse. Outstd. Qty. (Base)");`
- **record_calculation** — IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2885852` — `SalesLine.CALCFIELDS("Qty. On Whse. Shipment", "Qty. On Whse. Shipment (Base)");`
- **exit** — IF (SalesLine.AsmToOrderExists(AsmHeader)) THEN → IF (ATOWhseShptLineQtyBase > 0) THEN → IF (NOT CreateShptLineFromSalesLine(WhseShptHeader,SalesLine,ATOWhseShptLineQty,ATOWhseShptLineQtyBase,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2885866` — `EXIT(FALSE);`
- **exit** — IF (TotalOutstandingWhseShptQtyBase > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2885872` — `EXIT(CreateShptLineFromSalesLine(WhseShptHeader,SalesLine,TotalOutstandingWhseShptQty,TotalOutstandingWhseShptQtyBase,FALSE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2885873` — `EXIT(TRUE);`

---

### Codeunit 5750.FromServiceLine2ShptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.FromServiceLine2ShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5900 | READ | 1 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2885998` — `ServiceHeader.GET(ServiceLine."Document Type",ServiceLine."Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886018` — `ServiceLine.TESTFIELD("Unit of Measure Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886039` — `EXIT(NOT HasErrorOccured);`

---

### Codeunit 5750.FromTransLine2ShptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.FromTransLine2ShptLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5740 | READ | 1 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886187` — `TransLine.TESTFIELD("Unit of Measure Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886216` — `EXIT(NOT HasErrorOccured);`

---

### Codeunit 5750.PurchLine2ReceiptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.PurchLine2ReceiptLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 3 |
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886115` — `PurchLine.TESTFIELD("Unit of Measure Code");`
- **record_filter** — IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886147` — `PurchHeaderRec.RESET;`
- **record_filter** — IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886148` — `PurchHeaderRec.SETRANGE(PurchHeaderRec."Document Type", PurchLine."Document Type");`
- **record_filter** — IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886149` — `PurchHeaderRec.SETFILTER(PurchHeaderRec."No.", PurchLine."Document No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886161` — `EXIT(NOT HasErrorOccured);`

---

### Codeunit 5750.SalesLine2ReceiptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.SalesLine2ReceiptLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2885959` — `SalesLine.TESTFIELD("Unit of Measure Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2885989` — `EXIT(NOT HasErrorOccured);`

---

### Codeunit 5750.TransLine2ReceiptLine

- Depth: 1
- Call path: Report 5753 → Codeunit 5750.TransLine2ReceiptLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5740 | READ | 3 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886242` — `TransLine.TESTFIELD("Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886260` — `lRec_TransfHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886261` — `lRec_TransfHeader.SETRANGE("No.",TransLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886262` — `lRec_TransfHeader.SETFILTER("To Location Ownership",'<>%1','');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886270` — `EXIT(NOT HasErrorOccured);`

---

### Table 14.RequireReceive

- Depth: 1
- Call path: Report 5753 → Table 14.RequireReceive
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1653` — `EXIT(Location."Require Receive");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1654` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1655` — `EXIT(WhseSetup."Require Receive");`

---

### Table 14.RequireShipment

- Depth: 1
- Call path: Report 5753 → Table 14.RequireShipment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1637` — `EXIT(Location."Require Shipment");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1638` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1639` — `EXIT(WhseSetup."Require Shipment");`

---

### Table 18.CheckBlockedCustOnDocs

- Depth: 1
- Call path: Report 5753 → Table 18.CheckBlockedCustOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 7316.SortWhseDoc

- Depth: 1
- Call path: Report 5753 → Table 7316.SortWhseDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7317 | READ | 8 |
| Table 7317 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193745` — `WhseRcptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193746` — `WhseRcptLine.SETRANGE("No.","No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193750` — `WhseRcptLine.SETCURRENTKEY("No.","Item No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::Document (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193752` — `WhseRcptLine.SETCURRENTKEY("No.","Source Document","Source No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193756` — `WhseRcptLine.SETCURRENTKEY("No.","Bin Code")`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193758` — `WhseRcptLine.SETCURRENTKEY("No.","Shelf No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Due Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193761` — `WhseRcptLine.SETCURRENTKEY("No.","Due Date");`
- **record_write** — IF (WhseRcptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193768` — `WhseRcptLine.MODIFY;`

---

### Table 7317.DeleteQtyToReceive

- Depth: 1
- Call path: Report 5753 → Table 7317.DeleteQtyToReceive
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 7320.SortWhseDoc

- Depth: 1
- Call path: Report 5753 → Table 7320.SortWhseDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | READ | 9 |
| Table 7321 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195482` — `WhseShptLine.SETRANGE("No.","No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195485` — `WhseShptLine.SETCURRENTKEY("No.","Item No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::Document (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195487` — `WhseShptLine.SETCURRENTKEY("No.","Source Document","Source No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195492` — `WhseShptLine.SETCURRENTKEY("No.","Bin Code")`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195494` — `WhseShptLine.SETCURRENTKEY("No.","Shelf No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Due Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195497` — `WhseShptLine.SETCURRENTKEY("No.","Due Date");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::Destination (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195499` — `WhseShptLine.SETCURRENTKEY("No.","Destination Type","Destination No.");`
- **record_write** — IF (WhseShptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195506` — `WhseShptLine.MODIFY;`

---

### Codeunit 5750.CreateReceiptLine

- Depth: 2
- Call path: Report 5753 → Codeunit 5750.PurchLine2ReceiptLine → Codeunit 5750.CreateReceiptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5750.CreateShptLine

- Depth: 2
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ("Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886292` — `ATOSalesLine.GET("Source Subtype","Source No.","Source Line No.");`

---

### Codeunit 5750.CreateShptLineFromSalesLine

- Depth: 2
- Call path: Report 5753 → Codeunit 5750.FromSalesLine2ShptLine → Codeunit 5750.CreateShptLineFromSalesLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2885881` — `SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2885902` — `SalesLine.TESTFIELD("Unit of Measure Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2885933` — `EXIT(NOT HasErrorOccured);`

---

### Codeunit 5750.SetQtysOnRcptLine

- Depth: 2
- Call path: Report 5753 → Codeunit 5750.PurchLine2ReceiptLine → Codeunit 5750.SetQtysOnRcptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5750.SetQtysOnShptLine

- Depth: 2
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.SetQtysOnShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

---

### Codeunit 5750.UpdateReceiptLine

- Depth: 2
- Call path: Report 5753 → Codeunit 5750.PurchLine2ReceiptLine → Codeunit 5750.UpdateReceiptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5750.UpdateShptLine

- Depth: 2
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.UpdateShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5775.GetSourceDocument

- Depth: 2
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5775.GetSourceDocument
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
  - Evidence: `AllObjects.txt:2890382` — `EXIT(SourceDocument::"S. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890384` — `EXIT(SourceDocument::"S. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890386` — `EXIT(SourceDocument::"S. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890388` — `EXIT(SourceDocument::"S. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890393` — `EXIT(SourceDocument::"P. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890395` — `EXIT(SourceDocument::"P. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890397` — `EXIT(SourceDocument::"P. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890399` — `EXIT(SourceDocument::"P. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890402` — `EXIT(SourceDocument::"Serv. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890404` — `EXIT(SourceDocument::"Prod. Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890406` — `EXIT(SourceDocument::"Assembly Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890408` — `EXIT(SourceDocument::"Assembly Order");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890412` — `EXIT(SourceDocument::"Outb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890414` — `EXIT(SourceDocument::"Inb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890419` — `EXIT(SourceDocument::"Item Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890421` — `EXIT(SourceDocument::"Reclass. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890423` — `EXIT(SourceDocument::"Phys. Invt. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890425` — `EXIT(SourceDocument::"Consumption Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890427` — `EXIT(SourceDocument::"Output Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890430` — `EXIT(SourceDocument::"Job Jnl.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890432` — `ERROR(Text000);`

---

### Table 14.GetLocationSetup

- Depth: 2
- Call path: Report 5753 → Codeunit 5750.CheckIfFromTransLine2ShptLine → Table 14.GetLocationSetup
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

### Table 18.CustBlockedErrorMessage

- Depth: 2
- Call path: Report 5753 → Table 18.CheckBlockedCustOnDocs → Table 18.CustBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:4264` — `ERROR(Text006,Action,Cust2."No.",Cust2.Blocked);`

---

### Table 37.AsmToOrderExists

- Depth: 2
- Call path: Report 5753 → Codeunit 5750.FromSalesLine2ShptLine → Table 37.AsmToOrderExists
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

### Table 5902.GetDueDate

- Depth: 2
- Call path: Report 5753 → Codeunit 5750.FromServiceLine2ShptLine → Table 5902.GetDueDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:170826` — `EXIT(EvaluateDaysBack("Shipping Time","Needed by Date"));`

---

### Table 5902.GetShipmentDate

- Depth: 2
- Call path: Report 5753 → Codeunit 5750.FromServiceLine2ShptLine → Table 5902.GetShipmentDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 313 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET("Location Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:170835` — `EXIT(EvaluateDaysBack(Location."Outbound Whse. Handling Time",GetDueDate));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:170836` — `InventorySetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:170837` — `EXIT(EvaluateDaysBack(InventorySetup."Outbound Whse. Handling Time",GetDueDate));`

---

### Table 7316.GetLocation

- Depth: 2
- Call path: Report 5753 → Table 7316.SortWhseDoc → Table 7316.GetLocation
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
  - Evidence: `AllObjects.txt:193916` — `Location.GET(LocationCode);`

---

### Table 7320.GetLocation

- Depth: 2
- Call path: Report 5753 → Table 7320.SortWhseDoc → Table 7320.GetLocation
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
  - Evidence: `AllObjects.txt:195569` — `Location.GET(LocationCode);`

---

## 4. Condition-to-data lineage

### Report 5753.CreateReceiptHeader

IF condition: Location.Code = WhseReceiptHeader."Location Code"
- Source: AllObjects.txt:1468765
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
  - WhseReceiptHeader -> Table 7316 (Warehouse Receipt Header).Location Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseReceiptHeader."Location Code" := "Warehouse Request"."Location Code" (source line 1468764)
    - Unresolved incoming values: Location.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.CreateShptHeader

IF condition: Location.Code = WhseShptHeader."Location Code"
- Source: AllObjects.txt:1468749
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Location Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseShptHeader."Location Code" := "Warehouse Request"."Location Code" (source line 1468748)
    - Unresolved incoming values: Location.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.SetOneCreatedReceiptHeader

IF condition: WhseReceiptHeader.FIND
- Source: AllObjects.txt:1468714
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseReceiptHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.SetOneCreatedShptHeader

IF condition: WhseShptHeader.FIND
- Source: AllObjects.txt:1468704
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.TransferReceiptSourceInfo

CASE condition: "Warehouse Request"."Source Type"
- Source: AllObjects.txt:1469072
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order)
- Source: AllObjects.txt:1469075
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Sales Header"."Document Type" = "Sales Header"."Document Type"::"Return Order")
- Source: AllObjects.txt:1469077
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF (("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order)) = True
  - Incoming path 2: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF (("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::Order)
- Source: AllObjects.txt:1469088
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::"Return Order")
- Source: AllObjects.txt:1469090
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line") -> IF (("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::Order)) = True
  - Incoming path 2: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line") -> IF (("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::Order)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.TransferShipmentSourceInfo

CASE condition: "Warehouse Request"."Source Type"
- Source: AllObjects.txt:1468808
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Sales Header"."Document Type" = "Sales Header"."Document Type"::Order
- Source: AllObjects.txt:1468811
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Sales Header"."Document Type" = "Sales Header"."Document Type"::"Return Order")
- Source: AllObjects.txt:1468836
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF ("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order) = True
  - Incoming path 2: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF ("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::Order)
- Source: AllObjects.txt:1468900
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::"Return Order")
- Source: AllObjects.txt:1468903
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line") -> IF (("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::Order)) = True
  - Incoming path 2: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line") -> IF (("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::Order)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tWCL.FIND('-')
- Source: AllObjects.txt:1469005
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF ("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order) = True -> IF (("Sales Header"."Document Type" = "Sales Header"."Document Type"::"Return Order")) = True
  - Incoming path 2: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF ("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order) = False -> IF (("Sales Header"."Document Type" = "Sales Header"."Document Type"::"Return Order")) = True
  - Incoming path 3: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF ("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order) = True -> IF (("Sales Header"."Document Type" = "Sales Header"."Document Type"::"Return Order")) = False
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Warehouse Request"."Source Type"
- Source: AllObjects.txt:1469007
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSCL.FIND('-')
- Source: AllObjects.txt:1469014
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" unmatched -> IF (tWCL.FIND('-')) = False -> CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPCL.FIND('-')
- Source: AllObjects.txt:1469034
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" unmatched -> IF (tWCL.FIND('-')) = False -> CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tICL.FIND('-')
- Source: AllObjects.txt:1469053
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" unmatched -> IF (tWCL.FIND('-')) = False -> CASE "Warehouse Request"."Source Type" IN (DATABASE::"Transfer Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.VerifyItemNotBlocked

IF condition: SkipBlockedItem AND Item.Blocked
- Source: AllObjects.txt:1468792
- Table field references:
  - Item -> Table 27 (Item).Blocked [Field 54, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkipBlockedItem, Item.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CheckIfFromPurchLine2ShptLine

IF condition: ABS(PurchLine."Outstanding Qty. (Base)") <= "Qty. Outstanding (Base)"
- Source: AllObjects.txt:2886410
- Table field references:
  - PurchLine.Outstanding Qty. (Base) Qty. Outstanding (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Outstanding Qty. (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CheckIfFromSalesLine2ShptLine

IF condition: ABS(SalesLine."Outstanding Qty. (Base)") <= ABS(SalesLine."Whse. Outstanding Qty. (Base)")
- Source: AllObjects.txt:2886371
- Table field references:
  - SalesLine.Outstanding Qty. (Base) Whse. Outstanding Qty. (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Outstanding Qty. (Base)", SalesLine."Whse. Outstanding Qty. (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CheckIfFromTransLine2ShptLine

IF condition: Location.GetLocationSetup(TransLine."Transfer-from Code",Location)
- Source: AllObjects.txt:2886430
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Transfer-from Code [Field 36, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine."Transfer-from Code", Location
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Use As In-Transit"
- Source: AllObjects.txt:2886431
- Table field references:
  - Location -> Table 14 (Location).Use As In-Transit [Field 5724, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GetLocationSetup(TransLine."Transfer-from Code",Location)) = True
    - Unresolved incoming values: Location."Use As In-Transit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine."Outstanding Qty. (Base)" <= TransLine."Whse Outbnd. Otsdg. Qty (Base)"
- Source: AllObjects.txt:2886433
- Table field references:
  - TransLine.Outstanding Qty. (Base) Whse Outbnd. Otsdg. Qty (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GetLocationSetup(TransLine."Transfer-from Code",Location)) = True -> IF (Location."Use As In-Transit") = True
    - Unresolved incoming values: TransLine."Outstanding Qty. (Base)", TransLine."Whse Outbnd. Otsdg. Qty (Base)"
  - Incoming path 2: IF (Location.GetLocationSetup(TransLine."Transfer-from Code",Location)) = True -> IF (Location."Use As In-Transit") = False
    - Unresolved incoming values: TransLine."Outstanding Qty. (Base)", TransLine."Whse Outbnd. Otsdg. Qty (Base)"
  - Incoming path 3: IF (Location.GetLocationSetup(TransLine."Transfer-from Code",Location)) = False
    - Unresolved incoming values: TransLine."Outstanding Qty. (Base)", TransLine."Whse Outbnd. Otsdg. Qty (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CheckIfPurchLine2ReceiptLine

IF condition: ABS(PurchLine."Outstanding Qty. (Base)") <= ABS(PurchLine."Whse. Outstanding Qty. (Base)")
- Source: AllObjects.txt:2886419
- Table field references:
  - PurchLine.Outstanding Qty. (Base) Whse. Outstanding Qty. (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Outstanding Qty. (Base)", PurchLine."Whse. Outstanding Qty. (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CheckIfSalesLine2ReceiptLine

IF condition: ABS(SalesLine."Outstanding Qty. (Base)") <= ABS("Qty. Outstanding (Base)")
- Source: AllObjects.txt:2886393
- Table field references:
  - SalesLine.Outstanding Qty. (Base) Qty. Outstanding (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Outstanding Qty. (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CheckIfTransLine2ReceiptLine

IF condition: Location.GetLocationSetup(TransLine."Transfer-to Code",Location)
- Source: AllObjects.txt:2886444
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Transfer-to Code [Field 37, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine."Transfer-to Code", Location
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Use As In-Transit"
- Source: AllObjects.txt:2886445
- Table field references:
  - Location -> Table 14 (Location).Use As In-Transit [Field 5724, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GetLocationSetup(TransLine."Transfer-to Code",Location)) = True
    - Unresolved incoming values: Location."Use As In-Transit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine."Qty. in Transit (Base)" <= TransLine."Whse. Inbnd. Otsdg. Qty (Base)"
- Source: AllObjects.txt:2886447
- Table field references:
  - TransLine.Qty. in Transit (Base) Whse. Inbnd. Otsdg. Qty (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GetLocationSetup(TransLine."Transfer-to Code",Location)) = True -> IF (Location."Use As In-Transit") = True
    - Unresolved incoming values: TransLine."Qty. in Transit (Base)", TransLine."Whse. Inbnd. Otsdg. Qty (Base)"
  - Incoming path 2: IF (Location.GetLocationSetup(TransLine."Transfer-to Code",Location)) = True -> IF (Location."Use As In-Transit") = False
    - Unresolved incoming values: TransLine."Qty. in Transit (Base)", TransLine."Whse. Inbnd. Otsdg. Qty (Base)"
  - Incoming path 3: IF (Location.GetLocationSetup(TransLine."Transfer-to Code",Location)) = False
    - Unresolved incoming values: TransLine."Qty. in Transit (Base)", TransLine."Whse. Inbnd. Otsdg. Qty (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.FromPurchLine2ShptLine

IF condition: FINDLAST
- Source: AllObjects.txt:2886052
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Document Type" = PurchLine."Document Type"::Order
- Source: AllObjects.txt:2886072
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: PurchLine."Document Type"
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: PurchLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Document Type" = PurchLine."Document Type"::"Return Order"
- Source: AllObjects.txt:2886074
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True
    - Unresolved incoming values: PurchLine."Document Type"
  - Incoming path 2: IF (FINDLAST) = False -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True
    - Unresolved incoming values: PurchLine."Document Type"
  - Incoming path 3: IF (FINDLAST) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = False
    - Unresolved incoming values: PurchLine."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeader."Shipment Date" = 0D
- Source: AllObjects.txt:2886076
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
  - Incoming path 2: IF (FINDLAST) = False -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
  - Incoming path 3: IF (FINDLAST) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = False -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" = WhseShptHeader."Location Code"
- Source: AllObjects.txt:2886082
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Location Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True
    - Unresolved incoming values: WhseShptHeader."Location Code"
  - Incoming path 2: IF (FINDLAST) = False -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True
    - Unresolved incoming values: WhseShptHeader."Location Code"
  - Incoming path 3: IF (FINDLAST) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = False -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True
    - Unresolved incoming values: WhseShptHeader."Location Code"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = ''
- Source: AllObjects.txt:2886084
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = False -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = False -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.FromSalesLine2ShptLine

IF condition: SalesLine."Document Type" = SalesLine."Document Type"::Order
- Source: AllObjects.txt:2885851
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.AsmToOrderExists(AsmHeader)
- Source: AllObjects.txt:2885861
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True
    - Unresolved incoming values: AsmHeader
  - Incoming path 2: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = False
    - Unresolved incoming values: AsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOWhseShptLineQtyBase > 0
- Source: AllObjects.txt:2885864
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - ATOWhseShptLineQtyBase := AsmHeader."Remaining Quantity (Base)" - SalesLine."ATO Whse. Outstd. Qty. (Base)" (source line 2885863)
      - Upstream AsmHeader."Remaining Quantity (Base)" has no tracked assignment on this path
      - Upstream SalesLine."ATO Whse. Outstd. Qty. (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = False -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - ATOWhseShptLineQtyBase := AsmHeader."Remaining Quantity (Base)" - SalesLine."ATO Whse. Outstd. Qty. (Base)" (source line 2885863)
      - Upstream AsmHeader."Remaining Quantity (Base)" has no tracked assignment on this path
      - Upstream SalesLine."ATO Whse. Outstd. Qty. (Base)" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateShptLineFromSalesLine(WhseShptHeader,SalesLine,ATOWhseShptLineQty,ATOWhseShptLineQtyBase,TRUE)
- Source: AllObjects.txt:2885865
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True -> IF (ATOWhseShptLineQtyBase > 0) = True
    - ATOWhseShptLineQtyBase := AsmHeader."Remaining Quantity (Base)" - SalesLine."ATO Whse. Outstd. Qty. (Base)" (source line 2885863)
      - Upstream AsmHeader."Remaining Quantity (Base)" has no tracked assignment on this path
      - Upstream SalesLine."ATO Whse. Outstd. Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptHeader, SalesLine, ATOWhseShptLineQty
  - Incoming path 2: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = False -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True -> IF (ATOWhseShptLineQtyBase > 0) = True
    - ATOWhseShptLineQtyBase := AsmHeader."Remaining Quantity (Base)" - SalesLine."ATO Whse. Outstd. Qty. (Base)" (source line 2885863)
      - Upstream AsmHeader."Remaining Quantity (Base)" has no tracked assignment on this path
      - Upstream SalesLine."ATO Whse. Outstd. Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptHeader, SalesLine, ATOWhseShptLineQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalOutstandingWhseShptQtyBase > 0
- Source: AllObjects.txt:2885871
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True -> IF (ATOWhseShptLineQtyBase > 0) = True -> IF (NOT CreateShptLineFromSalesLine(WhseShptHeader,SalesLine,ATOWhseShptLineQty,ATOWhseShptLineQtyBase,…) = True
    - Unresolved incoming values: TotalOutstandingWhseShptQtyBase
  - Incoming path 2: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = False -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True -> IF (ATOWhseShptLineQtyBase > 0) = True -> IF (NOT CreateShptLineFromSalesLine(WhseShptHeader,SalesLine,ATOWhseShptLineQty,ATOWhseShptLineQtyBase,…) = True
    - Unresolved incoming values: TotalOutstandingWhseShptQtyBase
  - Incoming path 3: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True -> IF (ATOWhseShptLineQtyBase > 0) = True -> IF (NOT CreateShptLineFromSalesLine(WhseShptHeader,SalesLine,ATOWhseShptLineQty,ATOWhseShptLineQtyBase,…) = False
    - Unresolved incoming values: TotalOutstandingWhseShptQtyBase
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.FromServiceLine2ShptLine

IF condition: FINDLAST
- Source: AllObjects.txt:2886005
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceLine."Document Type" = ServiceLine."Document Type"::Order
- Source: AllObjects.txt:2886024
- Table field references:
  - ServiceLine -> Table 5902 (Service Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: ServiceLine."Document Type"
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: ServiceLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeader."Shipment Date" = 0D
- Source: AllObjects.txt:2886026
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (ServiceLine."Document Type" = ServiceLine."Document Type"::Order) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
  - Incoming path 2: IF (FINDLAST) = False -> IF (ServiceLine."Document Type" = ServiceLine."Document Type"::Order) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
  - Incoming path 3: IF (FINDLAST) = True -> IF (ServiceLine."Document Type" = ServiceLine."Document Type"::Order) = False
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" = WhseShptHeader."Location Code"
- Source: AllObjects.txt:2886033
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Location Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (ServiceLine."Document Type" = ServiceLine."Document Type"::Order) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True
    - Unresolved incoming values: WhseShptHeader."Location Code"
  - Incoming path 2: IF (FINDLAST) = False -> IF (ServiceLine."Document Type" = ServiceLine."Document Type"::Order) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True
    - Unresolved incoming values: WhseShptHeader."Location Code"
  - Incoming path 3: IF (FINDLAST) = True -> IF (ServiceLine."Document Type" = ServiceLine."Document Type"::Order) = False -> IF (WhseShptHeader."Shipment Date" = 0D) = True
    - Unresolved incoming values: WhseShptHeader."Location Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = ''
- Source: AllObjects.txt:2886035
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (ServiceLine."Document Type" = ServiceLine."Document Type"::Order) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = False -> IF (ServiceLine."Document Type" = ServiceLine."Document Type"::Order) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> IF (ServiceLine."Document Type" = ServiceLine."Document Type"::Order) = False -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.FromTransLine2ShptLine

IF condition: FINDLAST
- Source: AllObjects.txt:2886175
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeader."Shipment Date" = 0D
- Source: AllObjects.txt:2886195
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransHeader.GET(TransLine."Document No.")
- Source: AllObjects.txt:2886201
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Document No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True
    - Unresolved incoming values: TransLine."Document No."
  - Incoming path 2: IF (FINDLAST) = False -> IF (WhseShptHeader."Shipment Date" = 0D) = True
    - Unresolved incoming values: TransLine."Document No."
  - Incoming path 3: IF (FINDLAST) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = False
    - Unresolved incoming values: TransLine."Document No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" = WhseShptHeader."Location Code"
- Source: AllObjects.txt:2886203
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Location Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF (TransHeader.GET(TransLine."Document No.")) = True
    - Unresolved incoming values: WhseShptHeader."Location Code"
  - Incoming path 2: IF (FINDLAST) = False -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF (TransHeader.GET(TransLine."Document No.")) = True
    - Unresolved incoming values: WhseShptHeader."Location Code"
  - Incoming path 3: IF (FINDLAST) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = False -> IF (TransHeader.GET(TransLine."Document No.")) = True
    - Unresolved incoming values: WhseShptHeader."Location Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = ''
- Source: AllObjects.txt:2886205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF (TransHeader.GET(TransLine."Document No.")) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = False -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF (TransHeader.GET(TransLine."Document No.")) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = False -> IF (TransHeader.GET(TransLine."Document No.")) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransLine.Owner <> '')
- Source: AllObjects.txt:2886208
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Owner [Field 50035, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF (TransHeader.GET(TransLine."Document No.")) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True -> IF ("Bin Code" = '') = True
    - Unresolved incoming values: TransLine.Owner
  - Incoming path 2: IF (FINDLAST) = False -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF (TransHeader.GET(TransLine."Document No.")) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True -> IF ("Bin Code" = '') = True
    - Unresolved incoming values: TransLine.Owner
  - Incoming path 3: IF (FINDLAST) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = False -> IF (TransHeader.GET(TransLine."Document No.")) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True -> IF ("Bin Code" = '') = True
    - Unresolved incoming values: TransLine.Owner
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.PurchLine2ReceiptLine

IF condition: FINDLAST
- Source: AllObjects.txt:2886102
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine."Document Type"
- Source: AllObjects.txt:2886120
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" = WhseReceiptHeader."Location Code"
- Source: AllObjects.txt:2886134
- Table field references:
  - WhseReceiptHeader -> Table 7316 (Warehouse Receipt Header).Location Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::Order)
    - Unresolved incoming values: WhseReceiptHeader."Location Code"
  - Incoming path 2: IF (FINDLAST) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::"Return Order")
    - Unresolved incoming values: WhseReceiptHeader."Location Code"
  - Incoming path 3: IF (FINDLAST) = True -> CASE PurchLine."Document Type" unmatched
    - Unresolved incoming values: WhseReceiptHeader."Location Code"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = ''
- Source: AllObjects.txt:2886136
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::Order) -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::"Return Order") -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> CASE PurchLine."Document Type" unmatched -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Document Type" = PurchLine."Document Type"::Order
- Source: AllObjects.txt:2886145
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::Order) -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True -> IF ("Bin Code" = '') = True
    - Unresolved incoming values: PurchLine."Document Type"
  - Incoming path 2: IF (FINDLAST) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::"Return Order") -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True -> IF ("Bin Code" = '') = True
    - Unresolved incoming values: PurchLine."Document Type"
  - Incoming path 3: IF (FINDLAST) = True -> CASE PurchLine."Document Type" unmatched -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True -> IF ("Bin Code" = '') = True
    - Unresolved incoming values: PurchLine."Document Type"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeaderRec.FINDFIRST
- Source: AllObjects.txt:2886150
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::Order) -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True -> IF ("Bin Code" = '') = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True
    - Unresolved incoming values: PurchHeaderRec.FINDFIRST
  - Incoming path 2: IF (FINDLAST) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::"Return Order") -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True -> IF ("Bin Code" = '') = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True
    - Unresolved incoming values: PurchHeaderRec.FINDFIRST
  - Incoming path 3: IF (FINDLAST) = True -> CASE PurchLine."Document Type" unmatched -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True -> IF ("Bin Code" = '') = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True
    - Unresolved incoming values: PurchHeaderRec.FINDFIRST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.SalesLine2ReceiptLine

IF condition: FINDLAST
- Source: AllObjects.txt:2885946
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine."Document Type"
- Source: AllObjects.txt:2885964
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" = WhseReceiptHeader."Location Code"
- Source: AllObjects.txt:2885978
- Table field references:
  - WhseReceiptHeader -> Table 7316 (Warehouse Receipt Header).Location Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::Order)
    - Unresolved incoming values: WhseReceiptHeader."Location Code"
  - Incoming path 2: IF (FINDLAST) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::"Return Order")
    - Unresolved incoming values: WhseReceiptHeader."Location Code"
  - Incoming path 3: IF (FINDLAST) = True -> CASE SalesLine."Document Type" unmatched
    - Unresolved incoming values: WhseReceiptHeader."Location Code"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = ''
- Source: AllObjects.txt:2885980
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::Order) -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::"Return Order") -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> CASE SalesLine."Document Type" unmatched -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.TransLine2ReceiptLine

IF condition: FINDLAST
- Source: AllObjects.txt:2886230
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" = WhseReceiptHeader."Location Code"
- Source: AllObjects.txt:2886253
- Table field references:
  - WhseReceiptHeader -> Table 7316 (Warehouse Receipt Header).Location Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: WhseReceiptHeader."Location Code"
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: WhseReceiptHeader."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = ''
- Source: AllObjects.txt:2886255
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = False -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> IF ("Location Code" = WhseReceiptHeader."Location Code") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_TransfHeader.FINDFIRST
- Source: AllObjects.txt:2886263
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True -> IF ("Bin Code" = '') = True
    - Unresolved incoming values: lRec_TransfHeader.FINDFIRST
  - Incoming path 2: IF (FINDLAST) = False -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True -> IF ("Bin Code" = '') = True
    - Unresolved incoming values: lRec_TransfHeader.FINDFIRST
  - Incoming path 3: IF (FINDLAST) = True -> IF ("Location Code" = WhseReceiptHeader."Location Code") = False -> IF ("Bin Code" = '') = True
    - Unresolved incoming values: lRec_TransfHeader.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireReceive

IF condition: Location.GET(LocationCode)
- Source: AllObjects.txt:1652
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireShipment

IF condition: Location.GET(LocationCode)
- Source: AllObjects.txt:1636
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7316.SortWhseDoc

CASE condition: "Sorting Method"
- Source: AllObjects.txt:193748
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:193755
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin")
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptLine.FIND('-')
- Source: AllObjects.txt:193764
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::Item)
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::Document)
  - Incoming path 3: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin") -> IF (Location."Bin Mandatory") = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7320.SortWhseDoc

CASE condition: "Sorting Method"
- Source: AllObjects.txt:195483
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:195491
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin")
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FIND('-')
- Source: AllObjects.txt:195502
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::Item)
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::Document)
  - Incoming path 3: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin") -> IF (Location."Bin Mandatory") = True
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CreateShptLine

IF condition: "Assemble to Order"
- Source: AllObjects.txt:2886290
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired OR WhseLNRequired
- Source: AllObjects.txt:2886297
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Assemble to Order") = False
    - Unresolved incoming values: WhseSNRequired, WhseLNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CreateShptLineFromSalesLine

IF condition: FINDLAST
- Source: AllObjects.txt:2885888
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: AllObjects.txt:2885908
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Document Type" = SalesLine."Document Type"::Order
- Source: AllObjects.txt:2885916
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesLine."Document Type"
  - Incoming path 2: IF (FINDLAST) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesLine."Document Type"
  - Incoming path 3: IF (FINDLAST) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False
    - Unresolved incoming values: SalesLine."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Document Type" = SalesLine."Document Type"::"Return Order"
- Source: AllObjects.txt:2885918
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True
    - Unresolved incoming values: SalesLine."Document Type"
  - Incoming path 2: IF (FINDLAST) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True
    - Unresolved incoming values: SalesLine."Document Type"
  - Incoming path 3: IF (FINDLAST) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True
    - Unresolved incoming values: SalesLine."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeader."Shipment Date" = 0D
- Source: AllObjects.txt:2885920
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
  - Incoming path 2: IF (FINDLAST) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
  - Incoming path 3: IF (FINDLAST) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" = WhseShptHeader."Location Code"
- Source: AllObjects.txt:2885927
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Location Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True
    - Unresolved incoming values: WhseShptHeader."Location Code"
  - Incoming path 2: IF (FINDLAST) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True
    - Unresolved incoming values: WhseShptHeader."Location Code"
  - Incoming path 3: IF (FINDLAST) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True
    - Unresolved incoming values: WhseShptHeader."Location Code"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = ''
- Source: AllObjects.txt:2885929
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.SetQtysOnShptLine

IF condition: Location.GET("Location Code")
- Source: AllObjects.txt:2886316
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2886317
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GET("Location Code")) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.UpdateReceiptLine

IF condition: WhseReceiptHeader."Bin Code" <> ''
- Source: AllObjects.txt:2886359
- Table field references:
  - WhseReceiptHeader -> Table 7316 (Warehouse Receipt Header).Bin Code [Field 9, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseReceiptHeader."Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseReceiptHeader."Cross-Dock Zone Code" <> ''
- Source: AllObjects.txt:2886361
- Table field references:
  - WhseReceiptHeader -> Table 7316 (Warehouse Receipt Header).Cross-Dock Zone Code [Field 16, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseReceiptHeader."Bin Code" <> '') = True
    - Unresolved incoming values: WhseReceiptHeader."Cross-Dock Zone Code"
  - Incoming path 2: IF (WhseReceiptHeader."Bin Code" <> '') = False
    - Unresolved incoming values: WhseReceiptHeader."Cross-Dock Zone Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseReceiptHeader."Cross-Dock Bin Code" <> ''
- Source: AllObjects.txt:2886363
- Table field references:
  - WhseReceiptHeader -> Table 7316 (Warehouse Receipt Header).Cross-Dock Bin Code [Field 17, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseReceiptHeader."Bin Code" <> '') = True -> IF (WhseReceiptHeader."Cross-Dock Zone Code" <> '') = True
    - Unresolved incoming values: WhseReceiptHeader."Cross-Dock Bin Code"
  - Incoming path 2: IF (WhseReceiptHeader."Bin Code" <> '') = False -> IF (WhseReceiptHeader."Cross-Dock Zone Code" <> '') = True
    - Unresolved incoming values: WhseReceiptHeader."Cross-Dock Bin Code"
  - Incoming path 3: IF (WhseReceiptHeader."Bin Code" <> '') = True -> IF (WhseReceiptHeader."Cross-Dock Zone Code" <> '') = False
    - Unresolved incoming values: WhseReceiptHeader."Cross-Dock Bin Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.UpdateShptLine

IF condition: WhseShptHeader."Bin Code" <> ''
- Source: AllObjects.txt:2886349
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Bin Code [Field 12, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptHeader."Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5775.GetSourceDocument

CASE condition: SourceType
- Source: AllObjects.txt:2890378
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: AllObjects.txt:2890380
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: AllObjects.txt:2890391
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: AllObjects.txt:2890410
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: AllObjects.txt:2890417
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.GetLocationSetup

IF condition: NOT GET(LocationCode)
- Source: AllObjects.txt:1668
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 18.CustBlockedErrorMessage

IF condition: Transaction
- Source: AllObjects.txt:4260
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: AllObjects.txt:19610
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5902.GetShipmentDate

IF condition: Location.GET("Location Code")
- Source: AllObjects.txt:170834
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7316.GetLocation

IF condition: LocationCode = ''
- Source: AllObjects.txt:193912
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:193915
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7320.GetLocation

IF condition: LocationCode = ''
- Source: AllObjects.txt:195565
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:195568
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 12 | 0 |
| Table 111 — Sales Shipment Line | READ | 2 | 0 |
| Table 14 — Location | READ | 25 | 0 |
| Table 15 — G/L Account | READ | 5 | 0 |
| Table 156 — Resource | READ | 7 | 0 |
| Table 167 — Job | READ | 3 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 39 | 1 |
| Table 200 — Work Type | READ | 2 | 0 |
| Table 204 — Unit of Measure | READ | 3 | 0 |
| Table 205 — Resource Unit of Measure | READ | 2 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 9 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 11 | 0 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 1 | 0 |
| Table 290 — VAT Amount Line | READ | 6 | 0 |
| Table 30 — Item Translation | READ | 2 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 5 | 0 |
| Table 313 — Inventory Setup | READ | 3 | 0 |
| Table 32 — Item Ledger Entry | READ | 37 | 0 |
| Table 325 — VAT Posting Setup | READ | 3 | 0 |
| Table 330 — Currency Exchange Rate | READ | 3 | 0 |
| Table 337 — Reservation Entry | READ | 10 | 1 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 18 | 1 |
| Table 37 — Sales Line | READ | 68 | 1 |
| Table 38 — Purchase Header | READ | 3 | 1 |
| Table 39 — Purchase Line | READ | 4 | 1 |
| Table 4 — Currency | READ | 11 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 4 | 0 |
| Table 43 — Purch. Comment Line | READ | 5 | 1 |
| Table 44 — Sales Comment Line | READ | 12 | 1 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50032 — Penerimaan Barang Line | READ | 6 | 1 |
| Table 50033 — Penerimaan Barang Application | READ | 10 | 1 |
| Table 5050 — Contact | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 16 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 6 | 0 |
| Table 5406 — Prod. Order Line | READ | 1 | 0 |
| Table 5407 — Prod. Order Component | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 2 | 0 |
| Table 5717 — Item Cross Reference | READ | 15 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 2 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5740 — Transfer Header | READ | 4 | 1 |
| Table 5741 — Transfer Line | READ | 5 | 1 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5748 — Inventory Comment Line | READ | 4 | 1 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 4 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | READ | 2 | 0 |
| Table 5769 — Warehouse Setup | READ | 17 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 10 | 1 |
| Table 5790 — Shipping Agent Services | READ | 4 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 31 | 0 |
| Table 5900 — Service Header | READ | 11 | 0 |
| Table 5901 — Service Item Line | READ | 24 | 0 |
| Table 5902 — Service Line | READ | 57 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5907 — Service Ledger Entry | READ | 1 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 0 |
| Table 5917 — Fault Reason Code | READ | 4 | 0 |
| Table 5936 — Service Document Register | READ | 9 | 0 |
| Table 5940 — Service Item | READ | 8 | 0 |
| Table 5941 — Service Item Component | READ | 2 | 0 |
| Table 5965 — Service Contract Header | READ | 11 | 0 |
| Table 5966 — Contract Group | READ | 1 | 0 |
| Table 5990 — Service Shipment Header | READ | 10 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 6635 — Return Reason | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 2 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 9 | 0 |
| Table 7302 — Bin Content | READ | 2 | 0 |
| Table 7303 — Bin Type | READ | 1 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 17 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 21 | 1 |
| Table 7317 — Warehouse Receipt Line | READ | 27 | 1 |
| Table 7318 — Posted Whse. Receipt Header | READ | 4 | 1 |
| Table 7320 — Warehouse Shipment Header | READ | 20 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 35 | 0 |
| Table 7325 — Whse. Pick Request | READ | 4 | 0 |
| Table 7354 — Bin | READ | 7 | 0 |
| Table 800 — Online Map Setup | READ | 2 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 900 — Assembly Header | READ | 2 | 0 |
| Table 901 — Assembly Line | READ | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 3 | 0 |
| Table 97 — Comment Line | READ | 9 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 99000754 — Work Center | READ | 3 | 0 |
| Table 99000880 — Order Promising Line | READ | 4 | 0 |
| Table 14 — Location | REF | 7 | 0 |
| Table 167 — Job | REF | 6 | 0 |
| Table 18 — Customer | REF | 7 | 0 |
| Table 210 — Job Journal Line | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 17 | 1 |
| Table 39 — Purchase Line | REF | 11 | 1 |
| Table 5406 — Prod. Order Line | REF | 1 | 0 |
| Table 5407 — Prod. Order Component | REF | 3 | 0 |
| Table 5714 — Responsibility Center | REF | 6 | 0 |
| Table 5741 — Transfer Line | REF | 10 | 1 |
| Table 5902 — Service Line | REF | 10 | 0 |
| Table 7316 — Warehouse Receipt Header | REF | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | REF | 3 | 1 |
| Table 7319 — Posted Whse. Receipt Line | REF | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | REF | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 2 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 1 | 0 |
| Table 900 — Assembly Header | REF | 1 | 0 |
| Table 901 — Assembly Line | REF | 3 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 1001 — Job Task | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 63 | 0 |
| Table 15 — G/L Account | RELATION | 3 | 0 |
| Table 156 — Resource | RELATION | 8 | 0 |
| Table 167 — Job | RELATION | 8 | 1 |
| Table 18 — Customer | RELATION | 15 | 1 |
| Table 200 — Work Type | RELATION | 2 | 0 |
| Table 204 — Unit of Measure | RELATION | 2 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 2 | 0 |
| Table 222 — Ship-to Address | RELATION | 3 | 1 |
| Table 225 — Post Code | RELATION | 10 | 1 |
| Table 250 — Gen. Business Posting Group | RELATION | 3 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 2 | 0 |
| Table 258 — Transaction Type | RELATION | 2 | 0 |
| Table 259 — Transport Method | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 42 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 2 | 0 |
| Table 284 — Area | RELATION | 4 | 0 |
| Table 285 — Transaction Specification | RELATION | 2 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 4 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 5 | 0 |
| Table 318 — Tax Area | RELATION | 4 | 0 |
| Table 321 — Tax Group | RELATION | 3 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 3 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 340 — Customer Discount Group | RELATION | 3 | 0 |
| Table 348 — Dimension | RELATION | 11 | 1 |
| Table 349 — Dimension Value | RELATION | 11 | 1 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 2 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 4 | 0 |
| Table 413 — IC Partner | RELATION | 2 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 50031 — Penerimaan Barang Header | RELATION | 1 | 1 |
| Table 5050 — Contact | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 4 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 4 | 0 |
| Table 560 — VAT Clause | RELATION | 2 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 3 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 2 | 0 |
| Table 5723 — Product Group | RELATION | 3 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 4 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 5900 — Service Header | RELATION | 1 | 0 |
| Table 5901 — Service Item Line | RELATION | 1 | 0 |
| Table 5902 — Service Line | RELATION | 1 | 0 |
| Table 5905 — Service Cost | RELATION | 1 | 0 |
| Table 5915 — Fault Area | RELATION | 1 | 0 |
| Table 5916 — Symptom Code | RELATION | 1 | 0 |
| Table 5917 — Fault Reason Code | RELATION | 1 | 0 |
| Table 5918 — Fault Code | RELATION | 1 | 0 |
| Table 5919 — Resolution Code | RELATION | 1 | 0 |
| Table 5940 — Service Item | RELATION | 2 | 0 |
| Table 5957 — Service Zone | RELATION | 1 | 0 |
| Table 5965 — Service Contract Header | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 3 | 0 |
| Table 6080 — Service Price Group | RELATION | 1 | 0 |
| Table 6082 — Service Price Adjustment Group | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 2 | 0 |
| Table 7 — Standard Text | RELATION | 2 | 0 |
| Table 7300 — Zone | RELATION | 27 | 0 |
| Table 7301 — Warehouse Employee | RELATION | 2 | 0 |
| Table 7302 — Bin Content | RELATION | 3 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | RELATION | 1 | 0 |
| Table 7322 — Posted Whse. Shipment Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 29 | 0 |
| Table 7600 — Base Calendar | RELATION | 2 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 2 | 0 |
| Table 950 — Time Sheet Header | RELATION | 1 | 0 |
| Table 951 — Time Sheet Line | RELATION | 1 | 0 |
| Table 952 — Time Sheet Detail | RELATION | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 0 |
| Table 38 — Purchase Header | SOURCE | 1 | 0 |
| Table 39 — Purchase Line | SOURCE | 1 | 0 |
| Table 5740 — Transfer Header | SOURCE | 1 | 0 |
| Table 5741 — Transfer Line | SOURCE | 1 | 0 |
| Table 5765 — Warehouse Request | SOURCE | 1 | 0 |
| Table 5900 — Service Header | SOURCE | 1 | 0 |
| Table 5902 — Service Line | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 4 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 14 — Location | VAR | 22 | 0 |
| Table 15 — G/L Account | VAR | 4 | 0 |
| Table 156 — Resource | VAR | 5 | 0 |
| Table 167 — Job | VAR | 3 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 14 | 0 |
| Table 200 — Work Type | VAR | 2 | 0 |
| Table 202 — Resource Cost | VAR | 2 | 0 |
| Table 204 — Unit of Measure | VAR | 2 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 2 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 3 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 2 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 14 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 6 | 0 |
| Table 30 — Item Translation | VAR | 2 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 0 |
| Table 313 — Inventory Setup | VAR | 3 | 0 |
| Table 32 — Item Ledger Entry | VAR | 18 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 3 | 0 |
| Table 337 — Reservation Entry | VAR | 4 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 15 | 0 |
| Table 37 — Sales Line | VAR | 23 | 1 |
| Table 38 — Purchase Header | VAR | 1 | 1 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 7 | 0 |
| Table 4 — Currency | VAR | 12 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 2 | 0 |
| Table 43 — Purch. Comment Line | VAR | 1 | 1 |
| Table 44 — Sales Comment Line | VAR | 3 | 1 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 50032 — Penerimaan Barang Line | VAR | 2 | 1 |
| Table 50033 — Penerimaan Barang Application | VAR | 2 | 1 |
| Table 5050 — Contact | VAR | 3 | 0 |
| Table 5054 — Contact Business Relation | VAR | 4 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5717 — Item Cross Reference | VAR | 5 | 0 |
| Table 5718 — Nonstock Item | VAR | 2 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 2 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 7 | 0 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 1 | 1 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 1 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 6 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 3 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 3 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 7 | 0 |
| Table 5901 — Service Item Line | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 15 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5907 — Service Ledger Entry | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 5917 — Fault Reason Code | VAR | 1 | 0 |
| Table 5936 — Service Document Register | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 3 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 3 | 0 |
| Table 5966 — Contract Group | VAR | 1 | 0 |
| Table 5972 — Contract/Service Discount | VAR | 1 | 0 |
| Table 5990 — Service Shipment Header | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 2 | 0 |
| Table 6661 — Return Receipt Line | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 2 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 3 | 0 |
| Table 7302 — Bin Content | VAR | 2 | 0 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 7312 — Warehouse Entry | VAR | 5 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 19 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 16 | 1 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 2 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 1 |
| Table 7320 — Warehouse Shipment Header | VAR | 23 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 16 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 2 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 2 | 0 |
| Table 7354 — Bin | VAR | 8 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 800 — Online Map Setup | VAR | 2 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 900 — Assembly Header | VAR | 8 | 0 |
| Table 901 — Assembly Line | VAR | 1 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 4 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 97 — Comment Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000880 — Order Promising Line | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 12 | 0 |
| Table 337 — Reservation Entry | WRITE | 2 | 1 |
| Table 36 — Sales Header | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 50032 — Penerimaan Barang Line | WRITE | 2 | 1 |
| Table 50033 — Penerimaan Barang Application | WRITE | 2 | 1 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | WRITE | 1 | 0 |
| Table 5770 — Warehouse Comment Line | WRITE | 6 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 3 | 0 |
| Table 5902 — Service Line | WRITE | 4 | 0 |
| Table 5907 — Service Ledger Entry | WRITE | 1 | 0 |
| Table 5936 — Service Document Register | WRITE | 2 | 0 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5965 — Service Contract Header | WRITE | 2 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | WRITE | 5 | 1 |
| Table 7317 — Warehouse Receipt Line | WRITE | 4 | 1 |
| Table 7320 — Warehouse Shipment Header | WRITE | 4 | 1 |
| Table 7321 — Warehouse Shipment Line | WRITE | 3 | 0 |
| Table 7325 — Whse. Pick Request | WRITE | 2 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 2 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5750.CreateShptLineFromSalesLine | CHANGED | Codeunit 5750.CreateShptLine | MODIFIED_STANDARD |
| Codeunit 5750.CreateShptLineFromSalesLine | CHANGED | Codeunit 5750.SetQtysOnShptLine | MODIFIED_STANDARD |
| Codeunit 5750.CreateShptLineFromSalesLine | CHANGED | Codeunit 5750.UpdateShptLine | MODIFIED_STANDARD |
| Codeunit 5750.CreateShptLineFromSalesLine | CHANGED | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 5750.FromPurchLine2ShptLine | CHANGED | Codeunit 5750.CreateShptLine | MODIFIED_STANDARD |
| Codeunit 5750.FromPurchLine2ShptLine | CHANGED | Codeunit 5750.SetQtysOnShptLine | MODIFIED_STANDARD |
| Codeunit 5750.FromPurchLine2ShptLine | CHANGED | Codeunit 5750.UpdateShptLine | MODIFIED_STANDARD |
| Codeunit 5750.FromPurchLine2ShptLine | CHANGED | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 5750.FromSalesLine2ShptLine | CHANGED | Table 37.AsmToOrderExists | MODIFIED_STANDARD |
| Codeunit 5750.FromServiceLine2ShptLine | MODIFIED_STANDARD | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 5750.FromServiceLine2ShptLine | MODIFIED_STANDARD | Table 5902.GetDueDate | STANDARD_UNCHANGED |
| Codeunit 5750.FromServiceLine2ShptLine | MODIFIED_STANDARD | Table 5902.GetShipmentDate | STANDARD_UNCHANGED |
| Codeunit 5750.FromTransLine2ShptLine | CHANGED | Codeunit 5750.CreateShptLine | MODIFIED_STANDARD |
| Codeunit 5750.FromTransLine2ShptLine | CHANGED | Codeunit 5750.SetQtysOnShptLine | MODIFIED_STANDARD |
| Codeunit 5750.FromTransLine2ShptLine | CHANGED | Codeunit 5750.UpdateShptLine | MODIFIED_STANDARD |
| Codeunit 5750.FromTransLine2ShptLine | CHANGED | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 5750.PurchLine2ReceiptLine | CHANGED | Codeunit 5750.CreateReceiptLine | MODIFIED_STANDARD |
| Codeunit 5750.PurchLine2ReceiptLine | CHANGED | Codeunit 5750.SetQtysOnRcptLine | MODIFIED_STANDARD |
| Codeunit 5750.PurchLine2ReceiptLine | CHANGED | Codeunit 5750.UpdateReceiptLine | MODIFIED_STANDARD |
| Codeunit 5750.PurchLine2ReceiptLine | CHANGED | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 5750.SalesLine2ReceiptLine | CHANGED | Codeunit 5750.CreateReceiptLine | MODIFIED_STANDARD |
| Codeunit 5750.SalesLine2ReceiptLine | CHANGED | Codeunit 5750.SetQtysOnRcptLine | MODIFIED_STANDARD |
| Codeunit 5750.SalesLine2ReceiptLine | CHANGED | Codeunit 5750.UpdateReceiptLine | MODIFIED_STANDARD |
| Codeunit 5750.SalesLine2ReceiptLine | CHANGED | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 5750.TransLine2ReceiptLine | CHANGED | Codeunit 5750.CreateReceiptLine | MODIFIED_STANDARD |
| Codeunit 5750.TransLine2ReceiptLine | CHANGED | Codeunit 5750.SetQtysOnRcptLine | MODIFIED_STANDARD |
| Codeunit 5750.TransLine2ReceiptLine | CHANGED | Codeunit 5750.UpdateReceiptLine | MODIFIED_STANDARD |
| Codeunit 5750.TransLine2ReceiptLine | CHANGED | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Report 5753.CreateReceiptHeader | CHANGED | Report 5753.TransferReceiptSourceInfo | ADDED |
| Report 5753.CreateShptHeader | CHANGED | Report 5753.TransferShipmentSourceInfo | ADDED |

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

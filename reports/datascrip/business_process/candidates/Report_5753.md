# NAV Business Process: Report 5753

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 5753`
- Maximum call depth: `5`
- Procedures discovered: `65`
- CALL edges: `89`
- Procedures with condition analysis: `65`
- Table metadata loaded: `235`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 65 |
| Call edges | 89 |
| Tables referenced | 235 |
| Unresolved call targets | 0 |
| Table usage DELETE | 14 |
| Table usage DELETEALL | 67 |
| Table usage INSERT | 45 |
| Table usage MODIFY | 65 |
| Table usage MODIFYALL | 7 |
| Table usage READ | 1625 |
| Table usage REF | 223 |
| Table usage RELATION | 429 |
| Table usage SOURCE | 9 |
| Table usage VALIDATE | 79 |
| Table usage VAR | 880 |
| Table usage WRITE | 198 |
| Source effect commit | 1 |
| Source effect error | 3 |
| Source effect exit | 60 |
| Source effect record_calculation | 8 |
| Source effect record_filter | 96 |
| Source effect record_lookup | 16 |
| Source effect record_validation | 13 |
| Source effect record_write | 23 |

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
| Table 7316 | INSERT | 1 |
| Table 7316 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5753.txt:516` — `WhseReceiptHeader.INSERT(TRUE);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5753.txt:519` — `COMMIT;`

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
| Table 7320 | INSERT | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5753.txt:500` — `WhseShptHeader.INSERT(TRUE);`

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
  - Evidence: `Report5753.txt:489` — `EXIT(Completed);`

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
| Table 7316 | MODIFY | 3 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 7316 | WRITE | 3 |

**Source-level effects by branch**

- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:831` — `WhseReceiptHeader.MODIFY;`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:846` — `WhseReceiptHeader.MODIFY;`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:861` — `WhseReceiptHeader.MODIFY;`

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
| Table 5770 | DELETEALL | 1 |
| Table 5770 | INSERT | 3 |
| Table 7320 | MODIFY | 3 |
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
  - Evidence: `Report5753.txt:643` — `WhseShptHeader.MODIFY;`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:694` — `WhseShptHeader.MODIFY;`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:743` — `WhseShptHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5753.txt:749` — `tWCL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5753.txt:750` — `tWCL.SETRANGE("Table Name", tWCL."Table Name"::"Whse. Shipment");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5753.txt:751` — `tWCL.SETRANGE(Type, tWCL.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5753.txt:752` — `tWCL.SETRANGE("No.", WhseShptHeader."No.");`
- **record_write** — IF (tWCL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:753` — `tWCL.DELETEALL();`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:758` — `tSCL.RESET;`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:759` — `tSCL.SETRANGE("Document Type","Sales Header"."Document Type");`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:760` — `tSCL.SETRANGE("No.", "Sales Header"."No.");`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:761` — `tSCL.SETRANGE("Document Line No.", 0);`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:772` — `tWCL.INSERT;`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:778` — `tPCL.RESET;`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:779` — `tPCL.SETRANGE("Document Type","Purchase Header"."Document Type");`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:780` — `tPCL.SETRANGE("No.", "Purchase Header"."No.");`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:781` — `tPCL.SETRANGE("Document Line No.", 0);`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:792` — `tWCL.INSERT;`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:798` — `tICL.RESET;`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:799` — `tICL.SETRANGE("Document Type", tICL."Document Type"::"Transfer Order");`
- **record_filter** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:800` — `tICL.SETRANGE("No.", "Transfer Header"."No.");`
- **record_write** — CASE ("Warehouse Request"."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report5753.txt:811` — `tWCL.INSERT;`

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
  - Evidence: `Report5753.txt:539` — `Item.GET(ItemNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5753.txt:543` — `Item.TESTFIELD(Blocked,FALSE);`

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
  - Evidence: `Codeunit5750.txt:592` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:593` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit5750.txt:551` — `SalesLine.CALCFIELDS("Whse. Outstanding Qty. (Base)");`
- **exit** — IF (ABS(SalesLine."Outstanding Qty. (Base)") <= ABS(SalesLine."Whse. Outstanding Qty. (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:553` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:554` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit5750.txt:559` — `ServiceLine.CALCFIELDS("Whse. Outstanding Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:560` — `EXIT(ABS(ServiceLine."Outstanding Qty. (Base)") > ABS(ServiceLine."Whse. Outstanding Qty. (Base)"));`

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
  - Evidence: `Codeunit5750.txt:609` — `TransLine.CALCFIELDS("Whse Outbnd. Otsdg. Qty (Base)");`
- **exit** — IF (Location.GetLocationSetup(TransLine."Transfer-from Code",Location)) THEN → IF (Location."Use As In-Transit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:613` — `EXIT;`
- **exit** — IF (TransLine."Outstanding Qty. (Base)" <= TransLine."Whse Outbnd. Otsdg. Qty (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:615` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:616` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit5750.txt:599` — `PurchLine.CALCFIELDS("Whse. Outstanding Qty. (Base)");`
- **exit** — IF (ABS(PurchLine."Outstanding Qty. (Base)") <= ABS(PurchLine."Whse. Outstanding Qty. (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:601` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:602` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit5750.txt:575` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:576` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit5750.txt:623` — `TransLine.CALCFIELDS("Whse. Inbnd. Otsdg. Qty (Base)");`
- **exit** — IF (Location.GetLocationSetup(TransLine."Transfer-to Code",Location)) THEN → IF (Location."Use As In-Transit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:627` — `EXIT;`
- **exit** — IF (TransLine."Qty. in Transit (Base)" <= TransLine."Whse. Inbnd. Otsdg. Qty (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:629` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:631` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit5750.txt:247` — `PurchLine.TESTFIELD("Unit of Measure Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:269` — `EXIT(NOT HasErrorOccured);`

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
  - Evidence: `Codeunit5750.txt:29-30` — `SalesLine.CALCFIELDS("Whse. Outstanding Qty.","ATO Whse. Outstanding Qty.",
        "Whse. Outstanding Qty. (Base)","ATO Whse. Outstd. Qty. (Base)");`
- **record_calculation** — IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:33` — `SalesLine.CALCFIELDS("Qty. On Whse. Shipment", "Qty. On Whse. Shipment (Base)");`
- **exit** — IF (SalesLine.AsmToOrderExists(AsmHeader)) THEN → IF (ATOWhseShptLineQtyBase > 0) THEN → IF (NOT CreateShptLineFromSalesLine(WhseShptHeader,SalesLine,ATOWhseShptLineQty,ATOWhseShptLineQtyBase,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:47` — `EXIT(FALSE);`
- **exit** — IF (TotalOutstandingWhseShptQtyBase > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:53` — `EXIT(CreateShptLineFromSalesLine(WhseShptHeader,SalesLine,TotalOutstandingWhseShptQty,TotalOutstandingWhseShptQtyBase,FALSE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:54` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit5750.txt:179` — `ServiceHeader.GET(ServiceLine."Document Type",ServiceLine."Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:199` — `ServiceLine.TESTFIELD("Unit of Measure Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:220` — `EXIT(NOT HasErrorOccured);`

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
  - Evidence: `Codeunit5750.txt:368` — `TransLine.TESTFIELD("Unit of Measure Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:397` — `EXIT(NOT HasErrorOccured);`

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
  - Evidence: `Codeunit5750.txt:296` — `PurchLine.TESTFIELD("Unit of Measure Code");`
- **record_filter** — IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:328` — `PurchHeaderRec.RESET;`
- **record_filter** — IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:329` — `PurchHeaderRec.SETRANGE(PurchHeaderRec."Document Type", PurchLine."Document Type");`
- **record_filter** — IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:330` — `PurchHeaderRec.SETFILTER(PurchHeaderRec."No.", PurchLine."Document No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:342` — `EXIT(NOT HasErrorOccured);`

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
  - Evidence: `Codeunit5750.txt:140` — `SalesLine.TESTFIELD("Unit of Measure Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:170` — `EXIT(NOT HasErrorOccured);`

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
  - Evidence: `Codeunit5750.txt:423` — `TransLine.TESTFIELD("Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:441` — `lRec_TransfHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:442` — `lRec_TransfHeader.SETRANGE("No.",TransLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:443` — `lRec_TransfHeader.SETFILTER("To Location Ownership",'<>%1','');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:451` — `EXIT(NOT HasErrorOccured);`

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
  - Evidence: `Table14.txt:504` — `EXIT(Location."Require Receive");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:505` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:506` — `EXIT(WhseSetup."Require Receive");`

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
  - Evidence: `Table14.txt:488` — `EXIT(Location."Require Shipment");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:489` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:490` — `EXIT(WhseSetup."Require Shipment");`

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
| Table 7317 | MODIFY | 1 |
| Table 7317 | READ | 8 |
| Table 7317 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:310` — `WhseRcptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:311` — `WhseRcptLine.SETRANGE("No.","No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:315` — `WhseRcptLine.SETCURRENTKEY("No.","Item No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::Document (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:317` — `WhseRcptLine.SETCURRENTKEY("No.","Source Document","Source No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:321` — `WhseRcptLine.SETCURRENTKEY("No.","Bin Code")`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:323` — `WhseRcptLine.SETCURRENTKEY("No.","Shelf No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Due Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:326` — `WhseRcptLine.SETCURRENTKEY("No.","Due Date");`
- **record_write** — IF (WhseRcptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:333` — `WhseRcptLine.MODIFY;`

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
| Table 7321 | MODIFY | 1 |
| Table 7321 | READ | 9 |
| Table 7321 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:407` — `WhseShptLine.SETRANGE("No.","No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:410` — `WhseShptLine.SETCURRENTKEY("No.","Item No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::Document (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:412` — `WhseShptLine.SETCURRENTKEY("No.","Source Document","Source No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:417` — `WhseShptLine.SETCURRENTKEY("No.","Bin Code")`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Shelf or Bin" → IF (Location."Bin Mandatory") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:419` — `WhseShptLine.SETCURRENTKEY("No.","Shelf No.");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::"Due Date" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:422` — `WhseShptLine.SETCURRENTKEY("No.","Due Date");`
- **record_filter** — CASE ("Sorting Method") = "Sorting Method"::Destination (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:424` — `WhseShptLine.SETCURRENTKEY("No.","Destination Type","Destination No.");`
- **record_write** — IF (WhseShptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:431` — `WhseShptLine.MODIFY;`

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
  - Evidence: `Codeunit5750.txt:473` — `ATOSalesLine.GET("Source Subtype","Source No.","Source Line No.");`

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
  - Evidence: `Codeunit5750.txt:62` — `SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:83` — `SalesLine.TESTFIELD("Unit of Measure Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5750.txt:114` — `EXIT(NOT HasErrorOccured);`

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
  - Evidence: `Table14.txt:522` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:531` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:535` — `EXIT(TRUE);`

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
  - Evidence: `Table18.txt:1489` — `ERROR(Text006,Action,Cust2."No.",Cust2.Blocked);`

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
  - Evidence: `Table37.txt:4902` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`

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
  - Evidence: `Table5902.txt:4164` — `EXIT(EvaluateDaysBack("Shipping Time","Needed by Date"));`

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
  - Evidence: `Table5902.txt:4173` — `EXIT(EvaluateDaysBack(Location."Outbound Whse. Handling Time",GetDueDate));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4174` — `InventorySetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4175` — `EXIT(EvaluateDaysBack(InventorySetup."Outbound Whse. Handling Time",GetDueDate));`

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
  - Evidence: `Table7316.txt:481` — `Location.GET(LocationCode);`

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
  - Evidence: `Table7320.txt:494` — `Location.GET(LocationCode);`

---

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 3
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 6500.CheckWhseItemTrkgSetup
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

### Codeunit 6500.InitItemTrkgForTempWkshLine

- Depth: 3
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 6500.InitItemTrkgForTempWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 905.CreateWhseItemTrkgForAsmLines

- Depth: 3
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 905.CreateWhseItemTrkgForAsmLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | REF | 1 |

---

### Table 27.ItemSKUGet

- Depth: 3
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Table 27.ItemSKUGet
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

### Table 5902.EvaluateDaysBack

- Depth: 3
- Call path: Report 5753 → Codeunit 5750.FromServiceLine2ShptLine → Table 5902.GetDueDate → Table 5902.EvaluateDaysBack
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (FORMAT(InputFormula) = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4196` — `EXIT(InputDate);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4202` — `EXIT(CALCDATE(DF,InputDate));`

---

### Table 904.AsmExistsForSalesLine

- Depth: 3
- Call path: Report 5753 → Codeunit 5750.FromSalesLine2ShptLine → Table 37.AsmToOrderExists → Table 904.AsmExistsForSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:958` — `EXIT(FINDFIRST);`

---

### Codeunit 6500.InitTrackingSpecification

- Depth: 4
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 6500.InitItemTrkgForTempWkshLine → Codeunit 6500.InitTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | INSERT | 1 |
| Table 6550 | MODIFY | 1 |
| Table 6550 | READ | 11 |
| Table 7319 | READ | 3 |
| Table 5407 | REF | 3 |
| Table 7319 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 901 | REF | 2 |
| Table 6550 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1402-1404` — `WITH WhseWkshLine DO BEGIN
        IF "Whse. Document Type" = "Whse. Document Type"::Receipt THEN BEGIN
          PostedWhseReceiptLine.SETRANGE("No.","Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1411-1412` — `WhseItemTrkgLine.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1414` — `WhseItemTrkgLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1416` — `WhseItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1417` — `WhseItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1418` — `WhseItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1419` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1421` — `WhseItemTrkgLine.SETRANGE("Source ID","Whse. Document No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1422` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Whse. Document Line No.");`
- **record_write** — IF (WhseItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1429` — `WhseItemTrkgLine.MODIFY;`
- **record_write** — IF (WhseItemTrkgLine.FINDSET) THEN → IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1432` — `TempWhseItemTrkgLine.INSERT;`

---

### Codeunit 6500.InitWhseWkshLine

- Depth: 4
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 6500.InitItemTrkgForTempWkshLine → Codeunit 6500.InitWhseWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 905.SetLinkToItemLines

- Depth: 4
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 905.CreateWhseItemTrkgForAsmLines → Codeunit 905.SetLinkToItemLines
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

### Codeunit 5775.GetSourceType

- Depth: 5
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 6500.InitItemTrkgForTempWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 5775.GetSourceType
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | REF | 1 |
| Table 7319 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 7332 | REF | 1 |
| Table 7334 | REF | 1 |
| Table 901 | REF | 1 |

---

### Codeunit 6500.CalcWhseItemTrkgLine

- Depth: 5
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 6500.InitItemTrkgForTempWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.CalcWhseItemTrkgLine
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

### Codeunit 6500.CheckWhseItemTrkg

- Depth: 5
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 6500.InitItemTrkgForTempWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.CheckWhseItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 24

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | DELETE | 2 |
| Table 6550 | INSERT | 1 |
| Table 337 | READ | 11 |
| Table 6550 | READ | 15 |
| Table 5407 | REF | 3 |
| Table 6550 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2176-2178` — `SourceItemTrkgLine.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2179` — `SourceItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2180` — `SourceItemTrkgLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2181` — `SourceItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2182` — `SourceItemTrkgLine.SETRANGE("Source Batch Name",'');`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2184` — `SourceItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2185` — `SourceItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2187` — `SourceItemTrkgLine.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2188` — `SourceItemTrkgLine.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — IF (SourceItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2191-2196` — `REPEAT
            IF (SourceItemTrkgLine."Serial No." <> '') OR
               (SourceItemTrkgLine."Lot No." <> '')
            THEN BEGIN
              TempWhseItemTrkgLine.SETCURRENTKEY(
                "Source ID","Source Type","Source Subtype","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2197` — `TempWhseItemTrkgLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2198` — `TempWhseItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2199` — `TempWhseItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2200` — `TempWhseItemTrkgLine.SETRANGE("Serial No.",SourceItemTrkgLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2201` — `TempWhseItemTrkgLine.SETRANGE("Lot No.",SourceItemTrkgLine."Lot No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2203` — `TempWhseItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2204` — `TempWhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2206` — `TempWhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2207` — `TempWhseItemTrkgLine.SETRANGE("Source Prod. Order Line",0);`
- **record_write** — IF (TempWhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2211` — `TempWhseItemTrkgLine.DELETE`
- **record_write** — IF (TempWhseItemTrkgLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2240` — `WhseItemTrackingLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2245` — `TempWhseItemTrkgLine.RESET;`
- **record_lookup** — IF (TempWhseItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2247-2252` — `REPEAT
            IF ((TempWhseItemTrkgLine."Serial No." <> '') OR
                (TempWhseItemTrkgLine."Lot No." <> '')) AND
               (TempWhseItemTrkgLine."Quantity Handled (Base)" = 0)
            THEN BEGIN
              WhseItemTrackingLine.GET(TempWhseItemTrkgLine."Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2253` — `WhseItemTrackingLine.DELETE;`

---

### Codeunit 6500.CreateWhseItemTrkgBatch

- Depth: 5
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 6500.InitItemTrkgForTempWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.CreateWhseItemTrkgBatch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 11 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1505-1508` — `WITH WhseWkshLine DO BEGIN
        SourceItemTrackingLine.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1509` — `SourceItemTrackingLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1510` — `SourceItemTrackingLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1511` — `SourceItemTrackingLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1512` — `SourceItemTrackingLine.SETRANGE("Source Batch Name",'');`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1516` — `SourceItemTrackingLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1517` — `SourceItemTrackingLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — CASE (SourceType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1520` — `SourceItemTrackingLine.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — CASE (SourceType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1521` — `SourceItemTrackingLine.SETRANGE("Source Prod. Order Line",0);`

---

### Codeunit 6500.CreateWhseItemTrkgForReceipt

- Depth: 5
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 6500.InitItemTrkgForTempWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.CreateWhseItemTrkgForReceipt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | INSERT | 1 |
| Table 32 | READ | 1 |
| Table 6509 | READ | 7 |
| Table 6550 | READ | 1 |
| Table 7319 | REF | 2 |
| Table 6550 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1458-1459` — `WITH WhseWkshLine DO BEGIN
        WhseItemTrackingLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1463-1464` — `WhseItemEntryRelation.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1465` — `WhseItemEntryRelation.SETRANGE("Source ID","Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1466` — `WhseItemEntryRelation.SETRANGE("Source Type",DATABASE::"Posted Whse. Receipt Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1467` — `WhseItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1468` — `WhseItemEntryRelation.SETRANGE("Source Ref. No.","Whse. Document Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1482` — `ItemLedgEntry.GET(WhseItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1492` — `WhseItemTrackingLine.INSERT;`

---

### Codeunit 6500.InsertWhseItemTrkgLines

- Depth: 5
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 6500.InitItemTrkgForTempWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.InsertWhseItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | DELETEALL | 1 |
| Table 6550 | INSERT | 1 |
| Table 6550 | MODIFY | 1 |
| Table 32 | READ | 1 |
| Table 6509 | READ | 7 |
| Table 6550 | READ | 10 |
| Table 6550 | VALIDATE | 2 |
| Table 6550 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1701-1702` — `WITH PostedWhseReceiptLine DO BEGIN
        WhseItemEntryRelation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1703-1704` — `WhseItemEntryRelation.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1705` — `WhseItemEntryRelation.SETRANGE("Source ID","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1706` — `WhseItemEntryRelation.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1707` — `WhseItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1708` — `WhseItemEntryRelation.SETRANGE("Source Ref. No.","Line No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1710` — `WhseItemTrkgLine.SETCURRENTKEY("Source ID","Source Type","Source Subtype");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1711` — `WhseItemTrkgLine.SETRANGE("Source ID","No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1712` — `WhseItemTrkgLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1713` — `WhseItemTrkgLine.SETRANGE("Source Subtype",0);`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1714` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Line No.");`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1715` — `WhseItemTrkgLine.DELETEALL;`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1716` — `WhseItemTrkgLine.SETCURRENTKEY("Serial No.","Lot No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1717-1718` — `REPEAT
            WhseItemTrkgLine.SETRANGE("Serial No.",WhseItemEntryRelation."Serial No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1719` — `WhseItemTrkgLine.SETRANGE("Lot No.",WhseItemEntryRelation."Lot No.");`
- **record_lookup** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1720` — `ItemLedgEntry.GET(WhseItemEntryRelation."Item Entry No.");`
- **record_validation** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1744` — `WhseItemTrkgLine.VALIDATE("Quantity (Base)",ItemLedgEntry.Quantity);`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1745` — `WhseItemTrkgLine.INSERT;`
- **record_validation** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1747` — `WhseItemTrkgLine.VALIDATE("Quantity (Base)",WhseItemTrkgLine."Quantity (Base)" + ItemLedgEntry.Quantity);`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1750` — `WhseItemTrkgLine.MODIFY;`

---

### Codeunit 905.SetLinkToLines

- Depth: 5
- Call path: Report 5753 → Codeunit 5750.FromPurchLine2ShptLine → Codeunit 5750.CreateShptLine → Codeunit 905.CreateWhseItemTrkgForAsmLines → Codeunit 905.SetLinkToItemLines → Codeunit 905.SetLinkToLines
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

## 4. Condition-to-data lineage

### Report 5753.CreateReceiptHeader

IF condition: Location.Code = WhseReceiptHeader."Location Code"
- Source: Report5753.txt:513
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
  - WhseReceiptHeader -> Table 7316 (Warehouse Receipt Header).Location Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseReceiptHeader."Location Code" := "Warehouse Request"."Location Code" (source line 512)
    - Unresolved incoming values: Location.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.CreateShptHeader

IF condition: Location.Code = WhseShptHeader."Location Code"
- Source: Report5753.txt:497
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Location Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseShptHeader."Location Code" := "Warehouse Request"."Location Code" (source line 496)
    - Unresolved incoming values: Location.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.SetOneCreatedReceiptHeader

IF condition: WhseReceiptHeader.FIND
- Source: Report5753.txt:462
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseReceiptHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.SetOneCreatedShptHeader

IF condition: WhseShptHeader.FIND
- Source: Report5753.txt:452
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.TransferReceiptSourceInfo

CASE condition: "Warehouse Request"."Source Type"
- Source: Report5753.txt:820
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order)
- Source: Report5753.txt:823
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Sales Header"."Document Type" = "Sales Header"."Document Type"::"Return Order")
- Source: Report5753.txt:825
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF (("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order)) = True
  - Incoming path 2: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF (("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::Order)
- Source: Report5753.txt:836
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::"Return Order")
- Source: Report5753.txt:838
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line") -> IF (("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::Order)) = True
  - Incoming path 2: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line") -> IF (("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::Order)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.TransferShipmentSourceInfo

CASE condition: "Warehouse Request"."Source Type"
- Source: Report5753.txt:556
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Sales Header"."Document Type" = "Sales Header"."Document Type"::Order
- Source: Report5753.txt:559
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Sales Header"."Document Type" = "Sales Header"."Document Type"::"Return Order")
- Source: Report5753.txt:584
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF ("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order) = True
  - Incoming path 2: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF ("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::Order)
- Source: Report5753.txt:648
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::"Return Order")
- Source: Report5753.txt:651
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line") -> IF (("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::Order)) = True
  - Incoming path 2: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line") -> IF (("Purchase Header"."Document Type" = "Purchase Header"."Document Type"::Order)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tWCL.FIND('-')
- Source: Report5753.txt:753
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF ("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order) = True -> IF (("Sales Header"."Document Type" = "Sales Header"."Document Type"::"Return Order")) = True
  - Incoming path 2: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF ("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order) = False -> IF (("Sales Header"."Document Type" = "Sales Header"."Document Type"::"Return Order")) = True
  - Incoming path 3: CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line") -> IF ("Sales Header"."Document Type" = "Sales Header"."Document Type"::Order) = True -> IF (("Sales Header"."Document Type" = "Sales Header"."Document Type"::"Return Order")) = False
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Warehouse Request"."Source Type"
- Source: Report5753.txt:755
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSCL.FIND('-')
- Source: Report5753.txt:762
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" unmatched -> IF (tWCL.FIND('-')) = False -> CASE "Warehouse Request"."Source Type" IN (DATABASE::"Sales Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPCL.FIND('-')
- Source: Report5753.txt:782
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" unmatched -> IF (tWCL.FIND('-')) = False -> CASE "Warehouse Request"."Source Type" IN (DATABASE::"Purchase Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tICL.FIND('-')
- Source: Report5753.txt:801
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Warehouse Request"."Source Type" unmatched -> IF (tWCL.FIND('-')) = False -> CASE "Warehouse Request"."Source Type" IN (DATABASE::"Transfer Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.VerifyItemNotBlocked

IF condition: SkipBlockedItem AND Item.Blocked
- Source: Report5753.txt:540
- Table field references:
  - Item -> Table 27 (Item).Blocked [Field 54, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkipBlockedItem, Item.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CheckIfFromPurchLine2ShptLine

IF condition: ABS(PurchLine."Outstanding Qty. (Base)") <= "Qty. Outstanding (Base)"
- Source: Codeunit5750.txt:591
- Table field references:
  - PurchLine.Outstanding Qty. (Base) Qty. Outstanding (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Outstanding Qty. (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CheckIfFromSalesLine2ShptLine

IF condition: ABS(SalesLine."Outstanding Qty. (Base)") <= ABS(SalesLine."Whse. Outstanding Qty. (Base)")
- Source: Codeunit5750.txt:552
- Table field references:
  - SalesLine.Outstanding Qty. (Base) Whse. Outstanding Qty. (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Outstanding Qty. (Base)", SalesLine."Whse. Outstanding Qty. (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CheckIfFromTransLine2ShptLine

IF condition: Location.GetLocationSetup(TransLine."Transfer-from Code",Location)
- Source: Codeunit5750.txt:611
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Transfer-from Code [Field 36, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine."Transfer-from Code", Location
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Use As In-Transit"
- Source: Codeunit5750.txt:612
- Table field references:
  - Location -> Table 14 (Location).Use As In-Transit [Field 5724, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GetLocationSetup(TransLine."Transfer-from Code",Location)) = True
    - Unresolved incoming values: Location."Use As In-Transit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine."Outstanding Qty. (Base)" <= TransLine."Whse Outbnd. Otsdg. Qty (Base)"
- Source: Codeunit5750.txt:614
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
- Source: Codeunit5750.txt:600
- Table field references:
  - PurchLine.Outstanding Qty. (Base) Whse. Outstanding Qty. (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Outstanding Qty. (Base)", PurchLine."Whse. Outstanding Qty. (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CheckIfSalesLine2ReceiptLine

IF condition: ABS(SalesLine."Outstanding Qty. (Base)") <= ABS("Qty. Outstanding (Base)")
- Source: Codeunit5750.txt:574
- Table field references:
  - SalesLine.Outstanding Qty. (Base) Qty. Outstanding (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Outstanding Qty. (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CheckIfTransLine2ReceiptLine

IF condition: Location.GetLocationSetup(TransLine."Transfer-to Code",Location)
- Source: Codeunit5750.txt:625
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Transfer-to Code [Field 37, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine."Transfer-to Code", Location
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Use As In-Transit"
- Source: Codeunit5750.txt:626
- Table field references:
  - Location -> Table 14 (Location).Use As In-Transit [Field 5724, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GetLocationSetup(TransLine."Transfer-to Code",Location)) = True
    - Unresolved incoming values: Location."Use As In-Transit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine."Qty. in Transit (Base)" <= TransLine."Whse. Inbnd. Otsdg. Qty (Base)"
- Source: Codeunit5750.txt:628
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
- Source: Codeunit5750.txt:233
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Document Type" = PurchLine."Document Type"::Order
- Source: Codeunit5750.txt:253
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
- Source: Codeunit5750.txt:255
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
- Source: Codeunit5750.txt:257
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
- Source: Codeunit5750.txt:263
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
- Source: Codeunit5750.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = False -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> IF (PurchLine."Document Type" = PurchLine."Document Type"::Order) = False -> IF (PurchLine."Document Type" = PurchLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.FromSalesLine2ShptLine

IF condition: SalesLine."Document Type" = SalesLine."Document Type"::Order
- Source: Codeunit5750.txt:32
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.AsmToOrderExists(AsmHeader)
- Source: Codeunit5750.txt:42
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True
    - Unresolved incoming values: AsmHeader
  - Incoming path 2: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = False
    - Unresolved incoming values: AsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOWhseShptLineQtyBase > 0
- Source: Codeunit5750.txt:45
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - ATOWhseShptLineQtyBase := AsmHeader."Remaining Quantity (Base)" - SalesLine."ATO Whse. Outstd. Qty. (Base)" (source line 44)
      - Upstream AsmHeader."Remaining Quantity (Base)" has no tracked assignment on this path
      - Upstream SalesLine."ATO Whse. Outstd. Qty. (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = False -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - ATOWhseShptLineQtyBase := AsmHeader."Remaining Quantity (Base)" - SalesLine."ATO Whse. Outstd. Qty. (Base)" (source line 44)
      - Upstream AsmHeader."Remaining Quantity (Base)" has no tracked assignment on this path
      - Upstream SalesLine."ATO Whse. Outstd. Qty. (Base)" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateShptLineFromSalesLine(WhseShptHeader,SalesLine,ATOWhseShptLineQty,ATOWhseShptLineQtyBase,TRUE)
- Source: Codeunit5750.txt:46
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True -> IF (ATOWhseShptLineQtyBase > 0) = True
    - ATOWhseShptLineQtyBase := AsmHeader."Remaining Quantity (Base)" - SalesLine."ATO Whse. Outstd. Qty. (Base)" (source line 44)
      - Upstream AsmHeader."Remaining Quantity (Base)" has no tracked assignment on this path
      - Upstream SalesLine."ATO Whse. Outstd. Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptHeader, SalesLine, ATOWhseShptLineQty
  - Incoming path 2: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = False -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True -> IF (ATOWhseShptLineQtyBase > 0) = True
    - ATOWhseShptLineQtyBase := AsmHeader."Remaining Quantity (Base)" - SalesLine."ATO Whse. Outstd. Qty. (Base)" (source line 44)
      - Upstream AsmHeader."Remaining Quantity (Base)" has no tracked assignment on this path
      - Upstream SalesLine."ATO Whse. Outstd. Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptHeader, SalesLine, ATOWhseShptLineQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalOutstandingWhseShptQtyBase > 0
- Source: Codeunit5750.txt:52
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
- Source: Codeunit5750.txt:186
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceLine."Document Type" = ServiceLine."Document Type"::Order
- Source: Codeunit5750.txt:205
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
- Source: Codeunit5750.txt:207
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
- Source: Codeunit5750.txt:214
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
- Source: Codeunit5750.txt:216
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (ServiceLine."Document Type" = ServiceLine."Document Type"::Order) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = False -> IF (ServiceLine."Document Type" = ServiceLine."Document Type"::Order) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> IF (ServiceLine."Document Type" = ServiceLine."Document Type"::Order) = False -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.FromTransLine2ShptLine

IF condition: FINDLAST
- Source: Codeunit5750.txt:356
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeader."Shipment Date" = 0D
- Source: Codeunit5750.txt:376
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransHeader.GET(TransLine."Document No.")
- Source: Codeunit5750.txt:382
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
- Source: Codeunit5750.txt:384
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
- Source: Codeunit5750.txt:386
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF (TransHeader.GET(TransLine."Document No.")) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = False -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF (TransHeader.GET(TransLine."Document No.")) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> IF (WhseShptHeader."Shipment Date" = 0D) = False -> IF (TransHeader.GET(TransLine."Document No.")) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransLine.Owner <> '')
- Source: Codeunit5750.txt:389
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
- Source: Codeunit5750.txt:283
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine."Document Type"
- Source: Codeunit5750.txt:301
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" = WhseReceiptHeader."Location Code"
- Source: Codeunit5750.txt:315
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
- Source: Codeunit5750.txt:317
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::Order) -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = True -> CASE PurchLine."Document Type" IN (PurchLine."Document Type"::"Return Order") -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> CASE PurchLine."Document Type" unmatched -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Document Type" = PurchLine."Document Type"::Order
- Source: Codeunit5750.txt:326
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
- Source: Codeunit5750.txt:331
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
- Source: Codeunit5750.txt:127
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine."Document Type"
- Source: Codeunit5750.txt:145
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" = WhseReceiptHeader."Location Code"
- Source: Codeunit5750.txt:159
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
- Source: Codeunit5750.txt:161
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::Order) -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::"Return Order") -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> CASE SalesLine."Document Type" unmatched -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.TransLine2ReceiptLine

IF condition: FINDLAST
- Source: Codeunit5750.txt:411
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" = WhseReceiptHeader."Location Code"
- Source: Codeunit5750.txt:434
- Table field references:
  - WhseReceiptHeader -> Table 7316 (Warehouse Receipt Header).Location Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: WhseReceiptHeader."Location Code"
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: WhseReceiptHeader."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = ''
- Source: Codeunit5750.txt:436
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = False -> IF ("Location Code" = WhseReceiptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> IF ("Location Code" = WhseReceiptHeader."Location Code") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_TransfHeader.FINDFIRST
- Source: Codeunit5750.txt:444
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
- Source: Table14.txt:503
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireShipment

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:487
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7316.SortWhseDoc

CASE condition: "Sorting Method"
- Source: Table7316.txt:313
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Table7316.txt:320
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin")
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptLine.FIND('-')
- Source: Table7316.txt:329
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::Item)
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::Document)
  - Incoming path 3: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin") -> IF (Location."Bin Mandatory") = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7320.SortWhseDoc

CASE condition: "Sorting Method"
- Source: Table7320.txt:408
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Table7320.txt:416
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin")
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FIND('-')
- Source: Table7320.txt:427
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Sorting Method" IN ("Sorting Method"::Item)
  - Incoming path 2: CASE "Sorting Method" IN ("Sorting Method"::Document)
  - Incoming path 3: CASE "Sorting Method" IN ("Sorting Method"::"Shelf or Bin") -> IF (Location."Bin Mandatory") = True
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CreateShptLine

IF condition: "Assemble to Order"
- Source: Codeunit5750.txt:471
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired OR WhseLNRequired
- Source: Codeunit5750.txt:478
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Assemble to Order") = False
    - WhseSNRequired := FALSE (source line 477)
    - WhseLNRequired := FALSE (source line 477)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.CreateShptLineFromSalesLine

IF condition: FINDLAST
- Source: Codeunit5750.txt:69
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: Codeunit5750.txt:89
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
- Source: Codeunit5750.txt:97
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
- Source: Codeunit5750.txt:99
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
- Source: Codeunit5750.txt:101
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
- Source: Codeunit5750.txt:108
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
- Source: Codeunit5750.txt:110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 2: IF (FINDLAST) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - Incoming path 3: IF (FINDLAST) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True -> IF (WhseShptHeader."Shipment Date" = 0D) = True -> IF ("Location Code" = WhseShptHeader."Location Code") = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.SetQtysOnShptLine

IF condition: Location.GET("Location Code")
- Source: Codeunit5750.txt:497
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit5750.txt:498
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GET("Location Code")) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5750.UpdateReceiptLine

IF condition: WhseReceiptHeader."Bin Code" <> ''
- Source: Codeunit5750.txt:540
- Table field references:
  - WhseReceiptHeader -> Table 7316 (Warehouse Receipt Header).Bin Code [Field 9, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseReceiptHeader."Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseReceiptHeader."Cross-Dock Zone Code" <> ''
- Source: Codeunit5750.txt:542
- Table field references:
  - WhseReceiptHeader -> Table 7316 (Warehouse Receipt Header).Cross-Dock Zone Code [Field 16, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseReceiptHeader."Bin Code" <> '') = True
    - Unresolved incoming values: WhseReceiptHeader."Cross-Dock Zone Code"
  - Incoming path 2: IF (WhseReceiptHeader."Bin Code" <> '') = False
    - Unresolved incoming values: WhseReceiptHeader."Cross-Dock Zone Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseReceiptHeader."Cross-Dock Bin Code" <> ''
- Source: Codeunit5750.txt:544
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
- Source: Codeunit5750.txt:530
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Bin Code [Field 12, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptHeader."Bin Code"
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

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: Table37.txt:4901
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5902.GetShipmentDate

IF condition: Location.GET("Location Code")
- Source: Table5902.txt:4172
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7316.GetLocation

IF condition: LocationCode = ''
- Source: Table7316.txt:477
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Table7316.txt:480
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7320.GetLocation

IF condition: LocationCode = ''
- Source: Table7320.txt:490
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Table7320.txt:493
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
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

### Codeunit 905.CreateWhseItemTrkgForAsmLines

IF condition: FINDSET
- Source: Codeunit905.txt:666
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired OR WhseLNRequired
- Source: Codeunit905.txt:669
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: WhseSNRequired, WhseLNRequired
  - Incoming path 2: IF (FINDSET) = False
    - Unresolved incoming values: WhseSNRequired, WhseLNRequired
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

### Table 5902.EvaluateDaysBack

IF condition: FORMAT(InputFormula) = ''
- Source: Table5902.txt:4195
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InputFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (COPYSTR(DFCode,1,1) IN ['+','-'])
- Source: Table5902.txt:4198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FORMAT(InputFormula) = '') = True
    - DFCode := FORMAT(InputFormula) (source line 4197)
      - Upstream InputFormula has no tracked assignment on this path
  - Incoming path 2: IF (FORMAT(InputFormula) = '') = False
    - DFCode := FORMAT(InputFormula) (source line 4197)
      - Upstream InputFormula has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.InitTrackingSpecification

IF condition: PostedWhseReceiptLine.FINDSET
- Source: Codeunit6500.txt:1405
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedWhseReceiptLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: Codeunit6500.txt:1415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False
    - SourceType := WhseManagement.GetSourceType(WhseWkshLine) (source line 1401)
      - Upstream WhseWkshLine has no tracked assignment on this path
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine.FINDSET
- Source: Codeunit6500.txt:1426
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDSET
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDSET
  - Incoming path 3: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: WhseItemTrkgLine.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]
- Source: Codeunit6500.txt:1430
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (WhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (WhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 3: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (WhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempWhseItemTrkgLine.ISEMPTY
- Source: Codeunit6500.txt:1435
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (WhseItemTrkgLine.FINDSET) = True -> IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.ISEMPTY
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (WhseItemTrkgLine.FINDSET) = True -> IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.ISEMPTY
  - Incoming path 3: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (WhseItemTrkgLine.FINDSET) = True -> IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceType
- Source: Codeunit6500.txt:1438
- Assignment provenance: no tracked prior explicit assignment found.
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

### Codeunit 6500.CheckWhseItemTrkg

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: Codeunit6500.txt:2183
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceItemTrkgLine.FINDSET
- Source: Codeunit6500.txt:2190
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: SourceItemTrkgLine.FINDSET
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: SourceItemTrkgLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: Codeunit6500.txt:2202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: DATABASE
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: DATABASE
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False
    - Unresolved incoming values: DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine.FINDFIRST
- Source: Codeunit6500.txt:2210
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDFIRST
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDFIRST
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: Codeunit6500.txt:2224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False
    - Unresolved incoming values: DATABASE
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False
    - Unresolved incoming values: DATABASE
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False
    - Unresolved incoming values: DATABASE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. (Base)" = "Qty. to Handle (Base)"
- Source: Codeunit6500.txt:2236
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine.FINDSET
- Source: Codeunit6500.txt:2246
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDSET
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDSET
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDSET
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CreateWhseItemTrkgBatch

CASE condition: SourceType
- Source: Codeunit6500.txt:1513
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceItemTrackingLine.FINDSET
- Source: Codeunit6500.txt:1524
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Prod. Order Component")
    - Unresolved incoming values: SourceItemTrackingLine.FINDSET
  - Incoming path 2: CASE SourceType unmatched
    - Unresolved incoming values: SourceItemTrackingLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CreateWhseItemTrkgForReceipt

IF condition: WhseItemTrackingLine.FINDLAST
- Source: Codeunit6500.txt:1460
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrackingLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:1469
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrackingLine.FINDLAST) = True
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
  - Incoming path 2: IF (WhseItemTrackingLine.FINDLAST) = False
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. (Base)" = "Qty. to Handle (Base)"
- Source: Codeunit6500.txt:1488
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrackingLine.FINDLAST) = True -> IF (WhseItemEntryRelation.FINDSET) = True
  - Incoming path 2: IF (WhseItemTrackingLine.FINDLAST) = False -> IF (WhseItemEntryRelation.FINDSET) = True
  - Incoming path 3: IF (WhseItemTrackingLine.FINDLAST) = True -> IF (WhseItemEntryRelation.FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.InsertWhseItemTrkgLines

IF condition: WhseItemTrkgLine.FINDLAST
- Source: Codeunit6500.txt:1696
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:1709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLine.FINDLAST) = True
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
  - Incoming path 2: IF (WhseItemTrkgLine.FINDLAST) = False
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseItemTrkgLine.FINDFIRST
- Source: Codeunit6500.txt:1723
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLine.FINDLAST) = True -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
  - Incoming path 2: IF (WhseItemTrkgLine.FINDLAST) = False -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 337 — Reservation Entry | DELETE | 3 | 1 |
| Table 352 — Default Dimension | DELETE | 1 | 1 |
| Table 50017 — P2B Item | DELETE | 2 | 1 |
| Table 50033 — Penerimaan Barang Application | DELETE | 2 | 1 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | DELETE | 1 | 0 |
| Table 900 — Assembly Header | DELETE | 1 | 0 |
| Table 901 — Assembly Line | DELETE | 1 | 0 |
| Table 97 — Comment Line | DELETE | 1 | 1 |
| Table 172 — Standard Customer Sales Code | DELETEALL | 1 | 0 |
| Table 222 — Ship-to Address | DELETEALL | 1 | 0 |
| Table 279 — Extended Text Header | DELETEALL | 1 | 0 |
| Table 287 — Customer Bank Account | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 2 | 0 |
| Table 30 — Item Translation | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 3 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 2 | 0 |
| Table 37 — Sales Line | DELETEALL | 1 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 1 | 0 |
| Table 459 — Sales Prepayment % | DELETEALL | 2 | 0 |
| Table 460 — Purchase Prepayment % | DELETEALL | 1 | 0 |
| Table 5401 — Item Variant | DELETEALL | 1 | 0 |
| Table 5404 — Item Unit of Measure | DELETEALL | 1 | 0 |
| Table 5700 — Stockkeeping Unit | DELETEALL | 1 | 0 |
| Table 5715 — Item Substitution | DELETEALL | 2 | 0 |
| Table 5717 — Item Cross Reference | DELETEALL | 2 | 0 |
| Table 5742 — Transfer Route | DELETEALL | 2 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | DELETEALL | 1 | 0 |
| Table 5770 — Warehouse Comment Line | DELETEALL | 3 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 2 | 0 |
| Table 5902 — Service Line | DELETEALL | 1 | 0 |
| Table 5936 — Service Document Register | DELETEALL | 2 | 0 |
| Table 5945 — Troubleshooting Setup | DELETEALL | 1 | 0 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
| Table 7002 — Sales Price | DELETEALL | 2 | 0 |
| Table 7004 — Sales Line Discount | DELETEALL | 2 | 0 |
| Table 7012 — Purchase Price | DELETEALL | 1 | 0 |
| Table 7014 — Purchase Line Discount | DELETEALL | 1 | 0 |
| Table 7134 — Item Budget Entry | DELETEALL | 1 | 0 |
| Table 7154 — Item Analysis View Entry | DELETEALL | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | DELETEALL | 1 | 0 |
| Table 7300 — Zone | DELETEALL | 1 | 0 |
| Table 7301 — Warehouse Employee | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | DELETEALL | 2 | 0 |
| Table 7325 — Whse. Pick Request | DELETEALL | 1 | 0 |
| Table 7354 — Bin | DELETEALL | 1 | 0 |
| Table 7704 — Item Identifier | DELETEALL | 1 | 0 |
| Table 871 — Social Listening Search Topic | DELETEALL | 2 | 0 |
| Table 90 — BOM Component | DELETEALL | 1 | 0 |
| Table 901 — Assembly Line | DELETEALL | 1 | 0 |
| Table 97 — Comment Line | DELETEALL | 2 | 0 |
| Table 99 — Item Vendor | DELETEALL | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETEALL | 1 | 0 |
| Table 99000850 — Planning Assignment | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 2 | 0 |
| Table 336 — Tracking Specification | INSERT | 2 | 0 |
| Table 337 — Reservation Entry | INSERT | 6 | 0 |
| Table 352 — Default Dimension | INSERT | 3 | 1 |
| Table 36 — Sales Header | INSERT | 3 | 0 |
| Table 50017 — P2B Item | INSERT | 2 | 1 |
| Table 5404 — Item Unit of Measure | INSERT | 1 | 0 |
| Table 5770 — Warehouse Comment Line | INSERT | 3 | 1 |
| Table 5902 — Service Line | INSERT | 1 | 0 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 5 | 0 |
| Table 7316 — Warehouse Receipt Header | INSERT | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | INSERT | 1 | 0 |
| Table 900 — Assembly Header | INSERT | 3 | 0 |
| Table 901 — Assembly Line | INSERT | 8 | 0 |
| Table 906 — Assembly Comment Line | INSERT | 1 | 0 |
| Table 18 — Customer | MODIFY | 5 | 1 |
| Table 290 — VAT Amount Line | MODIFY | 8 | 0 |
| Table 337 — Reservation Entry | MODIFY | 6 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 1 |
| Table 37 — Sales Line | MODIFY | 7 | 1 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 413 — IC Partner | MODIFY | 2 | 0 |
| Table 50017 — P2B Item | MODIFY | 1 | 1 |
| Table 50032 — Penerimaan Barang Line | MODIFY | 2 | 1 |
| Table 5718 — Nonstock Item | MODIFY | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 1 | 0 |
| Table 5902 — Service Line | MODIFY | 2 | 0 |
| Table 5907 — Service Ledger Entry | MODIFY | 1 | 0 |
| Table 5940 — Service Item | MODIFY | 1 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 3 | 0 |
| Table 7316 — Warehouse Receipt Header | MODIFY | 4 | 1 |
| Table 7317 — Warehouse Receipt Line | MODIFY | 2 | 1 |
| Table 7320 — Warehouse Shipment Header | MODIFY | 3 | 1 |
| Table 7321 — Warehouse Shipment Line | MODIFY | 1 | 0 |
| Table 900 — Assembly Header | MODIFY | 5 | 0 |
| Table 901 — Assembly Line | MODIFY | 5 | 0 |
| Table 99000754 — Work Center | MODIFY | 1 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 1 | 1 |
| Table 5940 — Service Item | MODIFYALL | 1 | 0 |
| Table 5941 — Service Item Component | MODIFYALL | 1 | 0 |
| Table 5965 — Service Contract Header | MODIFYALL | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | MODIFYALL | 1 | 0 |
| Table 7325 — Whse. Pick Request | MODIFYALL | 1 | 0 |
| Table 1003 — Job Planning Line | READ | 16 | 0 |
| Table 111 — Sales Shipment Line | READ | 6 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 14 — Location | READ | 26 | 0 |
| Table 15 — G/L Account | READ | 5 | 0 |
| Table 156 — Resource | READ | 8 | 0 |
| Table 167 — Job | READ | 3 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 39 | 1 |
| Table 200 — Work Type | READ | 2 | 0 |
| Table 204 — Unit of Measure | READ | 4 | 0 |
| Table 205 — Resource Unit of Measure | READ | 2 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 9 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 246 — Requisition Line | READ | 4 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 32 | 1 |
| Table 279 — Extended Text Header | READ | 2 | 0 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 1 | 0 |
| Table 290 — VAT Amount Line | READ | 6 | 0 |
| Table 30 — Item Translation | READ | 3 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 9 | 0 |
| Table 313 — Inventory Setup | READ | 5 | 0 |
| Table 32 — Item Ledger Entry | READ | 106 | 0 |
| Table 325 — VAT Posting Setup | READ | 5 | 0 |
| Table 330 — Currency Exchange Rate | READ | 3 | 0 |
| Table 336 — Tracking Specification | READ | 39 | 0 |
| Table 337 — Reservation Entry | READ | 130 | 1 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 348 — Dimension | READ | 3 | 1 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 352 — Default Dimension | READ | 4 | 1 |
| Table 36 — Sales Header | READ | 21 | 1 |
| Table 37 — Sales Line | READ | 84 | 1 |
| Table 38 — Purchase Header | READ | 3 | 1 |
| Table 39 — Purchase Line | READ | 18 | 1 |
| Table 4 — Currency | READ | 12 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 4 | 0 |
| Table 43 — Purch. Comment Line | READ | 5 | 1 |
| Table 44 — Sales Comment Line | READ | 12 | 1 |
| Table 459 — Sales Prepayment % | READ | 4 | 0 |
| Table 460 — Purchase Prepayment % | READ | 1 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50017 — P2B Item | READ | 3 | 1 |
| Table 50032 — Penerimaan Barang Line | READ | 6 | 1 |
| Table 50033 — Penerimaan Barang Application | READ | 10 | 1 |
| Table 50076 — Brand | READ | 1 | 1 |
| Table 5050 — Contact | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 16 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 2 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 6 | 0 |
| Table 5404 — Item Unit of Measure | READ | 4 | 0 |
| Table 5406 — Prod. Order Line | READ | 5 | 0 |
| Table 5407 — Prod. Order Component | READ | 5 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 5 | 0 |
| Table 5715 — Item Substitution | READ | 4 | 0 |
| Table 5717 — Item Cross Reference | READ | 16 | 0 |
| Table 5718 — Nonstock Item | READ | 3 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 3 | 0 |
| Table 5723 — Product Group | READ | 3 | 1 |
| Table 5740 — Transfer Header | READ | 4 | 1 |
| Table 5741 — Transfer Line | READ | 10 | 1 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5748 — Inventory Comment Line | READ | 4 | 1 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 20 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | READ | 2 | 0 |
| Table 5769 — Warehouse Setup | READ | 17 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 10 | 1 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5790 — Shipping Agent Services | READ | 4 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 31 | 0 |
| Table 5841 — Standard Cost Worksheet | READ | 3 | 0 |
| Table 5900 — Service Header | READ | 11 | 0 |
| Table 5901 — Service Item Line | READ | 24 | 0 |
| Table 5902 — Service Line | READ | 66 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5907 — Service Ledger Entry | READ | 1 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 0 |
| Table 5917 — Fault Reason Code | READ | 4 | 0 |
| Table 5936 — Service Document Register | READ | 9 | 0 |
| Table 5940 — Service Item | READ | 11 | 0 |
| Table 5941 — Service Item Component | READ | 4 | 0 |
| Table 5945 — Troubleshooting Setup | READ | 2 | 0 |
| Table 5964 — Service Contract Line | READ | 2 | 0 |
| Table 5965 — Service Contract Header | READ | 11 | 0 |
| Table 5966 — Contract Group | READ | 1 | 0 |
| Table 5990 — Service Shipment Header | READ | 10 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 11 | 1 |
| Table 6504 — Serial No. Information | READ | 2 | 0 |
| Table 6505 — Lot No. Information | READ | 2 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 6635 — Return Reason | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 2 | 0 |
| Table 7002 — Sales Price | READ | 3 | 0 |
| Table 7004 — Sales Line Discount | READ | 4 | 0 |
| Table 7012 — Purchase Price | READ | 1 | 0 |
| Table 7014 — Purchase Line Discount | READ | 1 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7134 — Item Budget Entry | READ | 2 | 0 |
| Table 7154 — Item Analysis View Entry | READ | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | READ | 1 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 9 | 0 |
| Table 7302 — Bin Content | READ | 4 | 0 |
| Table 7303 — Bin Type | READ | 1 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 17 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 21 | 1 |
| Table 7317 — Warehouse Receipt Line | READ | 27 | 1 |
| Table 7318 — Posted Whse. Receipt Header | READ | 4 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 20 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 45 | 0 |
| Table 7325 — Whse. Pick Request | READ | 4 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7354 — Bin | READ | 7 | 0 |
| Table 7381 — Phys. Invt. Counting Period | READ | 1 | 0 |
| Table 7704 — Item Identifier | READ | 2 | 0 |
| Table 800 — Online Map Setup | READ | 2 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 871 — Social Listening Search Topic | READ | 2 | 0 |
| Table 90 — BOM Component | READ | 16 | 0 |
| Table 900 — Assembly Header | READ | 10 | 0 |
| Table 901 — Assembly Line | READ | 55 | 0 |
| Table 905 — Assembly Setup | READ | 1 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 911 — Posted Assembly Line | READ | 7 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 3 | 0 |
| Table 97 — Comment Line | READ | 11 | 0 |
| Table 98 — General Ledger Setup | READ | 3 | 1 |
| Table 99 — Item Vendor | READ | 6 | 0 |
| Table 99000754 — Work Center | READ | 3 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 99000771 — Production BOM Header | READ | 2 | 0 |
| Table 99000772 — Production BOM Line | READ | 5 | 0 |
| Table 99000829 — Planning Component | READ | 3 | 0 |
| Table 99000849 — Action Message Entry | READ | 2 | 0 |
| Table 99000850 — Planning Assignment | READ | 1 | 0 |
| Table 99000880 — Order Promising Line | READ | 4 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 14 — Location | REF | 7 | 0 |
| Table 156 — Resource | REF | 1 | 0 |
| Table 167 — Job | REF | 6 | 0 |
| Table 18 — Customer | REF | 7 | 0 |
| Table 210 — Job Journal Line | REF | 2 | 0 |
| Table 27 — Item | REF | 6 | 0 |
| Table 32 — Item Ledger Entry | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 30 | 1 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 17 | 1 |
| Table 5406 — Prod. Order Line | REF | 8 | 0 |
| Table 5407 — Prod. Order Component | REF | 21 | 0 |
| Table 5714 — Responsibility Center | REF | 6 | 0 |
| Table 5741 — Transfer Line | REF | 19 | 1 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 14 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7316 — Warehouse Receipt Header | REF | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | REF | 3 | 1 |
| Table 7319 — Posted Whse. Receipt Line | REF | 8 | 0 |
| Table 7320 — Warehouse Shipment Header | REF | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 7 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 3 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 2 | 0 |
| Table 83 — Item Journal Line | REF | 3 | 0 |
| Table 900 — Assembly Header | REF | 6 | 0 |
| Table 901 — Assembly Line | REF | 11 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 1001 — Job Task | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 66 | 0 |
| Table 15 — G/L Account | RELATION | 3 | 0 |
| Table 156 — Resource | RELATION | 8 | 0 |
| Table 167 — Job | RELATION | 8 | 1 |
| Table 18 — Customer | RELATION | 15 | 1 |
| Table 200 — Work Type | RELATION | 2 | 0 |
| Table 204 — Unit of Measure | RELATION | 6 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 2 | 0 |
| Table 222 — Ship-to Address | RELATION | 3 | 1 |
| Table 225 — Post Code | RELATION | 10 | 1 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 3 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 3 | 0 |
| Table 258 — Transaction Type | RELATION | 2 | 0 |
| Table 259 — Transport Method | RELATION | 2 | 0 |
| Table 260 — Tariff Number | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 50 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 2 | 0 |
| Table 284 — Area | RELATION | 4 | 0 |
| Table 285 — Transaction Specification | RELATION | 2 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 4 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 8 | 0 |
| Table 318 — Tax Area | RELATION | 4 | 0 |
| Table 321 — Tax Group | RELATION | 4 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 4 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 3 | 0 |
| Table 340 — Customer Discount Group | RELATION | 3 | 0 |
| Table 341 — Item Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 16 | 1 |
| Table 349 — Dimension Value | RELATION | 16 | 1 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 3 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 4 | 0 |
| Table 413 — IC Partner | RELATION | 2 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 50031 — Penerimaan Barang Header | RELATION | 1 | 1 |
| Table 50073 — Reffcode DJP Mapping | RELATION | 1 | 1 |
| Table 50076 — Brand | RELATION | 1 | 1 |
| Table 5050 — Contact | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 5 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 7 | 0 |
| Table 560 — VAT Clause | RELATION | 2 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 3 | 0 |
| Table 5720 — Manufacturer | RELATION | 1 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 3 | 0 |
| Table 5723 — Product Group | RELATION | 4 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 4 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 5900 — Service Header | RELATION | 1 | 0 |
| Table 5901 — Service Item Line | RELATION | 1 | 0 |
| Table 5902 — Service Line | RELATION | 1 | 0 |
| Table 5904 — Service Item Group | RELATION | 1 | 0 |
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
| Table 6502 — Item Tracking Code | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 2 | 0 |
| Table 7 — Standard Text | RELATION | 2 | 0 |
| Table 7300 — Zone | RELATION | 27 | 0 |
| Table 7301 — Warehouse Employee | RELATION | 2 | 0 |
| Table 7302 — Bin Content | RELATION | 3 | 0 |
| Table 7305 — Special Equipment | RELATION | 1 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 2 | 0 |
| Table 7318 — Posted Whse. Receipt Header | RELATION | 1 | 0 |
| Table 7322 — Posted Whse. Shipment Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 30 | 0 |
| Table 7381 — Phys. Invt. Counting Period | RELATION | 1 | 0 |
| Table 7600 — Base Calendar | RELATION | 2 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 3 | 0 |
| Table 950 — Time Sheet Header | RELATION | 1 | 0 |
| Table 951 — Time Sheet Line | RELATION | 1 | 0 |
| Table 952 — Time Sheet Detail | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 99000771 — Production BOM Header | RELATION | 1 | 0 |
| Table 99000851 — Production Forecast Name | RELATION | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 0 |
| Table 38 — Purchase Header | SOURCE | 1 | 0 |
| Table 39 — Purchase Line | SOURCE | 1 | 0 |
| Table 5740 — Transfer Header | SOURCE | 1 | 0 |
| Table 5741 — Transfer Line | SOURCE | 1 | 0 |
| Table 5765 — Warehouse Request | SOURCE | 1 | 0 |
| Table 5900 — Service Header | SOURCE | 1 | 0 |
| Table 5902 — Service Line | SOURCE | 1 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 13 | 0 |
| Table 37 — Sales Line | VALIDATE | 9 | 1 |
| Table 39 — Purchase Line | VALIDATE | 1 | 0 |
| Table 50032 — Penerimaan Barang Line | VALIDATE | 2 | 1 |
| Table 5404 — Item Unit of Measure | VALIDATE | 2 | 0 |
| Table 5902 — Service Line | VALIDATE | 11 | 0 |
| Table 5940 — Service Item | VALIDATE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 7316 — Warehouse Receipt Header | VALIDATE | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | VALIDATE | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VALIDATE | 1 | 0 |
| Table 900 — Assembly Header | VALIDATE | 13 | 0 |
| Table 901 — Assembly Line | VALIDATE | 17 | 0 |
| Table 99000754 — Work Center | VALIDATE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 5 | 0 |
| Table 111 — Sales Shipment Line | VAR | 3 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 14 — Location | VAR | 28 | 0 |
| Table 15 — G/L Account | VAR | 4 | 0 |
| Table 156 — Resource | VAR | 6 | 0 |
| Table 167 — Job | VAR | 3 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 14 | 0 |
| Table 200 — Work Type | VAR | 2 | 0 |
| Table 202 — Resource Cost | VAR | 2 | 0 |
| Table 204 — Unit of Measure | VAR | 3 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 2 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 246 — Requisition Line | VAR | 2 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 3 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 3 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 33 | 0 |
| Table 279 — Extended Text Header | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 6 | 0 |
| Table 30 — Item Translation | VAR | 3 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 7 | 0 |
| Table 313 — Inventory Setup | VAR | 5 | 0 |
| Table 32 — Item Ledger Entry | VAR | 40 | 0 |
| Table 325 — VAT Posting Setup | VAR | 4 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 3 | 0 |
| Table 336 — Tracking Specification | VAR | 23 | 0 |
| Table 337 — Reservation Entry | VAR | 45 | 1 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 348 — Dimension | VAR | 1 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 352 — Default Dimension | VAR | 3 | 1 |
| Table 36 — Sales Header | VAR | 20 | 1 |
| Table 37 — Sales Line | VAR | 62 | 1 |
| Table 38 — Purchase Header | VAR | 1 | 1 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 12 | 0 |
| Table 4 — Currency | VAR | 13 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 2 | 0 |
| Table 43 — Purch. Comment Line | VAR | 1 | 1 |
| Table 44 — Sales Comment Line | VAR | 3 | 1 |
| Table 459 — Sales Prepayment % | VAR | 2 | 0 |
| Table 460 — Purchase Prepayment % | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 50017 — P2B Item | VAR | 1 | 1 |
| Table 50032 — Penerimaan Barang Line | VAR | 2 | 1 |
| Table 50033 — Penerimaan Barang Application | VAR | 2 | 1 |
| Table 50076 — Brand | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 3 | 0 |
| Table 5054 — Contact Business Relation | VAR | 4 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 2 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 2 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 3 | 0 |
| Table 5406 — Prod. Order Line | VAR | 2 | 0 |
| Table 5407 — Prod. Order Component | VAR | 2 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 4 | 0 |
| Table 5715 — Item Substitution | VAR | 1 | 0 |
| Table 5717 — Item Cross Reference | VAR | 6 | 0 |
| Table 5718 — Nonstock Item | VAR | 3 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 3 | 0 |
| Table 5723 — Product Group | VAR | 2 | 1 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 10 | 0 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 1 | 1 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 11 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 6 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 3 | 1 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 3 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 3 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 2 | 0 |
| Table 5841 — Standard Cost Worksheet | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 7 | 0 |
| Table 5901 — Service Item Line | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 19 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5907 — Service Ledger Entry | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 5917 — Fault Reason Code | VAR | 1 | 0 |
| Table 5936 — Service Document Register | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 4 | 0 |
| Table 5941 — Service Item Component | VAR | 2 | 0 |
| Table 5945 — Troubleshooting Setup | VAR | 1 | 0 |
| Table 5956 — Resource Skill | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 3 | 0 |
| Table 5966 — Contract Group | VAR | 1 | 0 |
| Table 5972 — Contract/Service Discount | VAR | 1 | 0 |
| Table 5990 — Service Shipment Header | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 9 | 0 |
| Table 6504 — Serial No. Information | VAR | 3 | 0 |
| Table 6505 — Lot No. Information | VAR | 3 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6635 — Return Reason | VAR | 2 | 0 |
| Table 6661 — Return Receipt Line | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 2 | 0 |
| Table 7002 — Sales Price | VAR | 2 | 0 |
| Table 7004 — Sales Line Discount | VAR | 2 | 0 |
| Table 7012 — Purchase Price | VAR | 1 | 0 |
| Table 7014 — Purchase Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7134 — Item Budget Entry | VAR | 1 | 0 |
| Table 7154 — Item Analysis View Entry | VAR | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 3 | 0 |
| Table 7302 — Bin Content | VAR | 3 | 0 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 3 | 0 |
| Table 7312 — Warehouse Entry | VAR | 7 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 19 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 16 | 1 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 2 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 6 | 1 |
| Table 7320 — Warehouse Shipment Header | VAR | 23 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 25 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 2 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 11 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 8 | 0 |
| Table 7381 — Phys. Invt. Counting Period | VAR | 1 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 7704 — Item Identifier | VAR | 1 | 0 |
| Table 800 — Online Map Setup | VAR | 2 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 4 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 2 | 0 |
| Table 90 — BOM Component | VAR | 8 | 0 |
| Table 900 — Assembly Header | VAR | 55 | 0 |
| Table 901 — Assembly Line | VAR | 36 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 6 | 0 |
| Table 905 — Assembly Setup | VAR | 1 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 910 — Posted Assembly Header | VAR | 3 | 0 |
| Table 911 — Posted Assembly Line | VAR | 2 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 97 — Comment Line | VAR | 3 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 99 — Item Vendor | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 99000771 — Production BOM Header | VAR | 2 | 0 |
| Table 99000772 — Production BOM Line | VAR | 1 | 0 |
| Table 99000829 — Planning Component | VAR | 1 | 0 |
| Table 99000849 — Action Message Entry | VAR | 1 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 99000880 — Order Promising Line | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 279 — Extended Text Header | WRITE | 1 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 12 | 0 |
| Table 30 — Item Translation | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 5 | 0 |
| Table 337 — Reservation Entry | WRITE | 18 | 1 |
| Table 352 — Default Dimension | WRITE | 5 | 1 |
| Table 36 — Sales Header | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 8 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 2 | 0 |
| Table 460 — Purchase Prepayment % | WRITE | 1 | 0 |
| Table 50017 — P2B Item | WRITE | 5 | 1 |
| Table 50032 — Penerimaan Barang Line | WRITE | 2 | 1 |
| Table 50033 — Penerimaan Barang Application | WRITE | 2 | 1 |
| Table 5401 — Item Variant | WRITE | 1 | 0 |
| Table 5404 — Item Unit of Measure | WRITE | 2 | 0 |
| Table 5700 — Stockkeeping Unit | WRITE | 1 | 0 |
| Table 5715 — Item Substitution | WRITE | 2 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 2 | 0 |
| Table 5718 — Nonstock Item | WRITE | 1 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | WRITE | 1 | 0 |
| Table 5770 — Warehouse Comment Line | WRITE | 6 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 3 | 0 |
| Table 5902 — Service Line | WRITE | 4 | 0 |
| Table 5907 — Service Ledger Entry | WRITE | 1 | 0 |
| Table 5936 — Service Document Register | WRITE | 2 | 0 |
| Table 5940 — Service Item | WRITE | 2 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 5945 — Troubleshooting Setup | WRITE | 1 | 0 |
| Table 5965 — Service Contract Header | WRITE | 2 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7002 — Sales Price | WRITE | 2 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 2 | 0 |
| Table 7012 — Purchase Price | WRITE | 1 | 0 |
| Table 7014 — Purchase Line Discount | WRITE | 1 | 0 |
| Table 7134 — Item Budget Entry | WRITE | 1 | 0 |
| Table 7154 — Item Analysis View Entry | WRITE | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | WRITE | 1 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 2 | 0 |
| Table 7316 — Warehouse Receipt Header | WRITE | 5 | 1 |
| Table 7317 — Warehouse Receipt Line | WRITE | 4 | 1 |
| Table 7320 — Warehouse Shipment Header | WRITE | 4 | 1 |
| Table 7321 — Warehouse Shipment Line | WRITE | 3 | 0 |
| Table 7325 — Whse. Pick Request | WRITE | 2 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 7704 — Item Identifier | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 2 | 0 |
| Table 90 — BOM Component | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 9 | 0 |
| Table 901 — Assembly Line | WRITE | 15 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |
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
| Codeunit 5750.CreateShptLine | MODIFIED_STANDARD | Codeunit 905.CreateWhseItemTrkgForAsmLines | STANDARD_UNCHANGED |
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
| Codeunit 6500.CreateWhseItemTrkgBatch | MODIFIED_STANDARD | Codeunit 5775.GetSourceType | STANDARD_UNCHANGED |
| Codeunit 6500.InitTrackingSpecification | MODIFIED_STANDARD | Codeunit 5775.GetSourceType | STANDARD_UNCHANGED |
| Codeunit 905.CreateWhseItemTrkgForAsmLines | STANDARD_UNCHANGED | Codeunit 6500.CheckWhseItemTrkgSetup | MODIFIED_STANDARD |
| Codeunit 905.CreateWhseItemTrkgForAsmLines | STANDARD_UNCHANGED | Codeunit 6500.InitItemTrkgForTempWkshLine | MODIFIED_STANDARD |
| Report 5753.CreateReceiptHeader | CHANGED | Report 5753.TransferReceiptSourceInfo | ADDED |
| Report 5753.CreateShptHeader | CHANGED | Report 5753.TransferShipmentSourceInfo | ADDED |
| Table 37.AsmToOrderExists | MODIFIED_STANDARD | Table 904.AsmExistsForSalesLine | STANDARD_UNCHANGED |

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

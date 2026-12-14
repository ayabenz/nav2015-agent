# NAV Business Process: Codeunit 5763

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5763`
- Maximum call depth: `5`
- Procedures discovered: `169`
- CALL edges: `197`
- Procedures with condition analysis: `169`
- Table metadata loaded: `284`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 169 |
| Call edges | 197 |
| Tables referenced | 278 |
| Unresolved call targets | 0 |
| Table usage DELETE | 19 |
| Table usage DELETEALL | 81 |
| Table usage INSERT | 149 |
| Table usage MODIFY | 211 |
| Table usage MODIFYALL | 14 |
| Table usage READ | 4449 |
| Table usage REF | 453 |
| Table usage RELATION | 641 |
| Table usage SOURCE | 10 |
| Table usage VALIDATE | 254 |
| Table usage VAR | 2316 |
| Table usage WRITE | 474 |
| Source effect commit | 3 |
| Source effect error | 37 |
| Source effect exit | 111 |
| Source effect message | 3 |
| Source effect object_run | 8 |
| Source effect record_calculation | 14 |
| Source effect record_filter | 198 |
| Source effect record_lookup | 73 |
| Source effect record_validation | 73 |
| Source effect record_write | 65 |

## 3. Procedure call paths

### Codeunit 5763.CheckDeptMAS

- Depth: 0
- Call path: Codeunit 5763.CheckDeptMAS
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7320 | READ | 13 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1204` — `whs_header.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1205` — `whs_header.SETFILTER("Source Department Code",'%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1206` — `whs_header.SETRANGE("No.",whs_line."No.");`
- **error** — IF (whs_header.COUNT > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1209` — `ERROR('Dept Code masih kosong');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1211` — `whs_header.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1212` — `whs_header.SETFILTER("Source Responsibility Center",'MAS JKT|KPC DAERAH|HYPER');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1213` — `whs_header.SETRANGE("Posting Date",0D,DateAkhir);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1214` — `whs_header.SETFILTER("Source Department Code",'%1..%2','401','499');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1215` — `whs_header.SETRANGE("No.",whs_line."No.");`
- **error** — IF (whs_header.COUNT > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1218` — `ERROR('Dept Code kepala 4 baru digunakan mulai 2 Jan 2017');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1220` — `whs_header.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1221` — `whs_header.SETFILTER("Source Responsibility Center",'MAS JKT|KPC DAERAH|HYPER|E-COMM');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1222` — `whs_header.SETRANGE("Posting Date",DateAkhir,DateLama);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1223` — `whs_header.SETFILTER("Source Department Code",'%1..%2','301','399');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1224` — `whs_header.SETRANGE("No.",whs_line."No.");`
- **error** — IF (whs_header.COUNT > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1227` — `ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');`

---

### Codeunit 5763.CheckItemTrkgPicked

- Depth: 0
- Call path: Codeunit 5763.CheckItemTrkgPicked
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 7 |
| Table 6550 | READ | 8 |
| Table 7321 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:858` — `EXIT;`
- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:861` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:862-863` — `ReservationEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:864` — `ReservationEntry.SETRANGE("Source ID",WhseShptLine."Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:865` — `ReservationEntry.SETRANGE("Source Ref. No.",WhseShptLine."Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:866` — `ReservationEntry.SETRANGE("Source Type",WhseShptLine."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:867` — `ReservationEntry.SETRANGE("Source Subtype",WhseShptLine."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:874` — `WhseItemTrkgLine.SETCURRENTKEY("Serial No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:875` — `WhseItemTrkgLine.SETRANGE("Serial No.",ReservationEntry."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:876` — `WhseItemTrkgLine.SETRANGE("Lot No.",ReservationEntry."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:877` — `WhseItemTrkgLine.SETRANGE("Source Type",DATABASE::"Warehouse Shipment Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:878` — `WhseItemTrkgLine.SETRANGE("Source ID",WhseShptLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:879` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.",WhseShptLine."Line No.");`
- **error** — IF (QtyPickedBase < ABS(ReservationEntry."Qty. to Handle (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:885-886` — `ERROR(Text006,
                WhseShptLine."No.",WhseShptLine.FIELDCAPTION("Line No."),WhseShptLine."Line No.");`

---

### Codeunit 5763.Code

- Depth: 0
- Call path: Codeunit 5763.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7320 | MODIFY | 1 |
| Table 5765 | READ | 1 |
| Table 7320 | READ | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:80-81` — `WhseRqst.GET(
              WhseRqst.Type::Outbound,"Location Code","Source Type","Source Subtype","Source No.");`
- **error** — IF (NOT "Assemble to Order") THEN → IF (NOT FullATOPosted) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:95` — `ERROR(FullATONotPostedErr,"No.","Line No.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:98` — `ERROR(Text001);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:104` — `WhseShptHeader.GET("No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:105` — `WhseShptHeader.TESTFIELD("Posting Date");`
- **record_validation** — IF (WhseShptHeader."Shipping No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:107` — `WhseShptHeader.TESTFIELD("Shipping No. Series");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:113` — `WhseShptHeader.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:114` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:129` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:144` — `WhseShptLine.RESET;`

---

### Codeunit 5763.CreatePostedShptHeader

- Depth: 0
- Call path: Codeunit 5763.CreatePostedShptHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5770 | INSERT | 1 |
| Table 7322 | INSERT | 1 |
| Table 5770 | READ | 5 |
| Table 7322 | READ | 1 |
| Table 5770 | WRITE | 1 |
| Table 7322 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT WhseShptHeader."Create Posted Header") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:593` — `PostedWhseShptHeader.GET(WhseShptHeader."Last Shipping No.");`
- **exit** — IF (NOT WhseShptHeader."Create Posted Header") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:594` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:655` — `PostedWhseShptHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:657` — `WhseComment.SETRANGE("Table Name",WhseComment."Table Name"::"Whse. Shipment");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:658` — `WhseComment.SETRANGE(Type,WhseComment.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:659` — `WhseComment.SETRANGE("No.",WhseShptHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:666` — `WhseComment2.INSERT;`

---

### Codeunit 5763.CreatePostedShptLine

- Depth: 0
- Call path: Codeunit 5763.CreatePostedShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.CreateWhseJnlLine

- Depth: 0
- Call path: Codeunit 5763.CreateWhseJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |
| Table 7321 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:774` — `WhseShptLineRec.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:775` — `WhseShptLineRec.SETFILTER(WhseShptLineRec."No.",PostedWhseShptLine."Whse. Shipment No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:776` — `WhseShptLineRec.SETRANGE(WhseShptLineRec."Line No.",PostedWhseShptLine."Whse Shipment Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:780` — `SourceCodeSetup.GET;`

---

### Codeunit 5763.EnsureAuthorization

- Depth: 0
- Call path: Codeunit 5763.EnsureAuthorization
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |

---

### Codeunit 5763.GetItemUnitOfMeasure2

- Depth: 0
- Call path: Codeunit 5763.GetItemUnitOfMeasure2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

---

### Codeunit 5763.GetLocation

- Depth: 0
- Call path: Codeunit 5763.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LocationCode = '') ELSE → IF (LocationCode <> Location.Code) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:836` — `Location.GET(LocationCode);`

---

### Codeunit 5763.GetResultMessage

- Depth: 0
- Call path: Codeunit 5763.GetResultMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:575` — `MESSAGE(MessageText,CounterSourceDocOK,CounterSourceDocTotal);`

---

### Codeunit 5763.GetSourceDocument

- Depth: 0
- Call path: Codeunit 5763.GetSourceDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 38 | READ | 1 |
| Table 5740 | READ | 1 |
| Table 5900 | READ | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:149-152` — `WITH WhseShptLine DO
        CASE "Source Type" OF
          DATABASE::"Sales Line":
            SalesHeader.GET("Source Subtype","Source No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:153-154` — `DATABASE::"Purchase Line": // Return Order
            PurchHeader.GET("Source Subtype","Source No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:155-156` — `DATABASE::"Transfer Line":
            TransHeader.GET("Source No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:157-158` — `DATABASE::"Service Line":
            ServiceHeader.GET("Source Subtype","Source No.");`

---

### Codeunit 5763.HandlePurchaseLine

- Depth: 0
- Call path: Codeunit 5763.HandlePurchaseLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | MODIFY | 1 |
| Table 39 | READ | 4 |
| Table 39 | VALIDATE | 7 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:991-992` — `WITH WhseShptLine DO BEGIN
        PurchLine.SETRANGE("Document Type","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:993` — `PurchLine.SETRANGE("Document No.","Source No.");`
- **record_validation** — IF (FIND('-')) THEN → IF ("Source Document" = "Source Document"::"Purchase Order") THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1001` — `PurchLine.VALIDATE("Qty. to Receive",-"Qty. to Ship");`
- **record_validation** — IF (FIND('-')) THEN → IF ("Source Document" = "Source Document"::"Purchase Order") THEN → IF (ModifyLine) THEN → IF (Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1003-1005` — `PurchLine.VALIDATE(
                      "Qty. to Invoice",
                      -"Qty. to Ship" + PurchLine."Quantity Received" - PurchLine."Quantity Invoiced");`
- **record_validation** — IF (FIND('-')) THEN → IF ("Source Document" = "Source Document"::"Purchase Order") ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1010` — `PurchLine.VALIDATE("Return Qty. to Ship","Qty. to Ship");`
- **record_validation** — IF (FIND('-')) THEN → IF ("Source Document" = "Source Document"::"Purchase Order") ELSE → IF (ModifyLine) THEN → IF (Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1012-1014` — `PurchLine.VALIDATE(
                      "Qty. to Invoice",
                      "Qty. to Ship" + PurchLine."Return Qty. Shipped" - PurchLine."Quantity Invoiced");`
- **record_validation** — IF (FIND('-')) ELSE → IF (ModifyLine) THEN → IF ("Source Document" = "Source Document"::"Purchase Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1035` — `PurchLine.VALIDATE("Qty. to Receive",0)`
- **record_validation** — IF (FIND('-')) ELSE → IF (ModifyLine) THEN → IF ("Source Document" = "Source Document"::"Purchase Order") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1037` — `PurchLine.VALIDATE("Return Qty. to Ship",0);`
- **record_validation** — IF (FIND('-')) ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1038` — `PurchLine.VALIDATE("Qty. to Invoice",0);`
- **record_write** — IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1042` — `PurchLine.MODIFY;`

---

### Codeunit 5763.HandleSalesLine

- Depth: 0
- Call path: Codeunit 5763.HandleSalesLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | MODIFY | 1 |
| Table 900 | MODIFY | 1 |
| Table 37 | READ | 4 |
| Table 900 | READ | 1 |
| Table 37 | VALIDATE | 7 |
| Table 37 | WRITE | 1 |
| Table 900 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:904-905` — `WITH WhseShptLine DO BEGIN
        SalesLine.SETRANGE("Document Type","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:906` — `SalesLine.SETRANGE("Document No.","Source No.");`
- **record_validation** — IF (FIND('-')) THEN → IF ("Source Document" = "Source Document"::"Sales Order") THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:926` — `SalesLine.VALIDATE("Qty. to Ship",SumOfQtyToShip);`
- **record_validation** — IF (FIND('-')) THEN → IF ("Source Document" = "Source Document"::"Sales Order") THEN → IF (ModifyLine) THEN → IF (Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:931-933` — `SalesLine.VALIDATE(
                      "Qty. to Invoice",
                      SalesLine."Qty. to Ship" + SalesLine."Quantity Shipped" - SalesLine."Quantity Invoiced");`
- **record_validation** — IF (FIND('-')) THEN → IF ("Source Document" = "Source Document"::"Sales Order") ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:938` — `SalesLine.VALIDATE("Return Qty. to Receive",-"Qty. to Ship");`
- **record_validation** — IF (FIND('-')) THEN → IF ("Source Document" = "Source Document"::"Sales Order") ELSE → IF (ModifyLine) THEN → IF (Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:940-942` — `SalesLine.VALIDATE(
                      "Qty. to Invoice",
                      -"Qty. to Ship" + SalesLine."Return Qty. Received" - SalesLine."Quantity Invoiced");`
- **record_write** — IF (FIND('-')) THEN → IF ((WhseShptHeader."Shipment Date" <> 0D) AND
                 (SalesLine."Shipment Date" <> WhseShptHeader."Shipment Date") AND
                 ("Qty. to Ship" = "Qty. Outstanding")) THEN → IF (ATOLineFound) THEN → IF (AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:955` — `AsmHeader.MODIFY(TRUE);`
- **record_validation** — IF (FIND('-')) ELSE → IF (ModifyLine) THEN → IF ("Source Document" = "Source Document"::"Sales Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:974` — `SalesLine.VALIDATE("Qty. to Ship",0)`
- **record_validation** — IF (FIND('-')) ELSE → IF (ModifyLine) THEN → IF ("Source Document" = "Source Document"::"Sales Order") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:976` — `SalesLine.VALIDATE("Return Qty. to Receive",0);`
- **record_validation** — IF (FIND('-')) ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:977` — `SalesLine.VALIDATE("Qty. to Invoice",0);`
- **record_write** — IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:981` — `SalesLine.MODIFY;`

---

### Codeunit 5763.HandleServiceLine

- Depth: 0
- Call path: Codeunit 5763.HandleServiceLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | MODIFY | 1 |
| Table 5902 | READ | 4 |
| Table 5902 | VALIDATE | 6 |
| Table 5902 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1091-1092` — `WITH WhseShptLine DO BEGIN
        ServLine.SETRANGE("Document Type","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1093` — `ServLine.SETRANGE("Document No.","Source No.");`
- **record_validation** — IF (FIND('-')) THEN → IF ("Source Document" = "Source Document"::"Service Order") THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1101` — `ServLine.VALIDATE("Qty. to Ship","Qty. to Ship");`
- **record_validation** — IF (FIND('-')) THEN → IF ("Source Document" = "Source Document"::"Service Order") THEN → IF (ModifyLine) THEN → IF (InvoiceService) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1104` — `ServLine.VALIDATE("Qty. to Consume",0);`
- **record_validation** — IF (FIND('-')) THEN → IF ("Source Document" = "Source Document"::"Service Order") THEN → IF (ModifyLine) THEN → IF (InvoiceService) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1105-1108` — `ServLine.VALIDATE(
                      "Qty. to Invoice",
                      "Qty. to Ship" + ServLine."Quantity Shipped" - ServLine."Quantity Invoiced" -
                      ServLine."Quantity Consumed");`
- **record_validation** — IF (FIND('-')) ELSE → IF (ModifyLine) THEN → IF ("Source Document" = "Source Document"::"Service Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1126` — `ServLine.VALIDATE("Qty. to Ship",0);`
- **record_validation** — IF (FIND('-')) ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1127` — `ServLine.VALIDATE("Qty. to Invoice",0);`
- **record_validation** — IF (FIND('-')) ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1128` — `ServLine.VALIDATE("Qty. to Consume",0);`
- **record_write** — IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1132` — `ServLine.MODIFY;`

---

### Codeunit 5763.HandleTransferLine

- Depth: 0
- Call path: Codeunit 5763.HandleTransferLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | MODIFY | 1 |
| Table 5741 | READ | 4 |
| Table 5741 | VALIDATE | 3 |
| Table 5741 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1052-1053` — `WITH WhseShptLine DO BEGIN
        TransLine.SETRANGE("Document No.","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1054` — `TransLine.SETRANGE("Derived From Line No.",0);`
- **record_validation** — IF (FIND('-')) THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1061` — `TransLine.VALIDATE("Qty. to Ship","Qty. to Ship");`
- **record_validation** — IF (FIND('-')) ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1076` — `TransLine.VALIDATE("Qty. to Ship",0);`
- **record_validation** — IF (FIND('-')) ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1077` — `TransLine.VALIDATE("Qty. to Receive",0);`
- **record_write** — IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1081` — `TransLine.MODIFY;`

---

### Codeunit 5763.InitSourceDocumentHeader

- Depth: 0
- Call path: Codeunit 5763.InitSourceDocumentHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | MODIFY | 1 |
| Table 38 | MODIFY | 1 |
| Table 5740 | MODIFY | 1 |
| Table 5900 | MODIFY | 2 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 36 | VALIDATE | 1 |
| Table 38 | VALIDATE | 1 |
| Table 5740 | VALIDATE | 1 |
| Table 5900 | VALIDATE | 1 |
| Table 36 | WRITE | 1 |
| Table 38 | WRITE | 1 |
| Table 5740 | WRITE | 1 |
| Table 5900 | WRITE | 2 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:188` — `SalesHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");`
- **record_write** — IF (ModifyHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:225` — `SalesHeader.MODIFY;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:234` — `PurchHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");`
- **record_write** — IF (ModifyHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:255` — `PurchHeader.MODIFY;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:263` — `TransHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");`
- **record_write** — IF (ModifyHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:297` — `TransHeader.MODIFY;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:304` — `ServiceHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:306` — `ServiceHeader.MODIFY;`
- **record_write** — IF (ModifyIfDifferent(ServiceHeader."Shipping Agent Code",WhseShptHeader."Shipping Agent Code") OR
                 ModifyIfDifferent(ServiceHeader."Shipping Agent Service Code",WhseShptHeader."Shipping Agent Service Code") OR
                 ModifyIfDifferent(ServiceHeader."Shipment Method Code",WhseShptHeader."Shipment Method Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:312` — `ServiceHeader.MODIFY;`

---

### Codeunit 5763.InitSourceDocumentLines

- Depth: 0
- Call path: Codeunit 5763.InitSourceDocumentLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | READ | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:332` — `WhseShptLine2.SETRANGE("Source Line No.");`

---

### Codeunit 5763.MakePreliminaryChecks

- Depth: 0
- Call path: Codeunit 5763.MakePreliminaryChecks
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.ModifyIfDifferent

- Depth: 0
- Call path: Codeunit 5763.ModifyIfDifferent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((Source = '') OR (Target = Source)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1140` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1142` — `EXIT(TRUE);`

---

### Codeunit 5763.PostSourceDocument

- Depth: 0
- Call path: Codeunit 5763.PostSourceDocument
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |
| Table 112 | READ | 1 |
| Table 124 | READ | 1 |
| Table 5744 | READ | 1 |
| Table 5769 | READ | 1 |
| Table 5990 | READ | 1 |
| Table 5992 | READ | 1 |
| Table 6650 | READ | 1 |
| Table 7320 | READ | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:345` — `WhseSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:346-347` — `WITH WhseShptLine DO BEGIN
        WhseShptHeader.GET("No.");`

---

### Codeunit 5763.PostUpdateWhseDocuments

- Depth: 0
- Call path: Codeunit 5763.PostUpdateWhseDocuments
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7320 | DELETE | 1 |
| Table 7321 | DELETE | 1 |
| Table 7320 | MODIFY | 1 |
| Table 7321 | MODIFY | 1 |
| Table 7321 | READ | 3 |
| Table 7321 | VALIDATE | 1 |
| Table 7320 | WRITE | 2 |
| Table 7321 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:533-536` — `WITH WhseShptLineBuf DO
        IF FIND('-') THEN BEGIN
          REPEAT
            WhseShptLine2.GET("No.","Line No.");`
- **record_write** — IF ("Qty. Outstanding" = "Qty. to Ship") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:538` — `WhseShptLine2.DELETE`
- **record_validation** — IF ("Qty. Outstanding" = "Qty. to Ship") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:541` — `WhseShptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Ship");`
- **record_write** — IF ("Qty. Outstanding" = "Qty. to Ship") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:545` — `WhseShptLine2.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:551` — `WhseShptLine2.SETRANGE("No.",WhseShptHeaderParam."No.");`
- **record_write** — IF (NOT WhseShptLine2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:554` — `WhseShptHeaderParam.DELETE;`
- **record_write** — IF (NOT WhseShptLine2.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:562` — `WhseShptHeaderParam.MODIFY;`

---

### Codeunit 5763.PostWhseJnlLine

- Depth: 0
- Call path: Codeunit 5763.PostWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.PrintReport

- Depth: 0
- Call path: Codeunit 5763.PrintReport
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:500` — `ReportSelection.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:501` — `ReportSelection.SETRANGE(Usage,ReportUsage);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:502` — `ReportSelection.FIND('-');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:503-504` — `REPEAT
        ReportSelection.TESTFIELD("Report ID");`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"SM.Contract" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:507` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,SalesShptHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:509` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,SalesInvHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"P.Ret.Shpt." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:511` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,ReturnShptHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"P.Cr.Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:513` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,PurchCrMemHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::Inv2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:515` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,TransShptHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:517` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,ServiceShptHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::Inv6 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:519` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,ServiceInvHeader);`

---

### Codeunit 5763.SetCustomProcess

- Depth: 0
- Call path: Codeunit 5763.SetCustomProcess
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.SetPostingSettings

- Depth: 0
- Call path: Codeunit 5763.SetPostingSettings
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.SetPrint

- Depth: 0
- Call path: Codeunit 5763.SetPrint
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.SetSkipOpenDoc

- Depth: 0
- Call path: Codeunit 5763.SetSkipOpenDoc
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.SetWhseJnlRegisterCU

- Depth: 0
- Call path: Codeunit 5763.SetWhseJnlRegisterCU
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.UpdatePostingDateBatch

- Depth: 0
- Call path: Codeunit 5763.UpdatePostingDateBatch
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | MODIFY | 2 |
| Table 7320 | MODIFY | 2 |
| Table 36 | VALIDATE | 1 |
| Table 36 | WRITE | 2 |
| Table 7320 | WRITE | 2 |

**Source-level effects by branch**

- **record_validation** — IF (CustomProcess) THEN → IF (NOT (CustomPostingDate = 0D)) THEN → IF (WhseShptHeader.CODJT OR WhseShptHeader.TTF) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1178` — `SalesHeader.VALIDATE("Document Date",SalesHeader.SetDocDate(SalesHeader."Document Date",CustomPostingDate));`
- **record_write** — IF (CustomProcess) THEN → IF (NOT (CustomPostingDate = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1181` — `SalesHeader.MODIFY;`
- **record_write** — IF (CustomProcess) THEN → IF (NOT (CustomPostingDate = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1182` — `WhseShptHeader.MODIFY;`
- **record_write** — IF (CustomProcess) ELSE → IF (WhseShptHeader.CODJT OR WhseShptHeader.TTF) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1187` — `SalesHeader.MODIFY;`
- **record_write** — IF (CustomProcess) ELSE → IF (WhseShptHeader.CODJT OR WhseShptHeader.TTF) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:1189` — `WhseShptHeader.MODIFY;`

---

### Codeunit 5763.UpdateWhseShptLineBuf

- Depth: 0
- Call path: Codeunit 5763.UpdateWhseShptLineBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — IF (NOT WhseShptLineBuf.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:717` — `WhseShptLineBuf.INSERT;`

---

### Codeunit 11.DateNotAllowed

- Depth: 1
- Call path: Codeunit 5763.MakePreliminaryChecks → Codeunit 11.DateNotAllowed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) THEN → IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:390` — `GLSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:397` — `EXIT((PostingDate < AllowPostingFrom) OR (PostingDate > AllowPostingTo));`

---

### Codeunit 396.GetNextNo

- Depth: 1
- Call path: Codeunit 5763.Code → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 414.Reopen

- Depth: 1
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 414.Reopen
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:209-211` — `WITH SalesHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`

---

### Codeunit 415.Reopen

- Depth: 1
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 415.Reopen
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:198-200` — `WITH PurchHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`
- **error** — IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:204` — `ERROR('Untuk reopen PO ini silakan terlebih dahulu minta reject kepada %1',PurchHeader."Approval Now" );`

---

### Codeunit 416.Reopen

- Depth: 1
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 416.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | MODIFY | 1 |
| Table 5902 | READ | 6 |
| Table 5902 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit416.txt:62-64` — `WITH ServHeader DO BEGIN
        IF "Release Status" = "Release Status"::Open THEN
          EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit416.txt:66` — `ServLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit416.txt:67` — `ServLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit416.txt:68` — `ServLine.SETFILTER(Type,'<>%1',ServLine.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit416.txt:69` — `ServLine.SETFILTER(Quantity,'<>0');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit416.txt:77` — `ServLine.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit416.txt:79` — `ServLine.RESET;`

---

### Codeunit 5704.SetWhseShptHeader

- Depth: 1
- Call path: Codeunit 5763.PostSourceDocument → Codeunit 5704.SetWhseShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5704.txt:703` — `TempWhseShptHeader.INSERT;`

---

### Codeunit 5980.SetPostingOptions

- Depth: 1
- Call path: Codeunit 5763.PostSourceDocument → Codeunit 5980.SetPostingOptions
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 1
- Call path: Codeunit 5763.CheckItemTrkgPicked → Codeunit 6500.CheckWhseItemTrkgSetup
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

### Codeunit 6500.SplitWhseJnlLine

- Depth: 1
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 6500.SplitWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 7311 | REF | 1 |
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1093` — `TempWhseJnlLine2.DELETEALL;`
- **record_write** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1098` — `TempWhseJnlLine2.INSERT;`
- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1099` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1177` — `TempWhseJnlLine2.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1181` — `TempWhseJnlLine2.INSERT;`

---

### Codeunit 7302.CheckWhseJnlLine

- Depth: 1
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6502 | READ | 1 |
| Table 7302 | READ | 5 |

**Source-level effects by branch**

- **error** — IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:391-395` — `ERROR(
                Text006,
                FIELDCAPTION("Zone Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF ("To Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:397-401` — `ERROR(
                Text006,
                FIELDCAPTION("Bin Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF (Location."Directed Put-away and Pick" AND ("From Zone Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:411-415` — `ERROR(
                Text006,
                FIELDCAPTION("Zone Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF ("From Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:417-421` — `ERROR(
                Text006,
                FIELDCAPTION("Bin Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::" ",SourceJnl::ItemJnl → IF (("From Bin Code" <> '') AND
                 ("From Bin Code" <> Location."Adjustment Bin Code") AND
                 Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:437-439` — `BinContent.GET(
                  "Location Code","From Bin Code",
                  "Item No.","Variant Code","Unit of Measure Code");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::OutputJnl,SourceJnl::ConsumpJnl → IF (("From Bin Code" <> '') AND
                 Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:471-473` — `BinContent.GET(
                  "Location Code","From Bin Code",
                  "Item No.","Variant Code","Unit of Measure Code");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::WhseJnl → IF (("From Bin Code" <> '') AND
                 ("From Bin Code" <> Location."Adjustment Bin Code") AND
                 Location."Directed Put-away and Pick") THEN → IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:500-502` — `BinContent.GET(
                    "Location Code","From Bin Code",
                    "Item No.","Variant Code","Unit of Measure Code");`

---

### Codeunit 80.SetWhseShptHeader

- Depth: 1
- Call path: Codeunit 5763.PostSourceDocument → Codeunit 80.SetWhseShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5359` — `TempWhseShptHeader.INSERT;`

---

### Codeunit 825.AuthorizeSalesDoc

- Depth: 1
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 2 |
| Table 829 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:81` — `EXIT;`
- **error** — IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(
           SalesHeader."Document Type",
           SalesHeader."No.",
           DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:90` — `ERROR(Text008,DOPaymentTransLogEntry."Transaction Type",SalesHeader."Document Type",SalesHeader."No.");`
- **record_lookup** — IF (AuthorizationRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:97` — `CustLedgEntry.GET(CustLedgerEntryNo);`
- **record_calculation** — IF (AuthorizationRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:98` — `CustLedgEntry.CALCFIELDS(Amount);`
- **error** — IF (AmountToCapture = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:103` — `ERROR(Text001);`
- **exit** — IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(
           SalesHeader."Document Type",
           SalesHeader."No.",
           DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:124` — `EXIT(DOPaymentTransLogEntryNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:144` — `EXIT(DOPaymentTransLogEntryNo);`

---

### Codeunit 825.IsAuthorizationRequired

- Depth: 1
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.IsAuthorizationRequired
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 826 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (DOPaymentSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:485` — `EXIT(DOPaymentSetup."Authorization Required");`

---

### Codeunit 825.IsValidPaymentMethod

- Depth: 1
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.IsValidPaymentMethod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 289 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (PaymentMethod.GET(PaymentMethodCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:493` — `EXIT(PaymentMethod."Payment Processor" = PaymentMethod."Payment Processor"::"Dynamics Online");`

---

### Codeunit 90.SetWhseShptHeader

- Depth: 1
- Call path: Codeunit 5763.PostSourceDocument → Codeunit 90.SetWhseShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5206` — `TempWhseShptHeader.INSERT;`

---

### Table 36.SetDocDate

- Depth: 1
- Call path: Codeunit 5763.UpdatePostingDateBatch → Table 36.SetDocDate
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 3 |
| Table 7601 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — IF ("Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:4391` — `lRec_Cust.RESET;`
- **record_filter** — IF ("Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:4392` — `lRec_Cust.SETRANGE("No.","Sell-to Customer No.");`
- **record_filter** — IF ("Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:4393` — `lRec_Cust.SETFILTER("Base Calendar Code",'<>%1','');`
- **record_filter** — IF ("Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]) THEN → IF (lRec_Cust.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:4398-4399` — `WHILE lVar_NonWorkingDay DO BEGIN
            lRec_BaseCalendarChange.RESET;`
- **record_filter** — IF ("Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]) THEN → IF (lRec_Cust.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:4400` — `lRec_BaseCalendarChange.SETRANGE("Base Calendar Code",lRec_Cust."Base Calendar Code");`
- **record_filter** — IF ("Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]) THEN → IF (lRec_Cust.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:4401` — `lRec_BaseCalendarChange.SETRANGE(Date,lVar_NewDocDate);`
- **record_filter** — IF ("Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]) THEN → IF (lRec_Cust.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:4402` — `lRec_BaseCalendarChange.SETRANGE(Nonworking,TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table36.txt:4414` — `EXIT(lVar_NewDocDate);`

---

### Table 36.SetHideValidationDialog

- Depth: 1
- Call path: Codeunit 5763.InitSourceDocumentHeader → Table 36.SetHideValidationDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 38.SetHideValidationDialog

- Depth: 1
- Call path: Codeunit 5763.InitSourceDocumentHeader → Table 38.SetHideValidationDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5740.CalledFromWarehouse

- Depth: 1
- Call path: Codeunit 5763.InitSourceDocumentHeader → Table 5740.CalledFromWarehouse
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5744.PrintRecords

- Depth: 1
- Call path: Codeunit 5763.PostSourceDocument → Table 5744.PrintRecords
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5744.txt:225` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::Inv2);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5744.txt:226` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5744.txt:227` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5744.txt:228-229` — `REPEAT
          REPORT.RUNMODAL(ReportSelection."Report ID",ShowRequestForm,FALSE,TransShptHeader);`

---

### Table 5900.SetHideValidationDialog

- Depth: 1
- Call path: Codeunit 5763.InitSourceDocumentHeader → Table 5900.SetHideValidationDialog
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 7320.DeleteRelatedLines

- Depth: 1
- Call path: Codeunit 5763.PostUpdateWhseDocuments → Table 7320.DeleteRelatedLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5770 | DELETEALL | 1 |
| Table 7325 | DELETEALL | 1 |
| Table 5770 | READ | 3 |
| Table 7325 | READ | 2 |
| Table 5770 | WRITE | 1 |
| Table 7325 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:534` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Shipment);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:535` — `WhsePickRqst.SETRANGE("Document No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:536` — `WhsePickRqst.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:538` — `WhseComment.SETRANGE("Table Name",WhseComment."Table Name"::"Whse. Shipment");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:539` — `WhseComment.SETRANGE(Type,WhseComment.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:540` — `WhseComment.SETRANGE("No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:541` — `WhseComment.DELETEALL;`

---

### Table 7320.GetDocumentStatus

- Depth: 1
- Call path: Codeunit 5763.PostUpdateWhseDocuments → Table 7320.GetDocumentStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | READ | 15 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:441` — `WhseShptLine.SETRANGE("No.","No.");`
- **record_filter** — IF (LineNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:443` — `WhseShptLine.SETFILTER("Line No.",'<>%1',LineNo);`
- **exit** — IF (NOT WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:445` — `EXIT(WhseShptLine.Status::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:447` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Partially Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:449` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:451` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Partially Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:453` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:455` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Completely Picked");`
- **record_filter** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:457` — `WhseShptLine.SETFILTER(Status,'<%1',WhseShptLine.Status::"Completely Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:459` — `EXIT(WhseShptLine.Status::"Partially Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:461` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:464` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Completely Shipped");`
- **record_filter** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:466` — `WhseShptLine.SETFILTER(Status,'<%1',WhseShptLine.Status::"Completely Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:468` — `EXIT(WhseShptLine.Status::"Partially Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:470` — `EXIT(WhseShptLine.Status);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:473` — `EXIT(WhseShptLine.Status);`

---

### Table 7321.CalcStatusShptLine

- Depth: 1
- Call path: Codeunit 5763.PostUpdateWhseDocuments → Table 7321.CalcStatusShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7321.txt:519` — `EXIT(Status::"Completely Shipped");`
- **exit** — IF ("Qty. Shipped" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7321.txt:521` — `EXIT(Status::"Partially Shipped");`
- **exit** — IF ((Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7321.txt:523` — `EXIT(Status::"Completely Picked");`
- **exit** — IF ("Qty. Picked" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7321.txt:525` — `EXIT(Status::"Partially Picked");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7321.txt:526` — `EXIT(Status::" ");`

---

### Table 904.UpdateAsmBinCodeFromWhseShptLine

- Depth: 1
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 904.UpdateQtyToAsmFromWhseShptLine

- Depth: 1
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateQtyToAsmFromWhseShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo3

- Depth: 2
- Call path: Codeunit 5763.Code → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | MODIFY | 1 |
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | VALIDATE | 1 |
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:247` — `NoSeries.GET(NoSeriesCode);`
- **exit** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:251` — `EXIT('');`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:252` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NOT NoSeriesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:254-256` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:257-259` — `ERROR(
            Text005,
            NoSeriesCode);`
- **exit** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:266` — `EXIT('');`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:267-269` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **exit** — IF (NoSeriesLine."Last No. Used" = '') THEN → IF (NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:274` — `EXIT('');`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:275` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:286` — `EXIT('');`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:287-289` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:298` — `EXIT('');`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:300-302` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:304` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:307` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:310` — `EXIT(NoSeriesLine."Last No. Used");`

---

### Codeunit 414.ReopenATOs

- Depth: 2
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 414.Reopen → Codeunit 414.ReopenATOs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:369` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:370` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`

---

### Codeunit 5770.Reopen

- Depth: 2
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 416.Reopen → Codeunit 5770.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | MODIFY | 1 |
| Table 5765 | READ | 2 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5770.txt:73` — `WhseRqst.MODIFY;`

---

### Codeunit 5771.Reopen

- Depth: 2
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 414.Reopen → Codeunit 5771.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | MODIFY | 1 |
| Table 5765 | READ | 8 |
| Table 37 | REF | 1 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:91` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:92` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:93` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:94` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:95` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:96` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:97` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:102` — `WhseRqst.MODIFY;`

---

### Codeunit 5772.Reopen

- Depth: 2
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 415.Reopen → Codeunit 5772.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | MODIFY | 1 |
| Table 5765 | READ | 8 |
| Table 39 | REF | 1 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:89` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:90` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:91` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:92` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:93` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:94` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:95` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:99` — `WhseRqst.MODIFY;`

---

### Codeunit 5988.SetPostingOptions

- Depth: 2
- Call path: Codeunit 5763.PostSourceDocument → Codeunit 5980.SetPostingOptions → Codeunit 5988.SetPostingOptions
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SetWhseSerialLotNo

- Depth: 2
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 6500.SplitWhseJnlLine → Codeunit 6500.SetWhseSerialLotNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7302.CalcReservEntryQuantity

- Depth: 2
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CalcReservEntryQuantity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 12 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1676-1679` — `WITH WhseJnlLine DO BEGIN
        ReservEntry.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1680` — `ReservEntry.SETRANGE("Source ID","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1681` — `ReservEntry.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1682` — `ReservEntry.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1683` — `ReservEntry.SETRANGE("Source Batch Name","Journal Batch Name");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1685` — `ReservEntry.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1686` — `ReservEntry.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1688` — `ReservEntry.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1689` — `ReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1691` — `ReservEntry.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1692` — `ReservEntry.SETRANGE("Lot No.","Lot No.");`
- **exit** — IF (ReservEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1694` — `EXIT(ReservEntry."Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1695` — `EXIT("Qty. (Base)");`

---

### Codeunit 7302.CheckAdjBinCode

- Depth: 2
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CheckAdjBinCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7309 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:527-529` — `WITH WhseJnlLine DO BEGIN
        IF "Entry Type" = "Entry Type"::Movement THEN
          EXIT;`
- **exit** — IF (NOT Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:533` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:535` — `WarehouseJournalTemplate.GET("Journal Template Name");`
- **exit** — IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:537` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:539` — `Location.TESTFIELD("Adjustment Bin Code");`
- **error** — IF (FieldCapTxt <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:549-554` — `ERROR(
            Text006,
            STRSUBSTNO('%1 = ''%2''',FieldCapTxt,Location."Adjustment Bin Code"),
            "Whse. Document Type",
            FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
            FIELDCAPTION("Line No."),"Line No.");`

---

### Codeunit 7302.CheckLotNo

- Depth: 2
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CheckLotNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1464` — `BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UOMCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1465` — `BinContent.SETRANGE("Lot No. Filter",LotNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1466` — `BinContent.CALCFIELDS("Quantity (Base)");`
- **record_validation** — IF (BinContent."Quantity (Base)" < ABS(QuantityBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1468-1469` — `BinContent.FIELDERROR(
          "Quantity (Base)",STRSUBSTNO(Text000,BinContent."Quantity (Base)" - ABS(QuantityBase)));`

---

### Codeunit 7302.CheckSerialNo

- Depth: 2
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CheckSerialNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1452` — `BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UOMCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1453` — `BinContent.SETRANGE("Serial No. Filter",SerialNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1454` — `BinContent.CALCFIELDS("Quantity (Base)");`
- **record_validation** — IF (BinContent."Quantity (Base)" < ABS(QuantityBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1456-1457` — `BinContent.FIELDERROR(
          "Quantity (Base)",STRSUBSTNO(Text000,ABS(QuantityBase) - 1));`

---

### Codeunit 7302.GetBin

- Depth: 2
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.GetBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((Bin."Location Code" <> LocationCode) OR
         (Bin.Code <> BinCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1036` — `Bin.GET(LocationCode,BinCode);`
- **record_validation** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1040` — `Bin.TESTFIELD("Zone Code");`

---

### Codeunit 7302.GetItem

- Depth: 2
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.GetItem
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

- **exit** — IF (ItemNo = Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1061` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1063` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1065` — `ItemTrackingCode.GET(Item."Item Tracking Code")`

---

### Codeunit 7302.GetLocation

- Depth: 2
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.GetLocation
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
  - Evidence: `Codeunit7302.txt:1028` — `Location.GET(LocationCode);`

---

### Codeunit 7600.CheckDateStatus

- Depth: 2
- Call path: Codeunit 5763.UpdatePostingDateBatch → Table 36.SetDocDate → Codeunit 7600.CheckDateStatus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7601 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:86` — `BaseCalChange.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:87` — `BaseCalChange.SETRANGE("Base Calendar Code",CalendarCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:94` — `EXIT(BaseCalChange.Nonworking);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:99` — `EXIT(BaseCalChange.Nonworking);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:106` — `EXIT(BaseCalChange.Nonworking);`

---

### Codeunit 825.CalcAmountToAuthorize

- Depth: 2
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcAmountToAuthorize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 826 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (AmountBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:545` — `DOPaymentSetup.GET;`
- **record_lookup** — IF (AmountBase <> 0) THEN → IF (DOPaymentSetup."Charge Value" <> 0) THEN → IF (CurrencyCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:551` — `Currency.GET(CurrencyCode);`
- **record_validation** — IF (AmountBase <> 0) THEN → IF (DOPaymentSetup."Charge Value" <> 0) THEN → IF (CurrencyCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:552` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — IF (AmountBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:571` — `EXIT(ChargeAmount);`

---

### Codeunit 825.CalcSalesDocAmount

- Depth: 2
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:615` — `Currency.GET(SalesHeader."Currency Code");`
- **record_validation** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:616` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:629` — `EXIT(TotalAmt);`

---

### Codeunit 825.CheckAssociatedDoc

- Depth: 2
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CheckAssociatedDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 5 |
| Table 36 | READ | 2 |
| Table 37 | READ | 14 |

**Source-level effects by branch**

- **exit** — IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:690` — `EXIT;`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:695` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:696` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:697` — `SalesLine.SETFILTER("Shipment No.",'<>%1','');`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:698` — `SalesLine.SETFILTER(Type,'<>%1',SalesLine.Type::" ");`
- **record_lookup** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice → IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:700-701` — `REPEAT
                SalesShptLine.GET(SalesLine."Shipment No.",SalesLine."Shipment Line No.");`
- **error** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice → IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) THEN → IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(
                       SalesHeader."Document Type",SalesHeader."No.",
                       DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:707-711` — `ERROR(
                      Text008,
                      DOPaymentTransLogEntry."Transaction Type",
                      SalesHeader."Document Type",
                      SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:724` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:725` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:726` — `SalesLine.SETFILTER(Type,'<>%1',SalesLine.Type::" ");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order → IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:728-729` — `REPEAT
                SalesShptLine.SETRANGE("Order No.",SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:730` — `SalesShptLine.SETRANGE("Order Line No.",SalesLine."Line No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order → IF (SalesShptLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:732-733` — `REPEAT
                    SalesLine2.SETRANGE("Document Type",SalesLine2."Document Type"::Invoice);`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:734` — `SalesLine2.SETRANGE("Shipment No.",SalesShptLine."Document No.");`
- **error** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order → IF (SalesLine2.FINDFIRST) THEN → IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) THEN → IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(
                             SalesHeader."Document Type",
                             SalesHeader."No.",
                             DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:742-746` — `ERROR(
                            Text008,
                            DOPaymentTransLogEntry."Transaction Type",
                            SalesHeader."Document Type",
                            SalesHeader."No.");`

---

### Codeunit 825.CheckSalesDoc

- Depth: 2
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CheckSalesDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 270 | READ | 1 |
| Table 289 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:405` — `SalesHeader.TESTFIELD("Payment Method Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:406` — `PaymentMethod.GET(SalesHeader."Payment Method Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:407` — `PaymentMethod.TESTFIELD("Payment Processor",PaymentMethod."Payment Processor"::"Dynamics Online");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:408` — `PaymentMethod.TESTFIELD("Bal. Account Type",PaymentMethod."Bal. Account Type"::"Bank Account");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:409` — `PaymentMethod.TESTFIELD("Bal. Account No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:410` — `BankAccount.GET(PaymentMethod."Bal. Account No.");`
- **error** — IF (BankAccount."Currency Code" <> SalesHeader."Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:412-419` — `ERROR(
          Text004,
          SalesHeader.FIELDCAPTION("Currency Code"),
          SalesHeader."Document Type",
          SalesHeader."No.",
          BankAccount.TABLECAPTION,
          BankAccount."No.",
          PaymentMethod.TABLECAPTION);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:421` — `SalesHeader.TESTFIELD("Credit Card No.");`

---

### Codeunit 825.FindCurrencyCode

- Depth: 2
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.FindCurrencyCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:848` — `GLSetup.GET;`
- **record_validation** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:849` — `GLSetup.TESTFIELD("LCY Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:852` — `EXIT(CurrencyCode);`

---

### Codeunit 825.FinishTransaction

- Depth: 2
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.FinishTransaction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:832` — `COMMIT;`
- **error** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) THEN → IF (DOPaymentTransLogEntry.Amount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:835-839` — `ERROR(
            Text002,
            DOPaymentTransLogEntry."Transaction Type",
            DOPaymentTransLogEntry.Amount,
            DOPaymentTransLogEntry."Transaction Description");`
- **error** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:841` — `ERROR(Text003,DOPaymentTransLogEntry."Transaction Type",DOPaymentTransLogEntry."Transaction Description");`

---

### Codeunit 825.InitTransaction

- Depth: 2
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.InitTransaction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 825 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (PaymentSetupLoaded) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:817` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:819` — `DOPaymentConnectionSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:820` — `DOPaymentConnectionSetup.TESTFIELD(Active);`
- **message** — IF (NOT TestMessageShown AND DOPaymentConnectionSetup."Run in Test Mode") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:823` — `MESSAGE(Text007);`

---

### Codeunit 825.VoidSalesDoc

- Depth: 2
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.VoidSalesDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 829 | MODIFY | 2 |
| Table 829 | READ | 1 |
| Table 829 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (VoidDOPaymentTransLogEntry.GET(TransEntryNo)) THEN → IF (VoidDOPaymentTransLogEntry."Transaction Result" = VoidDOPaymentTransLogEntry."Transaction Result"::Success) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:451` — `DOPaymentTransLogEntry.MODIFY;`
- **record_write** — IF (VoidDOPaymentTransLogEntry.GET(TransEntryNo)) THEN → IF (VoidDOPaymentTransLogEntry."Transaction Result" = VoidDOPaymentTransLogEntry."Transaction Result"::Success) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:454` — `DOPaymentTransLogEntry.MODIFY;`

---

### Codeunit 826.AuthorizePayment

- Depth: 2
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.AuthorizePayment
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:35-42` — `EXIT(
        CreatePayment(
          ParentDOPaymentTransLogEntry,
          CreditCardNo,
          PaymentInfo,
          SourceType,
          SourceNo,
          ParentDOPaymentTransLogEntry."Transaction Type"::Authorization));`

---

### Codeunit 826.CreateBasicPaymentInfo

- Depth: 2
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.CreateBasicPaymentInfo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 829.FindPostingNotFinishedEntry

- Depth: 2
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 829.FindPostingNotFinishedEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit829.txt:104` — `EXIT(FINDFIRST);`

---

### Codeunit 829.FindValidAuthorizationEntry

- Depth: 2
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 829.FindValidAuthorizationEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit829.txt:90` — `EXIT(FINDFIRST);`

---

### Table 5902.InitOutstandingAmount

- Depth: 2
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 416.Reopen → Table 5902.InitOutstandingAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 7302.CheckDecreaseBinContent

- Depth: 2
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 10 |

**Source-level effects by branch**

- **exit** — IF ("Bin Code" = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:610` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:612-615` — `WhseActivLine.SETCURRENTKEY(
        "Item No.","Bin Code","Location Code","Action Type",
        "Variant Code","Unit of Measure Code","Breakbulk No.",
        "Activity Type","Lot No.","Serial No.","Original Breakbulk");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:616` — `WhseActivLine.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:617` — `WhseActivLine.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:618` — `WhseActivLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:619` — `WhseActivLine.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:620` — `WhseActivLine.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:623` — `WhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Take);`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:624` — `WhseActivLine.SETRANGE("Original Breakbulk",TRUE);`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:625` — `WhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_calculation** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:626` — `WhseActivLine.CALCSUMS("Qty. (Base)");`

---

### Table 7302.CheckIncreaseBinContent

- Depth: 2
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent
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

### Table 7354.CheckIncreaseBin

- Depth: 2
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7354.CheckIncreaseBin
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

### Table 7354.CheckWhseClass

- Depth: 2
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7354.CheckWhseClass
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

### Table 904.AsmExistsForWhseShptLine

- Depth: 2
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.AsmExistsForWhseShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:965` — `WhseShptLine.TESTFIELD("Assemble to Order",TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:966` — `WhseShptLine.TESTFIELD("Source Type",DATABASE::"Sales Line");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:967` — `SalesLine.GET(WhseShptLine."Source Subtype",WhseShptLine."Source No.",WhseShptLine."Source Line No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:968` — `EXIT(AsmExistsForSalesLine(SalesLine));`

---

### Table 904.GetAsmHeader

- Depth: 2
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.GetAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ((AsmHeader."Document Type" = "Assembly Document Type") AND
         (AsmHeader."No." = "Assembly Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:988` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:989` — `EXIT(AsmHeader.GET("Assembly Document Type","Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:989` — `EXIT(AsmHeader.GET("Assembly Document Type","Assembly Document No."));`

---

### Table 904.GetWindowOpenTextWhseShpt

- Depth: 2
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.GetWindowOpenTextWhseShpt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:1100-1104` — `EXIT(STRSUBSTNO(Text000,
          WhseShptLine.TABLECAPTION,
          ConstructKeyTextWhseShptLine(WhseShptLine),
          AsmHeader.TABLECAPTION,
          ConstructKeyTextAsmHeader));`

---

### Table 904.UpdateAsmBinCode

- Depth: 2
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.UpdateAsmBinCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | MODIFY | 1 |
| Table 900 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (ChangeBinCode(NewBinCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:218` — `AsmHeader.MODIFY(TRUE);`

---

### Table 904.UpdateQtyToAsm

- Depth: 2
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateQtyToAsmFromWhseShptLine → Table 904.UpdateQtyToAsm
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | MODIFY | 1 |
| Table 900 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (ChangeQtyToAsm(NewQtyToAsm)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:174` — `AsmHeader.MODIFY(TRUE);`

---

### Codeunit 396.IncrementNoText

- Depth: 3
- Call path: Codeunit 5763.Code → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.SetNoSeriesLineFilter

- Depth: 3
- Call path: Codeunit 5763.Code → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.SetNoSeriesLineFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:343` — `NoSeriesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:344` — `NoSeriesLine.SETCURRENTKEY("Series Code","Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:345` — `NoSeriesLine.SETRANGE("Series Code",NoSeriesCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:346` — `NoSeriesLine.SETRANGE("Starting Date",0D,StartDate);`
- **record_filter** — IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:348` — `NoSeriesLine.SETRANGE("Starting Date",NoSeriesLine."Starting Date");`
- **record_filter** — IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:349` — `NoSeriesLine.SETRANGE(Open,TRUE);`

---

### Codeunit 398.CalculateTax

- Depth: 3
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 416.Reopen → Table 5902.InitOutstandingAmount → Codeunit 398.CalculateTax
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 319 | READ | 4 |
| Table 322 | READ | 9 |

**Source-level effects by branch**

- **exit** — IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR
         ((Amount = 0) AND (Quantity = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:46` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:55` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:56` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:66` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:67` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:69` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:71` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:73` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:75` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:76` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:94` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:111-114` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 3
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent → Codeunit 5402.GetQtyPerUnitOfMeasure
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

### Codeunit 5770.SetWhseRqstFiltersByStatus

- Depth: 3
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 416.Reopen → Codeunit 5770.Reopen → Codeunit 5770.SetWhseRqstFiltersByStatus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | REF | 1 |

---

### Codeunit 5987.SetPostingOptions

- Depth: 3
- Call path: Codeunit 5763.PostSourceDocument → Codeunit 5980.SetPostingOptions → Codeunit 5988.SetPostingOptions → Codeunit 5987.SetPostingOptions
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7302.CheckPutAwayAvailability

- Depth: 3
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Codeunit 7302.CheckPutAwayAvailability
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

### Codeunit 80.GetSalesLines

- Depth: 3
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.SumSalesLinesTemp

- Depth: 3
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.SumSalesLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 825.AmountToFCY

- Depth: 3
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcAmountToAuthorize → Codeunit 825.AmountToFCY
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:674` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:675-678` — `EXIT(
        ROUND(
          CurrExchRate.ExchangeAmtLCYToFCY(PostingDate,Currency.Code,AmountLCY,CurrencyFactor),
          Currency."Amount Rounding Precision"));`

---

### Codeunit 825.CalcSalesDocAmountForPostedDoc

- Depth: 3
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 825.CalcSalesDocAmountForPostedDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:583` — `SalesInvoiceHeader.SETCURRENTKEY("Order No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:584` — `SalesInvoiceHeader.SETRANGE("Order No.",SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:587` — `SalesInvoiceHeader.SETRANGE("Pre-Assigned No.",SalesHeader."No.");`
- **exit** — CASE (SalesHeader."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:589` — `EXIT(0);`
- **record_calculation** — IF (SalesInvoiceHeader.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:593-594` — `REPEAT
          SalesInvoiceHeader.CALCFIELDS("Amount Including VAT");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:598` — `EXIT(Amt);`

---

### Codeunit 825.CheckCreditCardData

- Depth: 3
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CheckSalesDoc → Codeunit 825.CheckCreditCardData
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 827 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:520` — `DOPaymentCreditCard.GET(CreditCardNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:521` — `DOPaymentCreditCard.TESTFIELD("Card Holder Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:522` — `DOPaymentCreditCard.TESTFIELD("Expiry Date");`
- **error** — IF (IntValue1 > IntValue2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:528` — `ERROR(Text006,CreditCardNo,DOPaymentCreditCard.FIELDCAPTION("No."));`
- **error** — IF (IntValue1 = IntValue2) THEN → IF (IntValue1 > IntValue2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:534` — `ERROR(Text006,CreditCardNo,DOPaymentCreditCard.FIELDCAPTION("No."));`

---

### Codeunit 826.CreatePayment

- Depth: 3
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.AuthorizePayment → Codeunit 826.CreatePayment
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 829 | MODIFY | 1 |
| Table 829 | READ | 1 |
| Table 829 | WRITE | 1 |

**Source-level effects by branch**

- **error** — CASE (TransactionType) = TransactionType::Void → IF (ISNULLGUID(ParentTransGuid)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:208` — `ERROR(Text002);`
- **record_write** — IF (DOPaymentTransLogEntry.Amount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:220` — `DOPaymentTransLogEntry.MODIFY;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:223` — `EXIT(TransactionLogEntryNo);`

---

### Codeunit 826.VoidPayment

- Depth: 3
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.VoidSalesDoc → Codeunit 826.VoidPayment
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:47-54` — `EXIT(
        CreatePayment(
          DOPaymentTransLogEntry,
          CreditCardNo,
          PaymentInfo,
          SourceType,
          SourceNo,
          DOPaymentTransLogEntry."Transaction Type"::Void));`

---

### Codeunit 829.UpdateExpirationInAuthEntries

- Depth: 3
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 829.FindValidAuthorizationEntry → Codeunit 829.UpdateExpirationInAuthEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 826 | READ | 1 |

---

### Codeunit 903.Reopen

- Depth: 3
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 414.Reopen → Codeunit 414.ReopenATOs → Codeunit 903.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit903.txt:54-56` — `WITH AssemblyHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`

---

### Table 37.AsmToOrderExists

- Depth: 3
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 414.Reopen → Codeunit 414.ReopenATOs → Table 37.AsmToOrderExists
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

### Table 4.InitRoundingPrecision

- Depth: 3
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcAmountToAuthorize → Table 4.InitRoundingPrecision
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
  - Evidence: `Table4.txt:324` — `GLSetup.GET;`

---

### Table 5902.CalcChargeableQty

- Depth: 3
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 416.Reopen → Table 5902.InitOutstandingAmount → Table 5902.CalcChargeableQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:3633` — `EXIT(Quantity - "Quantity Consumed" - "Qty. to Consume");`

---

### Table 5902.GetServHeader

- Depth: 3
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 416.Reopen → Table 5902.InitOutstandingAmount → Table 5902.GetServHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 5900 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (("Document Type" <> ServHeader."Document Type") OR ("Document No." <> ServHeader."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5902.txt:2527` — `ServHeader.GET("Document Type","Document No.");`
- **record_validation** — IF (("Document Type" <> ServHeader."Document Type") OR ("Document No." <> ServHeader."No.")) THEN → IF (ServHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5902.txt:2531` — `ServHeader.TESTFIELD("Currency Factor");`
- **record_lookup** — IF (("Document Type" <> ServHeader."Document Type") OR ("Document No." <> ServHeader."No.")) THEN → IF (ServHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5902.txt:2532` — `Currency.GET(ServHeader."Currency Code");`
- **record_validation** — IF (("Document Type" <> ServHeader."Document Type") OR ("Document No." <> ServHeader."No.")) THEN → IF (ServHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5902.txt:2533` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Table 7302.CalcQtyAvailToPutAway

- Depth: 3
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7302.CalcQtyAvailToPutAway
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

### Table 7302.CalcQtyAvailToTake

- Depth: 3
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent → Table 7302.CalcQtyAvailToTake
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:441-443` — `EXIT(
        "Quantity (Base)" -
        (("Pick Quantity (Base)" + "ATO Components Pick Qty (Base)") - ExcludeQtyBase + "Negative Adjmt. Qty. (Base)"));`

---

### Table 7302.CheckWhseClass

- Depth: 3
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7302.CheckWhseClass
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
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7302.GetBin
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

### Table 7302.GetItem

- Depth: 3
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent → Table 7302.GetItem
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

### Table 7302.GetLocation

- Depth: 3
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent → Table 7302.GetLocation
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

### Table 7354.CalcCubageAndWeight

- Depth: 3
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 7354.GetItem

- Depth: 3
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7354.CheckWhseClass → Table 7354.GetItem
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

### Table 7354.GetLocation

- Depth: 3
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7354.CheckIncreaseBin → Table 7354.GetLocation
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

### Table 900.SuspendStatusCheck

- Depth: 3
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.UpdateAsmBinCode → Table 900.SuspendStatusCheck
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 904.AsmExistsForSalesLine

- Depth: 3
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.AsmExistsForWhseShptLine → Table 904.AsmExistsForSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:958` — `EXIT(FINDFIRST);`

---

### Table 904.ChangeBinCode

- Depth: 3
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.UpdateAsmBinCode → Table 904.ChangeBinCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (AsmHeader."Bin Code" = NewBinCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:420` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:423` — `EXIT(TRUE);`

---

### Table 904.ChangeQtyToAsm

- Depth: 3
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateQtyToAsmFromWhseShptLine → Table 904.UpdateQtyToAsm → Table 904.ChangeQtyToAsm
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | VALIDATE | 1 |

**Source-level effects by branch**

- **exit** — IF (AsmHeader."Quantity to Assemble" = NewQtyToAsm) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:362` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:364` — `AsmHeader.VALIDATE("Quantity to Assemble",NewQtyToAsm);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:365` — `EXIT(TRUE)`

---

### Table 904.ConstructKeyTextAsmHeader

- Depth: 3
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.GetWindowOpenTextWhseShpt → Table 904.ConstructKeyTextAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:1123` — `EXIT(STRSUBSTNO(Text008,DocTypeText,DocNoText));`

---

### Table 904.ConstructKeyTextWhseShptLine

- Depth: 3
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.GetWindowOpenTextWhseShpt → Table 904.ConstructKeyTextWhseShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:1145` — `EXIT(STRSUBSTNO(Text008,NoText,LineNoText));`

---

### Codeunit 396.GetIntegerPos

- Depth: 4
- Call path: Codeunit 5763.Code → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.GetIntegerPos
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.ReplaceNoText

- Depth: 4
- Call path: Codeunit 5763.Code → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.ReplaceNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo) > 20) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:445-447` — `ERROR(
          Text010,
          No);`

---

### Codeunit 80.CreatePrepaymentLines

- Depth: 4
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 2 |
| Table 37 | MODIFY | 1 |
| Table 15 | READ | 1 |
| Table 252 | READ | 1 |
| Table 37 | READ | 3 |
| Table 113 | REF | 1 |
| Table 37 | VALIDATE | 7 |
| Table 37 | WRITE | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5420` — `EXIT;`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5466` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5467` — `GenPostingSetup.TESTFIELD("Sales Prepayments Account");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5469` — `GLAcc.GET(GenPostingSetup."Sales Prepayments Account");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5472` — `TempPrepmtSalesLine.SETRANGE("No.",GLAcc."No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5473` — `TempPrepmtSalesLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5474` — `TempLineFound := TempPrepmtSalesLine.FINDFIRST;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5481-5482` — `TempPrepmtSalesLine.VALIDATE(
                  "Unit Price",TempPrepmtSalesLine."Unit Price" + "Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5483` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5487` — `TempPrepmtSalesLine.MODIFY;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE → IF (CompleteFunctionality) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5495` — `TempPrepmtSalesLine.VALIDATE(Type,TempPrepmtSalesLine.Type::"G/L Account")`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5498` — `TempPrepmtSalesLine.VALIDATE("No.",GenPostingSetup."Sales Prepayments Account");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5500` — `TempPrepmtSalesLine.VALIDATE(Quantity,-1);`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5504` — `TempPrepmtSalesLine.VALIDATE("Unit Price","Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5505` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5514` — `TempPrepmtSalesLine.INSERT;`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5527` — `TempPrepmtSalesLine.INSERT;`

---

### Codeunit 80.MergeSaleslines

- Depth: 4
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.MergeSaleslines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 2 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5851` — `MergedSalesline.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5860` — `MergedSalesline.INSERT;`

---

### Codeunit 80.SumSalesLines2

- Depth: 4
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 311 | READ | 1 |
| Table 37 | READ | 4 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3899` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3903` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3905` — `OldSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3906` — `OldSalesLine.SETRANGE("Document No.","No.");`
- **record_write** — IF (InsertSalesLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3947` — `NewSalesLine.INSERT;`

---

### Codeunit 826.CreateCreditCardObject

- Depth: 4
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.AuthorizePayment → Codeunit 826.CreatePayment → Codeunit 826.CreateCreditCardObject
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5050 | READ | 1 |
| Table 827 | READ | 1 |
| Table 828 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:131` — `DOPaymentCreditCard.GET(CreditCardNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:132` — `DOPaymentCreditCardNo.GET(CreditCardNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:133` — `Contact.GET(DOPaymentCreditCard."Contact No.");`

---

### Codeunit 826.CreateProxyContext

- Depth: 4
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.AuthorizePayment → Codeunit 826.CreatePayment → Codeunit 826.CreateProxyContext
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 825 | READ | 1 |

**Source-level effects by branch**

- **error** — IF (NOT DOPaymentConnectionSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:86` — `ERROR(Text003);`
- **error** — IF (NOT DOPaymentConnectionSetup.Active) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:88` — `ERROR(Text004);`
- **error** — IF (NOT CreateNewProxyContext(DOPaymentConnectionSetup,ProxyContext)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:90` — `ERROR(Text003);`

---

### Codeunit 829.CompleteTransLogEntry

- Depth: 4
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.AuthorizePayment → Codeunit 826.CreatePayment → Codeunit 829.CompleteTransLogEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 829 | MODIFY | 1 |
| Table 829 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit829.txt:154` — `DOPaymentTransLogEntry.MODIFY;`

---

### Codeunit 829.InitializeTransactionLogEntry

- Depth: 4
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.AuthorizePayment → Codeunit 826.CreatePayment → Codeunit 829.InitializeTransactionLogEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 829 | INSERT | 1 |
| Table 829 | READ | 1 |
| Table 829 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit829.txt:185` — `NewDOPaymentTransLogEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit829.txt:188` — `EXIT(NewDOPaymentTransLogEntry."Entry No.");`

---

### Codeunit 904.Reopen

- Depth: 4
- Call path: Codeunit 5763.InitSourceDocumentHeader → Codeunit 414.Reopen → Codeunit 414.ReopenATOs → Codeunit 903.Reopen → Codeunit 904.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | MODIFY | 1 |
| Table 7325 | MODIFY | 1 |
| Table 5765 | READ | 8 |
| Table 7325 | READ | 5 |
| Table 901 | REF | 1 |
| Table 5765 | WRITE | 1 |
| Table 7325 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:57` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:58` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:59` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:60` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Assembly Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:61` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:62` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:63` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:68` — `WhseRqst.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:71` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Assembly);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:72` — `WhsePickRqst.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:73` — `WhsePickRqst.SETRANGE(Status,Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:77` — `WhsePickRqst.MODIFY;`

---

### Table 330.ExchangeAmtLCYToFCY

- Depth: 4
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcAmountToAuthorize → Codeunit 825.AmountToFCY → Table 330.ExchangeAmtLCYToFCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:137` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:178` — `EXIT(Amount);`

---

### Table 7302.SetFilterOnUnitOfMeasure

- Depth: 4
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent → Table 7302.CalcQtyAvailToTake → Table 7302.SetFilterOnUnitOfMeasure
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
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight → Table 7354.CalcPostedCubageAndWeight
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
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight → Table 7354.CalcPutAwayOnWhseActivity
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
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight → Table 7354.CalcPutAwayOnWhseIntPick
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
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight → Table 7354.CalcPutAwayOnWhseJnl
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
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight → Table 7354.CalcPutAwayOnWhseRcpt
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
- Call path: Codeunit 5763.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight → Table 7354.CalcPutAwayOnWhseShpt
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

### Table 900.ValidateBinCode

- Depth: 4
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.UpdateAsmBinCode → Table 904.ChangeBinCode → Table 900.ValidateBinCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | REF | 1 |

---

### Codeunit 378.PrepmtGetAnyExtText

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 378.PrepmtGetAnyExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 280 | DELETEALL | 1 |
| Table 280 | INSERT | 1 |
| Table 15 | READ | 1 |
| Table 279 | READ | 6 |
| Table 113 | REF | 1 |
| Table 115 | REF | 1 |
| Table 123 | REF | 1 |
| Table 125 | REF | 1 |
| Table 280 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:202` — `ExtTextLine.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:204` — `GLAcc.GET(GLAccNo);`
- **exit** — IF (NOT GLAcc."Automatic Ext. Texts") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:206` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:208` — `ExtTextHeader.SETRANGE("Table Name",ExtTextHeader."Table Name"::"G/L Account");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:209` — `ExtTextHeader.SETRANGE("No.",GLAccNo);`
- **record_filter** — CASE (TabNo) = DATABASE::"Sales Invoice Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:212` — `ExtTextHeader.SETRANGE("Prepmt. Sales Invoice",TRUE);`
- **record_filter** — CASE (TabNo) = DATABASE::"Sales Cr.Memo Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:214` — `ExtTextHeader.SETRANGE("Prepmt. Sales Credit Memo",TRUE);`
- **record_filter** — CASE (TabNo) = DATABASE::"Purch. Inv. Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:216` — `ExtTextHeader.SETRANGE("Prepmt. Purchase Invoice",TRUE);`
- **record_filter** — CASE (TabNo) = DATABASE::"Purch. Cr. Memo Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:218` — `ExtTextHeader.SETRANGE("Prepmt. Purchase Credit Memo",TRUE);`
- **record_lookup** — IF (ReadLines(ExtTextHeader,DocumentDate,LanguageCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:221` — `TmpExtTextLine.FIND('-');`
- **record_write** — IF (ReadLines(ExtTextHeader,DocumentDate,LanguageCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:224` — `ExtTextLine.INSERT;`

---

### Codeunit 5836.CalcSalesLineCostLCY

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7302.FindBin

- Depth: 5
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.UpdateAsmBinCode → Table 904.ChangeBinCode → Table 900.ValidateBinCode → Codeunit 7302.FindBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1523` — `Bin.SETCURRENTKEY("Location Code","Zone Code",Code);`
- **record_filter** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1524` — `Bin.SETRANGE("Location Code",LocationCode);`
- **record_filter** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1525` — `Bin.SETRANGE("Zone Code",ZoneCode);`
- **record_filter** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1526` — `Bin.SETRANGE(Code,BinCode);`
- **record_lookup** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1527` — `Bin.FINDFIRST;`
- **record_lookup** — IF (ZoneCode <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1529` — `Bin.GET(LocationCode,BinCode);`

---

### Codeunit 7302.FindBinContent

- Depth: 5
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.UpdateAsmBinCode → Table 904.ChangeBinCode → Table 900.ValidateBinCode → Codeunit 7302.FindBinContent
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
  - Evidence: `Codeunit7302.txt:1536` — `BinContent.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1537` — `BinContent.SETRANGE("Bin Code",BinCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1538` — `BinContent.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1539` — `BinContent.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1541` — `BinContent.SETRANGE("Zone Code",ZoneCode);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1542` — `BinContent.FINDFIRST;`

---

### Codeunit 7317.CheckBinTypeCode

- Depth: 5
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.UpdateAsmBinCode → Table 904.ChangeBinCode → Table 900.ValidateBinCode → Codeunit 7317.CheckBinTypeCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 7303 | READ | 1 |
| Table 7354 | READ | 1 |
| Table 14 | REF | 1 |
| Table 5405 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 7316 | REF | 1 |
| Table 7317 | REF | 1 |
| Table 7320 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000754 | REF | 1 |
| Table 99000758 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:35` — `Location.GET(LocationCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:36` — `Location.TESTFIELD("Bin Mandatory");`
- **exit** — IF (NOT Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:39` — `EXIT;`
- **error** — IF (BinCode = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:42` — `ERROR(Text000,BinCodeFieldCaption,LocationCode);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:44` — `Bin.GET(LocationCode,BinCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:45` — `Bin.TESTFIELD("Bin Type Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:46` — `BinType.GET(Bin."Bin Type Code");`
- **record_validation** — CASE (SourceTable) = DATABASE::"Warehouse Shipment Header",
        DATABASE::"Warehouse Shipment Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:50` — `BinType.TESTFIELD(Ship,TRUE);`
- **record_validation** — CASE (SourceTable) = DATABASE::"Warehouse Receipt Header",
        DATABASE::"Warehouse Receipt Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:53` — `BinType.TESTFIELD(Receive,TRUE);`
- **record_validation** — CASE (SourceTable) = DATABASE::"Service Line" → IF (AdditionalIdentifier = ServiceLine."Document Type"::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:96` — `BinType.TESTFIELD(Pick,TRUE);`

---

### Codeunit 80.DivideAmount

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.DivideAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3542` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3552` — `TempVATAmountLine.GET("VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0);`
- **record_write** — IF (NOT TempVATAmountLineRemainder.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3558` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3644` — `TempVATAmountLineRemainder.MODIFY;`

---

### Codeunit 80.DividePrepmtAmountLCY

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.DividePrepmtAmountLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.GetCurrency

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.GetCurrency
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
  - Evidence: `Codeunit80.txt:3534` — `Currency.GET("Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3535` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Codeunit 80.GetGLSetup

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.GetGLSetup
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
  - Evidence: `Codeunit80.txt:6175` — `GLSetup.GET;`

---

### Codeunit 80.GetSalesLineAdjCostLCY

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.GetSalesLineAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — CASE (TRUE) = "Shipment No." <> '',"Return Receipt No." <> '' (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3969` — `EXIT(AdjCostLCY);`
- **exit** — CASE (TRUE) = QtyType = QtyType::General (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3971` — `EXIT(ROUND("Outstanding Quantity" * "Unit Cost (LCY)") + AdjCostLCY);`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] → IF ("Qty. to Invoice" > "Qty. to Ship") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3975` — `EXIT(ROUND("Qty. to Ship" * "Unit Cost (LCY)") + AdjCostLCY);`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3976` — `EXIT(ROUND("Qty. to Invoice" * "Unit Cost (LCY)"));`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] → IF ("Qty. to Invoice" > "Return Qty. to Receive") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3981` — `EXIT(ROUND("Return Qty. to Receive" * "Unit Cost (LCY)") + AdjCostLCY);`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3982` — `EXIT(ROUND("Qty. to Invoice" * "Unit Cost (LCY)"));`

---

### Codeunit 80.InsertedPrepmtVATBaseToDeduct

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.InsertedPrepmtVATBaseToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5564` — `EXIT(PrepmtVATBaseToDeduct);`

---

### Codeunit 80.InvoiceRounding

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.InvoiceRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 92 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3759` — `Currency.TESTFIELD("Invoice Rounding Precision");`
- **record_lookup** — IF (InvoiceRoundingAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3769` — `CustPostingGr.GET(SalesHeader."Customer Posting Group");`
- **record_validation** — IF (InvoiceRoundingAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3770` — `CustPostingGr.TESTFIELD("Invoice Rounding Account");`

---

### Codeunit 80.MAX

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.MAX
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (number1 > number2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6304` — `EXIT(number1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6305` — `EXIT(number2);`

---

### Codeunit 80.RoundAmount

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.TestGetShipmentPPmtAmtToDeduct

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.TestGetShipmentPPmtAmtToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 1 |
| Table 37 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5989` — `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5990` — `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5991` — `SalesLine2.SETFILTER(Quantity,'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5992` — `SalesLine2.SETFILTER("Qty. to Invoice",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5993` — `SalesLine2.SETFILTER("Shipment No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5994` — `SalesLine2.SETFILTER("Prepmt Amt to Deduct",'<>0');`
- **exit** — IF (SalesLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5996` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5997` — `SalesLine2.SETRANGE("Prepmt Amt to Deduct");`
- **record_lookup** — IF (SalesLine2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6000-6002` — `REPEAT
          IF SalesShptLine.GET(SalesLine2."Shipment No.",SalesLine2."Shipment Line No.") THEN BEGIN
            TempSalesLine3 := SalesLine2;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6003` — `TempSalesLine3.INSERT;`
- **record_write** — IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLine."Order Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6012` — `TempTotalSalesLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6017` — `TempTotalSalesLine.MODIFY;`
- **record_lookup** — IF (TempSalesLine3.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6022-6028` — `REPEAT
          IF TempSalesShptLine.GET(TempSalesLine3."Shipment No.",TempSalesLine3."Shipment Line No.") THEN BEGIN
            IF SalesLine2.GET(TempSalesLine3."Document Type"::Order,TempSalesShptLine."Order No.",TempSalesShptLine."Order Line No.") THEN
              IF TempTotalSalesLine.GET(
                   TempSalesLine3."Document Type"::Order,TempSalesShptLine."Order No.",TempSalesShptLine."Order Line No.")
              THEN BEGIN
                MaxAmtToDeduct := SalesLine2."Prepmt. Amt. Inv." - SalesLine2."Prepmt Amt Deducted";`
- **error** — IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6031` — `ERROR(STRSUBSTNO(Text050,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`
- **error** — IF ((TempTotalSalesLine."Qty. to Invoice" = SalesLine2.Quantity - SalesLine2."Quantity Invoiced") AND
                   (TempTotalSalesLine."Prepmt Amt to Deduct" <> MaxAmtToDeduct)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6036` — `ERROR(STRSUBSTNO(Text051,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`

---

### Codeunit 826.CreateNewProxyContext

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.AuthorizePayment → Codeunit 826.CreatePayment → Codeunit 826.CreateProxyContext → Codeunit 826.CreateNewProxyContext
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 824 | READ | 3 |

**Source-level effects by branch**

- **record_calculation** — IF (DOPaymentConnectionDetails.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:371` — `DOPaymentConnectionDetails.CALCFIELDS(UserName);`
- **record_calculation** — IF (DOPaymentConnectionDetails.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:372` — `DOPaymentConnectionDetails.CALCFIELDS(Password);`

---

### Table 330.FindCurrency

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcAmountToAuthorize → Codeunit 825.AmountToFCY → Table 330.ExchangeAmtLCYToFCY → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.CalcVATAmountLines

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Table 37.CalcVATAmountLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | DELETEALL | 1 |
| Table 290 | INSERT | 1 |
| Table 290 | MODIFY | 4 |
| Table 290 | READ | 2 |
| Table 4 | READ | 1 |
| Table 290 | WRITE | 6 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3976` — `Currency.GET(SalesHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3978` — `VATAmountLine.DELETEALL;`
- **record_write** — IF (NOT VATAmountLine.GET(
                   "VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4002` — `VATAmountLine.INSERT;`
- **record_write** — CASE (QtyType) = QtyType::General (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4017` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Invoicing (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4067` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Shipping (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4091` — `VATAmountLine.MODIFY;`
- **record_write** — IF (RoundingLineInserted AND (TotalVATAmount <> 0)) THEN → IF (VATAmountLine.GET(SalesLine."VAT Identifier",SalesLine."VAT Calculation Type",
             SalesLine."Tax Group Code",FALSE,SalesLine."Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4221` — `VATAmountLine.MODIFY;`

---

### Table 37.SetHasBeenShown

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Table 37.SetHasBeenShown
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 828.GetData

- Depth: 5
- Call path: Codeunit 5763.EnsureAuthorization → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.AuthorizePayment → Codeunit 826.CreatePayment → Codeunit 826.CreateCreditCardObject → Table 828.GetData
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table828.txt:54` — `EXIT(DOEncryptionMgt.Decrypt(Value));`

---

### Table 900.CheckBin

- Depth: 5
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.UpdateAsmBinCode → Table 904.ChangeBinCode → Table 900.ValidateBinCode → Table 900.CheckBin
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 1 |
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ("Bin Code" <> '') THEN → IF (NOT Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table900.txt:1030` — `EXIT;`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (BinContent.GET(
             "Location Code","Bin Code",
             "Item No.","Variant Code","Unit of Measure Code")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table900.txt:1038` — `Bin.GET("Location Code","Bin Code");`

---

### Table 900.TestStatusOpen

- Depth: 5
- Call path: Codeunit 5763.HandleSalesLine → Table 904.UpdateAsmBinCodeFromWhseShptLine → Table 904.UpdateAsmBinCode → Table 904.ChangeBinCode → Table 900.ValidateBinCode → Table 900.TestStatusOpen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (StatusCheckSuspended) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table900.txt:1206` — `EXIT;`

---

## 4. Condition-to-data lineage

### Codeunit 5763.CheckDeptMAS

IF condition: whs_header.COUNT > 0
- Source: Codeunit5763.txt:1208
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: whs_header.COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: whs_header.COUNT > 0
- Source: Codeunit5763.txt:1217
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (whs_header.COUNT > 0) = True
    - Unresolved incoming values: whs_header.COUNT
  - Incoming path 2: IF (whs_header.COUNT > 0) = False
    - Unresolved incoming values: whs_header.COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: whs_header.COUNT > 0
- Source: Codeunit5763.txt:1226
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (whs_header.COUNT > 0) = True -> IF (whs_header.COUNT > 0) = True
    - Unresolved incoming values: whs_header.COUNT
  - Incoming path 2: IF (whs_header.COUNT > 0) = False -> IF (whs_header.COUNT > 0) = True
    - Unresolved incoming values: whs_header.COUNT
  - Incoming path 3: IF (whs_header.COUNT > 0) = True -> IF (whs_header.COUNT > 0) = False
    - Unresolved incoming values: whs_header.COUNT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.CheckItemTrkgPicked

IF condition: WhseShptLine."Assemble to Order"
- Source: Codeunit5763.txt:857
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Assemble to Order [Field 900, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptLine."Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: Codeunit5763.txt:860
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShptLine."Assemble to Order") = True
    - WhseSNRequired := FALSE (source line 859)
    - WhseLNRequired := FALSE (source line 859)
  - Incoming path 2: IF (WhseShptLine."Assemble to Order") = False
    - WhseSNRequired := FALSE (source line 859)
    - WhseLNRequired := FALSE (source line 859)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservationEntry.FIND('-')
- Source: Codeunit5763.txt:868
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShptLine."Assemble to Order") = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
  - Incoming path 2: IF (WhseShptLine."Assemble to Order") = False -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
  - Incoming path 3: IF (WhseShptLine."Assemble to Order") = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine.FIND('-')
- Source: Codeunit5763.txt:880
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShptLine."Assemble to Order") = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (ReservationEntry.FIND('-')) = True
  - Incoming path 2: IF (WhseShptLine."Assemble to Order") = False -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (ReservationEntry.FIND('-')) = True
  - Incoming path 3: IF (WhseShptLine."Assemble to Order") = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (ReservationEntry.FIND('-')) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyPickedBase < ABS(ReservationEntry."Qty. to Handle (Base)")
- Source: Codeunit5763.txt:884
- Table field references:
  - ReservationEntry -> Table 337 (Reservation Entry).Qty. to Handle (Base) [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShptLine."Assemble to Order") = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (ReservationEntry.FIND('-')) = True -> IF (WhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: QtyPickedBase, ReservationEntry."Qty. to Handle (Base)"
  - Incoming path 2: IF (WhseShptLine."Assemble to Order") = False -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (ReservationEntry.FIND('-')) = True -> IF (WhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: QtyPickedBase, ReservationEntry."Qty. to Handle (Base)"
  - Incoming path 3: IF (WhseShptLine."Assemble to Order") = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (ReservationEntry.FIND('-')) = True -> IF (WhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: QtyPickedBase, ReservationEntry."Qty. to Handle (Base)"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.Code

IF condition: FIND('-')
- Source: Codeunit5763.txt:75
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipping Advice" = "Shipping Advice"::Complete
- Source: Codeunit5763.txt:78
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)
- Source: Codeunit5763.txt:85
- Table field references:
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 2: IF (FIND('-')) = False -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = False
    - Unresolved incoming values: Location."Require Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit5763.txt:87
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = True -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (FIND('-')) = False -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = True -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = False -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Ownership
- Source: Codeunit5763.txt:90
- Table field references:
  - Location -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = True -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: Location.Ownership
  - Incoming path 2: IF (FIND('-')) = False -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = True -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: Location.Ownership
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = False -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: Location.Ownership
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Assemble to Order"
- Source: Codeunit5763.txt:93
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = True -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True -> IF (Location."Bin Mandatory") = True -> IF (Location.Ownership) = True
  - Incoming path 2: IF (FIND('-')) = False -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = True -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True -> IF (Location."Bin Mandatory") = True -> IF (Location.Ownership) = True
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = False -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True -> IF (Location."Bin Mandatory") = True -> IF (Location.Ownership) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FullATOPosted
- Source: Codeunit5763.txt:94
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = True -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True -> IF (Location."Bin Mandatory") = True -> IF (Location.Ownership) = True -> IF (NOT "Assemble to Order") = True
    - Unresolved incoming values: FullATOPosted
  - Incoming path 2: IF (FIND('-')) = False -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = True -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True -> IF (Location."Bin Mandatory") = True -> IF (Location.Ownership) = True -> IF (NOT "Assemble to Order") = True
    - Unresolved incoming values: FullATOPosted
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Shipping Advice" = "Shipping Advice"::Complete) = False -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True -> IF (Location."Bin Mandatory") = True -> IF (Location.Ownership) = True -> IF (NOT "Assemble to Order") = True
    - Unresolved incoming values: FullATOPosted
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeader."Shipping No." = ''
- Source: Codeunit5763.txt:106
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipping No. [Field 61, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Shipping Advice" = "Shipping Advice"::Complete) = True -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True -> IF (Location."Bin Mandatory") = True -> IF (Location.Ownership) = True -> IF (NOT "Assemble to Order") = True -> IF (NOT FullATOPosted) = True
    - Unresolved incoming values: WhseShptHeader."Shipping No."
  - Incoming path 2: IF ("Shipping Advice" = "Shipping Advice"::Complete) = True -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True -> IF (Location."Bin Mandatory") = True -> IF (Location.Ownership) = True -> IF (NOT "Assemble to Order") = True -> IF (NOT FullATOPosted) = True
    - Unresolved incoming values: WhseShptHeader."Shipping No."
  - Incoming path 3: IF ("Shipping Advice" = "Shipping Advice"::Complete) = False -> IF (Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete)) = True -> IF (Location."Bin Mandatory") = True -> IF (Location.Ownership) = True -> IF (NOT "Assemble to Order") = True -> IF (NOT FullATOPosted) = True
    - Unresolved incoming values: WhseShptHeader."Shipping No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: Codeunit5763.txt:134
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: CASE 
    - Unresolved incoming values: FINDLAST
  - Incoming path 3: CASE 
    - Unresolved incoming values: FINDLAST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.CreatePostedShptHeader

IF condition: NOT WhseShptHeader."Create Posted Header"
- Source: Codeunit5763.txt:592
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Create Posted Header [Field 50, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptHeader."Create Posted Header"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseComment.FIND('-')
- Source: Codeunit5763.txt:660
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptHeader."Create Posted Header") = True
  - Incoming path 2: IF (NOT WhseShptHeader."Create Posted Header") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.CreatePostedShptLine

IF condition: WhseShptHeader."Shipment Date" <> 0D
- Source: Codeunit5763.txt:679
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Source Document"
- Source: Codeunit5763.txt:686
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.CreateWhseJnlLine

IF condition: WhseShptLineRec.FIND('-')
- Source: Codeunit5763.txt:777
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Source Document"
- Source: Codeunit5763.txt:781
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.EnsureAuthorization

IF condition: NOT SalesHeader.ISEMPTY
- Source: Codeunit5763.txt:843
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentMgt.IsValidPaymentMethod(SalesHeader."Payment Method Code") AND DOPaymentMgt.IsAuthorizationRequired
- Source: Codeunit5763.txt:844
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Payment Method Code [Field 104, Code10]
  - DOPaymentMgt.IsAuthorizationRequired: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.ISEMPTY) = True
    - Unresolved incoming values: SalesHeader."Payment Method Code", DOPaymentMgt.IsAuthorizationRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.GetItemUnitOfMeasure2

IF condition: (ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)
- Source: Codeunit5763.txt:823
- Table field references:
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemUnitOfMeasure."Item No.", ItemNo, ItemUnitOfMeasure.Code, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode)
- Source: Codeunit5763.txt:826
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)) = True
    - Unresolved incoming values: ItemNo, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.GetLocation

IF condition: LocationCode = ''
- Source: Codeunit5763.txt:832
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> Location.Code
- Source: Codeunit5763.txt:835
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: LocationCode, Location.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.GetResultMessage

IF condition: CounterSourceDocOK > 0
- Source: Codeunit5763.txt:571
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CounterSourceDocOK
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CounterSourceDocOK < CounterSourceDocTotal
- Source: Codeunit5763.txt:573
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CounterSourceDocOK > 0) = True
    - Unresolved incoming values: CounterSourceDocOK, CounterSourceDocTotal
  - Incoming path 2: IF (CounterSourceDocOK > 0) = False
    - Unresolved incoming values: CounterSourceDocOK, CounterSourceDocTotal
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.HandlePurchaseLine

IF condition: PurchLine.FIND('-')
- Source: Codeunit5763.txt:994
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5763.txt:997
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True
  - Incoming path 2: IF (PurchLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Purchase Order"
- Source: Codeunit5763.txt:998
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FIND('-')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:1000
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True
    - ModifyLine := PurchLine."Qty. to Receive" <> -"Qty. to Ship" (source line 999)
      - Upstream PurchLine."Qty. to Receive" has no tracked assignment on this path
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True
    - ModifyLine := PurchLine."Qty. to Receive" <> -"Qty. to Ship" (source line 999)
      - Upstream PurchLine."Qty. to Receive" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit5763.txt:1002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:1009
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = False
    - ModifyLine := PurchLine."Return Qty. to Ship" <> "Qty. to Ship" (source line 1008)
      - Upstream PurchLine."Return Qty. to Ship" has no tracked assignment on this path
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = False
    - ModifyLine := PurchLine."Return Qty. to Ship" <> "Qty. to Ship" (source line 1008)
      - Upstream PurchLine."Return Qty. to Ship" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit5763.txt:1011
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = False -> IF (ModifyLine) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = False -> IF (ModifyLine) = True
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."Shipment Date" <> 0D) AND                  (PurchLine."Expected Receipt Date" <> WhseShptHeader."Shipment Date") AND                  ("Qty. to Ship" = "Qty. Outstanding")
- Source: Codeunit5763.txt:1017
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
  - PurchLine -> Table 39 (Purchase Line).Expected Receipt Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (Invoice) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date", PurchLine."Expected Receipt Date"
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (Invoice) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date", PurchLine."Expected Receipt Date"
  - Incoming path 3: IF (PurchLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (Invoice) = False
    - Unresolved incoming values: WhseShptHeader."Shipment Date", PurchLine."Expected Receipt Date"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Bin Code" <> "Bin Code"
- Source: Codeunit5763.txt:1024
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Bin Code [Field 5403, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (Invoice) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (PurchLine."Expected Receipt Date" <> W…) = True
    - Unresolved incoming values: PurchLine."Bin Code"
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (Invoice) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (PurchLine."Expected Receipt Date" <> W…) = True
    - Unresolved incoming values: PurchLine."Bin Code"
  - Incoming path 3: IF (PurchLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (Invoice) = False -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (PurchLine."Expected Receipt Date" <> W…) = True
    - Unresolved incoming values: PurchLine."Bin Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:1033
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FIND('-')) = False
    - ModifyLine := (PurchLine."Qty. to Receive" <> 0) OR                 (PurchLine."Return Qty. to Ship" <> 0) OR                 (PurchLine."Qty. to Invoice" <> 0) (source line 1029)
      - Upstream PurchLine."Qty. to Receive" has no tracked assignment on this path
      - Upstream PurchLine."Return Qty. to Ship" has no tracked assignment on this path
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FIND('-')) = False
    - ModifyLine := (PurchLine."Qty. to Receive" <> 0) OR                 (PurchLine."Return Qty. to Ship" <> 0) OR                 (PurchLine."Qty. to Invoice" <> 0) (source line 1029)
      - Upstream PurchLine."Qty. to Receive" has no tracked assignment on this path
      - Upstream PurchLine."Return Qty. to Ship" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Purchase Order"
- Source: Codeunit5763.txt:1034
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FIND('-')) = False -> IF (ModifyLine) = True
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FIND('-')) = False -> IF (ModifyLine) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:1041
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (Invoice) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (PurchLine."Expected Receipt Date" <> W…) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True
    - ModifyLine := TRUE (source line 1026)
  - Incoming path 2: IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (Invoice) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (PurchLine."Expected Receipt Date" <> W…) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True
    - ModifyLine := TRUE (source line 1026)
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (Invoice) = False -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (PurchLine."Expected Receipt Date" <> W…) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True
    - ModifyLine := TRUE (source line 1026)
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.HandleSalesLine

IF condition: SalesLine.FIND('-')
- Source: Codeunit5763.txt:907
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5763.txt:910
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True
  - Incoming path 2: IF (SalesLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Sales Order"
- Source: Codeunit5763.txt:911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (FIND('-')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLineFound
- Source: Codeunit5763.txt:915
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True
    - Unresolved incoming values: ATOLineFound
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True
    - Unresolved incoming values: ATOLineFound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NonATOLineFound
- Source: Codeunit5763.txt:919
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = True
    - Unresolved incoming values: NonATOLineFound
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = True
    - Unresolved incoming values: NonATOLineFound
  - Incoming path 3: IF (SalesLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = False
    - Unresolved incoming values: NonATOLineFound
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:925
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = True -> IF (NonATOLineFound) = True
    - ModifyLine := SalesLine."Qty. to Ship" <> SumOfQtyToShip (source line 924)
      - Upstream SalesLine."Qty. to Ship" has no tracked assignment on this path
      - Upstream SumOfQtyToShip has no tracked assignment on this path
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = True -> IF (NonATOLineFound) = True
    - ModifyLine := SalesLine."Qty. to Ship" <> SumOfQtyToShip (source line 924)
      - Upstream SalesLine."Qty. to Ship" has no tracked assignment on this path
      - Upstream SumOfQtyToShip has no tracked assignment on this path
  - Incoming path 3: IF (SalesLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = False -> IF (NonATOLineFound) = True
    - ModifyLine := SalesLine."Qty. to Ship" <> SumOfQtyToShip (source line 924)
      - Upstream SalesLine."Qty. to Ship" has no tracked assignment on this path
      - Upstream SumOfQtyToShip has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLineFound
- Source: Codeunit5763.txt:928
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = True -> IF (NonATOLineFound) = True -> IF (ModifyLine) = True
    - Unresolved incoming values: ATOLineFound
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = True -> IF (NonATOLineFound) = True -> IF (ModifyLine) = True
    - Unresolved incoming values: ATOLineFound
  - Incoming path 3: IF (SalesLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = False -> IF (NonATOLineFound) = True -> IF (ModifyLine) = True
    - Unresolved incoming values: ATOLineFound
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit5763.txt:930
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = True -> IF (NonATOLineFound) = True -> IF (ModifyLine) = True -> IF (ATOLineFound) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = True -> IF (NonATOLineFound) = True -> IF (ModifyLine) = True -> IF (ATOLineFound) = True
    - Unresolved incoming values: Invoice
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = False -> IF (NonATOLineFound) = True -> IF (ModifyLine) = True -> IF (ATOLineFound) = True
    - Unresolved incoming values: Invoice
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:937
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = False
    - ModifyLine := SalesLine."Return Qty. to Receive" <> -"Qty. to Ship" (source line 936)
      - Upstream SalesLine."Return Qty. to Receive" has no tracked assignment on this path
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = False
    - ModifyLine := SalesLine."Return Qty. to Receive" <> -"Qty. to Ship" (source line 936)
      - Upstream SalesLine."Return Qty. to Receive" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit5763.txt:939
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = False -> IF (ModifyLine) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = False -> IF (ModifyLine) = True
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."Shipment Date" <> 0D) AND                  (SalesLine."Shipment Date" <> WhseShptHeader."Shipment Date") AND                  ("Qty. to Ship" = "Qty. Outstanding")
- Source: Codeunit5763.txt:946
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
  - SalesLine -> Table 37 (Sales Line).Shipment Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = True -> IF (NonATOLineFound) = True -> IF (ModifyLine) = True -> IF (ATOLineFound) = True -> IF (Invoice) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date", SalesLine."Shipment Date"
  - Incoming path 2: IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = True -> IF (NonATOLineFound) = True -> IF (ModifyLine) = True -> IF (ATOLineFound) = True -> IF (Invoice) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date", SalesLine."Shipment Date"
  - Incoming path 3: IF ("Source Document" = "Source Document"::"Sales Order") = True -> IF (ATOLineFound) = False -> IF (NonATOLineFound) = True -> IF (ModifyLine) = True -> IF (ATOLineFound) = True -> IF (Invoice) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date", SalesLine."Shipment Date"
  - 43 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLineFound
- Source: Codeunit5763.txt:952
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ATOLineFound) = True -> IF (NonATOLineFound) = True -> IF (ModifyLine) = True -> IF (ATOLineFound) = True -> IF (Invoice) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (SalesLine."Shipment Date" <> WhseShptH…) = True
    - Unresolved incoming values: ATOLineFound
  - Incoming path 2: IF (ATOLineFound) = True -> IF (NonATOLineFound) = True -> IF (ModifyLine) = True -> IF (ATOLineFound) = True -> IF (Invoice) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (SalesLine."Shipment Date" <> WhseShptH…) = True
    - Unresolved incoming values: ATOLineFound
  - Incoming path 3: IF (ATOLineFound) = False -> IF (NonATOLineFound) = True -> IF (ModifyLine) = True -> IF (ATOLineFound) = True -> IF (Invoice) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (SalesLine."Shipment Date" <> WhseShptH…) = True
    - Unresolved incoming values: ATOLineFound
  - 43 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No.")
- Source: Codeunit5763.txt:953
- Table field references:
  - ATOLink -> Table 904 (Assemble-to-Order Link).Assembly Document Type [Field 1, Option]
  - ATOLink -> Table 904 (Assemble-to-Order Link).Assembly Document No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NonATOLineFound) = True -> IF (ModifyLine) = True -> IF (ATOLineFound) = True -> IF (Invoice) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (SalesLine."Shipment Date" <> WhseShptH…) = True -> IF (ATOLineFound) = True
    - Unresolved incoming values: ATOLink."Assembly Document Type", ATOLink."Assembly Document No."
  - Incoming path 2: IF (NonATOLineFound) = True -> IF (ModifyLine) = True -> IF (ATOLineFound) = True -> IF (Invoice) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (SalesLine."Shipment Date" <> WhseShptH…) = True -> IF (ATOLineFound) = True
    - Unresolved incoming values: ATOLink."Assembly Document Type", ATOLink."Assembly Document No."
  - Incoming path 3: IF (NonATOLineFound) = True -> IF (ModifyLine) = True -> IF (ATOLineFound) = True -> IF (Invoice) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (SalesLine."Shipment Date" <> WhseShptH…) = True -> IF (ATOLineFound) = True
    - Unresolved incoming values: ATOLink."Assembly Document Type", ATOLink."Assembly Document No."
  - 43 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Bin Code" <> "Bin Code"
- Source: Codeunit5763.txt:958
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Bin Code [Field 5403, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: SalesLine."Bin Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: SalesLine."Bin Code"
  - Incoming path 3: CASE 
    - Unresolved incoming values: SalesLine."Bin Code"
  - 112 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLineFound
- Source: Codeunit5763.txt:961
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (SalesLine."Bin Code" <> "Bin Code") = True
    - Unresolved incoming values: ATOLineFound
  - Incoming path 2: CASE  -> IF (SalesLine."Bin Code" <> "Bin Code") = True
    - Unresolved incoming values: ATOLineFound
  - Incoming path 3: CASE  -> IF (SalesLine."Bin Code" <> "Bin Code") = True
    - Unresolved incoming values: ATOLineFound
  - 112 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:972
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (FIND('-')) = False
    - ModifyLine := ((SalesHeader."Shipping Advice" <> SalesHeader."Shipping Advice"::Complete) OR                  (SalesLine.Type = SalesLine.Type::Item)) AND                 ((SalesLine."Qty. to Ship" <> 0) OR                  (SalesLine."Return Qty. to Re… (source line 965)
      - Upstream SalesHeader."Shipping Advice" has no tracked assignment on this path
      - Upstream SalesLine.Type has no tracked assignment on this path
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (FIND('-')) = False
    - ModifyLine := ((SalesHeader."Shipping Advice" <> SalesHeader."Shipping Advice"::Complete) OR                  (SalesLine.Type = SalesLine.Type::Item)) AND                 ((SalesLine."Qty. to Ship" <> 0) OR                  (SalesLine."Return Qty. to Re… (source line 965)
      - Upstream SalesHeader."Shipping Advice" has no tracked assignment on this path
      - Upstream SalesLine.Type has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Sales Order"
- Source: Codeunit5763.txt:973
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (FIND('-')) = False -> IF (ModifyLine) = True
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (FIND('-')) = False -> IF (ModifyLine) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:980
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (SalesLine."Bin Code" <> "Bin Code") = True -> IF (ATOLineFound) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifyLine
  - Incoming path 2: CASE  -> IF (SalesLine."Bin Code" <> "Bin Code") = True -> IF (ATOLineFound) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifyLine
  - Incoming path 3: CASE  -> IF (SalesLine."Bin Code" <> "Bin Code") = True -> IF (ATOLineFound) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifyLine
  - 118 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.HandleServiceLine

IF condition: ServLine.FIND('-')
- Source: Codeunit5763.txt:1094
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5763.txt:1097
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True
  - Incoming path 2: IF (ServLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Service Order"
- Source: Codeunit5763.txt:1098
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (FIND('-')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:1100
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True
    - ModifyLine := ServLine."Qty. to Ship" <> "Qty. to Ship" (source line 1099)
      - Upstream ServLine."Qty. to Ship" has no tracked assignment on this path
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True
    - ModifyLine := ServLine."Qty. to Ship" <> "Qty. to Ship" (source line 1099)
      - Upstream ServLine."Qty. to Ship" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceService
- Source: Codeunit5763.txt:1103
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True -> IF (ModifyLine) = True
    - Unresolved incoming values: InvoiceService
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True -> IF (ModifyLine) = True
    - Unresolved incoming values: InvoiceService
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine."Bin Code" <> "Bin Code"
- Source: Codeunit5763.txt:1112
- Table field references:
  - ServLine -> Table 5902 (Service Line).Bin Code [Field 5403, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True -> IF (ModifyLine) = True -> IF (InvoiceService) = True
    - Unresolved incoming values: ServLine."Bin Code"
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True -> IF (ModifyLine) = True -> IF (InvoiceService) = True
    - Unresolved incoming values: ServLine."Bin Code"
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True -> IF (ModifyLine) = True -> IF (InvoiceService) = False
    - Unresolved incoming values: ServLine."Bin Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:1124
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (FIND('-')) = False
    - ModifyLine := ((ServiceHeader."Shipping Advice" <> ServiceHeader."Shipping Advice"::Complete) OR                  (ServLine.Type = ServLine.Type::Item)) AND                 ((ServLine."Qty. to Ship" <> 0) OR                  (ServLine."Qty. to Consume" … (source line 1117)
      - Upstream ServiceHeader."Shipping Advice" has no tracked assignment on this path
      - Upstream ServLine.Type has no tracked assignment on this path
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (FIND('-')) = False
    - ModifyLine := ((ServiceHeader."Shipping Advice" <> ServiceHeader."Shipping Advice"::Complete) OR                  (ServLine.Type = ServLine.Type::Item)) AND                 ((ServLine."Qty. to Ship" <> 0) OR                  (ServLine."Qty. to Consume" … (source line 1117)
      - Upstream ServiceHeader."Shipping Advice" has no tracked assignment on this path
      - Upstream ServLine.Type has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Service Order"
- Source: Codeunit5763.txt:1125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (FIND('-')) = False -> IF (ModifyLine) = True
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (FIND('-')) = False -> IF (ModifyLine) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:1131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True -> IF (ModifyLine) = True -> IF (InvoiceService) = True -> IF (ServLine."Bin Code" <> "Bin Code") = True
    - ModifyLine := TRUE (source line 1114)
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True -> IF (ModifyLine) = True -> IF (InvoiceService) = True -> IF (ServLine."Bin Code" <> "Bin Code") = True
    - ModifyLine := TRUE (source line 1114)
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True -> IF (ModifyLine) = True -> IF (InvoiceService) = False -> IF (ServLine."Bin Code" <> "Bin Code") = True
    - ModifyLine := TRUE (source line 1114)
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.HandleTransferLine

IF condition: TransLine.FIND('-')
- Source: Codeunit5763.txt:1055
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5763.txt:1058
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine.FIND('-')) = True
  - Incoming path 2: IF (TransLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:1060
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine.FIND('-')) = True -> IF (FIND('-')) = True
    - ModifyLine := TransLine."Qty. to Ship" <> "Qty. to Ship" (source line 1059)
      - Upstream TransLine."Qty. to Ship" has no tracked assignment on this path
  - Incoming path 2: IF (TransLine.FIND('-')) = False -> IF (FIND('-')) = True
    - ModifyLine := TransLine."Qty. to Ship" <> "Qty. to Ship" (source line 1059)
      - Upstream TransLine."Qty. to Ship" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."Shipment Date" <> 0D) AND                  (TransLine."Shipment Date" <> WhseShptHeader."Shipment Date") AND                  ("Qty. to Ship" = "Qty. Outstanding")
- Source: Codeunit5763.txt:1062
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
  - TransLine -> Table 5741 (Transfer Line).Shipment Date [Field 38, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF (ModifyLine) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date", TransLine."Shipment Date"
  - Incoming path 2: IF (TransLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF (ModifyLine) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date", TransLine."Shipment Date"
  - Incoming path 3: IF (TransLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF (ModifyLine) = False
    - Unresolved incoming values: WhseShptHeader."Shipment Date", TransLine."Shipment Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine."Transfer-from Bin Code" <> "Bin Code"
- Source: Codeunit5763.txt:1069
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Transfer-from Bin Code [Field 7300, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF (ModifyLine) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransLine."Shipment Date" <> WhseShptH…) = True
    - Unresolved incoming values: TransLine."Transfer-from Bin Code"
  - Incoming path 2: IF (TransLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF (ModifyLine) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransLine."Shipment Date" <> WhseShptH…) = True
    - Unresolved incoming values: TransLine."Transfer-from Bin Code"
  - Incoming path 3: IF (TransLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF (ModifyLine) = False -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransLine."Shipment Date" <> WhseShptH…) = True
    - Unresolved incoming values: TransLine."Transfer-from Bin Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:1075
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine.FIND('-')) = True -> IF (FIND('-')) = False
    - ModifyLine := TransLine."Qty. to Ship" <> 0 (source line 1074)
      - Upstream TransLine."Qty. to Ship" has no tracked assignment on this path
  - Incoming path 2: IF (TransLine.FIND('-')) = False -> IF (FIND('-')) = False
    - ModifyLine := TransLine."Qty. to Ship" <> 0 (source line 1074)
      - Upstream TransLine."Qty. to Ship" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: Codeunit5763.txt:1080
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF (ModifyLine) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransLine."Shipment Date" <> WhseShptH…) = True -> IF (TransLine."Transfer-from Bin Code" <> "Bin Code") = True
    - ModifyLine := TRUE (source line 1071)
  - Incoming path 2: IF (TransLine.FIND('-')) = False -> IF (FIND('-')) = True -> IF (ModifyLine) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransLine."Shipment Date" <> WhseShptH…) = True -> IF (TransLine."Transfer-from Bin Code" <> "Bin Code") = True
    - ModifyLine := TRUE (source line 1071)
  - Incoming path 3: IF (TransLine.FIND('-')) = True -> IF (FIND('-')) = True -> IF (ModifyLine) = False -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransLine."Shipment Date" <> WhseShptH…) = True -> IF (TransLine."Transfer-from Bin Code" <> "Bin Code") = True
    - ModifyLine := TRUE (source line 1071)
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.InitSourceDocumentHeader

IF condition: (WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> SalesHeader."Shipment Date")
- Source: Codeunit5763.txt:192
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
  - SalesHeader -> Table 36 (Sales Header).Shipment Date [Field 21, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptHeader."Shipment Date", SalesHeader."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Document No." <> SalesHeader."External Document No.")
- Source: Codeunit5763.txt:198
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).External Document No. [Field 48, Code35]
  - SalesHeader -> Table 36 (Sales Header).External Document No. [Field 100, Code35]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = True
    - Unresolved incoming values: WhseShptHeader."External Document No.", SalesHeader."External Document No."
  - Incoming path 2: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = False
    - Unresolved incoming values: WhseShptHeader."External Document No.", SalesHeader."External Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent Code" <> SalesHeader."Shipping Agent Code")
- Source: Codeunit5763.txt:204
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipping Agent Code [Field 41, Code10]
  - SalesHeader -> Table 36 (Sales Header).Shipping Agent Code [Field 105, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = True -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = True
    - Unresolved incoming values: WhseShptHeader."Shipping Agent Code", SalesHeader."Shipping Agent Code"
  - Incoming path 2: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = False -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = True
    - Unresolved incoming values: WhseShptHeader."Shipping Agent Code", SalesHeader."Shipping Agent Code"
  - Incoming path 3: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = True -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = False
    - Unresolved incoming values: WhseShptHeader."Shipping Agent Code", SalesHeader."Shipping Agent Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping Agent Service Code" <>                   SalesHeader."Shipping Agent Service Code")
- Source: Codeunit5763.txt:210
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipping Agent Service Code [Field 42, Code10]
  - SalesHeader -> Table 36 (Sales Header).Shipping Agent Service Code [Field 5794, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = True -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = True -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True
    - Unresolved incoming values: WhseShptHeader."Shipping Agent Service Code", SalesHeader."Shipping Agent Service Code"
  - Incoming path 2: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = False -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = True -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True
    - Unresolved incoming values: WhseShptHeader."Shipping Agent Service Code", SalesHeader."Shipping Agent Service Code"
  - Incoming path 3: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = True -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = False -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True
    - Unresolved incoming values: WhseShptHeader."Shipping Agent Service Code", SalesHeader."Shipping Agent Service Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method Code" <> SalesHeader."Shipment Method Code")
- Source: Codeunit5763.txt:218
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Method Code [Field 43, Code10]
  - SalesHeader -> Table 36 (Sales Header).Shipment Method Code [Field 27, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = True -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = True -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Method Code", SalesHeader."Shipment Method Code"
  - Incoming path 2: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = False -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = True -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Method Code", SalesHeader."Shipment Method Code"
  - Incoming path 3: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = True -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = False -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Method Code", SalesHeader."Shipment Method Code"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyHeader
- Source: Codeunit5763.txt:224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = True -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = True -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True
    - ModifyHeader := TRUE (source line 222)
  - Incoming path 2: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = False -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = True -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True
    - ModifyHeader := TRUE (source line 222)
  - Incoming path 3: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = True -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = False -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True
    - ModifyHeader := TRUE (source line 222)
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> PurchHeader."Expected Receipt Date")
- Source: Codeunit5763.txt:238
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
  - PurchHeader -> Table 38 (Purchase Header).Expected Receipt Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = True -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = True -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> IF (ModifyHeader) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date", PurchHeader."Expected Receipt Date"
  - Incoming path 2: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = False -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = True -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> IF (ModifyHeader) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date", PurchHeader."Expected Receipt Date"
  - Incoming path 3: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Sale…) = True -> IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = False -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> IF (ModifyHeader) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date", PurchHeader."Expected Receipt Date"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeader."External Document No." <> ''
- Source: Codeunit5763.txt:244
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).External Document No. [Field 48, Code35]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = True -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> IF (ModifyHeader) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Purc…) = True
    - Unresolved incoming values: WhseShptHeader."External Document No."
  - Incoming path 2: IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = True -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> IF (ModifyHeader) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Purc…) = True
    - Unresolved incoming values: WhseShptHeader."External Document No."
  - Incoming path 3: IF ((WhseShptHeader."External Document No." <> '') AND                  (WhseShptHeader."External Docum…) = False -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> IF (ModifyHeader) = True -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (WhseShptHeader."Shipment Date" <> Purc…) = True
    - Unresolved incoming values: WhseShptHeader."External Document No."
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method Code" <> PurchHeader."Shipment Method Code")
- Source: Codeunit5763.txt:248
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Method Code [Field 43, Code10]
  - PurchHeader -> Table 38 (Purchase Header).Shipment Method Code [Field 27, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: WhseShptHeader."Shipment Method Code", PurchHeader."Shipment Method Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: WhseShptHeader."Shipment Method Code", PurchHeader."Shipment Method Code"
  - Incoming path 3: CASE 
    - Unresolved incoming values: WhseShptHeader."Shipment Method Code", PurchHeader."Shipment Method Code"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyHeader
- Source: Codeunit5763.txt:254
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> CASE 
    - ModifyHeader := TRUE (source line 252)
  - Incoming path 2: CASE  -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> CASE 
    - ModifyHeader := TRUE (source line 252)
  - Incoming path 3: CASE  -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> CASE 
    - ModifyHeader := TRUE (source line 252)
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."Shipment Date" <> 0D) AND                  (TransHeader."Shipment Date" <> WhseShptHeader."Shipment Date")
- Source: Codeunit5763.txt:266
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
  - TransHeader -> Table 5740 (Transfer Header).Shipment Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> CASE  -> IF (ModifyHeader) = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."Shipment Date", TransHeader."Shipment Date"
  - Incoming path 2: CASE  -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> CASE  -> IF (ModifyHeader) = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."Shipment Date", TransHeader."Shipment Date"
  - Incoming path 3: CASE  -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> CASE  -> IF (ModifyHeader) = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."Shipment Date", TransHeader."Shipment Date"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeader."External Document No." <> ''
- Source: Codeunit5763.txt:272
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).External Document No. [Field 48, Code35]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> CASE  -> IF (ModifyHeader) = True -> CASE  -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransHeader."Shipment Date" <> WhseShp…) = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."External Document No."
  - Incoming path 2: IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> CASE  -> IF (ModifyHeader) = True -> CASE  -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransHeader."Shipment Date" <> WhseShp…) = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."External Document No."
  - Incoming path 3: IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> CASE  -> IF (ModifyHeader) = True -> CASE  -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransHeader."Shipment Date" <> WhseShp…) = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."External Document No."
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent Code" <> TransHeader."Shipping Agent Code")
- Source: Codeunit5763.txt:276
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipping Agent Code [Field 41, Code10]
  - TransHeader -> Table 5740 (Transfer Header).Shipping Agent Code [Field 34, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifyHeader) = True -> CASE  -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransHeader."Shipment Date" <> WhseShp…) = True -> CASE  -> IF (WhseShptHeader."External Document No." <> '') = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."Shipping Agent Code", TransHeader."Shipping Agent Code"
  - Incoming path 2: IF (ModifyHeader) = True -> CASE  -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransHeader."Shipment Date" <> WhseShp…) = True -> CASE  -> IF (WhseShptHeader."External Document No." <> '') = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."Shipping Agent Code", TransHeader."Shipping Agent Code"
  - Incoming path 3: IF (ModifyHeader) = True -> CASE  -> IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransHeader."Shipment Date" <> WhseShp…) = True -> CASE  -> IF (WhseShptHeader."External Document No." <> '') = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."Shipping Agent Code", TransHeader."Shipping Agent Code"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping Agent Service Code" <>                   TransHeader."Shipping Agent Service Code")
- Source: Codeunit5763.txt:282
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipping Agent Service Code [Field 42, Code10]
  - TransHeader -> Table 5740 (Transfer Header).Shipping Agent Service Code [Field 35, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransHeader."Shipment Date" <> WhseShp…) = True -> CASE  -> IF (WhseShptHeader."External Document No." <> '') = True -> CASE  -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."Shipping Agent Service Code", TransHeader."Shipping Agent Service Code"
  - Incoming path 2: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransHeader."Shipment Date" <> WhseShp…) = True -> CASE  -> IF (WhseShptHeader."External Document No." <> '') = True -> CASE  -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."Shipping Agent Service Code", TransHeader."Shipping Agent Service Code"
  - Incoming path 3: IF ((WhseShptHeader."Shipment Date" <> 0D) AND                  (TransHeader."Shipment Date" <> WhseShp…) = True -> CASE  -> IF (WhseShptHeader."External Document No." <> '') = True -> CASE  -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."Shipping Agent Service Code", TransHeader."Shipping Agent Service Code"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method Code" <> TransHeader."Shipment Method Code")
- Source: Codeunit5763.txt:290
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Method Code [Field 43, Code10]
  - TransHeader -> Table 5740 (Transfer Header).Shipment Method Code [Field 37, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShptHeader."External Document No." <> '') = True -> CASE  -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> CASE  -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."Shipment Method Code", TransHeader."Shipment Method Code"
  - Incoming path 2: IF (WhseShptHeader."External Document No." <> '') = True -> CASE  -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> CASE  -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."Shipment Method Code", TransHeader."Shipment Method Code"
  - Incoming path 3: IF (WhseShptHeader."External Document No." <> '') = True -> CASE  -> IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> CASE  -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> CASE 
    - Unresolved incoming values: WhseShptHeader."Shipment Method Code", TransHeader."Shipment Method Code"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyHeader
- Source: Codeunit5763.txt:296
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> CASE  -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> CASE  -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> CASE 
    - ModifyHeader := TRUE (source line 294)
  - Incoming path 2: IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> CASE  -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> CASE  -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> CASE 
    - ModifyHeader := TRUE (source line 294)
  - Incoming path 3: IF ((WhseShptHeader."Shipping Agent Code" <> '') AND                  (WhseShptHeader."Shipping Agent C…) = True -> CASE  -> IF ((WhseShptHeader."Shipping Agent Service Code" <> '') AND                  (WhseShptHeader."Shipping…) = True -> CASE  -> IF ((WhseShptHeader."Shipment Method Code" <> '') AND                  (WhseShptHeader."Shipment Method…) = True -> CASE 
    - ModifyHeader := TRUE (source line 294)
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyIfDifferent(ServiceHeader."Shipping Agent Code",WhseShptHeader."Shipping Agent Code") OR                  ModifyIfDifferent(ServiceHeader."Shipping Agent Service Code",WhseShptHeader."Shipping Agent Service Code") OR                 …
- Source: Codeunit5763.txt:308
- Table field references:
  - ServiceHeader -> Table 5900 (Service Header).Shipping Agent Code [Field 105, Code10]
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipping Agent Code [Field 41, Code10]
  - ServiceHeader -> Table 5900 (Service Header).Shipping Agent Service Code [Field 5794, Code10]
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipping Agent Service Code [Field 42, Code10]
  - ServiceHeader -> Table 5900 (Service Header).Shipment Method Code [Field 27, Code10]
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Method Code [Field 43, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ServiceHeader."Shipping Agent Code", WhseShptHeader."Shipping Agent Code", ServiceHeader."Shipping Agent Service Code", WhseShptHeader."Shipping Agent Service Code", ServiceHeader."Shipment Method Code", WhseShptHeader."Shipment Method Code"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: ServiceHeader."Shipping Agent Code", WhseShptHeader."Shipping Agent Code", ServiceHeader."Shipping Agent Service Code", WhseShptHeader."Shipping Agent Service Code", ServiceHeader."Shipment Method Code", WhseShptHeader."Shipment Method Code"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: ServiceHeader."Shipping Agent Code", WhseShptHeader."Shipping Agent Code", ServiceHeader."Shipping Agent Service Code", WhseShptHeader."Shipping Agent Service Code", ServiceHeader."Shipment Method Code", WhseShptHeader."Shipment Method Code"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.InitSourceDocumentLines

CASE condition: WhseShptLine2."Source Type"
- Source: Codeunit5763.txt:322
- Table field references:
  - WhseShptLine2 -> Table 7321 (Warehouse Shipment Line).Source Type [Field 3, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.ModifyIfDifferent

IF condition: (Source = '') OR (Target = Source)
- Source: Codeunit5763.txt:1139
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Source, Target
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.PostSourceDocument

CASE condition: "Source Type"
- Source: Codeunit5763.txt:348
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Sales Order"
- Source: Codeunit5763.txt:366
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Sales Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSetup."Shipment Posting Policy"
- Source: Codeunit5763.txt:382
- Table field references:
  - WhseSetup -> Table 5769 (Warehouse Setup).Shipment Posting Policy [Field 19, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesPost.RUN(SalesHeader)
- Source: Codeunit5763.txt:385
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Sales Line") -> IF ("Source Document" = "Source Document"::"Sales Order") = False -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no…
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Print
- Source: Codeunit5763.txt:395
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Sales Line") -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (SalesPost.RUN(SalesHeader)) = True
    - Unresolved incoming values: Print
  - Incoming path 2: CASE "Source Type" IN (DATABASE::"Sales Line") -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (SalesPost.RUN(SalesHeader)) = False
    - Unresolved incoming values: Print
  - Incoming path 3: CASE "Source Type" IN (DATABASE::"Sales Line") -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Stop and show the fir…
    - Unresolved incoming values: Print
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Sales Order"
- Source: Codeunit5763.txt:396
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Sales Line") -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (SalesPost.RUN(SalesHeader)) = True -> IF (Print) = True
  - Incoming path 2: CASE "Source Type" IN (DATABASE::"Sales Line") -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (SalesPost.RUN(SalesHeader)) = False -> IF (Print) = True
  - Incoming path 3: CASE "Source Type" IN (DATABASE::"Sales Line") -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Stop and show the fir… -> IF (Print) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit5763.txt:400
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Sales Line") -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (SalesPost.RUN(SalesHeader)) = True -> IF (Print) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: CASE "Source Type" IN (DATABASE::"Sales Line") -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (SalesPost.RUN(SalesHeader)) = False -> IF (Print) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True
    - Unresolved incoming values: Invoice
  - Incoming path 3: CASE "Source Type" IN (DATABASE::"Sales Line") -> IF ("Source Document" = "Source Document"::"Sales Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Stop and show the fir… -> IF (Print) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True
    - Unresolved incoming values: Invoice
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Purchase Order"
- Source: Codeunit5763.txt:410
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Purchase Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSetup."Shipment Posting Policy"
- Source: Codeunit5763.txt:417
- Table field references:
  - WhseSetup -> Table 5769 (Warehouse Setup).Shipment Posting Policy [Field 19, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchPost.RUN(PurchHeader)
- Source: Codeunit5763.txt:420
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Purchase Line") -> IF ("Source Document" = "Source Document"::"Purchase Order") = False -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no…
    - Unresolved incoming values: PurchHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Print
- Source: Codeunit5763.txt:430
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Purchase Line") -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (PurchPost.RUN(PurchHeader)) = True
    - Unresolved incoming values: Print
  - Incoming path 2: CASE "Source Type" IN (DATABASE::"Purchase Line") -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (PurchPost.RUN(PurchHeader)) = False
    - Unresolved incoming values: Print
  - Incoming path 3: CASE "Source Type" IN (DATABASE::"Purchase Line") -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Stop and show the fir…
    - Unresolved incoming values: Print
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Purchase Return Order"
- Source: Codeunit5763.txt:431
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Purchase Line") -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (PurchPost.RUN(PurchHeader)) = True -> IF (Print) = True
  - Incoming path 2: CASE "Source Type" IN (DATABASE::"Purchase Line") -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (PurchPost.RUN(PurchHeader)) = False -> IF (Print) = True
  - Incoming path 3: CASE "Source Type" IN (DATABASE::"Purchase Line") -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Stop and show the fir… -> IF (Print) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit5763.txt:435
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Purchase Line") -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (PurchPost.RUN(PurchHeader)) = True -> IF (Print) = True -> IF ("Source Document" = "Source Document"::"Purchase Return Order") = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: CASE "Source Type" IN (DATABASE::"Purchase Line") -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (PurchPost.RUN(PurchHeader)) = False -> IF (Print) = True -> IF ("Source Document" = "Source Document"::"Purchase Return Order") = True
    - Unresolved incoming values: Invoice
  - Incoming path 3: CASE "Source Type" IN (DATABASE::"Purchase Line") -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Stop and show the fir… -> IF (Print) = True -> IF ("Source Document" = "Source Document"::"Purchase Return Order") = True
    - Unresolved incoming values: Invoice
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSetup."Shipment Posting Policy"
- Source: Codeunit5763.txt:446
- Table field references:
  - WhseSetup -> Table 5769 (Warehouse Setup).Shipment Posting Policy [Field 19, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferPostShipment.RUN(TransHeader)
- Source: Codeunit5763.txt:449
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Transfer Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no…
    - Unresolved incoming values: TransHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Print
- Source: Codeunit5763.txt:459
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Transfer Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (TransferPostShipment.RUN(TransHeader)) = True
    - Unresolved incoming values: Print
  - Incoming path 2: CASE "Source Type" IN (DATABASE::"Transfer Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (TransferPostShipment.RUN(TransHeader)) = False
    - Unresolved incoming values: Print
  - Incoming path 3: CASE "Source Type" IN (DATABASE::"Transfer Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Stop and show the fir…
    - Unresolved incoming values: Print
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSetup."Shipment Posting Policy"
- Source: Codeunit5763.txt:469
- Table field references:
  - WhseSetup -> Table 5769 (Warehouse Setup).Shipment Posting Policy [Field 19, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServicePost.RUN(ServiceHeader)
- Source: Codeunit5763.txt:472
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Service Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no…
    - Unresolved incoming values: ServiceHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Print
- Source: Codeunit5763.txt:481
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Service Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (ServicePost.RUN(ServiceHeader)) = True
    - Unresolved incoming values: Print
  - Incoming path 2: CASE "Source Type" IN (DATABASE::"Service Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (ServicePost.RUN(ServiceHeader)) = False
    - Unresolved incoming values: Print
  - Incoming path 3: CASE "Source Type" IN (DATABASE::"Service Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Stop and show the fir…
    - Unresolved incoming values: Print
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Service Order"
- Source: Codeunit5763.txt:482
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Service Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (ServicePost.RUN(ServiceHeader)) = True -> IF (Print) = True
  - Incoming path 2: CASE "Source Type" IN (DATABASE::"Service Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (ServicePost.RUN(ServiceHeader)) = False -> IF (Print) = True
  - Incoming path 3: CASE "Source Type" IN (DATABASE::"Service Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Stop and show the fir… -> IF (Print) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit5763.txt:486
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Service Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (ServicePost.RUN(ServiceHeader)) = True -> IF (Print) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: CASE "Source Type" IN (DATABASE::"Service Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Posting errors are no… -> IF (ServicePost.RUN(ServiceHeader)) = False -> IF (Print) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True
    - Unresolved incoming values: Invoice
  - Incoming path 3: CASE "Source Type" IN (DATABASE::"Service Line") -> CASE WhseSetup."Shipment Posting Policy" IN (WhseSetup."Shipment Posting Policy"::"Stop and show the fir… -> IF (Print) = True -> IF ("Source Document" = "Source Document"::"Service Order") = True
    - Unresolved incoming values: Invoice
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.PostUpdateWhseDocuments

IF condition: "Qty. Outstanding" = "Qty. to Ship"
- Source: Codeunit5763.txt:537
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShptLine2.FINDFIRST
- Source: Codeunit5763.txt:552
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = "Qty. to Ship") = True
    - Unresolved incoming values: WhseShptLine2.FINDFIRST
  - Incoming path 2: IF ("Qty. Outstanding" = "Qty. to Ship") = False
    - Unresolved incoming values: WhseShptLine2.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeaderParam."Create Posted Header"
- Source: Codeunit5763.txt:557
- Table field references:
  - WhseShptHeaderParam -> Table 7320 (Warehouse Shipment Header).Create Posted Header [Field 50, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = "Qty. to Ship") = True -> IF (NOT WhseShptLine2.FINDFIRST) = False
    - Unresolved incoming values: WhseShptHeaderParam."Create Posted Header"
  - Incoming path 2: IF ("Qty. Outstanding" = "Qty. to Ship") = False -> IF (NOT WhseShptLine2.FINDFIRST) = False
    - Unresolved incoming values: WhseShptHeaderParam."Create Posted Header"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.PostWhseJnlLine

IF condition: Location."Bin Mandatory"
- Source: Codeunit5763.txt:728
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine2.FIND('-')
- Source: Codeunit5763.txt:733
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.PrintReport

CASE condition: ReportUsage
- Source: Codeunit5763.txt:505
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.UpdatePostingDateBatch

IF condition: CustomProcess
- Source: Codeunit5763.txt:1168
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CustomProcess
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (CustomPostingDate = 0D)
- Source: Codeunit5763.txt:1169
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CustomProcess) = True
    - Unresolved incoming values: CustomPostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeader.CODJT OR WhseShptHeader.TTF
- Source: Codeunit5763.txt:1174
- Table field references:
  - WhseShptHeader.CODJT OR WhseShptHeader: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CustomProcess) = True -> IF (NOT (CustomPostingDate = 0D)) = True
    - Unresolved incoming values: WhseShptHeader.CODJT OR WhseShptHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeader.CODJT OR WhseShptHeader.TTF
- Source: Codeunit5763.txt:1185
- Table field references:
  - WhseShptHeader.CODJT OR WhseShptHeader: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CustomProcess) = False
    - Unresolved incoming values: WhseShptHeader.CODJT OR WhseShptHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.UpdateWhseShptLineBuf

IF condition: NOT WhseShptLineBuf.FIND
- Source: Codeunit5763.txt:714
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptLineBuf.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.DateNotAllowed

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: Codeunit11.txt:383
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: USERID <> ''
- Source: Codeunit11.txt:384
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(USERID)
- Source: Codeunit11.txt:385
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: Codeunit11.txt:389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True
    - AllowPostingFrom := UserSetup."Allow Posting From" (source line 386)
      - Upstream UserSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := UserSetup."Allow Posting To" (source line 387)
      - Upstream UserSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
  - Incoming path 3: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllowPostingTo = 0D
- Source: Codeunit11.txt:394
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 392)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 392)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 3: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 392)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.Reopen

IF condition: "Document Type" <> "Document Type"::Order
- Source: Codeunit414.txt:214
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: Codeunit414.txt:222
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" <> "Document Type"::Order) = True
  - Incoming path 2: IF ("Document Type" <> "Document Type"::Order) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 415.Reopen

IF condition: (PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')
- Source: Codeunit415.txt:203
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Approval Now [Field 50056, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Approval Now"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: Codeunit415.txt:207
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) = True
  - Incoming path 2: IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 416.Reopen

IF condition: ServLine.FINDSET
- Source: Codeunit416.txt:71
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order]
- Source: Codeunit416.txt:81
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FINDSET) = True
  - Incoming path 2: IF (ServLine.FINDSET) = False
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

### Codeunit 6500.SplitWhseJnlLine

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: Codeunit6500.txt:1096
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 1095)
    - WhseLNRequired := FALSE (source line 1095)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TempWhseJnlLine."Source Type"
- Source: Codeunit6500.txt:1108
- Table field references:
  - TempWhseJnlLine -> Table 7311 (Warehouse Journal Line).Source Type [Field 20, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6500.txt:1132
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L…
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0)
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched
    - Unresolved incoming values: FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: Codeunit6500.txt:1138
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS("Quantity (Base)") <> 1
- Source: Codeunit6500.txt:1139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransfer
- Source: Codeunit6500.txt:1142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True
    - Unresolved incoming values: ToTransfer
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "New Expiration Date" <> 0D
- Source: Codeunit6500.txt:1145
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine.Quantity > 0
- Source: Codeunit6500.txt:1159
- Table field references:
  - TempWhseJnlLine -> Table 7311 (Warehouse Journal Line).Quantity [Field 10, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True -> IF ("New Expiration Date" <> 0D) = True
    - Unresolved incoming values: TempWhseJnlLine.Quantity
  - Incoming path 2: CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True -> IF ("New Expiration Date" <> 0D) = True
    - Unresolved incoming values: TempWhseJnlLine.Quantity
  - Incoming path 3: CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True -> IF ("New Expiration Date" <> 0D) = True
    - Unresolved incoming values: TempWhseJnlLine.Quantity
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SplitFactor < 1
- Source: Codeunit6500.txt:1167
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 1166)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - Incoming path 2: CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 1166)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 1166)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckWhseJnlLine

IF condition: SourceJnl = SourceJnl::WhseJnl
- Source: Codeunit7302.txt:357
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.GET(Item."Item Tracking Code")
- Source: Codeunit7302.txt:360
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN Specific Tracking" AND              ("From Bin Code" <> Location."Adjustment Bin Code") AND              (((Location."Adjustment Bin Code" …
- Source: Codeunit7302.txt:361
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", Location."Adjustment Bin Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot Specific Tracking" AND              ("From Bin Code" <> Location."Adjustment Bin Code") AND              (((Location."Adjustment Bin Code" <>…
- Source: Codeunit7302.txt:374
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", Location."Adjustment Bin Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", Location."Adjustment Bin Code"
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", Location."Adjustment Bin Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]
- Source: Codeunit7302.txt:388
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceJnl = SourceJnl::" "
- Source: Codeunit7302.txt:389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick" AND ("To Zone Code" = '')
- Source: Codeunit7302.txt:390
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "To Bin Code" = ''
- Source: Codeunit7302.txt:396
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Movement) OR ToTransfer
- Source: Codeunit7302.txt:403
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:404
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]
- Source: Codeunit7302.txt:408
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - Incoming path 2: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - Incoming path 3: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceJnl = SourceJnl::" "
- Source: Codeunit7302.txt:409
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 2: IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 3: IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick" AND ("From Zone Code" = '')
- Source: Codeunit7302.txt:410
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "From Bin Code" = ''
- Source: Codeunit7302.txt:416
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer
- Source: Codeunit7302.txt:423
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:424
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceJnl
- Source: Codeunit7302.txt:430
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:433
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl)
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:443
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(                      "Location Code","To Bin Code",                      "Item No.","Variant Code","Unit of Measure Code")
- Source: Codeunit7302.txt:447
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Reference Document" = "Reference Document"::"Posted Rcpt.") OR                      ("Reference Document" = "Reference Document"::"Posted Rtrn. Rcpt.") OR                      ("Reference Document" = "Reference Document"::"Posted T. Rece…
- Source: Codeunit7302.txt:451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True -> IF (BinContent.GET(                      "Location Code","To Bin Code",                      "Item No."…) = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True -> IF (BinContent.GET(                      "Location Code","To Bin Code",                      "Item No."…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:468
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl)
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:477
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(                      "Location Code","To Bin Code",                      "Item No.","Variant Code","Unit of Measure Code")
- Source: Codeunit7302.txt:480
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True -> IF (("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = False -> IF (("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:494
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl)
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: Codeunit7302.txt:499
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True
    - WhseSNRequired := FALSE (source line 498)
    - WhseLNRequired := FALSE (source line 498)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:506
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 3: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAbsBase <> "Qty. (Absolute, Base)"
- Source: Codeunit7302.txt:515
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - Incoming path 2: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - Incoming path 3: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.AuthorizeSalesDoc

IF condition: NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")
- Source: Codeunit825.txt:80
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Payment Method Code [Field 104, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Payment Method Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",            SalesHeader."No.",            DOPaymentTransLogEntry)
- Source: Codeunit825.txt:85
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AuthorizationRequired
- Source: Codeunit825.txt:94
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True
    - Unresolved incoming values: AuthorizationRequired
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True
    - Unresolved incoming values: AuthorizationRequired
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False
    - Unresolved incoming values: AuthorizationRequired
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AmountToCapture = 0
- Source: Codeunit825.txt:102
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True
    - AmountToCapture := CalcSalesDocAmount(SalesHeader,AuthorizationRequired) (source line 95)
      - Upstream SalesHeader has no tracked assignment on this path
      - Upstream AuthorizationRequired has no tracked assignment on this path
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True
    - AmountToCapture := CalcSalesDocAmount(SalesHeader,AuthorizationRequired) (source line 95)
      - Upstream SalesHeader has no tracked assignment on this path
      - Upstream AuthorizationRequired has no tracked assignment on this path
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False -> IF (AuthorizationRequired) = True
    - AmountToCapture := CalcSalesDocAmount(SalesHeader,AuthorizationRequired) (source line 95)
      - Upstream SalesHeader has no tracked assignment on this path
      - Upstream AuthorizationRequired has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",            SalesHeader."No.",            DOPaymentTransLogEntry)
- Source: Codeunit825.txt:114
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AmountToCapture > DOPaymentTransLogEntry.Amount
- Source: Codeunit825.txt:119
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Amount [Field 9, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True
    - AmountToCapture := AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",           SalesHeader."Posting Date") (source line 105)
      - Depends on AmountToCapture assigned AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",    … at line 105
      - Upstream SalesHeader."Currency Code" has no tracked assignment on this path
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True
    - AmountToCapture := AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",           SalesHeader."Posting Date") (source line 105)
      - Depends on AmountToCapture assigned AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",    … at line 105
      - Upstream SalesHeader."Currency Code" has no tracked assignment on this path
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True
    - AmountToCapture := AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",           SalesHeader."Posting Date") (source line 105)
      - Depends on AmountToCapture assigned AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",    … at line 105
      - Upstream SalesHeader."Currency Code" has no tracked assignment on this path
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo)
- Source: Codeunit825.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True -> IF (AmountToCapture > DOPaymentTransLogEntry.Amount) = True
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           SalesHeader."Credit Card No.",           PaymentInfo,           SalesHeader."Document Type",           SalesHeader."No.") (source line 135)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream SalesHeader."Credit Card No." has no tracked assignment on this path
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True -> IF (AmountToCapture > DOPaymentTransLogEntry.Amount) = True
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           SalesHeader."Credit Card No.",           PaymentInfo,           SalesHeader."Document Type",           SalesHeader."No.") (source line 135)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream SalesHeader."Credit Card No." has no tracked assignment on this path
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True -> IF (AmountToCapture > DOPaymentTransLogEntry.Amount) = True
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           SalesHeader."Credit Card No.",           PaymentInfo,           SalesHeader."Document Type",           SalesHeader."No.") (source line 135)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream SalesHeader."Credit Card No." has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.IsAuthorizationRequired

IF condition: DOPaymentSetup.GET
- Source: Codeunit825.txt:484
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.IsValidPaymentMethod

IF condition: PaymentMethod.GET(PaymentMethodCode)
- Source: Codeunit825.txt:492
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PaymentMethodCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 36.SetDocDate

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: Table36.txt:4389
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_Cust.FINDFIRST
- Source: Table36.txt:4394
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]) = True
    - Unresolved incoming values: lRec_Cust.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_BaseCalendarChange.FINDFIRST
- Source: Table36.txt:4403
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]) = True -> IF (lRec_Cust.FINDFIRST) = True
    - Unresolved incoming values: lRec_BaseCalendarChange.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lVar_NonWorkingDay
- Source: Table36.txt:4407
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]) = True -> IF (lRec_Cust.FINDFIRST) = True -> IF (lRec_BaseCalendarChange.FINDFIRST) = False
    - lVar_NonWorkingDay := CalendarMgmt.CheckDateStatus(lRec_Cust."Base Calendar Code",lVar_NewDocDate,lVar_EmptyText) (source line 4406)
      - Upstream lRec_Cust."Base Calendar Code" has no tracked assignment on this path
      - Upstream lVar_NewDocDate has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7320.GetDocumentStatus

IF condition: LineNo <> 0
- Source: Table7320.txt:442
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShptLine.FINDFIRST
- Source: Table7320.txt:444
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False
    - Unresolved incoming values: WhseShptLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:448
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:452
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:456
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:458
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:465
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:467
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7321.CalcStatusShptLine

IF condition: (Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")
- Source: Table7321.txt:518
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Shipped" > 0
- Source: Table7321.txt:520
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True
  - Incoming path 2: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")
- Source: Table7321.txt:522
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True -> IF ("Qty. Shipped" > 0) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = False -> IF ("Qty. Shipped" > 0) = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True -> IF ("Qty. Shipped" > 0) = False
    - Unresolved incoming values: Quantity
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Picked" > 0
- Source: Table7321.txt:524
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True -> IF ("Qty. Shipped" > 0) = True -> IF ((Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")) = True
  - Incoming path 2: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = False -> IF ("Qty. Shipped" > 0) = True -> IF ((Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")) = True
  - Incoming path 3: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True -> IF ("Qty. Shipped" > 0) = False -> IF ((Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.UpdateAsmBinCodeFromWhseShptLine

IF condition: AsmExistsForWhseShptLine(WhseShptLine)
- Source: Table904.txt:194
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetAsmHeader
- Source: Table904.txt:195
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AsmExistsForWhseShptLine(WhseShptLine)) = True
    - Unresolved incoming values: GetAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.UpdateQtyToAsmFromWhseShptLine

IF condition: AsmExistsForWhseShptLine(WhseShptLine)
- Source: Table904.txt:138
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetAsmHeader
- Source: Table904.txt:139
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AsmExistsForWhseShptLine(WhseShptLine)) = True
    - Unresolved incoming values: GetAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetNextNo3

IF condition: SeriesDate = 0D
- Source: Codeunit396.txt:241
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: Codeunit396.txt:244
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:245
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FINDFIRST
- Source: Codeunit396.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:250
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.ISEMPTY
- Source: Codeunit396.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")
- Source: Codeunit396.txt:264
- Table field references:
  - NoSeries -> Table 308 (No. Series).Date Order [Field 5, Boolean]
  - NoSeriesLine -> Table 309 (No. Series Line).Last Date Used [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Last No. Used" = ''
- Source: Codeunit396.txt:272
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 2: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 3: IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')
- Source: Codeunit396.txt:273
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Starting No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Increment-by No." <= 1
- Source: Codeunit396.txt:278
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Increment-by No. [Field 7, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")
- Source: Codeunit396.txt:282
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND          (NoSeriesCode <> WarningNoSeriesCode) AND          (TryNoSeriesCode = …
- Source: Codeunit396.txt:291
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Warning No. [Field 6, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.ReopenATOs

IF condition: SalesLine.FINDSET
- Source: Codeunit414.txt:371
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5770.Reopen

IF condition: WhseRqst.FINDSET
- Source: Codeunit5770.txt:70
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5771.Reopen

IF condition: WhseRqst.FINDSET
- Source: Codeunit5771.txt:99
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5772.Reopen

IF condition: WhseRqst.FIND('-')
- Source: Codeunit5772.txt:96
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SetWhseSerialLotNo

IF condition: NoRequired
- Source: Codeunit6500.txt:3636
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CalcReservEntryQuantity

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: Codeunit7302.txt:1684
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDFIRST
- Source: Codeunit7302.txt:1693
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: ReservEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckAdjBinCode

IF condition: NOT Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:532
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item
- Source: Codeunit7302.txt:536
- Table field references:
  - WarehouseJournalTemplate -> Table 7309 (Warehouse Journal Template).Type [Field 9, Option]
- Option member: Type::Item - resolved; allowed values: Item, Physical Inventory, Reclassification
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: WarehouseJournalTemplate.Type
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: WarehouseJournalTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: Codeunit7302.txt:540
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "From Bin Code" <> Location."Adjustment Bin Code"
- Source: Codeunit7302.txt:542
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = False -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = False -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.")
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "To Bin Code" <> Location."Adjustment Bin Code"
- Source: Codeunit7302.txt:545
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = False -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = False -> CASE "Entry Type" IN ("Entry Type"::"Negative Adjmt.")
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldCapTxt <> ''
- Source: Codeunit7302.txt:548
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.") -> IF ("From Bin Code" <> Location."Adjustment Bin Code") = True
    - FieldCapTxt := FIELDCAPTION("From Bin Code") (source line 543)
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.") -> IF ("From Bin Code" <> Location."Adjustment Bin Code") = False
    - Unresolved incoming values: FieldCapTxt
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Negative Adjmt.") -> IF ("To Bin Code" <> Location."Adjustment Bin Code") = True
    - FieldCapTxt := FIELDCAPTION("To Bin Code") (source line 546)
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckLotNo

IF condition: BinContent."Quantity (Base)" < ABS(QuantityBase)
- Source: Codeunit7302.txt:1467
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Quantity (Base) [Field 50, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent."Quantity (Base)", QuantityBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckSerialNo

IF condition: BinContent."Quantity (Base)" < ABS(QuantityBase)
- Source: Codeunit7302.txt:1455
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Quantity (Base) [Field 50, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent."Quantity (Base)", QuantityBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetBin

IF condition: (Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)
- Source: Codeunit7302.txt:1033
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:1039
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetItem

IF condition: ItemNo = Item."No."
- Source: Codeunit7302.txt:1060
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit7302.txt:1064
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo = Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (ItemNo = Item."No.") = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetLocation

IF condition: LocationCode = ''
- Source: Codeunit7302.txt:1024
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Codeunit7302.txt:1027
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7600.CheckDateStatus

IF condition: BaseCalChange.FINDSET
- Source: Codeunit7600.txt:88
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BaseCalChange.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CalcAmountToAuthorize

IF condition: AmountBase <> 0
- Source: Codeunit825.txt:544
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AmountBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentSetup."Charge Value" <> 0
- Source: Codeunit825.txt:546
- Table field references:
  - DOPaymentSetup -> Table 826 (DO Payment Setup).Charge Value [Field 6, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AmountBase <> 0) = True
    - Unresolved incoming values: DOPaymentSetup."Charge Value"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode = ''
- Source: Codeunit825.txt:547
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AmountBase <> 0) = True -> IF (DOPaymentSetup."Charge Value" <> 0) = True
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DOPaymentSetup."Charge Type"
- Source: Codeunit825.txt:556
- Table field references:
  - DOPaymentSetup -> Table 826 (DO Payment Setup).Charge Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MaxChargeAmount > 0) AND (ChargeAmount > MaxChargeAmount)
- Source: Codeunit825.txt:560
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AmountBase <> 0) = True -> IF (DOPaymentSetup."Charge Value" <> 0) = True -> IF (CurrencyCode = '') = False -> CASE DOPaymentSetup."Charge Type" IN (DOPaymentSetup."Charge Type"::Percent)
    - ChargeAmount := ROUND(AmountBase * DOPaymentSetup."Charge Value" / 100,Currency."Amount Rounding Precision") (source line 559)
      - Upstream AmountBase has no tracked assignment on this path
      - Upstream DOPaymentSetup."Charge Value" has no tracked assignment on this path
    - Unresolved incoming values: MaxChargeAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode <> ''
- Source: Codeunit825.txt:566
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AmountBase <> 0) = True -> IF (DOPaymentSetup."Charge Value" <> 0) = True -> IF (CurrencyCode = '') = False -> CASE DOPaymentSetup."Charge Type" IN (DOPaymentSetup."Charge Type"::Fixed)
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CalcSalesDocAmount

IF condition: SalesHeader."Currency Code" = ''
- Source: Codeunit825.txt:612
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AuthorizationRequired
- Source: Codeunit825.txt:626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: AuthorizationRequired
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: AuthorizationRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CheckAssociatedDoc

IF condition: NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")
- Source: Codeunit825.txt:689
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Payment Method Code [Field 104, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Payment Method Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesHeader."Document Type"
- Source: Codeunit825.txt:692
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDSET
- Source: Codeunit825.txt:699
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice)
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")
- Source: Codeunit825.txt:702
- Table field references:
  - SalesHeader2 -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesShptLine -> Table 111 (Sales Shipment Line).Order No. [Field 65, Code20]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesShptLine."Order No."
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = False
    - Unresolved incoming values: SalesHeader2."Document Type", SalesShptLine."Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                        SalesHeader."Document Type",SalesHeader."No.",                        DOPaymentTransLogEntry)
- Source: Codeunit825.txt:703
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = False -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindValidAuthorizationEntry(                        SalesHeader."Document Type",                        SalesHeader2."No.",                        DOPaymentTransLogEntry)
- Source: Codeunit825.txt:713
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader2 -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                        SalesHeader."Document Type…) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = False -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                        SalesHeader."Document Type…) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                        SalesHeader."Document Type…) = False
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDSET
- Source: Codeunit825.txt:727
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order)
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesShptLine.FINDSET
- Source: Codeunit825.txt:731
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: SalesShptLine.FINDSET
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False
    - Unresolved incoming values: SalesShptLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2.FINDFIRST
- Source: Codeunit825.txt:735
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = True
    - Unresolved incoming values: SalesLine2.FINDFIRST
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False -> IF (SalesShptLine.FINDSET) = True
    - Unresolved incoming values: SalesLine2.FINDFIRST
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = False
    - Unresolved incoming values: SalesLine2.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")
- Source: Codeunit825.txt:736
- Table field references:
  - SalesHeader2 -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesLine2 -> Table 37 (Sales Line).Document No. [Field 3, Code20]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesLine2."Document No."
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesLine2."Document No."
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = False -> IF (SalesLine2.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesLine2."Document No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                              SalesHeader."Document Type",                              SalesHeader."No.",                              DOPaymentTransLogEntry)
- Source: Codeunit825.txt:737
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = False -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindValidAuthorizationEntry(                              SalesHeader2."Document Type",                              SalesHeader2."No.",                              DOPaymentTransLogEntry)
- Source: Codeunit825.txt:748
- Table field references:
  - SalesHeader2 -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader2 -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                              SalesHeader."Documen…) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - Incoming path 2: CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                              SalesHeader."Documen…) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - Incoming path 3: CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = False -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                              SalesHeader."Documen…) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CheckSalesDoc

IF condition: BankAccount."Currency Code" <> SalesHeader."Currency Code"
- Source: Codeunit825.txt:411
- Table field references:
  - BankAccount -> Table 270 (Bank Account).Currency Code [Field 22, Code10]
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BankAccount."Currency Code", SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FindCurrencyCode

IF condition: CurrencyCode = ''
- Source: Codeunit825.txt:847
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FinishTransaction

IF condition: DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed
- Source: Codeunit825.txt:833
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Failed - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.Amount <> 0
- Source: Codeunit825.txt:834
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Amount [Field 9, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) = True
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.InitTransaction

IF condition: PaymentSetupLoaded
- Source: Codeunit825.txt:816
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PaymentSetupLoaded
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TestMessageShown AND DOPaymentConnectionSetup."Run in Test Mode"
- Source: Codeunit825.txt:822
- Table field references:
  - DOPaymentConnectionSetup -> Table 825 (DO Payment Connection Setup).Run in Test Mode [Field 4, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PaymentSetupLoaded) = True
    - Unresolved incoming values: TestMessageShown, DOPaymentConnectionSetup."Run in Test Mode"
  - Incoming path 2: IF (PaymentSetupLoaded) = False
    - Unresolved incoming values: TestMessageShown, DOPaymentConnectionSetup."Run in Test Mode"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.VoidSalesDoc

IF condition: VoidDOPaymentTransLogEntry.GET(TransEntryNo)
- Source: Codeunit825.txt:448
- Assignment provenance: path_specific; symbolic only, not evaluated
    - TransEntryNo := DOPaymentIntegrationMgt.VoidPayment(           DOPaymentTransLogEntry,           DOPaymentTransLogEntry."Credit Card No.",           PaymentInfo,           SalesHeader."Document Type",           SalesHeader."No.") (source line 441)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream DOPaymentTransLogEntry."Credit Card No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VoidDOPaymentTransLogEntry."Transaction Result" = VoidDOPaymentTransLogEntry."Transaction Result"::Success
- Source: Codeunit825.txt:449
- Table field references:
  - VoidDOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Success - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VoidDOPaymentTransLogEntry.GET(TransEntryNo)) = True
    - Unresolved incoming values: VoidDOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5902.InitOutstandingAmount

IF condition: (Quantity = 0) OR (CalcChargeableQty = 0)
- Source: Table5902.txt:2840
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity, CalcChargeableQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ServHeader."Prices Including VAT"
- Source: Table5902.txt:2848
- Table field references:
  - ServHeader -> Table 5900 (Service Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity = 0) OR (CalcChargeableQty = 0)) = False
    - Unresolved incoming values: ServHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: Table5902.txt:2849
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity = 0) OR (CalcChargeableQty = 0)) = False -> IF (NOT ServHeader."Prices Including VAT") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <> "Document Type"::"Credit Memo"
- Source: Table5902.txt:2867
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity = 0) OR (CalcChargeableQty = 0)) = False -> IF (NOT ServHeader."Prices Including VAT") = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
  - Incoming path 2: IF ((Quantity = 0) OR (CalcChargeableQty = 0)) = False -> IF (NOT ServHeader."Prices Including VAT") = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False
  - Incoming path 3: IF ((Quantity = 0) OR (CalcChargeableQty = 0)) = False -> IF (NOT ServHeader."Prices Including VAT") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.CheckDecreaseBinContent

IF condition: "Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]
- Source: Table7302.txt:605
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = Location."Adjustment Bin Code"
- Source: Table7302.txt:609
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Allow Breakbulk"
- Source: Table7302.txt:622
- Table field references:
  - Location -> Table 14 (Location).Allow Breakbulk [Field 7308, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False
    - Unresolved incoming values: Location."Allow Breakbulk"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToPickBase < QtyBase
- Source: Table7302.txt:631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 630)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 630)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 630)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToPick = Qty
- Source: Table7302.txt:634
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 633)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 633)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 633)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - 5 additional incoming paths omitted.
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

### Table 904.GetAsmHeader

IF condition: (AsmHeader."Document Type" = "Assembly Document Type") AND          (AsmHeader."No." = "Assembly Document No.")
- Source: Table904.txt:985
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Document Type [Field 1, Option]
  - AsmHeader -> Table 900 (Assembly Header).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader."Document Type", AsmHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.UpdateAsmBinCode

IF condition: ChangeBinCode(NewBinCode)
- Source: Table904.txt:217
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewBinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.UpdateQtyToAsm

IF condition: ChangeQtyToAsm(NewQtyToAsm)
- Source: Table904.txt:173
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewQtyToAsm
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.SetNoSeriesLineFilter

IF condition: StartDate = 0D
- Source: Codeunit396.txt:341
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine.FINDLAST
- Source: Codeunit396.txt:347
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate = 0D) = True
    - Unresolved incoming values: NoSeriesLine.FINDLAST
  - Incoming path 2: IF (StartDate = 0D) = False
    - Unresolved incoming values: NoSeriesLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.CalculateTax

IF condition: NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity = 0))
- Source: Codeunit398.txt:43
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Amount, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: Codeunit398.txt:48
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: Codeunit398.txt:57
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: Codeunit398.txt:68
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Codeunit398.txt:72
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:79
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:83
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:95
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:96
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: Codeunit398.txt:110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - 77 additional incoming paths omitted.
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

### Codeunit 80.GetSalesLines

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit80.txt:3844
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLinesTemp

IF condition: TotalSalesLineLCY.Amount = 0
- Source: Codeunit80.txt:3878
- Table field references:
  - TotalSalesLineLCY -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalSalesLineLCY.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine."VAT %" = 0
- Source: Codeunit80.txt:3883
- Table field references:
  - TotalSalesLine -> Table 37 (Sales Line).VAT % [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalSalesLineLCY.Amount = 0) = True
    - Unresolved incoming values: TotalSalesLine."VAT %"
  - Incoming path 2: IF (TotalSalesLineLCY.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CalcSalesDocAmountForPostedDoc

CASE condition: SalesHeader."Document Type"
- Source: Codeunit825.txt:580
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvoiceHeader.FINDSET
- Source: Codeunit825.txt:592
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order)
    - Unresolved incoming values: SalesInvoiceHeader.FINDSET
  - Incoming path 2: CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice)
    - Unresolved incoming values: SalesInvoiceHeader.FINDSET
  - Incoming path 3: CASE SalesHeader."Document Type" unmatched
    - Unresolved incoming values: SalesInvoiceHeader.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CheckCreditCardData

IF condition: IntValue1 > IntValue2
- Source: Codeunit825.txt:527
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IntValue1, IntValue2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IntValue1 = IntValue2
- Source: Codeunit825.txt:530
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IntValue1 > IntValue2) = True
    - Unresolved incoming values: IntValue1, IntValue2
  - Incoming path 2: IF (IntValue1 > IntValue2) = False
    - Unresolved incoming values: IntValue1, IntValue2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IntValue1 > IntValue2
- Source: Codeunit825.txt:533
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IntValue1 > IntValue2) = True -> IF (IntValue1 = IntValue2) = True
    - Unresolved incoming values: IntValue1, IntValue2
  - Incoming path 2: IF (IntValue1 > IntValue2) = False -> IF (IntValue1 = IntValue2) = True
    - Unresolved incoming values: IntValue1, IntValue2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 826.CreatePayment

IF condition: NOT ParentDOPaymentTransLogEntry.ISEMPTY
- Source: Codeunit826.txt:176
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ParentDOPaymentTransLogEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TransactionType
- Source: Codeunit826.txt:196
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISNULLGUID(ParentTransGuid)
- Source: Codeunit826.txt:207
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ParentDOPaymentTransLogEntry.ISEMPTY) = False -> CASE TransactionType IN (TransactionType::Void)
    - Unresolved incoming values: ParentTransGuid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.Amount = 0
- Source: Codeunit826.txt:218
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Amount [Field 9, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ParentDOPaymentTransLogEntry.ISEMPTY) = True -> CASE TransactionType IN (TransactionType::Authorization)
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
  - Incoming path 2: IF (NOT ParentDOPaymentTransLogEntry.ISEMPTY) = True -> CASE TransactionType IN (TransactionType::Capture)
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
  - Incoming path 3: IF (NOT ParentDOPaymentTransLogEntry.ISEMPTY) = True -> CASE TransactionType IN (TransactionType::Void) -> IF (ISNULLGUID(ParentTransGuid)) = True
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 829.UpdateExpirationInAuthEntries

IF condition: DOPaymentSetup.GET
- Source: Codeunit829.txt:58
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentSetup."Days Before Auth. Expiry" <> 0
- Source: Codeunit829.txt:59
- Table field references:
  - DOPaymentSetup -> Table 826 (DO Payment Setup).Days Before Auth. Expiry [Field 3, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentSetup.GET) = True
    - Unresolved incoming values: DOPaymentSetup."Days Before Auth. Expiry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit829.txt:67
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentSetup.GET) = True -> IF (DOPaymentSetup."Days Before Auth. Expiry" <> 0) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (DOPaymentSetup.GET) = True -> IF (DOPaymentSetup."Days Before Auth. Expiry" <> 0) = False
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (DOPaymentSetup.GET) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 903.Reopen

IF condition: "Document Type" = "Document Type"::Order
- Source: Codeunit903.txt:61
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: Table37.txt:4901
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.InitRoundingPrecision

IF condition: GLSetup."Amount Rounding Precision" <> 0
- Source: Table4.txt:325
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unit-Amount Rounding Precision" <> 0
- Source: Table4.txt:329
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unit-Amount Rounding Precision [Field 74, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Amount Rounding Precision" <> 0) = True
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
  - Incoming path 2: IF (GLSetup."Amount Rounding Precision" <> 0) = False
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5902.GetServHeader

IF condition: ("Document Type" <> ServHeader."Document Type") OR ("Document No." <> ServHeader."No.")
- Source: Table5902.txt:2526
- Table field references:
  - ServHeader -> Table 5900 (Service Header).Document Type [Field 1, Option]
  - ServHeader -> Table 5900 (Service Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServHeader."Currency Code" = ''
- Source: Table5902.txt:2528
- Table field references:
  - ServHeader -> Table 5900 (Service Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Document Type" <> ServHeader."Document Type") OR ("Document No." <> ServHeader."No.")) = True
    - Unresolved incoming values: ServHeader."Currency Code"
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

### Table 7302.GetLocation

IF condition: Location.Code <> LocationCode
- Source: Table7302.txt:727
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location.Code, LocationCode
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

### Table 7354.GetItem

IF condition: ItemNo <> Item."No."
- Source: Table7354.txt:376
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.GetLocation

IF condition: Location.Code <> LocationCode
- Source: Table7354.txt:538
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.ChangeBinCode

IF condition: AsmHeader."Bin Code" = NewBinCode
- Source: Table904.txt:419
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Bin Code [Field 33, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader."Bin Code", NewBinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.ChangeQtyToAsm

IF condition: AsmHeader."Quantity to Assemble" = NewQtyToAsm
- Source: Table904.txt:361
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Quantity to Assemble [Field 46, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader."Quantity to Assemble", NewQtyToAsm
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetIntegerPos

IF condition: No <> ''
- Source: Codeunit396.txt:468
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsDigit
- Source: Codeunit396.txt:472
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True
    - Unresolved incoming values: IsDigit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndPos = 0
- Source: Codeunit396.txt:473
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True -> IF (IsDigit) = True
    - Unresolved incoming values: EndPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.ReplaceNoText

IF condition: StartPos > 1
- Source: Codeunit396.txt:434
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndPos < STRLEN(No)
- Source: Codeunit396.txt:436
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True
    - Unresolved incoming values: EndPos, No
  - Incoming path 2: IF (StartPos > 1) = False
    - Unresolved incoming values: EndPos, No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FixedLength > OldLength
- Source: Codeunit396.txt:440
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldLength > NewLength
- Source: Codeunit396.txt:442
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo) > 20
- Source: Codeunit396.txt:444
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CreatePrepaymentLines

IF condition: NOT FIND('+')
- Source: Codeunit80.txt:5419
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit80.txt:5425
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" <> 100
- Source: Codeunit80.txt:5434
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit80.txt:5435
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrePmtTestRun
- Source: Codeunit80.txt:5457
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched
    - Unresolved incoming values: PrePmtTestRun
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt Amt to Deduct" <> 0
- Source: Codeunit80.txt:5462
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: Codeunit80.txt:5463
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Compress Prepayment"
- Source: Codeunit80.txt:5471
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Compress Prepayment [Field 132, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - Incoming path 2: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempLineFound
- Source: Codeunit80.txt:5476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 5474)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 5474)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 5474)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" < TempPrepmtSalesLine."Prepayment %"
- Source: Codeunit80.txt:5485
- Table field references:
  - TempPrepmtSalesLine -> Table 37 (Sales Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompleteFunctionality
- Source: Codeunit80.txt:5494
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempExtTextLine.FIND('-')
- Source: Codeunit80.txt:5519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.MergeSaleslines

IF condition: FIND('-')
- Source: Codeunit80.txt:5848
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit80.txt:5857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLines2

IF condition: OldSalesLine.FINDSET
- Source: Codeunit80.txt:3908
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldSalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: Codeunit80.txt:3912
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit80.txt:3919
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineQty <> 0
- Source: Codeunit80.txt:3927
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General)
    - Unresolved incoming values: SalesLineQty
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing)
    - Unresolved incoming values: SalesLineQty
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesLineQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine.Amount <> 0) AND NOT RoundingLineInserted
- Source: Codeunit80.txt:3928
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine.Amount = 0
- Source: Codeunit80.txt:3929
- Table field references:
  - TotalSalesLine -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine."VAT %" <> SalesLine."VAT %"
- Source: Codeunit80.txt:3932
- Table field references:
  - TotalSalesLine.VAT % VAT %: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND CalcAdCostLCY
- Source: Codeunit80.txt:3936
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertSalesLine
- Source: Codeunit80.txt:3945
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - Incoming path 3: CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: Codeunit80.txt:3949
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: CASE 
    - Unresolved incoming values: RoundingLineInserted
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLineRetrieved AND SalesSetup."Invoice Rounding"
- Source: Codeunit80.txt:3954
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 3953)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 3953)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 3: CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 3953)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 826.CreateProxyContext

IF condition: NOT DOPaymentConnectionSetup.GET
- Source: Codeunit826.txt:85
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentConnectionSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DOPaymentConnectionSetup.Active
- Source: Codeunit826.txt:87
- Table field references:
  - DOPaymentConnectionSetup -> Table 825 (DO Payment Connection Setup).Active [Field 2, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DOPaymentConnectionSetup.GET) = True
    - Unresolved incoming values: DOPaymentConnectionSetup.Active
  - Incoming path 2: IF (NOT DOPaymentConnectionSetup.GET) = False
    - Unresolved incoming values: DOPaymentConnectionSetup.Active
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateNewProxyContext(DOPaymentConnectionSetup,ProxyContext)
- Source: Codeunit826.txt:89
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DOPaymentConnectionSetup.GET) = True -> IF (NOT DOPaymentConnectionSetup.Active) = True
    - Unresolved incoming values: DOPaymentConnectionSetup, ProxyContext
  - Incoming path 2: IF (NOT DOPaymentConnectionSetup.GET) = False -> IF (NOT DOPaymentConnectionSetup.Active) = True
    - Unresolved incoming values: DOPaymentConnectionSetup, ProxyContext
  - Incoming path 3: IF (NOT DOPaymentConnectionSetup.GET) = True -> IF (NOT DOPaymentConnectionSetup.Active) = False
    - Unresolved incoming values: DOPaymentConnectionSetup, ProxyContext
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 829.CompleteTransLogEntry

IF condition: NOT TransactionResult.IsSuccess
- Source: Codeunit829.txt:134
- Table field references:
  - TransactionResult.IsSuccess: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransactionResult.IsSuccess
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry."Transaction Description" = ''
- Source: Codeunit829.txt:139
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Description [Field 8, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransactionResult.IsSuccess) = True
    - DOPaymentTransLogEntry."Transaction Description" := COPYSTR(STRSUBSTNO(Text001,TransactionResult.LastErrorCode,TransactionResult.               LastErrorMessage),1,MAXSTRLEN(DOPaymentTransLogEntry."Transaction Description")) (source line 136)
      - Upstream Text001 has no tracked assignment on this path
      - Upstream TransactionResult.LastErrorCode has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry."Transaction Description" = ''
- Source: Codeunit829.txt:145
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Description [Field 8, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransactionResult.IsSuccess) = False
    - DOPaymentTransLogEntry."Transaction Description" := COPYSTR(TransactionResult.Description,1,MAXSTRLEN(DOPaymentTransLogEntry.               "Transaction Description")) (source line 143)
      - Upstream TransactionResult.Description has no tracked assignment on this path
      - Depends on DOPaymentTransLogEntry."Transaction Description" assigned COPYSTR(TransactionResult.Description,1,MAXSTRLEN(DOPaymentTransLogEntry.               "Transaction Description")) at line 143
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 829.InitializeTransactionLogEntry

IF condition: NOT ParentDOPaymentTransLogEntry.ISEMPTY
- Source: Codeunit829.txt:183
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ParentDOPaymentTransLogEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 904.Reopen

IF condition: WhseRqst.FINDSET
- Source: Codeunit904.txt:65
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsePickRqst.FIND('-')
- Source: Codeunit904.txt:74
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRqst.FINDSET) = True
  - Incoming path 2: IF (WhseRqst.FINDSET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtLCYToFCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:136
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:141
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: Table330.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ("Relational Currency Code" = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: Table330.txt:154
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: Table330.txt:164
- Assignment provenance: no tracked prior explicit assignment found.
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

### Table 900.ValidateBinCode

IF condition: "Bin Code" <> ''
- Source: Table900.txt:1082
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity < 0
- Source: Table900.txt:1083
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Assemble to Order"
- Source: Table900.txt:1088
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True -> IF (Quantity < 0) = True
  - Incoming path 2: IF ("Bin Code" <> '') = True -> IF (Quantity < 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.PrepmtGetAnyExtText

IF condition: NOT GLAcc."Automatic Ext. Texts"
- Source: Codeunit378.txt:205
- Table field references:
  - GLAcc -> Table 15 (G/L Account).Automatic Ext. Texts [Field 49, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLAcc."Automatic Ext. Texts"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TabNo
- Source: Codeunit378.txt:210
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadLines(ExtTextHeader,DocumentDate,LanguageCode)
- Source: Codeunit378.txt:220
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLAcc."Automatic Ext. Texts") = True -> CASE TabNo IN (DATABASE::"Sales Invoice Line")
    - Unresolved incoming values: ExtTextHeader, DocumentDate, LanguageCode
  - Incoming path 2: IF (NOT GLAcc."Automatic Ext. Texts") = True -> CASE TabNo IN (DATABASE::"Sales Cr.Memo Line")
    - Unresolved incoming values: ExtTextHeader, DocumentDate, LanguageCode
  - Incoming path 3: IF (NOT GLAcc."Automatic Ext. Texts") = True -> CASE TabNo IN (DATABASE::"Purch. Inv. Line")
    - Unresolved incoming values: ExtTextHeader, DocumentDate, LanguageCode
  - 7 additional incoming paths omitted.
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

### Codeunit 7302.FindBin

IF condition: ZoneCode <> ''
- Source: Codeunit7302.txt:1522
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ZoneCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.FindBinContent

IF condition: ZoneCode <> ''
- Source: Codeunit7302.txt:1540
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ZoneCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7317.CheckBinTypeCode

IF condition: NOT Location."Directed Put-away and Pick"
- Source: Codeunit7317.txt:38
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinCode = Location."Adjustment Bin Code"
- Source: Codeunit7317.txt:41
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: BinCode, Location."Adjustment Bin Code"
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: BinCode, Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceTable
- Source: Codeunit7317.txt:47
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: BinCodeFieldCaption
- Source: Codeunit7317.txt:62
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: BinCodeFieldCaption
- Source: Codeunit7317.txt:70
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: BinCodeFieldCaption
- Source: Codeunit7317.txt:78
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AdditionalIdentifier
- Source: Codeunit7317.txt:88
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AdditionalIdentifier = ServiceLine."Document Type"::Invoice
- Source: Codeunit7317.txt:95
- Table field references:
  - ServiceLine -> Table 5902 (Service Line).Document Type [Field 1, Option]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = False -> IF (BinCode = Location."Adjustment Bin Code") = False -> CASE SourceTable IN (DATABASE::"Service Line")
    - Unresolved incoming values: AdditionalIdentifier, ServiceLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.DivideAmount

IF condition: RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")
- Source: Codeunit80.txt:3541
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RoundingLineInserted, RoundingLineNo, SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: Codeunit80.txt:3553
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.FIND
- Source: Codeunit80.txt:3556
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineQty <> Quantity
- Source: Codeunit80.txt:3561
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: SalesLineQty, Quantity
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: SalesLineQty, Quantity
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: SalesLineQty, Quantity
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)
- Source: Codeunit80.txt:3565
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Inv. Disc. Base Amount [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit80.txt:3566
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Codeunit80.txt:3580
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR                ("Line Amount" = 0)
- Source: Codeunit80.txt:3581
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: Codeunit80.txt:3598
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Codeunit80.txt:3614
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: Codeunit80.txt:3615
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine."VAT Base" = 0
- Source: Codeunit80.txt:3626
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).VAT Base [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: Codeunit80.txt:3634
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - Incoming path 2: IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - Incoming path 3: IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.DividePrepmtAmountLCY

IF condition: FINDSET
- Source: Codeunit80.txt:5574
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Codeunit80.txt:6174
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetSalesLineAdjCostLCY

CASE condition: TRUE
- Source: Codeunit80.txt:3967
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > "Qty. to Ship"
- Source: Codeunit80.txt:3974
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice])
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > "Return Qty. to Receive"
- Source: Codeunit80.txt:3980
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InsertedPrepmtVATBaseToDeduct

IF condition: "Document Type" = "Document Type"::Order
- Source: Codeunit80.txt:5554
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InvoiceRounding

IF condition: InvoiceRoundingAmount <> 0
- Source: Codeunit80.txt:3768
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvoiceRoundingAmount := -ROUND(           TotalSalesLine."Amount Including VAT" -           ROUND(             TotalSalesLine."Amount Including VAT",             Currency."Invoice Rounding Precision",             Currency.InvoiceRoundingDirection),           Curr… (source line 3760)
      - Upstream TotalSalesLine."Amount Including VAT" has no tracked assignment on this path
      - Upstream Currency."Invoice Rounding Precision" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseTempData
- Source: Codeunit80.txt:3775
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True
    - Unresolved incoming values: UseTempData
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit80.txt:3784
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Codeunit80.txt:3788
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseTempData
- Source: Codeunit80.txt:3799
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: UseTempData
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: UseTempData
  - Incoming path 3: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: UseTempData
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.MAX

IF condition: number1 > number2
- Source: Codeunit80.txt:6303
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: number1, number2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.RoundAmount

IF condition: "Units per Parcel" > 0
- Source: Codeunit80.txt:3658
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" <> ''
- Source: Codeunit80.txt:3666
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF ("Units per Parcel" > 0) = False
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Posting Date" = 0D
- Source: Codeunit80.txt:3667
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Posting Date"
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::" "
- Source: Codeunit80.txt:3682
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = False
    - Unresolved incoming values: Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No." <> '')
- Source: Codeunit80.txt:3683
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = False -> IF (Type <> Type::" ") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoVAT
- Source: Codeunit80.txt:3696
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = False -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.TestGetShipmentPPmtAmtToDeduct

IF condition: SalesLine2.ISEMPTY
- Source: Codeunit80.txt:5995
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2.FINDSET
- Source: Codeunit80.txt:5999
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True
    - Unresolved incoming values: SalesLine2.FINDSET
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False
    - Unresolved incoming values: SalesLine2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSalesShptLine.INSERT
- Source: Codeunit80.txt:6005
- Table field references:
  - TempSalesShptLine.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True
    - Unresolved incoming values: TempSalesShptLine.INSERT
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True
    - Unresolved incoming values: TempSalesShptLine.INSERT
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False
    - Unresolved incoming values: TempSalesShptLine.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLine."Order Line No.")
- Source: Codeunit80.txt:6007
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - SalesShptLine -> Table 111 (Sales Shipment Line).Order No. [Field 65, Code20]
  - SalesShptLine -> Table 111 (Sales Shipment Line).Order Line No. [Field 66, Integer]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True
    - Unresolved incoming values: SalesLine2."Document Type", SalesShptLine."Order No.", SalesShptLine."Order Line No."
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True
    - Unresolved incoming values: SalesLine2."Document Type", SalesShptLine."Order No.", SalesShptLine."Order Line No."
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False -> IF (TempSalesShptLine.INSERT) = True
    - Unresolved incoming values: SalesLine2."Document Type", SalesShptLine."Order No.", SalesShptLine."Order Line No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSalesLine3.FINDSET
- Source: Codeunit80.txt:6021
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True
    - Unresolved incoming values: TempSalesLine3.FINDSET
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True
    - Unresolved incoming values: TempSalesLine3.FINDSET
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True
    - Unresolved incoming values: TempSalesLine3.FINDSET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct
- Source: Codeunit80.txt:6030
- Table field references:
  - TempTotalSalesLine -> Table 37 (Sales Line).Prepmt Amt to Deduct [Field 121, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempTotalSalesLine."Qty. to Invoice" = SalesLine2.Quantity - SalesLine2."Quantity Invoiced") AND                    (TempTotalSalesLine."Prepmt Amt to Deduct" <> MaxAmtToDeduct)
- Source: Codeunit80.txt:6033
- Table field references:
  - TempTotalSalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
  - TempTotalSalesLine -> Table 37 (Sales Line).Prepmt Amt to Deduct [Field 121, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True -> IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalSalesLine."Qty. to Invoice", SalesLine2.Quantity, SalesLine2."Quantity Invoiced", TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True -> IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalSalesLine."Qty. to Invoice", SalesLine2.Quantity, SalesLine2."Quantity Invoiced", TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True -> IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalSalesLine."Qty. to Invoice", SalesLine2.Quantity, SalesLine2."Quantity Invoiced", TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 826.CreateNewProxyContext

IF condition: DOPaymentConnectionDetails.GET
- Source: Codeunit826.txt:370
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentConnectionDetails.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentConnectionDetails.UserName.HASVALUE
- Source: Codeunit826.txt:373
- Table field references:
  - DOPaymentConnectionDetails -> Table 824 (DO Payment Connection Details).UserName [Field 2, BLOB]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentConnectionDetails.GET) = True
    - Unresolved incoming values: DOPaymentConnectionDetails.UserName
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

### Table 37.CalcVATAmountLines

IF condition: SalesHeader."Currency Code" = ''
- Source: Table37.txt:3973
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Table37.txt:3983
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calculation Type"::"Sales Tax"]
- Source: Table37.txt:3988
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0)
- Source: Table37.txt:3992
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: Table37.txt:4004
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table37.txt:4009
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table37.txt:4015
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General) -> IF ("Allow Invoice Disc.") = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General) -> IF ("Allow Invoice Disc.") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Table37.txt:4021
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipment No." = ''
- Source: Table37.txt:4025
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Return Receipt No." = ''
- Source: Table37.txt:4037
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table37.txt:4054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = True
  - Incoming path 2: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = False
  - Incoming path 3: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Receipt No." = '') = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Invoice Discount Calculation" <> SalesHeader."Invoice Discount Calculation"::Amount
- Source: Table37.txt:4057
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Invoice Discount Calculation [Field 121, Option]
- Option member: Invoice Discount Calculation::Amount - unverified; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = True -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation"
  - Incoming path 2: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = False -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation"
  - Incoming path 3: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Receipt No." = '') = True -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table37.txt:4065
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = True -> IF ("Allow Invoice Disc.") = True -> IF (SalesHeader."Invoice Discount Calculation" <> SalesHeader."Invoice Discount Calculation"::Amount) = True
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = False -> IF ("Allow Invoice Disc.") = True -> IF (SalesHeader."Invoice Discount Calculation" <> SalesHeader."Invoice Discount Calculation"::Amount) = True
  - Incoming path 3: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Receipt No." = '') = True -> IF ("Allow Invoice Disc.") = True -> IF (SalesHeader."Invoice Discount Calculation" <> SalesHeader."Invoice Discount Calculation"::Amount) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table37.txt:4071
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table37.txt:4082
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table37.txt:4089
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True -> IF ("Allow Invoice Disc.") = True
  - Incoming path 2: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = False -> IF ("Allow Invoice Disc.") = True
  - Incoming path 3: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True -> IF ("Allow Invoice Disc.") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table37.txt:4108
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE 
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE 
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Table37.txt:4109
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Table37.txt:4125
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Table37.txt:4153
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Table37.txt:4160
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Table37.txt:4172
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Includes Prepayment"
- Source: Table37.txt:4175
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T… -> IF (Positive) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Table37.txt:4197
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: Table37.txt:4208
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE  -> IF (SalesHeader."Prices Including VAT") = True -> CASE  -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE  -> IF (SalesHeader."Prices Including VAT") = True -> CASE  -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted AND (TotalVATAmount <> 0)
- Source: Table37.txt:4214
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4209)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4209
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4209)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4209
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4209)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4209
    - Unresolved incoming values: RoundingLineInserted
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.GET(SalesLine."VAT Identifier",SalesLine."VAT Calculation Type",              SalesLine."Tax Group Code",FALSE,SalesLine."Line Amount" >= 0)
- Source: Table37.txt:4215
- Table field references:
  - SalesLine -> Table 37 (Sales Line).VAT Identifier [Field 106, Code10]
  - SalesLine -> Table 37 (Sales Line).VAT Calculation Type [Field 77, Option]
  - SalesLine -> Table 37 (Sales Line).Tax Group Code [Field 87, Code10]
  - SalesLine -> Table 37 (Sales Line).Line Amount [Field 103, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: SalesLine."VAT Identifier", SalesLine."VAT Calculation Type", SalesLine."Tax Group Code", SalesLine."Line Amount"
  - Incoming path 2: CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: SalesLine."VAT Identifier", SalesLine."VAT Calculation Type", SalesLine."Tax Group Code", SalesLine."Line Amount"
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: SalesLine."VAT Identifier", SalesLine."VAT Calculation Type", SalesLine."Tax Group Code", SalesLine."Line Amount"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 828.GetData

IF condition: Data.HASVALUE
- Source: Table828.txt:49
- Table field references:
  - Data.HASVALUE: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Data.HASVALUE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 900.CheckBin

IF condition: "Bin Code" <> ''
- Source: Table900.txt:1027
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Directed Put-away and Pick"
- Source: Table900.txt:1029
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(              "Location Code","Bin Code",              "Item No.","Variant Code","Unit of Measure Code")
- Source: Table900.txt:1032
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True -> IF (NOT Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF ("Bin Code" <> '') = True -> IF (NOT Location."Directed Put-away and Pick") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 900.TestStatusOpen

IF condition: StatusCheckSuspended
- Source: Table900.txt:1205
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StatusCheckSuspended
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 296 — Reminder Line | DELETE | 1 | 0 |
| Table 303 — Finance Charge Memo Line | DELETE | 1 | 0 |
| Table 37 — Sales Line | DELETE | 2 | 0 |
| Table 39 — Purchase Line | DELETE | 3 | 0 |
| Table 5740 — Transfer Header | DELETE | 1 | 0 |
| Table 5745 — Transfer Shipment Line | DELETE | 1 | 0 |
| Table 5901 — Service Item Line | DELETE | 1 | 0 |
| Table 5902 — Service Line | DELETE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | DELETE | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | DELETE | 2 | 0 |
| Table 900 — Assembly Header | DELETE | 1 | 0 |
| Table 904 — Assemble-to-Order Link | DELETE | 2 | 0 |
| Table 246 — Requisition Line | DELETEALL | 1 | 0 |
| Table 280 — Extended Text Line | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 2 | 0 |
| Table 32 — Item Ledger Entry | DELETEALL | 1 | 0 |
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 3 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 4 | 0 |
| Table 37 — Sales Line | DELETEALL | 3 | 0 |
| Table 39 — Purchase Line | DELETEALL | 2 | 0 |
| Table 43 — Purch. Comment Line | DELETEALL | 2 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 3 | 0 |
| Table 50010 — External Document Line | DELETEALL | 1 | 1 |
| Table 5741 — Transfer Line | DELETEALL | 2 | 0 |
| Table 5748 — Inventory Comment Line | DELETEALL | 3 | 0 |
| Table 5765 — Warehouse Request | DELETEALL | 12 | 0 |
| Table 5770 — Warehouse Comment Line | DELETEALL | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | DELETEALL | 4 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 5 | 0 |
| Table 5901 — Service Item Line | DELETEALL | 3 | 0 |
| Table 5902 — Service Line | DELETEALL | 6 | 0 |
| Table 5906 — Service Comment Line | DELETEALL | 2 | 0 |
| Table 5912 — Service Document Log | DELETEALL | 2 | 0 |
| Table 5914 — Loaner Entry | DELETEALL | 1 | 0 |
| Table 5936 — Service Document Register | DELETEALL | 4 | 0 |
| Table 5950 — Service Order Allocation | DELETEALL | 1 | 0 |
| Table 5990 — Service Shipment Header | DELETEALL | 1 | 0 |
| Table 5991 — Service Shipment Line | DELETEALL | 1 | 0 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7325 — Whse. Pick Request | DELETEALL | 2 | 0 |
| Table 7604 — Where Used Base Calendar | DELETEALL | 1 | 0 |
| Table 825 — DO Payment Connection Setup | DELETEALL | 1 | 0 |
| Table 110 — Sales Shipment Header | INSERT | 3 | 0 |
| Table 111 — Sales Shipment Line | INSERT | 4 | 0 |
| Table 112 — Sales Invoice Header | INSERT | 3 | 0 |
| Table 113 — Sales Invoice Line | INSERT | 3 | 0 |
| Table 114 — Sales Cr.Memo Header | INSERT | 3 | 0 |
| Table 115 — Sales Cr.Memo Line | INSERT | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | INSERT | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | INSERT | 3 | 0 |
| Table 122 — Purch. Inv. Header | INSERT | 3 | 0 |
| Table 123 — Purch. Inv. Line | INSERT | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | INSERT | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | INSERT | 3 | 0 |
| Table 246 — Requisition Line | INSERT | 1 | 0 |
| Table 280 — Extended Text Line | INSERT | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 2 | 0 |
| Table 296 — Reminder Line | INSERT | 1 | 0 |
| Table 303 — Finance Charge Memo Line | INSERT | 1 | 0 |
| Table 32 — Item Ledger Entry | INSERT | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 4 | 0 |
| Table 337 — Reservation Entry | INSERT | 9 | 0 |
| Table 352 — Default Dimension | INSERT | 1 | 1 |
| Table 37 — Sales Line | INSERT | 7 | 0 |
| Table 39 — Purchase Line | INSERT | 7 | 0 |
| Table 43 — Purch. Comment Line | INSERT | 2 | 0 |
| Table 44 — Sales Comment Line | INSERT | 3 | 1 |
| Table 50010 — External Document Line | INSERT | 1 | 1 |
| Table 50016 — Sales Item Customer Register | INSERT | 1 | 1 |
| Table 5741 — Transfer Line | INSERT | 1 | 0 |
| Table 5744 — Transfer Shipment Header | INSERT | 1 | 0 |
| Table 5745 — Transfer Shipment Line | INSERT | 1 | 0 |
| Table 5748 — Inventory Comment Line | INSERT | 1 | 0 |
| Table 5765 — Warehouse Request | INSERT | 4 | 0 |
| Table 5770 — Warehouse Comment Line | INSERT | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | INSERT | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | INSERT | 2 | 0 |
| Table 5902 — Service Line | INSERT | 4 | 0 |
| Table 5936 — Service Document Register | INSERT | 1 | 0 |
| Table 5990 — Service Shipment Header | INSERT | 2 | 0 |
| Table 5991 — Service Shipment Line | INSERT | 2 | 0 |
| Table 5992 — Service Invoice Header | INSERT | 1 | 0 |
| Table 5993 — Service Invoice Line | INSERT | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | INSERT | 1 | 0 |
| Table 5995 — Service Cr.Memo Line | INSERT | 1 | 0 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6507 — Item Entry Relation | INSERT | 7 | 0 |
| Table 6508 — Value Entry Relation | INSERT | 2 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 5 | 0 |
| Table 6650 — Return Shipment Header | INSERT | 2 | 0 |
| Table 6651 — Return Shipment Line | INSERT | 2 | 0 |
| Table 6660 — Return Receipt Header | INSERT | 2 | 0 |
| Table 6661 — Return Receipt Line | INSERT | 2 | 0 |
| Table 7322 — Posted Whse. Shipment Header | INSERT | 1 | 0 |
| Table 7325 — Whse. Pick Request | INSERT | 1 | 0 |
| Table 7604 — Where Used Base Calendar | INSERT | 6 | 0 |
| Table 824 — DO Payment Connection Details | INSERT | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | INSERT | 1 | 0 |
| Table 900 — Assembly Header | INSERT | 2 | 0 |
| Table 901 — Assembly Line | INSERT | 4 | 0 |
| Table 904 — Assemble-to-Order Link | INSERT | 1 | 0 |
| Table 906 — Assembly Comment Line | INSERT | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | INSERT | 1 | 0 |
| Table 112 — Sales Invoice Header | MODIFY | 4 | 1 |
| Table 113 — Sales Invoice Line | MODIFY | 4 | 1 |
| Table 114 — Sales Cr.Memo Header | MODIFY | 4 | 1 |
| Table 115 — Sales Cr.Memo Line | MODIFY | 4 | 1 |
| Table 122 — Purch. Inv. Header | MODIFY | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | MODIFY | 1 | 0 |
| Table 17 — G/L Entry | MODIFY | 1 | 1 |
| Table 18 — Customer | MODIFY | 1 | 1 |
| Table 290 — VAT Amount Line | MODIFY | 8 | 0 |
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 336 — Tracking Specification | MODIFY | 2 | 0 |
| Table 337 — Reservation Entry | MODIFY | 10 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 1 |
| Table 36 — Sales Header | MODIFY | 12 | 1 |
| Table 37 — Sales Line | MODIFY | 31 | 1 |
| Table 38 — Purchase Header | MODIFY | 3 | 0 |
| Table 39 — Purchase Line | MODIFY | 17 | 0 |
| Table 420 — Handled IC Inbox Trans. | MODIFY | 2 | 0 |
| Table 50016 — Sales Item Customer Register | MODIFY | 1 | 1 |
| Table 5092 — Opportunity | MODIFY | 4 | 0 |
| Table 5093 — Opportunity Entry | MODIFY | 1 | 0 |
| Table 5740 — Transfer Header | MODIFY | 1 | 0 |
| Table 5741 — Transfer Line | MODIFY | 4 | 0 |
| Table 5765 — Warehouse Request | MODIFY | 8 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | MODIFY | 4 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 5 | 0 |
| Table 5900 — Service Header | MODIFY | 2 | 0 |
| Table 5901 — Service Item Line | MODIFY | 7 | 0 |
| Table 5902 — Service Line | MODIFY | 23 | 0 |
| Table 5907 — Service Ledger Entry | MODIFY | 2 | 0 |
| Table 5941 — Service Item Component | MODIFY | 1 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 3 | 0 |
| Table 6651 — Return Shipment Line | MODIFY | 1 | 0 |
| Table 6661 — Return Receipt Line | MODIFY | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | MODIFY | 6 | 1 |
| Table 7321 — Warehouse Shipment Line | MODIFY | 2 | 0 |
| Table 7325 — Whse. Pick Request | MODIFY | 2 | 0 |
| Table 824 — DO Payment Connection Details | MODIFY | 1 | 0 |
| Table 825 — DO Payment Connection Setup | MODIFY | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | MODIFY | 12 | 0 |
| Table 900 — Assembly Header | MODIFY | 8 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 1 | 1 |
| Table 37 — Sales Line | MODIFYALL | 1 | 0 |
| Table 39 — Purchase Line | MODIFYALL | 1 | 0 |
| Table 5767 — Warehouse Activity Line | MODIFYALL | 1 | 0 |
| Table 5902 — Service Line | MODIFYALL | 1 | 0 |
| Table 7302 — Bin Content | MODIFYALL | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | MODIFYALL | 1 | 0 |
| Table 7325 — Whse. Pick Request | MODIFYALL | 1 | 0 |
| Table 1001 — Job Task | READ | 1 | 0 |
| Table 1003 — Job Planning Line | READ | 12 | 0 |
| Table 110 — Sales Shipment Header | READ | 8 | 1 |
| Table 1108 — Cost Accounting Setup | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 30 | 0 |
| Table 112 — Sales Invoice Header | READ | 15 | 1 |
| Table 113 — Sales Invoice Line | READ | 14 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 5 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 10 | 1 |
| Table 120 — Purch. Rcpt. Header | READ | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 15 | 0 |
| Table 122 — Purch. Inv. Header | READ | 6 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 3 | 0 |
| Table 13 — Salesperson/Purchaser | READ | 4 | 1 |
| Table 14 — Location | READ | 61 | 1 |
| Table 15 — G/L Account | READ | 22 | 0 |
| Table 156 — Resource | READ | 13 | 1 |
| Table 167 — Job | READ | 3 | 0 |
| Table 17 — G/L Entry | READ | 19 | 1 |
| Table 18 — Customer | READ | 43 | 1 |
| Table 200 — Work Type | READ | 2 | 0 |
| Table 204 — Unit of Measure | READ | 3 | 0 |
| Table 205 — Resource Unit of Measure | READ | 3 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 75 | 0 |
| Table 222 — Ship-to Address | READ | 8 | 1 |
| Table 224 — Order Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 2 | 1 |
| Table 23 — Vendor | READ | 23 | 1 |
| Table 230 — Source Code | READ | 3 | 0 |
| Table 242 — Source Code Setup | READ | 17 | 0 |
| Table 246 — Requisition Line | READ | 5 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 42 | 0 |
| Table 252 — General Posting Setup | READ | 8 | 0 |
| Table 27 — Item | READ | 59 | 1 |
| Table 270 — Bank Account | READ | 4 | 0 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 289 — Payment Method | READ | 5 | 0 |
| Table 290 — VAT Amount Line | READ | 6 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 3 — Payment Terms | READ | 9 | 0 |
| Table 30 — Item Translation | READ | 2 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 308 — No. Series | READ | 22 | 1 |
| Table 309 — No. Series Line | READ | 21 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 42 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 25 | 1 |
| Table 313 — Inventory Setup | READ | 19 | 1 |
| Table 319 — Tax Area Line | READ | 12 | 0 |
| Table 32 — Item Ledger Entry | READ | 129 | 1 |
| Table 322 — Tax Detail | READ | 27 | 0 |
| Table 323 — VAT Business Posting Group | READ | 6 | 1 |
| Table 325 — VAT Posting Setup | READ | 8 | 0 |
| Table 330 — Currency Exchange Rate | READ | 4 | 0 |
| Table 336 — Tracking Specification | READ | 42 | 0 |
| Table 337 — Reservation Entry | READ | 205 | 1 |
| Table 339 — Item Application Entry | READ | 10 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 352 — Default Dimension | READ | 10 | 1 |
| Table 36 — Sales Header | READ | 82 | 1 |
| Table 37 — Sales Line | READ | 506 | 1 |
| Table 38 — Purchase Header | READ | 18 | 0 |
| Table 39 — Purchase Line | READ | 325 | 1 |
| Table 4 — Currency | READ | 25 | 0 |
| Table 409 — SMTP Mail Setup | READ | 1 | 1 |
| Table 410 — IC G/L Account | READ | 4 | 0 |
| Table 413 — IC Partner | READ | 14 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 9 | 0 |
| Table 43 — Purch. Comment Line | READ | 13 | 0 |
| Table 436 — IC Inbox Purchase Header | READ | 6 | 0 |
| Table 44 — Sales Comment Line | READ | 20 | 0 |
| Table 454 — Approval Entry | READ | 34 | 0 |
| Table 480 — Dimension Set Entry | READ | 9 | 1 |
| Table 50 — Accounting Period | READ | 1 | 0 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 5050 — Contact | READ | 53 | 0 |
| Table 5054 — Contact Business Relation | READ | 104 | 0 |
| Table 5092 — Opportunity | READ | 10 | 0 |
| Table 5093 — Opportunity Entry | READ | 4 | 0 |
| Table 5105 — Customer Template | READ | 5 | 0 |
| Table 5401 — Item Variant | READ | 3 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 6 | 0 |
| Table 5404 — Item Unit of Measure | READ | 5 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 11 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 11 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 9 | 0 |
| Table 5600 — Fixed Asset | READ | 4 | 0 |
| Table 5603 — FA Setup | READ | 2 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 2 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 3 | 0 |
| Table 5714 — Responsibility Center | READ | 6 | 1 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 2 | 0 |
| Table 5723 — Product Group | READ | 4 | 1 |
| Table 5740 — Transfer Header | READ | 3 | 0 |
| Table 5741 — Transfer Line | READ | 52 | 1 |
| Table 5744 — Transfer Shipment Header | READ | 4 | 1 |
| Table 5745 — Transfer Shipment Line | READ | 3 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5747 — Transfer Receipt Line | READ | 1 | 0 |
| Table 5748 — Inventory Comment Line | READ | 10 | 0 |
| Table 5765 — Warehouse Request | READ | 89 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 72 | 0 |
| Table 5769 — Warehouse Setup | READ | 11 | 1 |
| Table 5770 — Warehouse Comment Line | READ | 13 | 1 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5790 — Shipping Agent Services | READ | 9 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 34 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 46 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 74 | 0 |
| Table 5813 — Inventory Posting Setup | READ | 4 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 4 | 0 |
| Table 5900 — Service Header | READ | 10 | 0 |
| Table 5901 — Service Item Line | READ | 115 | 0 |
| Table 5902 — Service Line | READ | 205 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5905 — Service Cost | READ | 8 | 0 |
| Table 5906 — Service Comment Line | READ | 4 | 0 |
| Table 5907 — Service Ledger Entry | READ | 9 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 16 | 1 |
| Table 5912 — Service Document Log | READ | 4 | 0 |
| Table 5913 — Loaner | READ | 1 | 0 |
| Table 5914 — Loaner Entry | READ | 7 | 0 |
| Table 5917 — Fault Reason Code | READ | 4 | 0 |
| Table 5927 — Repair Status | READ | 1 | 0 |
| Table 5936 — Service Document Register | READ | 19 | 0 |
| Table 5940 — Service Item | READ | 6 | 0 |
| Table 5941 — Service Item Component | READ | 3 | 0 |
| Table 5950 — Service Order Allocation | READ | 4 | 0 |
| Table 5965 — Service Contract Header | READ | 14 | 0 |
| Table 5966 — Contract Group | READ | 1 | 0 |
| Table 5990 — Service Shipment Header | READ | 16 | 0 |
| Table 5991 — Service Shipment Line | READ | 15 | 0 |
| Table 5992 — Service Invoice Header | READ | 2 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 9 | 1 |
| Table 6504 — Serial No. Information | READ | 10 | 0 |
| Table 6505 — Lot No. Information | READ | 10 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 69 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 80 | 0 |
| Table 6635 — Return Reason | READ | 2 | 0 |
| Table 6650 — Return Shipment Header | READ | 3 | 0 |
| Table 6651 — Return Shipment Line | READ | 12 | 0 |
| Table 6660 — Return Receipt Header | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 15 | 0 |
| Table 7 — Standard Text | READ | 2 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 19 | 1 |
| Table 7302 — Bin Content | READ | 73 | 0 |
| Table 7303 — Bin Type | READ | 2 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 18 | 0 |
| Table 7312 — Warehouse Entry | READ | 22 | 1 |
| Table 7316 — Warehouse Receipt Header | READ | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 54 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 5 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 32 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 141 | 1 |
| Table 7322 — Posted Whse. Shipment Header | READ | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7325 — Whse. Pick Request | READ | 13 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 6 | 0 |
| Table 7354 — Bin | READ | 20 | 0 |
| Table 7601 — Base Calendar Change | READ | 10 | 1 |
| Table 7602 — Customized Calendar Change | READ | 11 | 0 |
| Table 77 — Report Selections | READ | 7 | 0 |
| Table 79 — Company Information | READ | 10 | 0 |
| Table 80 — Gen. Journal Template | READ | 1 | 0 |
| Table 824 — DO Payment Connection Details | READ | 4 | 0 |
| Table 825 — DO Payment Connection Setup | READ | 6 | 0 |
| Table 826 — DO Payment Setup | READ | 3 | 0 |
| Table 827 — DO Payment Credit Card | READ | 2 | 0 |
| Table 828 — DO Payment Credit Card Number | READ | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | READ | 24 | 0 |
| Table 83 — Item Journal Line | READ | 4 | 0 |
| Table 9 — Country/Region | READ | 2 | 1 |
| Table 90 — BOM Component | READ | 5 | 0 |
| Table 900 — Assembly Header | READ | 12 | 0 |
| Table 901 — Assembly Line | READ | 61 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 8 | 0 |
| Table 905 — Assembly Setup | READ | 7 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 91 — User Setup | READ | 17 | 1 |
| Table 911 — Posted Assembly Line | READ | 7 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 2 | 0 |
| Table 92 — Customer Posting Group | READ | 11 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 28 | 1 |
| Table 99000754 — Work Center | READ | 13 | 0 |
| Table 99000758 — Machine Center | READ | 5 | 0 |
| Table 99000764 — Routing Line | READ | 7 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 99000880 — Order Promising Line | READ | 4 | 0 |
| Table 110 — Sales Shipment Header | REF | 4 | 0 |
| Table 111 — Sales Shipment Line | REF | 7 | 0 |
| Table 112 — Sales Invoice Header | REF | 3 | 0 |
| Table 113 — Sales Invoice Line | REF | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 2 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 4 | 0 |
| Table 122 — Purch. Inv. Header | REF | 2 | 0 |
| Table 123 — Purch. Inv. Line | REF | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 2 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 20 | 1 |
| Table 14 — Location | REF | 3 | 0 |
| Table 15 — G/L Account | REF | 4 | 0 |
| Table 167 — Job | REF | 12 | 0 |
| Table 18 — Customer | REF | 14 | 0 |
| Table 210 — Job Journal Line | REF | 2 | 0 |
| Table 23 — Vendor | REF | 5 | 0 |
| Table 27 — Item | REF | 3 | 0 |
| Table 32 — Item Ledger Entry | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 7 | 0 |
| Table 37 — Sales Line | REF | 58 | 1 |
| Table 38 — Purchase Header | REF | 7 | 0 |
| Table 39 — Purchase Line | REF | 39 | 0 |
| Table 5071 — Campaign | REF | 12 | 0 |
| Table 5105 — Customer Template | REF | 5 | 0 |
| Table 5401 — Item Variant | REF | 1 | 0 |
| Table 5405 — Production Order | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 9 | 0 |
| Table 5407 — Prod. Order Component | REF | 23 | 0 |
| Table 5714 — Responsibility Center | REF | 26 | 0 |
| Table 5741 — Transfer Line | REF | 25 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 2 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 3 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 2 | 0 |
| Table 5902 — Service Line | REF | 30 | 0 |
| Table 5903 — Service Order Type | REF | 6 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 6 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6650 — Return Shipment Header | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 3 | 0 |
| Table 6660 — Return Receipt Header | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 3 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7316 — Warehouse Receipt Header | REF | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 7 | 0 |
| Table 7320 — Warehouse Shipment Header | REF | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 10 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 7 | 0 |
| Table 900 — Assembly Header | REF | 7 | 0 |
| Table 901 — Assembly Line | REF | 15 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000754 — Work Center | REF | 5 | 0 |
| Table 99000758 — Machine Center | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 7 | 0 |
| Table 1001 — Job Task | RELATION | 2 | 0 |
| Table 110 — Sales Shipment Header | RELATION | 1 | 0 |
| Table 112 — Sales Invoice Header | RELATION | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | RELATION | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | RELATION | 1 | 0 |
| Table 122 — Purch. Inv. Header | RELATION | 2 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | RELATION | 1 | 0 |
| Table 130 — Incoming Document | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 66 | 0 |
| Table 15 — G/L Account | RELATION | 16 | 0 |
| Table 152 — Resource Group | RELATION | 1 | 0 |
| Table 156 — Resource | RELATION | 9 | 0 |
| Table 167 — Job | RELATION | 6 | 0 |
| Table 18 — Customer | RELATION | 41 | 1 |
| Table 200 — Work Type | RELATION | 2 | 0 |
| Table 204 — Unit of Measure | RELATION | 2 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 2 | 0 |
| Table 222 — Ship-to Address | RELATION | 7 | 1 |
| Table 224 — Order Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 42 | 1 |
| Table 23 — Vendor | RELATION | 7 | 0 |
| Table 231 — Reason Code | RELATION | 3 | 0 |
| Table 233 — Item Journal Batch | RELATION | 2 | 1 |
| Table 250 — Gen. Business Posting Group | RELATION | 7 | 1 |
| Table 251 — Gen. Product Posting Group | RELATION | 3 | 0 |
| Table 258 — Transaction Type | RELATION | 7 | 0 |
| Table 259 — Transport Method | RELATION | 7 | 0 |
| Table 27 — Item | RELATION | 61 | 0 |
| Table 270 — Bank Account | RELATION | 3 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 7 | 0 |
| Table 284 — Area | RELATION | 9 | 0 |
| Table 285 — Transaction Specification | RELATION | 7 | 0 |
| Table 289 — Payment Method | RELATION | 3 | 0 |
| Table 291 — Shipping Agent | RELATION | 7 | 0 |
| Table 3 — Payment Terms | RELATION | 5 | 0 |
| Table 308 — No. Series | RELATION | 22 | 0 |
| Table 318 — Tax Area | RELATION | 6 | 0 |
| Table 321 — Tax Group | RELATION | 3 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 5 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 340 — Customer Discount Group | RELATION | 4 | 0 |
| Table 348 — Dimension | RELATION | 32 | 1 |
| Table 349 — Dimension Value | RELATION | 32 | 1 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 3 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 7 | 0 |
| Table 413 — IC Partner | RELATION | 5 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 8 | 0 |
| Table 50071 — General Dimension | RELATION | 1 | 1 |
| Table 5050 — Contact | RELATION | 10 | 0 |
| Table 5071 — Campaign | RELATION | 2 | 0 |
| Table 5092 — Opportunity | RELATION | 2 | 0 |
| Table 5105 — Customer Template | RELATION | 2 | 0 |
| Table 5401 — Item Variant | RELATION | 6 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 7 | 0 |
| Table 560 — VAT Clause | RELATION | 2 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5700 — Stockkeeping Unit | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 5 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 3 | 1 |
| Table 5723 — Product Group | RELATION | 4 | 1 |
| Table 5740 — Transfer Header | RELATION | 1 | 0 |
| Table 5744 — Transfer Shipment Header | RELATION | 1 | 0 |
| Table 5746 — Transfer Receipt Header | RELATION | 1 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 7 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 5900 — Service Header | RELATION | 1 | 0 |
| Table 5901 — Service Item Line | RELATION | 1 | 0 |
| Table 5902 — Service Line | RELATION | 1 | 0 |
| Table 5903 — Service Order Type | RELATION | 1 | 0 |
| Table 5905 — Service Cost | RELATION | 1 | 0 |
| Table 5915 — Fault Area | RELATION | 1 | 0 |
| Table 5916 — Symptom Code | RELATION | 1 | 0 |
| Table 5917 — Fault Reason Code | RELATION | 1 | 0 |
| Table 5918 — Fault Code | RELATION | 1 | 0 |
| Table 5919 — Resolution Code | RELATION | 1 | 0 |
| Table 5940 — Service Item | RELATION | 2 | 0 |
| Table 5957 — Service Zone | RELATION | 2 | 0 |
| Table 5965 — Service Contract Header | RELATION | 3 | 0 |
| Table 5990 — Service Shipment Header | RELATION | 1 | 0 |
| Table 5992 — Service Invoice Header | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 4 | 0 |
| Table 6080 — Service Price Group | RELATION | 1 | 0 |
| Table 6082 — Service Price Adjustment Group | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 5 | 1 |
| Table 6650 — Return Shipment Header | RELATION | 1 | 0 |
| Table 6660 — Return Receipt Header | RELATION | 1 | 0 |
| Table 7 — Standard Text | RELATION | 2 | 0 |
| Table 7300 — Zone | RELATION | 16 | 0 |
| Table 7301 — Warehouse Employee | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 4 | 0 |
| Table 7303 — Bin Type | RELATION | 2 | 0 |
| Table 7304 — Warehouse Class | RELATION | 2 | 0 |
| Table 7305 — Special Equipment | RELATION | 1 | 0 |
| Table 7322 — Posted Whse. Shipment Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 9 | 0 |
| Table 8 — Language | RELATION | 3 | 0 |
| Table 82 — Item Journal Template | RELATION | 2 | 1 |
| Table 827 — DO Payment Credit Card | RELATION | 2 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 91 — User Setup | RELATION | 5 | 0 |
| Table 92 — Customer Posting Group | RELATION | 2 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 3 | 0 |
| Table 950 — Time Sheet Header | RELATION | 1 | 0 |
| Table 951 — Time Sheet Line | RELATION | 1 | 0 |
| Table 952 — Time Sheet Detail | RELATION | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 2 | 0 |
| Table 38 — Purchase Header | SOURCE | 2 | 0 |
| Table 5740 — Transfer Header | SOURCE | 1 | 0 |
| Table 5900 — Service Header | SOURCE | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | SOURCE | 1 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 1 | 0 |
| Table 900 — Assembly Header | SOURCE | 1 | 0 |
| Table 17 — G/L Entry | VALIDATE | 2 | 1 |
| Table 210 — Job Journal Line | VALIDATE | 13 | 0 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 337 — Reservation Entry | VALIDATE | 13 | 0 |
| Table 36 — Sales Header | VALIDATE | 2 | 1 |
| Table 37 — Sales Line | VALIDATE | 56 | 1 |
| Table 38 — Purchase Header | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 49 | 0 |
| Table 5092 — Opportunity | VALIDATE | 1 | 0 |
| Table 5740 — Transfer Header | VALIDATE | 1 | 0 |
| Table 5741 — Transfer Line | VALIDATE | 36 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VALIDATE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VALIDATE | 1 | 0 |
| Table 5900 — Service Header | VALIDATE | 3 | 0 |
| Table 5901 — Service Item Line | VALIDATE | 3 | 0 |
| Table 5902 — Service Line | VALIDATE | 41 | 0 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 7320 — Warehouse Shipment Header | VALIDATE | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | VALIDATE | 2 | 0 |
| Table 81 — Gen. Journal Line | VALIDATE | 4 | 0 |
| Table 900 — Assembly Header | VALIDATE | 14 | 0 |
| Table 901 — Assembly Line | VALIDATE | 1 | 0 |
| Table 1001 — Job Task | VAR | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 4 | 0 |
| Table 110 — Sales Shipment Header | VAR | 12 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 23 | 0 |
| Table 112 — Sales Invoice Header | VAR | 15 | 0 |
| Table 113 — Sales Invoice Line | VAR | 6 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 9 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 6 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 9 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 8 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 8 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 1 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 1 | 1 |
| Table 130 — Incoming Document | VAR | 4 | 0 |
| Table 14 — Location | VAR | 62 | 0 |
| Table 15 — G/L Account | VAR | 16 | 0 |
| Table 156 — Resource | VAR | 11 | 1 |
| Table 167 — Job | VAR | 4 | 0 |
| Table 17 — G/L Entry | VAR | 7 | 0 |
| Table 18 — Customer | VAR | 30 | 1 |
| Table 200 — Work Type | VAR | 2 | 0 |
| Table 202 — Resource Cost | VAR | 2 | 0 |
| Table 204 — Unit of Measure | VAR | 2 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 3 | 0 |
| Table 207 — Res. Journal Line | VAR | 5 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 22 | 0 |
| Table 210 — Job Journal Line | VAR | 1 | 0 |
| Table 222 — Ship-to Address | VAR | 6 | 1 |
| Table 224 — Order Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 4 | 0 |
| Table 23 — Vendor | VAR | 15 | 1 |
| Table 230 — Source Code | VAR | 3 | 0 |
| Table 242 — Source Code Setup | VAR | 15 | 0 |
| Table 246 — Requisition Line | VAR | 5 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 8 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 5 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 2 | 0 |
| Table 252 — General Posting Setup | VAR | 6 | 0 |
| Table 27 — Item | VAR | 52 | 1 |
| Table 270 — Bank Account | VAR | 4 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 289 — Payment Method | VAR | 6 | 0 |
| Table 290 — VAT Amount Line | VAR | 7 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 3 — Payment Terms | VAR | 6 | 0 |
| Table 30 — Item Translation | VAR | 2 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 308 — No. Series | VAR | 8 | 1 |
| Table 309 — No. Series Line | VAR | 9 | 1 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 14 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 5 | 1 |
| Table 313 — Inventory Setup | VAR | 13 | 1 |
| Table 318 — Tax Area | VAR | 1 | 0 |
| Table 319 — Tax Area Line | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 55 | 0 |
| Table 322 — Tax Detail | VAR | 2 | 0 |
| Table 323 — VAT Business Posting Group | VAR | 1 | 1 |
| Table 325 — VAT Posting Setup | VAR | 7 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 11 | 0 |
| Table 336 — Tracking Specification | VAR | 47 | 0 |
| Table 337 — Reservation Entry | VAR | 64 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 352 — Default Dimension | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 105 | 1 |
| Table 37 — Sales Line | VAR | 219 | 1 |
| Table 377 — Object Translation | VAR | 2 | 0 |
| Table 38 — Purchase Header | VAR | 34 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 126 | 0 |
| Table 4 — Currency | VAR | 24 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 1 | 1 |
| Table 410 — IC G/L Account | VAR | 5 | 0 |
| Table 413 — IC Partner | VAR | 6 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 2 | 0 |
| Table 43 — Purch. Comment Line | VAR | 6 | 0 |
| Table 436 — IC Inbox Purchase Header | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 9 | 0 |
| Table 454 — Approval Entry | VAR | 6 | 0 |
| Table 472 — Job Queue Entry | VAR | 2 | 0 |
| Table 480 — Dimension Set Entry | VAR | 1 | 1 |
| Table 49 — Invoice Post. Buffer | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 26 | 0 |
| Table 5054 — Contact Business Relation | VAR | 26 | 0 |
| Table 5092 — Opportunity | VAR | 5 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5105 — Customer Template | VAR | 5 | 0 |
| Table 5401 — Item Variant | VAR | 3 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 2 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 5 | 0 |
| Table 5405 — Production Order | VAR | 3 | 0 |
| Table 5406 — Prod. Order Line | VAR | 10 | 0 |
| Table 5407 — Prod. Order Component | VAR | 5 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 7 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 3 | 0 |
| Table 5603 — FA Setup | VAR | 2 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 2 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 3 | 0 |
| Table 5714 — Responsibility Center | VAR | 7 | 1 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5718 — Nonstock Item | VAR | 2 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 2 | 0 |
| Table 5723 — Product Group | VAR | 3 | 1 |
| Table 5740 — Transfer Header | VAR | 9 | 0 |
| Table 5741 — Transfer Line | VAR | 25 | 0 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 6 | 1 |
| Table 5745 — Transfer Shipment Line | VAR | 4 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5747 — Transfer Receipt Line | VAR | 2 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 5 | 0 |
| Table 5765 — Warehouse Request | VAR | 21 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 26 | 0 |
| Table 5769 — Warehouse Setup | VAR | 7 | 1 |
| Table 5770 — Warehouse Comment Line | VAR | 4 | 1 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 5 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 19 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 10 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 13 | 0 |
| Table 5813 — Inventory Posting Setup | VAR | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 5 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 39 | 0 |
| Table 5901 — Service Item Line | VAR | 7 | 0 |
| Table 5902 — Service Line | VAR | 65 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5905 — Service Cost | VAR | 5 | 0 |
| Table 5906 — Service Comment Line | VAR | 2 | 0 |
| Table 5907 — Service Ledger Entry | VAR | 2 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 7 | 1 |
| Table 5912 — Service Document Log | VAR | 1 | 0 |
| Table 5913 — Loaner | VAR | 1 | 0 |
| Table 5914 — Loaner Entry | VAR | 1 | 0 |
| Table 5917 — Fault Reason Code | VAR | 1 | 0 |
| Table 5927 — Repair Status | VAR | 1 | 0 |
| Table 5936 — Service Document Register | VAR | 5 | 0 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5941 — Service Item Component | VAR | 2 | 0 |
| Table 5950 — Service Order Allocation | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 4 | 0 |
| Table 5966 — Contract Group | VAR | 1 | 0 |
| Table 5972 — Contract/Service Discount | VAR | 1 | 0 |
| Table 5990 — Service Shipment Header | VAR | 9 | 0 |
| Table 5991 — Service Shipment Line | VAR | 6 | 0 |
| Table 5992 — Service Invoice Header | VAR | 4 | 0 |
| Table 5993 — Service Invoice Line | VAR | 3 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 3 | 0 |
| Table 5995 — Service Cr.Memo Line | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 11 | 0 |
| Table 6504 — Serial No. Information | VAR | 4 | 0 |
| Table 6505 — Lot No. Information | VAR | 4 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 17 | 0 |
| Table 6508 — Value Entry Relation | VAR | 5 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 13 | 0 |
| Table 6635 — Return Reason | VAR | 2 | 0 |
| Table 6650 — Return Shipment Header | VAR | 7 | 0 |
| Table 6651 — Return Shipment Line | VAR | 4 | 0 |
| Table 6660 — Return Receipt Header | VAR | 5 | 0 |
| Table 6661 — Return Receipt Line | VAR | 9 | 0 |
| Table 7 — Standard Text | VAR | 2 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 7 | 1 |
| Table 7302 — Bin Content | VAR | 15 | 0 |
| Table 7303 — Bin Type | VAR | 4 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 15 | 0 |
| Table 7312 — Warehouse Entry | VAR | 7 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 7 | 1 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 8 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 26 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 56 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 6 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 8 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 2 | 0 |
| Table 7354 — Bin | VAR | 12 | 0 |
| Table 7601 — Base Calendar Change | VAR | 2 | 1 |
| Table 7602 — Customized Calendar Change | VAR | 2 | 0 |
| Table 7604 — Where Used Base Calendar | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 2 | 0 |
| Table 780 — Certificate of Supply | VAR | 4 | 0 |
| Table 79 — Company Information | VAR | 4 | 0 |
| Table 80 — Gen. Journal Template | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 25 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 824 — DO Payment Connection Details | VAR | 2 | 0 |
| Table 825 — DO Payment Connection Setup | VAR | 6 | 0 |
| Table 826 — DO Payment Setup | VAR | 3 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 3 | 0 |
| Table 828 — DO Payment Credit Card Number | VAR | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | VAR | 44 | 0 |
| Table 83 — Item Journal Line | VAR | 34 | 0 |
| Table 9 — Country/Region | VAR | 2 | 1 |
| Table 90 — BOM Component | VAR | 4 | 0 |
| Table 900 — Assembly Header | VAR | 49 | 0 |
| Table 901 — Assembly Line | VAR | 29 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 18 | 0 |
| Table 905 — Assembly Setup | VAR | 2 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 11 | 1 |
| Table 910 — Posted Assembly Header | VAR | 3 | 0 |
| Table 911 — Posted Assembly Line | VAR | 2 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 4 | 0 |
| Table 92 — Customer Posting Group | VAR | 5 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 12 | 0 |
| Table 99000754 — Work Center | VAR | 11 | 0 |
| Table 99000758 — Machine Center | VAR | 6 | 0 |
| Table 99000764 — Routing Line | VAR | 2 | 0 |
| Table 99000772 — Production BOM Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 99000880 — Order Promising Line | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 3 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 4 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 7 | 0 |
| Table 113 — Sales Invoice Line | WRITE | 7 | 0 |
| Table 114 — Sales Cr.Memo Header | WRITE | 7 | 0 |
| Table 115 — Sales Cr.Memo Line | WRITE | 7 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 3 | 0 |
| Table 122 — Purch. Inv. Header | WRITE | 4 | 0 |
| Table 123 — Purch. Inv. Line | WRITE | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | WRITE | 4 | 0 |
| Table 125 — Purch. Cr. Memo Line | WRITE | 3 | 0 |
| Table 17 — G/L Entry | WRITE | 1 | 1 |
| Table 18 — Customer | WRITE | 1 | 1 |
| Table 246 — Requisition Line | WRITE | 2 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 290 — VAT Amount Line | WRITE | 12 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 9 | 0 |
| Table 337 — Reservation Entry | WRITE | 24 | 1 |
| Table 352 — Default Dimension | WRITE | 2 | 1 |
| Table 36 — Sales Header | WRITE | 12 | 1 |
| Table 37 — Sales Line | WRITE | 44 | 1 |
| Table 38 — Purchase Header | WRITE | 3 | 0 |
| Table 39 — Purchase Line | WRITE | 30 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 2 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 4 | 0 |
| Table 44 — Sales Comment Line | WRITE | 6 | 0 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 5092 — Opportunity | WRITE | 4 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 1 | 0 |
| Table 5740 — Transfer Header | WRITE | 2 | 0 |
| Table 5741 — Transfer Line | WRITE | 7 | 0 |
| Table 5744 — Transfer Shipment Header | WRITE | 1 | 0 |
| Table 5745 — Transfer Shipment Line | WRITE | 2 | 0 |
| Table 5748 — Inventory Comment Line | WRITE | 4 | 0 |
| Table 5765 — Warehouse Request | WRITE | 24 | 0 |
| Table 5767 — Warehouse Activity Line | WRITE | 1 | 0 |
| Table 5770 — Warehouse Comment Line | WRITE | 2 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | WRITE | 10 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 12 | 0 |
| Table 5900 — Service Header | WRITE | 2 | 0 |
| Table 5901 — Service Item Line | WRITE | 11 | 0 |
| Table 5902 — Service Line | WRITE | 35 | 0 |
| Table 5906 — Service Comment Line | WRITE | 2 | 0 |
| Table 5907 — Service Ledger Entry | WRITE | 2 | 0 |
| Table 5912 — Service Document Log | WRITE | 2 | 0 |
| Table 5914 — Loaner Entry | WRITE | 1 | 0 |
| Table 5936 — Service Document Register | WRITE | 5 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 5950 — Service Order Allocation | WRITE | 1 | 0 |
| Table 5990 — Service Shipment Header | WRITE | 3 | 0 |
| Table 5991 — Service Shipment Line | WRITE | 3 | 0 |
| Table 5992 — Service Invoice Header | WRITE | 1 | 0 |
| Table 5993 — Service Invoice Line | WRITE | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | WRITE | 1 | 0 |
| Table 5995 — Service Cr.Memo Line | WRITE | 1 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 8 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 3 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 6650 — Return Shipment Header | WRITE | 2 | 0 |
| Table 6651 — Return Shipment Line | WRITE | 3 | 0 |
| Table 6660 — Return Receipt Header | WRITE | 2 | 0 |
| Table 6661 — Return Receipt Line | WRITE | 3 | 0 |
| Table 7302 — Bin Content | WRITE | 8 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 7 | 1 |
| Table 7321 — Warehouse Shipment Line | WRITE | 5 | 0 |
| Table 7322 — Posted Whse. Shipment Header | WRITE | 1 | 0 |
| Table 7325 — Whse. Pick Request | WRITE | 6 | 0 |
| Table 7604 — Where Used Base Calendar | WRITE | 7 | 0 |
| Table 824 — DO Payment Connection Details | WRITE | 2 | 0 |
| Table 825 — DO Payment Connection Setup | WRITE | 2 | 0 |
| Table 829 — DO Payment Trans. Log Entry | WRITE | 13 | 0 |
| Table 900 — Assembly Header | WRITE | 11 | 0 |
| Table 901 — Assembly Line | WRITE | 4 | 0 |
| Table 904 — Assemble-to-Order Link | WRITE | 3 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 414.Reopen | CHANGED | Codeunit 414.ReopenATOs | MODIFIED_STANDARD |
| Codeunit 414.Reopen | CHANGED | Codeunit 5771.Reopen | STANDARD_UNCHANGED |
| Codeunit 414.ReopenATOs | MODIFIED_STANDARD | Codeunit 903.Reopen | STANDARD_UNCHANGED |
| Codeunit 415.Reopen | CHANGED | Codeunit 5772.Reopen | STANDARD_UNCHANGED |
| Codeunit 5763.Code | CHANGED | Codeunit 5763.CheckItemTrkgPicked | MODIFIED_STANDARD |
| Codeunit 5763.Code | CHANGED | Codeunit 5763.EnsureAuthorization | MODIFIED_STANDARD |
| Codeunit 5763.Code | CHANGED | Codeunit 5763.GetLocation | MODIFIED_STANDARD |
| Codeunit 5763.Code | CHANGED | Codeunit 5763.GetSourceDocument | MODIFIED_STANDARD |
| Codeunit 5763.Code | CHANGED | Codeunit 5763.InitSourceDocumentHeader | MODIFIED_STANDARD |
| Codeunit 5763.Code | CHANGED | Codeunit 5763.InitSourceDocumentLines | MODIFIED_STANDARD |
| Codeunit 5763.Code | CHANGED | Codeunit 5763.MakePreliminaryChecks | MODIFIED_STANDARD |
| Codeunit 5763.Code | CHANGED | Codeunit 5763.UpdatePostingDateBatch | ADDED |
| Codeunit 5763.CreateWhseJnlLine | CHANGED | Codeunit 5763.GetItemUnitOfMeasure2 | MODIFIED_STANDARD |
| Codeunit 5763.EnsureAuthorization | MODIFIED_STANDARD | Codeunit 825.AuthorizeSalesDoc | STANDARD_UNCHANGED |
| Codeunit 5763.EnsureAuthorization | MODIFIED_STANDARD | Codeunit 825.IsAuthorizationRequired | STANDARD_UNCHANGED |
| Codeunit 5763.EnsureAuthorization | MODIFIED_STANDARD | Codeunit 825.IsValidPaymentMethod | STANDARD_UNCHANGED |
| Codeunit 5763.GetItemUnitOfMeasure2 | MODIFIED_STANDARD | Codeunit 5763.Code | CHANGED |
| Codeunit 5763.GetLocation | MODIFIED_STANDARD | Codeunit 5763.Code | CHANGED |
| Codeunit 5763.HandleSalesLine | MODIFIED_STANDARD | Table 904.UpdateAsmBinCodeFromWhseShptLine | STANDARD_UNCHANGED |
| Codeunit 5763.HandleSalesLine | MODIFIED_STANDARD | Table 904.UpdateQtyToAsmFromWhseShptLine | STANDARD_UNCHANGED |
| Codeunit 5763.InitSourceDocumentHeader | MODIFIED_STANDARD | Codeunit 414.Reopen | CHANGED |
| Codeunit 5763.InitSourceDocumentHeader | MODIFIED_STANDARD | Codeunit 415.Reopen | CHANGED |
| Codeunit 5763.InitSourceDocumentHeader | MODIFIED_STANDARD | Codeunit 416.Reopen | STANDARD_UNCHANGED |
| Codeunit 5763.InitSourceDocumentHeader | MODIFIED_STANDARD | Table 5900.SetHideValidationDialog | STANDARD_UNCHANGED |
| Codeunit 5763.MakePreliminaryChecks | MODIFIED_STANDARD | Codeunit 11.DateNotAllowed | STANDARD_UNCHANGED |
| Codeunit 5763.ModifyIfDifferent | MODIFIED_STANDARD | Codeunit 5763.Code | CHANGED |
| Codeunit 5763.PostSourceDocument | CHANGED | Codeunit 5704.SetWhseShptHeader | MODIFIED_STANDARD |
| Codeunit 5763.PostSourceDocument | CHANGED | Codeunit 5980.SetPostingOptions | STANDARD_UNCHANGED |
| Codeunit 5763.PostSourceDocument | CHANGED | Codeunit 80.SetWhseShptHeader | MODIFIED_STANDARD |
| Codeunit 5763.PostSourceDocument | CHANGED | Codeunit 90.SetWhseShptHeader | MODIFIED_STANDARD |
| Codeunit 5763.PostSourceDocument | CHANGED | Table 5744.PrintRecords | MODIFIED_STANDARD |
| Codeunit 5763.PostWhseJnlLine | MODIFIED_STANDARD | Codeunit 5763.CreateWhseJnlLine | CHANGED |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 378.PrepmtGetAnyExtText | STANDARD_UNCHANGED |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.DividePrepmtAmountLCY | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.GetGLSetup | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.InsertedPrepmtVATBaseToDeduct | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.TestGetShipmentPPmtAmtToDeduct | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Table 37.SetHasBeenShown | MODIFIED_STANDARD |
| Codeunit 80.GetCurrency | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 80.GetSalesLines | MODIFIED_STANDARD | Codeunit 80.CreatePrepaymentLines | CHANGED |
| Codeunit 80.SumSalesLines2 | MODIFIED_STANDARD | Codeunit 80.RoundAmount | CHANGED |
| Codeunit 825.AmountToFCY | STANDARD_UNCHANGED | Table 330.ExchangeAmtLCYToFCY | MODIFIED_STANDARD |
| Codeunit 825.CalcSalesDocAmount | STANDARD_UNCHANGED | Codeunit 80.GetSalesLines | MODIFIED_STANDARD |
| Codeunit 825.CalcSalesDocAmount | STANDARD_UNCHANGED | Codeunit 80.SumSalesLinesTemp | MODIFIED_STANDARD |
| Table 36.SetDocDate | ADDED | Codeunit 7600.CheckDateStatus | STANDARD_UNCHANGED |
| Table 37.AsmToOrderExists | MODIFIED_STANDARD | Table 904.AsmExistsForSalesLine | STANDARD_UNCHANGED |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 7302.CheckDecreaseBinContent | MODIFIED_STANDARD | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Table 900.CheckBin | STANDARD_UNCHANGED | Table 7302.CheckWhseClass | MODIFIED_STANDARD |
| Table 900.CheckBin | STANDARD_UNCHANGED | Table 7354.CheckWhseClass | MODIFIED_STANDARD |
| Table 900.ValidateBinCode | STANDARD_UNCHANGED | Codeunit 7302.FindBin | MODIFIED_STANDARD |
| Table 900.ValidateBinCode | STANDARD_UNCHANGED | Codeunit 7302.FindBinContent | MODIFIED_STANDARD |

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

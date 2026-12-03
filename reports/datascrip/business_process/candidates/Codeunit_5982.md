# NAV Business Process: Codeunit 5982

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5982`
- Maximum call depth: `2`
- Procedures discovered: `28`
- CALL edges: `28`
- Procedures with condition analysis: `28`
- Table metadata loaded: `74`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 28 |
| Call edges | 28 |
| Tables referenced | 72 |
| Unresolved call targets | 0 |
| Table usage READ | 245 |
| Table usage REF | 40 |
| Table usage SOURCE | 4 |
| Table usage VAR | 174 |
| Table usage WRITE | 61 |
| Source effect commit | 2 |
| Source effect exit | 10 |
| Source effect object_run | 3 |
| Source effect record_filter | 39 |
| Source effect record_lookup | 10 |
| Source effect record_validation | 4 |
| Source effect record_write | 21 |

## 3. Procedure call paths

### Codeunit 5982.Code

- Depth: 0
- Call path: Codeunit 5982.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Selection = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918423` — `EXIT;`
- **exit** — IF (NOT CONFIRM(Text001,FALSE,"Document Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918430` — `EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918434` — `COMMIT;`

---

### Codeunit 5982.GetReport

- Depth: 0
- Call path: Codeunit 5982.GetReport
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5990 | READ | 1 |
| Table 5992 | READ | 2 |
| Table 5994 | READ | 1 |

---

### Codeunit 5982.PostDocument

- Depth: 0
- Call path: Codeunit 5982.PostDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5982.PostDocumentWithLines

- Depth: 0
- Call path: Codeunit 5982.PostDocumentWithLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5982.PrintReport

- Depth: 0
- Call path: Codeunit 5982.PrintReport
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918478` — `ReportSelection.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918479` — `ReportSelection.SETRANGE(Usage,ReportUsage);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918480` — `ReportSelection.FIND('-');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918481-2918482` — `REPEAT
        ReportSelection.TESTFIELD("Report ID");`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::Inv6 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918485` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,ServInvHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::Inv7 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918487` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,ServCrMemoHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918489` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,ServShptHeader);`

---

### Codeunit 5980.PostWithLines

- Depth: 1
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7320 | READ | 2 |
| Table 7321 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2917903` — `ServiceHeader.VALIDATE("Currency Code");`
- **record_validation** — IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2917906` — `ServiceHeader.VALIDATE("Document Date",PostingDate);`
- **record_lookup** — IF (Ship) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2917937` — `WhseShip := NOT TempWarehouseShipmentHeader.ISEMPTY;`
- **record_lookup** — IF (WhseShip) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2917946` — `WarehouseShipmentHeader.GET(TempWarehouseShipmentHeader."No.");`
- **record_lookup** — IF (WhseShip) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2917966` — `WarehouseShipmentLine.GET(TempWarehouseShipmentLine."No.",TempWarehouseShipmentLine."Line No.");`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2917979` — `COMMIT;`

---

### Codeunit 410.UpdateAll

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 410.UpdateAll
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800910` — `AnalysisView2.SETRANGE(Blocked,FALSE);`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800912` — `AnalysisView2.SETRANGE("Update on Posting",TRUE);`
- **exit** — IF (AnalysisView2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800915` — `EXIT;`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800920` — `AnalysisView2.SETFILTER("Last Entry No.",'<%1',LastGLEntryNo);`

---

### Codeunit 5763.CreatePostedShptHeader

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5763.CreatePostedShptHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5770 | READ | 5 |
| Table 7322 | READ | 1 |
| Table 5770 | WRITE | 1 |
| Table 7322 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT WhseShptHeader."Create Posted Header") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888639` — `PostedWhseShptHeader.GET(WhseShptHeader."Last Shipping No.");`
- **exit** — IF (NOT WhseShptHeader."Create Posted Header") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888640` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888701` — `PostedWhseShptHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888703` — `WhseComment.SETRANGE("Table Name",WhseComment."Table Name"::"Whse. Shipment");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888704` — `WhseComment.SETRANGE(Type,WhseComment.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888705` — `WhseComment.SETRANGE("No.",WhseShptHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888712` — `WhseComment2.INSERT;`

---

### Codeunit 5763.CreatePostedShptLine

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5763.CreatePostedShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.PostUpdateWhseDocuments

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5763.PostUpdateWhseDocuments
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | READ | 3 |
| Table 7320 | WRITE | 2 |
| Table 7321 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888579-2888582` — `WITH WhseShptLineBuf DO
        IF FIND('-') THEN BEGIN
          REPEAT
            WhseShptLine2.GET("No.","Line No.");`
- **record_write** — IF ("Qty. Outstanding" = "Qty. to Ship") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888584` — `WhseShptLine2.DELETE`
- **record_validation** — IF ("Qty. Outstanding" = "Qty. to Ship") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888587` — `WhseShptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Ship");`
- **record_write** — IF ("Qty. Outstanding" = "Qty. to Ship") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888591` — `WhseShptLine2.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888597` — `WhseShptLine2.SETRANGE("No.",WhseShptHeaderParam."No.");`
- **record_write** — IF (NOT WhseShptLine2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888600` — `WhseShptHeaderParam.DELETE;`
- **record_write** — IF (NOT WhseShptLine2.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2888608` — `WhseShptHeaderParam.MODIFY;`

---

### Codeunit 5770.Release

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5770.Release
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | READ | 7 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889503-2889505` — `WITH ServiceHeader DO BEGIN
        IF "Document Type" <> "Document Type"::Order THEN
          EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889508` — `ServiceLine.SETCURRENTKEY("Document Type","Document No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889509` — `ServiceLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889510` — `ServiceLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889511` — `ServiceLine.SETRANGE(Type,ServiceLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889512` — `ServiceLine.SETRANGE("Job No.",'');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889532` — `WhseRqst.DELETEALL(TRUE);`

---

### Codeunit 5980.CollectItemTrackingInformationFromWhseShptLine

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5980.CollectItemTrackingInformationFromWhseShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918232` — `TempTrackingSpecification.DELETEALL;`
- **exit** — IF (NOT FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918241` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918245` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 5980.CollectWhseShipmentInformation

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5980.CollectWhseShipmentInformation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | READ | 6 |
| Table 7320 | READ | 1 |
| Table 7321 | READ | 7 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918201` — `TempWarehouseShipmentHeader.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918202` — `TempWarehouseShipmentLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918203` — `TempReservationEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918204` — `ServiceLine.SETRANGE("Document Type",ServiceHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918205` — `ServiceLine.SETRANGE("Document No.",ServiceHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918206` — `ServiceLine.SETRANGE(Type,ServiceLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918207` — `ServiceLine.SETFILTER("Qty. to Ship",'<>%1',0);`
- **exit** — IF (NOT ServiceLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918209` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918210` — `WarehouseShipmentLineLocal.SETCURRENTKEY("Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918211` — `WarehouseShipmentLineLocal.SETRANGE("Source Type",DATABASE::"Service Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918212` — `WarehouseShipmentLineLocal.SETRANGE("Source Subtype",ServiceHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918213` — `WarehouseShipmentLineLocal.SETRANGE("Source No.",ServiceHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918214-2918215` — `REPEAT
        WarehouseShipmentLineLocal.SETRANGE("Source Line No.",ServiceLine."Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918220` — `TempWarehouseShipmentLine.INSERT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918222` — `WarehouseShipmentHeaderLocal.GET(WarehouseShipmentLineLocal."No.");`

---

### Codeunit 5980.Finalize

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5980.Finalize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5980.Initialize

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5980.Initialize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5980.LockTables

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5980.LockTables
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 17 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2918155` — `GLSetup.GET;`

---

### Codeunit 5988.CalcInvDiscount

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5988.CalcInvDiscount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2920524` — `ServLine.FIND('-');`

---

### Codeunit 5988.CheckAndBlankQtys

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5988.CheckAndBlankQtys
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5900 | REF | 1 |
| Table 5965 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2921668` — `ServLine.RESET;`

---

### Codeunit 5988.InsertValueEntryRelation

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5988.InsertValueEntryRelation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5988.PostDocumentLines

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5988.PostDocumentLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5907 | READ | 1 |
| Table 5902 | REF | 1 |
| Table 5907 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2920557` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2920566` — `ServLine.RESET;`
- **record_filter** — IF (Consume AND ("Document Type" = "Document Type"::Order)) THEN → IF (ServPostingJnlsMgt.PostJobJnlLine(ServHeader,ServLine,RemQtyToBeConsumed,ItemLedgShptEntryNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2920757` — `ServLedgEntry.RESET;`
- **record_lookup** — IF (Consume AND ("Document Type" = "Document Type"::Order)) THEN → IF (ServPostingJnlsMgt.PostJobJnlLine(ServHeader,ServLine,RemQtyToBeConsumed,ItemLedgShptEntryNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2920758` — `ServLedgEntry.GET(NextServLedgerEntryNo - 1);`
- **record_write** — IF (Consume AND ("Document Type" = "Document Type"::Order)) THEN → IF (ServPostingJnlsMgt.PostJobJnlLine(ServHeader,ServLine,RemQtyToBeConsumed,ItemLedgShptEntryNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2920760` — `ServLedgEntry.MODIFY;`
- **record_write** — IF ((Type <> Type::" ") AND ("Qty. to Invoice" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2920776` — `TempDimBuf.DELETEALL;`

---

### Codeunit 5988.PrepareCrMemoHeader

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5988.PrepareCrMemoHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2921192` — `ServCrMemoHeader.INSERT;`

---

### Codeunit 5988.PrepareInvoiceHeader

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5988.PrepareInvoiceHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2921137` — `ServInvHeader.INSERT;`

---

### Codeunit 5988.PrepareShipmentHeader

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5988.PrepareShipmentHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5990 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2920997` — `ServShptHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2921009` — `ServItemLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2921015` — `ServShptItemLine.INSERT;`
- **record_filter** — IF ((ServItemLine."Contract No." <> '') AND (ServItemLine."Contract Line No." <> 0) AND
                 ("Contract No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2921021` — `ServLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF ((ServItemLine."Contract No." <> '') AND (ServItemLine."Contract Line No." <> 0) AND
                 ("Contract No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2921022` — `ServLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF ((ServItemLine."Contract No." <> '') AND (ServItemLine."Contract Line No." <> 0) AND
                 ("Contract No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2921023` — `ServLine.SETFILTER("Quantity Shipped",'>%1',0);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2921034` — `ServShptItemLine.INSERT;`

---

### Codeunit 5988.SetLastNos

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5988.SetLastNos
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5988.SetNoSeries

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5988.SetNoSeries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2921840` — `EXIT(ModifyHeader);`

---

### Codeunit 5988.UpdateDocumentLines

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 5988.UpdateDocumentLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7150.UpdateAll

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Codeunit 7150.UpdateAll
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7152 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942063` — `ItemAnalysisView2.SETRANGE(Blocked,FALSE);`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942065` — `ItemAnalysisView2.SETRANGE("Update on Posting",TRUE);`
- **exit** — IF (ItemAnalysisView2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942068` — `EXIT;`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2942073` — `ItemAnalysisView2.SETFILTER("Last Entry No.",'<%1',LastValueEntryNo);`

---

### Table 5936.ServiceDocument

- Depth: 2
- Call path: Codeunit 5982.Code → Codeunit 5980.PostWithLines → Table 5936.ServiceDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5936 | READ | 8 |
| Table 5900 | REF | 2 |
| Table 5965 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — CASE (SalesDocType) = SalesDocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:173199` — `ServDocReg.SETCURRENTKEY("Destination Document Type","Destination Document No.");`
- **record_filter** — CASE (SalesDocType) = SalesDocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:173200` — `ServDocReg.SETRANGE("Destination Document Type",ServDocReg."Destination Document Type"::Invoice);`
- **record_filter** — CASE (SalesDocType) = SalesDocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:173201` — `ServDocReg.SETRANGE("Destination Document No.",SalesDocNo);`
- **record_filter** — CASE (SalesDocType) = SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:173219` — `ServDocReg.SETCURRENTKEY("Destination Document Type","Destination Document No.");`
- **record_filter** — CASE (SalesDocType) = SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:173220` — `ServDocReg.SETRANGE("Destination Document Type",ServDocReg."Destination Document Type"::"Credit Memo");`
- **record_filter** — CASE (SalesDocType) = SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:173221` — `ServDocReg.SETRANGE("Destination Document No.",SalesDocNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:173238` — `EXIT(ServTable <> 0)`

---

## 4. Condition-to-data lineage

### Codeunit 5982.Code

IF condition: Selection = 0
- Source: AllObjects.txt:2918422
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Selection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text001,FALSE,"Document Type")
- Source: AllObjects.txt:2918429
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True
    - Unresolved incoming values: Text001
  - Incoming path 2: IF (Selection = 0) = False
    - Unresolved incoming values: Text001
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5982.GetReport

IF condition: Invoice
- Source: AllObjects.txt:2918449
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5982.PrintReport

CASE condition: ReportUsage
- Source: AllObjects.txt:2918483
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5980.PostWithLines

IF condition: PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))
- Source: AllObjects.txt:2917901
- Table field references:
  - ServiceHeader -> Table 5900 (Service Header).Posting Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingDateExists, ReplacePostingDate, ServiceHeader."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))
- Source: AllObjects.txt:2917905
- Table field references:
  - ServiceHeader -> Table 5900 (Service Header).Document Date [Field 99, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = True
    - Unresolved incoming values: PostingDateExists, ReplaceDocumentDate, ServiceHeader."Document Date"
  - Incoming path 2: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = False
    - Unresolved incoming values: PostingDateExists, ReplaceDocumentDate, ServiceHeader."Document Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServDocumentsMgt.SetNoSeries(ServiceHeader)
- Source: AllObjects.txt:2917916
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = True -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = True
    - Unresolved incoming values: ServiceHeader
  - Incoming path 2: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = False -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = True
    - Unresolved incoming values: ServiceHeader
  - Incoming path 3: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = True -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = False
    - Unresolved incoming values: ServiceHeader
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ship
- Source: AllObjects.txt:2917935
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = True -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = True -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True
    - Unresolved incoming values: Ship
  - Incoming path 2: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = False -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = True -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True
    - Unresolved incoming values: Ship
  - Incoming path 3: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = True -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = False -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True
    - Unresolved incoming values: Ship
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: AllObjects.txt:2917939
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = True -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = True -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = False -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = True -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True
    - Unresolved incoming values: Invoice
  - Incoming path 3: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = True -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = False -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True
    - Unresolved incoming values: Invoice
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]
- Source: AllObjects.txt:2917940
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = True -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = True -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True -> IF (Invoice) = True
  - Incoming path 2: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = False -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = True -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True -> IF (Invoice) = True
  - Incoming path 3: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = True -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = False -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True -> IF (Invoice) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShip
- Source: AllObjects.txt:2917945
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = True -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = True -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True -> IF (Invoice) = True -> IF ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = True
    - Unresolved incoming values: WhseShip
  - Incoming path 2: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = False -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = True -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True -> IF (Invoice) = True -> IF ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = True
    - Unresolved incoming values: WhseShip
  - Incoming path 3: IF (PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D))) = True -> IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = False -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True -> IF (Invoice) = True -> IF ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = True
    - Unresolved incoming values: WhseShip
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShip
- Source: AllObjects.txt:2917962
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = True -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True -> IF (Invoice) = True -> IF ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = True -> IF (WhseShip) = True
    - Unresolved incoming values: WhseShip
  - Incoming path 2: IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = True -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True -> IF (Invoice) = True -> IF ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = True -> IF (WhseShip) = True
    - Unresolved incoming values: WhseShip
  - Incoming path 3: IF (PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D))) = False -> IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True -> IF (Invoice) = True -> IF ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = True -> IF (WhseShip) = True
    - Unresolved incoming values: WhseShip
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWarehouseShipmentLine.FINDSET
- Source: AllObjects.txt:2917963
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True -> IF (Invoice) = True -> IF ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = True -> IF (WhseShip) = True -> IF (WhseShip) = True
    - Unresolved incoming values: TempWarehouseShipmentLine.FINDSET
  - Incoming path 2: IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True -> IF (Invoice) = True -> IF ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = True -> IF (WhseShip) = True -> IF (WhseShip) = True
    - Unresolved incoming values: TempWarehouseShipmentLine.FINDSET
  - Incoming path 3: IF (ServDocumentsMgt.SetNoSeries(ServiceHeader)) = True -> IF (Ship) = True -> IF (Invoice) = True -> IF ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) = True -> IF (WhseShip) = True -> IF (WhseShip) = True
    - Unresolved incoming values: TempWarehouseShipmentLine.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WarehouseShipmentHeaderLocal.GET(WarehouseShipmentHeader."No.")
- Source: AllObjects.txt:2917970
- Table field references:
  - WarehouseShipmentHeader -> Table 7320 (Warehouse Shipment Header).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: WarehouseShipmentHeader."No."
  - Incoming path 2: CASE 
    - Unresolved incoming values: WarehouseShipmentHeader."No."
  - Incoming path 3: CASE 
    - Unresolved incoming values: WarehouseShipmentHeader."No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShip
- Source: AllObjects.txt:2917977
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (WarehouseShipmentHeaderLocal.GET(WarehouseShipmentHeader."No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: WhseShip
  - Incoming path 2: CASE  -> IF (WarehouseShipmentHeaderLocal.GET(WarehouseShipmentHeader."No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: WhseShip
  - Incoming path 3: CASE  -> IF (WarehouseShipmentHeaderLocal.GET(WarehouseShipmentHeader."No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: WhseShip
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateAll

IF condition: DirectlyFromPosting
- Source: AllObjects.txt:2800911
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DirectlyFromPosting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView2.ISEMPTY
- Source: AllObjects.txt:2800914
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.ISEMPTY
  - Incoming path 2: IF (DirectlyFromPosting) = False
    - Unresolved incoming values: AnalysisView2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DirectlyFromPosting
- Source: AllObjects.txt:2800919
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = True
    - Unresolved incoming values: DirectlyFromPosting
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (AnalysisView2.ISEMPTY) = True
    - Unresolved incoming values: DirectlyFromPosting
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = False
    - Unresolved incoming values: DirectlyFromPosting
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView2.FINDSET
- Source: AllObjects.txt:2800923
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.FINDSET
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (AnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.FINDSET
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = False -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.CreatePostedShptHeader

IF condition: NOT WhseShptHeader."Create Posted Header"
- Source: AllObjects.txt:2888638
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Create Posted Header [Field 50, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptHeader."Create Posted Header"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseComment.FIND('-')
- Source: AllObjects.txt:2888706
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptHeader."Create Posted Header") = True
  - Incoming path 2: IF (NOT WhseShptHeader."Create Posted Header") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.CreatePostedShptLine

IF condition: WhseShptHeader."Shipment Date" <> 0D
- Source: AllObjects.txt:2888725
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Source Document"
- Source: AllObjects.txt:2888732
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.PostUpdateWhseDocuments

IF condition: "Qty. Outstanding" = "Qty. to Ship"
- Source: AllObjects.txt:2888583
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShptLine2.FINDFIRST
- Source: AllObjects.txt:2888598
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = "Qty. to Ship") = True
    - Unresolved incoming values: WhseShptLine2.FINDFIRST
  - Incoming path 2: IF ("Qty. Outstanding" = "Qty. to Ship") = False
    - Unresolved incoming values: WhseShptLine2.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeaderParam."Create Posted Header"
- Source: AllObjects.txt:2888603
- Table field references:
  - WhseShptHeaderParam -> Table 7320 (Warehouse Shipment Header).Create Posted Header [Field 50, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = "Qty. to Ship") = True -> IF (NOT WhseShptLine2.FINDFIRST) = False
    - Unresolved incoming values: WhseShptHeaderParam."Create Posted Header"
  - Incoming path 2: IF ("Qty. Outstanding" = "Qty. to Ship") = False -> IF (NOT WhseShptLine2.FINDFIRST) = False
    - Unresolved incoming values: WhseShptHeaderParam."Create Posted Header"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5770.Release

IF condition: ServiceLine.FINDSET
- Source: AllObjects.txt:2889513
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServiceLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: First OR (ServiceLine."Location Code" <> OldLocationCode) OR                (WhseType <> OldWhseType)
- Source: AllObjects.txt:2889521
- Table field references:
  - ServiceLine -> Table 5902 (Service Line).Location Code [Field 7, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServiceLine.FINDSET) = True
    - WhseType := WhseType::Inbound (source line 2889519)
      - Depends on WhseType assigned WhseType::Inbound at line 2889519
    - Unresolved incoming values: First, ServiceLine."Location Code", OldLocationCode, OldWhseType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5980.CollectItemTrackingInformationFromWhseShptLine

IF condition: NOT FINDSET
- Source: AllObjects.txt:2918240
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5980.CollectWhseShipmentInformation

IF condition: NOT ServiceLine.FINDSET
- Source: AllObjects.txt:2918208
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServiceLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WarehouseShipmentLineLocal.FINDSET
- Source: AllObjects.txt:2918216
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceLine.FINDSET) = True
    - Unresolved incoming values: WarehouseShipmentLineLocal.FINDSET
  - Incoming path 2: IF (NOT ServiceLine.FINDSET) = False
    - Unresolved incoming values: WarehouseShipmentLineLocal.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWarehouseShipmentHeader.INSERT
- Source: AllObjects.txt:2918224
- Table field references:
  - TempWarehouseShipmentHeader.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceLine.FINDSET) = True -> IF (WarehouseShipmentLineLocal.FINDSET) = True
    - Unresolved incoming values: TempWarehouseShipmentHeader.INSERT
  - Incoming path 2: IF (NOT ServiceLine.FINDSET) = False -> IF (WarehouseShipmentLineLocal.FINDSET) = True
    - Unresolved incoming values: TempWarehouseShipmentHeader.INSERT
  - Incoming path 3: IF (NOT ServiceLine.FINDSET) = True -> IF (WarehouseShipmentLineLocal.FINDSET) = False
    - Unresolved incoming values: TempWarehouseShipmentHeader.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5980.Initialize

IF condition: (NOT HideValidationDialog OR NOT GUIALLOWED) AND          Invoice AND (PassedServiceHeader."Document Type" = PassedServiceHeader."Document Type"::Order)
- Source: AllObjects.txt:2917998
- Table field references:
  - PassedServiceHeader -> Table 5900 (Service Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideValidationDialog, GUIALLOWED, Invoice, PassedServiceHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5980.LockTables

IF condition: NOT GLSetup.OptimGLEntLockForMultiuserEnv
- Source: AllObjects.txt:2918156
- Table field references:
  - GLSetup.OptimGLEntLockForMultiuserEnv: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup.OptimGLEntLockForMultiuserEnv
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLEntry.FIND('+')
- Source: AllObjects.txt:2918158
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLSetup.OptimGLEntLockForMultiuserEnv) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5988.CalcInvDiscount

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: AllObjects.txt:2920523
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5988.CheckAndBlankQtys

IF condition: ServLine.FIND('-')
- Source: AllObjects.txt:2921669
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServDocType = DATABASE::"Service Header"
- Source: AllObjects.txt:2921676
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True
    - Unresolved incoming values: ServDocType, DATABASE
  - Incoming path 2: IF (ServLine.FIND('-')) = False
    - Unresolved incoming values: ServDocType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Unit of Measure" = 0
- Source: AllObjects.txt:2921680
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = True
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (ServDocType = DATABASE::"Service Header") = True
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Document Type"
- Source: AllObjects.txt:2921682
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipment No." = ''
- Source: AllObjects.txt:2921685
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = False -> IF (ServDocType = DATABASE::"Service Header") = False -> IF ("Qty. per Unit of Measure" = 0) = False -> CASE "Document Type" IN ("Document Type"::Invoice)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (Ship OR ServAmountsMgt.RoundingLineInserted)
- Source: AllObjects.txt:2921696
- Table field references:
  - ServAmountsMgt.RoundingLineInserted: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE "Document Type" IN ("Document Type"::Invoice) -> IF ("Shipment No." = '') = True
    - Unresolved incoming values: Ship, ServAmountsMgt.RoundingLineInserted
  - Incoming path 2: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE "Document Type" IN ("Document Type"::Invoice) -> IF ("Shipment No." = '') = False
    - Unresolved incoming values: Ship, ServAmountsMgt.RoundingLineInserted
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE "Document Type" IN ("Document Type"::"Credit Memo")
    - Unresolved incoming values: Ship, ServAmountsMgt.RoundingLineInserted
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Invoice) AND ("Shipment No." <> '')
- Source: AllObjects.txt:2921701
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE "Document Type" IN ("Document Type"::Invoice) -> IF ("Shipment No." = '') = True -> IF (NOT (Ship OR ServAmountsMgt.RoundingLineInserted)) = True
  - Incoming path 2: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE "Document Type" IN ("Document Type"::Invoice) -> IF ("Shipment No." = '') = False -> IF (NOT (Ship OR ServAmountsMgt.RoundingLineInserted)) = True
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE "Document Type" IN ("Document Type"::"Credit Memo") -> IF (NOT (Ship OR ServAmountsMgt.RoundingLineInserted)) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: AllObjects.txt:2921708
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE "Document Type" IN ("Document Type"::Invoice) -> IF ("Shipment No." = '') = True -> IF (NOT (Ship OR ServAmountsMgt.RoundingLineInserted)) = True -> IF (("Document Type" = "Document Type"::Invoice) AND ("Shipment No." <> '')) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE "Document Type" IN ("Document Type"::Invoice) -> IF ("Shipment No." = '') = False -> IF (NOT (Ship OR ServAmountsMgt.RoundingLineInserted)) = True -> IF (("Document Type" = "Document Type"::Invoice) AND ("Shipment No." <> '')) = True
    - Unresolved incoming values: Invoice
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE "Document Type" IN ("Document Type"::"Credit Memo") -> IF (NOT (Ship OR ServAmountsMgt.RoundingLineInserted)) = True -> IF (("Document Type" = "Document Type"::Invoice) AND ("Shipment No." <> '')) = True
    - Unresolved incoming values: Invoice
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS("Qty. to Invoice") > ABS(MaxQtyToInvoice)
- Source: AllObjects.txt:2921709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. per Unit of Measure" = 0) = True -> CASE "Document Type" IN ("Document Type"::Invoice) -> IF ("Shipment No." = '') = True -> IF (NOT (Ship OR ServAmountsMgt.RoundingLineInserted)) = True -> IF (("Document Type" = "Document Type"::Invoice) AND ("Shipment No." <> '')) = True -> IF (Invoice) = True
    - Unresolved incoming values: MaxQtyToInvoice
  - Incoming path 2: IF ("Qty. per Unit of Measure" = 0) = True -> CASE "Document Type" IN ("Document Type"::Invoice) -> IF ("Shipment No." = '') = False -> IF (NOT (Ship OR ServAmountsMgt.RoundingLineInserted)) = True -> IF (("Document Type" = "Document Type"::Invoice) AND ("Shipment No." <> '')) = True -> IF (Invoice) = True
    - Unresolved incoming values: MaxQtyToInvoice
  - Incoming path 3: IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE "Document Type" IN ("Document Type"::"Credit Memo") -> IF (NOT (Ship OR ServAmountsMgt.RoundingLineInserted)) = True -> IF (("Document Type" = "Document Type"::Invoice) AND ("Shipment No." <> '')) = True -> IF (Invoice) = True
    - Unresolved incoming values: MaxQtyToInvoice
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Consume
- Source: AllObjects.txt:2921719
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE 
    - Unresolved incoming values: Consume
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE 
    - Unresolved incoming values: Consume
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = False -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE 
    - Unresolved incoming values: Consume
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS("Qty. to Consume") > ABS(MaxQtyToConsume)
- Source: AllObjects.txt:2921720
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE  -> IF (Consume) = True
    - Unresolved incoming values: MaxQtyToConsume
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (ServDocType = DATABASE::"Service Header") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE  -> IF (Consume) = True
    - Unresolved incoming values: MaxQtyToConsume
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (ServDocType = DATABASE::"Service Header") = False -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE  -> IF (Consume) = True
    - Unresolved incoming values: MaxQtyToConsume
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5988.PostDocumentLines

IF condition: ServLine.FIND('-')
- Source: AllObjects.txt:2920569
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.Type = ServLine.Type::Item
- Source: AllObjects.txt:2920572
- Table field references:
  - ServLine -> Table 5902 (Service Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, Item, Resource, Cost, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True
    - Unresolved incoming values: ServLine.Type
  - Incoming path 2: IF (ServLine.FIND('-')) = False
    - Unresolved incoming values: ServLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::Item
- Source: AllObjects.txt:2920583
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (ServLine.Type = ServLine.Type::Item) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (ServLine.Type = ServLine.Type::Item) = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (ServLine.Type = ServLine.Type::Item) = False
    - Unresolved incoming values: Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "Spare Part Action"::Permanent,                 "Spare Part Action"::"Temporary"]
- Source: AllObjects.txt:2920587
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (ServLine.Type = ServLine.Type::Item) = True -> IF (Type = Type::Item) = True
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (ServLine.Type = ServLine.Type::Item) = True -> IF (Type = Type::Item) = True
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (ServLine.Type = ServLine.Type::Item) = False -> IF (Type = Type::Item) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Ship AND ("Document Type" = "Document Type"::Order) OR                 ("Document Type" = "Document Type"::Invoice)) AND                ("Qty. to Ship" <> 0) AND NOT ServAmountsMgt.RoundingLineInserted
- Source: AllObjects.txt:2920597
- Table field references:
  - ServAmountsMgt.RoundingLineInserted: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (ServLine.Type = ServLine.Type::Item) = True -> IF (Type = Type::Item) = True -> IF ("Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "…) = True
    - Unresolved incoming values: Ship, ServAmountsMgt.RoundingLineInserted
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (ServLine.Type = ServLine.Type::Item) = True -> IF (Type = Type::Item) = True -> IF ("Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "…) = True
    - Unresolved incoming values: Ship, ServAmountsMgt.RoundingLineInserted
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (ServLine.Type = ServLine.Type::Item) = False -> IF (Type = Type::Item) = True -> IF ("Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "…) = True
    - Unresolved incoming values: Ship, ServAmountsMgt.RoundingLineInserted
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Appl.-to Service Entry" = 0
- Source: AllObjects.txt:2920608
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (ServLine.Type = ServLine.Type::Item) = True -> IF (Type = Type::Item) = True -> IF ("Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "…) = True -> IF ((Ship AND ("Document Type" = "Document Type"::Order) OR                 ("Document Type" = "Documen…) = True
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (ServLine.Type = ServLine.Type::Item) = True -> IF (Type = Type::Item) = True -> IF ("Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "…) = True -> IF ((Ship AND ("Document Type" = "Document Type"::Order) OR                 ("Document Type" = "Documen…) = True
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (ServLine.Type = ServLine.Type::Item) = False -> IF (Type = Type::Item) = True -> IF ("Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "…) = True -> IF ((Ship AND ("Document Type" = "Document Type"::Order) OR                 ("Document Type" = "Documen…) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND ("No." <> '')
- Source: AllObjects.txt:2920612
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FIND('-')) = True -> IF (ServLine.Type = ServLine.Type::Item) = True -> IF (Type = Type::Item) = True -> IF ("Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "…) = True -> IF ((Ship AND ("Document Type" = "Document Type"::Order) OR                 ("Document Type" = "Documen…) = True -> IF ("Appl.-to Service Entry" = 0) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (ServLine.FIND('-')) = False -> IF (ServLine.Type = ServLine.Type::Item) = True -> IF (Type = Type::Item) = True -> IF ("Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "…) = True -> IF ((Ship AND ("Document Type" = "Document Type"::Order) OR                 ("Document Type" = "Documen…) = True -> IF ("Appl.-to Service Entry" = 0) = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF (ServLine.FIND('-')) = True -> IF (ServLine.Type = ServLine.Type::Item) = False -> IF (Type = Type::Item) = True -> IF ("Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "…) = True -> IF ((Ship AND ("Document Type" = "Document Type"::Order) OR                 ("Document Type" = "Documen…) = True -> IF ("Appl.-to Service Entry" = 0) = True
    - Unresolved incoming values: Type
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Costing Method" = Item."Costing Method"::Standard) AND NOT IsShipment
- Source: AllObjects.txt:2920614
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.Type = ServLine.Type::Item) = True -> IF (Type = Type::Item) = True -> IF ("Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "…) = True -> IF ((Ship AND ("Document Type" = "Document Type"::Order) OR                 ("Document Type" = "Documen…) = True -> IF ("Appl.-to Service Entry" = 0) = True -> IF ((Type = Type::Item) AND ("No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method", IsShipment
  - Incoming path 2: IF (ServLine.Type = ServLine.Type::Item) = True -> IF (Type = Type::Item) = True -> IF ("Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "…) = True -> IF ((Ship AND ("Document Type" = "Document Type"::Order) OR                 ("Document Type" = "Documen…) = True -> IF ("Appl.-to Service Entry" = 0) = True -> IF ((Type = Type::Item) AND ("No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method", IsShipment
  - Incoming path 3: IF (ServLine.Type = ServLine.Type::Item) = False -> IF (Type = Type::Item) = True -> IF ("Spare Part Action" IN                ["Spare Part Action"::"Component Replaced",                 "…) = True -> IF ((Ship AND ("Document Type" = "Document Type"::Order) OR                 ("Document Type" = "Documen…) = True -> IF ("Appl.-to Service Entry" = 0) = True -> IF ((Type = Type::Item) AND ("No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method", IsShipment
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckCloseCondition(                  Quantity,"Qty. to Invoice","Qty. to Consume","Quantity Invoiced","Quantity Consumed") = FALSE
- Source: AllObjects.txt:2920618
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 2: CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 3: CASE 
    - Unresolved incoming values: Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity = 0
- Source: AllObjects.txt:2920623
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (CheckCloseCondition(                  Quantity,"Qty. to Invoice","Qty. to Consume","Quantity Invoic…) = True -> CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 2: CASE  -> IF (CheckCloseCondition(                  Quantity,"Qty. to Invoice","Qty. to Consume","Quantity Invoic…) = True -> CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 3: CASE  -> IF (CheckCloseCondition(                  Quantity,"Qty. to Invoice","Qty. to Consume","Quantity Invoic…) = True -> CASE 
    - Unresolved incoming values: Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <> "Document Type"::"Credit Memo"
- Source: AllObjects.txt:2920638
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (CheckCloseCondition(                  Quantity,"Qty. to Invoice","Qty. to Consume","Quantity Invoic…) = True -> CASE  -> IF (Quantity = 0) = True -> CASE 
  - Incoming path 2: CASE  -> IF (CheckCloseCondition(                  Quantity,"Qty. to Invoice","Qty. to Consume","Quantity Invoic…) = True -> CASE  -> IF (Quantity = 0) = True -> CASE 
  - Incoming path 3: CASE  -> IF (CheckCloseCondition(                  Quantity,"Qty. to Invoice","Qty. to Consume","Quantity Invoic…) = True -> CASE  -> IF (Quantity = 0) = True -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Credit Memo"
- Source: AllObjects.txt:2920644
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckCloseCondition(                  Quantity,"Qty. to Invoice","Qty. to Consume","Quantity Invoic…) = True -> CASE  -> IF (Quantity = 0) = True -> CASE  -> IF ("Document Type" <> "Document Type"::"Credit Memo") = True -> CASE 
  - Incoming path 2: IF (CheckCloseCondition(                  Quantity,"Qty. to Invoice","Qty. to Consume","Quantity Invoic…) = True -> CASE  -> IF (Quantity = 0) = True -> CASE  -> IF ("Document Type" <> "Document Type"::"Credit Memo") = True -> CASE 
  - Incoming path 3: IF (CheckCloseCondition(                  Quantity,"Qty. to Invoice","Qty. to Consume","Quantity Invoic…) = True -> CASE  -> IF (Quantity = 0) = True -> CASE  -> IF ("Document Type" <> "Document Type"::"Credit Memo") = True -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Invoice OR ("Document Type" = "Document Type"::Invoice)) AND                  ("Qty. to Invoice" <> 0) AND NOT ServAmountsMgt.RoundingLineInserted
- Source: AllObjects.txt:2920649
- Table field references:
  - ServAmountsMgt.RoundingLineInserted: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Quantity = 0) = True -> CASE  -> IF ("Document Type" <> "Document Type"::"Credit Memo") = True -> CASE  -> IF ("Document Type" = "Document Type"::"Credit Memo") = False
    - Unresolved incoming values: Invoice, ServAmountsMgt.RoundingLineInserted
  - Incoming path 2: CASE  -> IF (Quantity = 0) = True -> CASE  -> IF ("Document Type" <> "Document Type"::"Credit Memo") = True -> CASE  -> IF ("Document Type" = "Document Type"::"Credit Memo") = False
    - Unresolved incoming values: Invoice, ServAmountsMgt.RoundingLineInserted
  - Incoming path 3: CASE  -> IF (Quantity = 0) = True -> CASE  -> IF ("Document Type" <> "Document Type"::"Credit Memo") = True -> CASE  -> IF ("Document Type" = "Document Type"::"Credit Memo") = False
    - Unresolved incoming values: Invoice, ServAmountsMgt.RoundingLineInserted
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Consume AND ("Document Type" = "Document Type"::Order) AND                ("Qty. to Consume" <> 0)
- Source: AllObjects.txt:2920657
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> CASE  -> IF ("Document Type" <> "Document Type"::"Credit Memo") = True -> CASE  -> IF ("Document Type" = "Document Type"::"Credit Memo") = True -> CASE 
    - Unresolved incoming values: Consume
  - Incoming path 2: IF (Quantity = 0) = True -> CASE  -> IF ("Document Type" <> "Document Type"::"Credit Memo") = True -> CASE  -> IF ("Document Type" = "Document Type"::"Credit Memo") = True -> CASE 
    - Unresolved incoming values: Consume
  - Incoming path 3: IF (Quantity = 0) = True -> CASE  -> IF ("Document Type" <> "Document Type"::"Credit Memo") = True -> CASE  -> IF ("Document Type" = "Document Type"::"Credit Memo") = True -> CASE 
    - Unresolved incoming values: Consume
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: AllObjects.txt:2920668
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" <> "Document Type"::"Credit Memo") = True -> CASE  -> IF ("Document Type" = "Document Type"::"Credit Memo") = True -> CASE  -> IF (Consume AND ("Document Type" = "Document Type"::Order) AND                ("Qty. to Consume" <> 0)) = True -> CASE 
    - Unresolved incoming values: Invoice
  - Incoming path 2: IF ("Document Type" <> "Document Type"::"Credit Memo") = True -> CASE  -> IF ("Document Type" = "Document Type"::"Credit Memo") = True -> CASE  -> IF (Consume AND ("Document Type" = "Document Type"::Order) AND                ("Qty. to Consume" <> 0)) = True -> CASE 
    - Unresolved incoming values: Invoice
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Invoice
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" = 0
- Source: AllObjects.txt:2920669
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document Type" = "Document Type"::"Credit Memo") = True -> CASE  -> IF (Consume AND ("Document Type" = "Document Type"::Order) AND                ("Qty. to Consume" <> 0)) = True -> CASE  -> IF (Invoice) = True
  - Incoming path 2: CASE  -> IF ("Document Type" = "Document Type"::"Credit Memo") = True -> CASE  -> IF (Consume AND ("Document Type" = "Document Type"::Order) AND                ("Qty. to Consume" <> 0)) = True -> CASE  -> IF (Invoice) = True
  - Incoming path 3: CASE  -> CASE  -> IF (Invoice) = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Consume
- Source: AllObjects.txt:2920675
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Consume
  - Incoming path 2: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: Consume
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: Consume
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Consume" = 0
- Source: AllObjects.txt:2920676
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (Consume) = True
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (Consume) = True
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (Consume) = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Credit Memo"
- Source: AllObjects.txt:2920683
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecificationExists
- Source: AllObjects.txt:2920690
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - TrackingSpecificationExists := FALSE (source line 2920677)
  - Incoming path 2: CASE  -> CASE 
    - TrackingSpecificationExists := FALSE (source line 2920677)
  - Incoming path 3: CASE  -> CASE 
    - TrackingSpecificationExists := FALSE (source line 2920677)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Type
- Source: AllObjects.txt:2920694
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ship AND ("Document Type" = "Document Type"::Order)
- Source: AllObjects.txt:2920701
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Item)
    - Unresolved incoming values: Ship
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice AND (RemQtyToBeInvoiced <> 0)
- Source: AllObjects.txt:2920710
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Item) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = True
    - Unresolved incoming values: Invoice, RemQtyToBeInvoiced
  - Incoming path 2: CASE  -> CASE  -> IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Item) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = False
    - Unresolved incoming values: Invoice, RemQtyToBeInvoiced
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Consume AND (RemQtyToBeConsumed <> 0)
- Source: AllObjects.txt:2920719
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Item) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = True -> IF (Invoice AND (RemQtyToBeInvoiced <> 0)) = True
    - Unresolved incoming values: Consume, RemQtyToBeConsumed
  - Incoming path 2: CASE  -> IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Item) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = False -> IF (Invoice AND (RemQtyToBeInvoiced <> 0)) = True
    - Unresolved incoming values: Consume, RemQtyToBeConsumed
  - Incoming path 3: CASE  -> IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Item) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = True -> IF (Invoice AND (RemQtyToBeInvoiced <> 0)) = False
    - Unresolved incoming values: Consume, RemQtyToBeConsumed
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ("Document Type" IN ["Document Type"::"Credit Memo"])
- Source: AllObjects.txt:2920728
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Item) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = True -> IF (Invoice AND (RemQtyToBeInvoiced <> 0)) = True -> IF (Consume AND (RemQtyToBeConsumed <> 0)) = True
  - Incoming path 2: IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Item) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = False -> IF (Invoice AND (RemQtyToBeInvoiced <> 0)) = True -> IF (Consume AND (RemQtyToBeConsumed <> 0)) = True
  - Incoming path 3: IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Item) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = True -> IF (Invoice AND (RemQtyToBeInvoiced <> 0)) = False -> IF (Consume AND (RemQtyToBeConsumed <> 0)) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ABS("Qty. to Ship") - ABS("Qty. to Consume") - ABS("Qty. to Invoice")) > ABS(RemQtyToBeConsumed)) OR                        ((ABS("Qty. to Ship") - ABS("Qty. to Consume") - ABS("Qty. to Invoice")) > ABS(RemQtyToBeInvoiced))
- Source: AllObjects.txt:2920729
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE Type IN (Type::Item) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = True -> IF (Invoice AND (RemQtyToBeInvoiced <> 0)) = True -> IF (Consume AND (RemQtyToBeConsumed <> 0)) = True -> IF (NOT ("Document Type" IN ["Document Type"::"Credit Memo"])) = True
    - Unresolved incoming values: RemQtyToBeConsumed, RemQtyToBeInvoiced
  - Incoming path 2: CASE  -> CASE Type IN (Type::Item) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = False -> IF (Invoice AND (RemQtyToBeInvoiced <> 0)) = True -> IF (Consume AND (RemQtyToBeConsumed <> 0)) = True -> IF (NOT ("Document Type" IN ["Document Type"::"Credit Memo"])) = True
    - Unresolved incoming values: RemQtyToBeConsumed, RemQtyToBeInvoiced
  - Incoming path 3: CASE  -> CASE Type IN (Type::Item) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = True -> IF (Invoice AND (RemQtyToBeInvoiced <> 0)) = False -> IF (Consume AND (RemQtyToBeConsumed <> 0)) = True -> IF (NOT ("Document Type" IN ["Document Type"::"Credit Memo"])) = True
    - Unresolved incoming values: RemQtyToBeConsumed, RemQtyToBeInvoiced
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ship AND ("Document Type" = "Document Type"::Order)
- Source: AllObjects.txt:2920744
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Resource)
    - Unresolved incoming values: Ship
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT Consume) AND ("Qty. to Ship" <> 0)
- Source: AllObjects.txt:2920747
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Resource) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = True
    - Unresolved incoming values: Consume
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" <> 0
- Source: AllObjects.txt:2920750
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Resource) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = True -> IF ((NOT Consume) AND ("Qty. to Ship" <> 0)) = True
  - Incoming path 2: CASE  -> IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Resource) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = True -> IF ((NOT Consume) AND ("Qty. to Ship" <> 0)) = False
  - Incoming path 3: CASE  -> CASE  -> IF (TrackingSpecificationExists) = False -> CASE  -> CASE Type IN (Type::Resource) -> IF (Ship AND ("Document Type" = "Document Type"::Order)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Consume AND ("Document Type" = "Document Type"::Order)
- Source: AllObjects.txt:2920755
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TrackingSpecificationExists) = True -> CASE  -> CASE 
    - Unresolved incoming values: Consume
  - Incoming path 2: CASE  -> CASE  -> IF (TrackingSpecificationExists) = True -> CASE  -> CASE 
    - Unresolved incoming values: Consume
  - Incoming path 3: CASE  -> CASE  -> IF (TrackingSpecificationExists) = True -> CASE  -> CASE Type IN (Type::Item) -> CASE 
    - Unresolved incoming values: Consume
  - 123 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServPostingJnlsMgt.PostJobJnlLine(ServHeader,ServLine,RemQtyToBeConsumed,ItemLedgShptEntryNo)
- Source: AllObjects.txt:2920756
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TrackingSpecificationExists) = True -> CASE  -> CASE  -> IF (Consume AND ("Document Type" = "Document Type"::Order)) = True
    - Unresolved incoming values: ServHeader, ServLine, RemQtyToBeConsumed, ItemLedgShptEntryNo
  - Incoming path 2: CASE  -> CASE  -> IF (TrackingSpecificationExists) = True -> CASE  -> CASE  -> IF (Consume AND ("Document Type" = "Document Type"::Order)) = True
    - Unresolved incoming values: ServHeader, ServLine, RemQtyToBeConsumed, ItemLedgShptEntryNo
  - Incoming path 3: CASE  -> IF (TrackingSpecificationExists) = True -> CASE  -> CASE Type IN (Type::Item) -> CASE  -> IF (Consume AND ("Document Type" = "Document Type"::Order)) = True
    - Unresolved incoming values: ServHeader, ServLine, RemQtyToBeConsumed, ItemLedgShptEntryNo
  - 123 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Resource) AND (RemQtyToBeConsumed <> 0)
- Source: AllObjects.txt:2920762
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TrackingSpecificationExists) = True -> CASE  -> CASE  -> IF (Consume AND ("Document Type" = "Document Type"::Order)) = True -> IF (ServPostingJnlsMgt.PostJobJnlLine(ServHeader,ServLine,RemQtyToBeConsumed,ItemLedgShptEntryNo)) = False
    - Unresolved incoming values: Type, RemQtyToBeConsumed
  - Incoming path 2: CASE  -> IF (TrackingSpecificationExists) = True -> CASE  -> CASE  -> IF (Consume AND ("Document Type" = "Document Type"::Order)) = True -> IF (ServPostingJnlsMgt.PostJobJnlLine(ServHeader,ServLine,RemQtyToBeConsumed,ItemLedgShptEntryNo)) = False
    - Unresolved incoming values: Type, RemQtyToBeConsumed
  - Incoming path 3: IF (TrackingSpecificationExists) = True -> CASE  -> CASE Type IN (Type::Item) -> CASE  -> IF (Consume AND ("Document Type" = "Document Type"::Order)) = True -> IF (ServPostingJnlsMgt.PostJobJnlLine(ServHeader,ServLine,RemQtyToBeConsumed,ItemLedgShptEntryNo)) = False
    - Unresolved incoming values: Type, RemQtyToBeConsumed
  - 123 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ship AND ("Document Type" = "Document Type"::Order)
- Source: AllObjects.txt:2920766
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Ship
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Ship
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Ship
  - 123 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type <> Type::" ") AND ("Qty. to Invoice" <> 0)
- Source: AllObjects.txt:2920774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Type
  - 123 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ship
- Source: AllObjects.txt:2920781
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Ship
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Ship
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Ship
  - 123 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: AllObjects.txt:2920783
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Invoice
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Invoice
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Invoice
  - 123 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]
- Source: AllObjects.txt:2920784
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (Invoice) = True
  - Incoming path 2: CASE  -> CASE  -> IF (Invoice) = True
  - Incoming path 3: CASE  -> CASE  -> IF (Invoice) = True
  - 123 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice OR Consume
- Source: AllObjects.txt:2920789
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Invoice, Consume
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Invoice, Consume
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: Invoice, Consume
  - 123 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServAmountsMgt.RoundingLineInserted
- Source: AllObjects.txt:2920792
- Table field references:
  - ServAmountsMgt.RoundingLineInserted: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ServAmountsMgt.RoundingLineInserted
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: ServAmountsMgt.RoundingLineInserted
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: ServAmountsMgt.RoundingLineInserted
  - 123 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLineRetrieved AND SalesSetup."Invoice Rounding"
- Source: AllObjects.txt:2920797
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (ServAmountsMgt.RoundingLineInserted) = False
    - LastLineRetrieved := NEXT = 0 (source line 2920796)
      - Upstream NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 2: CASE  -> CASE  -> IF (ServAmountsMgt.RoundingLineInserted) = False
    - LastLineRetrieved := NEXT = 0 (source line 2920796)
      - Upstream NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 3: CASE  -> CASE  -> IF (ServAmountsMgt.RoundingLineInserted) = False
    - LastLineRetrieved := NEXT = 0 (source line 2920796)
      - Upstream NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - 123 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

- 8 additional IF/CASE nodes omitted for report size.

### Codeunit 5988.PrepareCrMemoHeader

IF condition: "Posting No." <> ''
- Source: AllObjects.txt:2921182
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5988.PrepareInvoiceHeader

IF condition: "Document Type" = "Document Type"::Order
- Source: AllObjects.txt:2921116
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting No." <> ''
- Source: AllObjects.txt:2921125
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::Order) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Copy Comments Order to Invoice"
- Source: AllObjects.txt:2921131
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Copy Comments Order to Invoice [Field 81, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: ServMgtSetup."Copy Comments Order to Invoice"
  - Incoming path 2: IF ("Document Type" = "Document Type"::Order) = False -> IF ("Posting No." <> '') = True
    - Unresolved incoming values: ServMgtSetup."Copy Comments Order to Invoice"
  - Incoming path 3: IF ("Document Type" = "Document Type"::Order) = False -> IF ("Posting No." <> '') = False
    - Unresolved incoming values: ServMgtSetup."Copy Comments Order to Invoice"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Document Type"
- Source: AllObjects.txt:2921140
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Invoice) OR            ("Document Type" = "Document Type"::Order) AND ServMgtSetup."Copy Comments Order to Invoice"
- Source: AllObjects.txt:2921150
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Copy Comments Order to Invoice [Field 81, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::Order) = True -> IF (ServMgtSetup."Copy Comments Order to Invoice") = True -> CASE "Document Type" IN ("Document Type"::Invoice)
    - Unresolved incoming values: ServMgtSetup."Copy Comments Order to Invoice"
  - Incoming path 2: IF ("Document Type" = "Document Type"::Order) = True -> IF (ServMgtSetup."Copy Comments Order to Invoice") = True -> CASE "Document Type" IN ("Document Type"::Order)
    - Unresolved incoming values: ServMgtSetup."Copy Comments Order to Invoice"
  - Incoming path 3: IF ("Document Type" = "Document Type"::Order) = True -> IF (ServMgtSetup."Copy Comments Order to Invoice") = True -> CASE "Document Type" unmatched
    - Unresolved incoming values: ServMgtSetup."Copy Comments Order to Invoice"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5988.PrepareShipmentHeader

IF condition: "Document Type" = "Document Type"::Order
- Source: AllObjects.txt:2920986
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Copy Comments Order to Shpt."
- Source: AllObjects.txt:2920991
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Copy Comments Order to Shpt. [Field 82, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: ServMgtSetup."Copy Comments Order to Shpt."
  - Incoming path 2: IF ("Document Type" = "Document Type"::Order) = False
    - Unresolved incoming values: ServMgtSetup."Copy Comments Order to Shpt."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Order) AND ServMgtSetup."Copy Comments Order to Shpt."
- Source: AllObjects.txt:2921002
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Copy Comments Order to Shpt. [Field 82, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::Order) = True -> IF (ServMgtSetup."Copy Comments Order to Shpt.") = True
    - Unresolved incoming values: ServMgtSetup."Copy Comments Order to Shpt."
  - Incoming path 2: IF ("Document Type" = "Document Type"::Order) = False -> IF (ServMgtSetup."Copy Comments Order to Shpt.") = True
    - Unresolved incoming values: ServMgtSetup."Copy Comments Order to Shpt."
  - Incoming path 3: IF ("Document Type" = "Document Type"::Order) = True -> IF (ServMgtSetup."Copy Comments Order to Shpt.") = False
    - Unresolved incoming values: ServMgtSetup."Copy Comments Order to Shpt."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServItemLine.FIND('-')
- Source: AllObjects.txt:2921010
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::Order) = True -> IF (ServMgtSetup."Copy Comments Order to Shpt.") = True -> IF (("Document Type" = "Document Type"::Order) AND ServMgtSetup."Copy Comments Order to Shpt.") = True
  - Incoming path 2: IF ("Document Type" = "Document Type"::Order) = False -> IF (ServMgtSetup."Copy Comments Order to Shpt.") = True -> IF (("Document Type" = "Document Type"::Order) AND ServMgtSetup."Copy Comments Order to Shpt.") = True
  - Incoming path 3: IF ("Document Type" = "Document Type"::Order) = True -> IF (ServMgtSetup."Copy Comments Order to Shpt.") = False -> IF (("Document Type" = "Document Type"::Order) AND ServMgtSetup."Copy Comments Order to Shpt.") = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServItemLine."Contract No." <> '') AND (ServItemLine."Contract Line No." <> 0) AND                  ("Contract No." <> '')
- Source: AllObjects.txt:2921018
- Table field references:
  - ServItemLine -> Table 5901 (Service Item Line).Contract No. [Field 26, Code20]
  - ServItemLine -> Table 5901 (Service Item Line).Contract Line No. [Field 63, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::Order) = True -> IF (ServMgtSetup."Copy Comments Order to Shpt.") = True -> IF (("Document Type" = "Document Type"::Order) AND ServMgtSetup."Copy Comments Order to Shpt.") = True -> IF (ServItemLine.FIND('-')) = True
    - Unresolved incoming values: ServItemLine."Contract No.", ServItemLine."Contract Line No."
  - Incoming path 2: IF ("Document Type" = "Document Type"::Order) = False -> IF (ServMgtSetup."Copy Comments Order to Shpt.") = True -> IF (("Document Type" = "Document Type"::Order) AND ServMgtSetup."Copy Comments Order to Shpt.") = True -> IF (ServItemLine.FIND('-')) = True
    - Unresolved incoming values: ServItemLine."Contract No.", ServItemLine."Contract Line No."
  - Incoming path 3: IF ("Document Type" = "Document Type"::Order) = True -> IF (ServMgtSetup."Copy Comments Order to Shpt.") = False -> IF (("Document Type" = "Document Type"::Order) AND ServMgtSetup."Copy Comments Order to Shpt.") = True -> IF (ServItemLine.FIND('-')) = True
    - Unresolved incoming values: ServItemLine."Contract No.", ServItemLine."Contract Line No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ServLine.FINDFIRST
- Source: AllObjects.txt:2921024
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::Order) = True -> IF (ServMgtSetup."Copy Comments Order to Shpt.") = True -> IF (("Document Type" = "Document Type"::Order) AND ServMgtSetup."Copy Comments Order to Shpt.") = True -> IF (ServItemLine.FIND('-')) = True -> IF ((ServItemLine."Contract No." <> '') AND (ServItemLine."Contract Line No." <> 0) AND                …) = True
    - Unresolved incoming values: ServLine.FINDFIRST
  - Incoming path 2: IF ("Document Type" = "Document Type"::Order) = False -> IF (ServMgtSetup."Copy Comments Order to Shpt.") = True -> IF (("Document Type" = "Document Type"::Order) AND ServMgtSetup."Copy Comments Order to Shpt.") = True -> IF (ServItemLine.FIND('-')) = True -> IF ((ServItemLine."Contract No." <> '') AND (ServItemLine."Contract Line No." <> 0) AND                …) = True
    - Unresolved incoming values: ServLine.FINDFIRST
  - Incoming path 3: IF ("Document Type" = "Document Type"::Order) = True -> IF (ServMgtSetup."Copy Comments Order to Shpt.") = False -> IF (("Document Type" = "Document Type"::Order) AND ServMgtSetup."Copy Comments Order to Shpt.") = True -> IF (ServItemLine.FIND('-')) = True -> IF ((ServItemLine."Contract No." <> '') AND (ServItemLine."Contract Line No." <> 0) AND                …) = True
    - Unresolved incoming values: ServLine.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5988.SetLastNos

IF condition: Ship
- Source: AllObjects.txt:2921845
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Ship
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: AllObjects.txt:2921850
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Ship) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: IF (Ship) = False
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLinesPassed AND CloseCondition
- Source: AllObjects.txt:2921854
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Ship) = True -> IF (Invoice) = True
    - Unresolved incoming values: ServLinesPassed, CloseCondition
  - Incoming path 2: IF (Ship) = False -> IF (Invoice) = True
    - Unresolved incoming values: ServLinesPassed, CloseCondition
  - Incoming path 3: IF (Ship) = True -> IF (Invoice) = False
    - Unresolved incoming values: ServLinesPassed, CloseCondition
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5988.SetNoSeries

IF condition: Invoice AND ("Posting No." = '')
- Source: AllObjects.txt:2921822
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No. Series" <> '') OR ("Document Type" = "Document Type"::Order)
- Source: AllObjects.txt:2921823
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Invoice AND ("Posting No." = '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No. Series" <> "Posting No. Series") OR ("Document Type" = "Document Type"::Order)
- Source: AllObjects.txt:2921826
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Invoice AND ("Posting No." = '')) = True -> IF (("No. Series" <> '') OR ("Document Type" = "Document Type"::Order)) = True
  - Incoming path 2: IF (Invoice AND ("Posting No." = '')) = True -> IF (("No. Series" <> '') OR ("Document Type" = "Document Type"::Order)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyHeader
- Source: AllObjects.txt:2921835
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Invoice AND ("Posting No." = '')) = True -> IF (("No. Series" <> '') OR ("Document Type" = "Document Type"::Order)) = True -> IF (("No. Series" <> "Posting No. Series") OR ("Document Type" = "Document Type"::Order)) = True
    - ModifyHeader := TRUE (source line 2921829)
  - Incoming path 2: IF (Invoice AND ("Posting No." = '')) = True -> IF (("No. Series" <> '') OR ("Document Type" = "Document Type"::Order)) = False -> IF (("No. Series" <> "Posting No. Series") OR ("Document Type" = "Document Type"::Order)) = True
    - ModifyHeader := TRUE (source line 2921829)
  - Incoming path 3: IF (Invoice AND ("Posting No." = '')) = True -> IF (("No. Series" <> '') OR ("Document Type" = "Document Type"::Order)) = True -> IF (("No. Series" <> "Posting No. Series") OR ("Document Type" = "Document Type"::Order)) = False
    - Unresolved incoming values: ModifyHeader
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5988.UpdateDocumentLines

IF condition: ("Document Type" = "Document Type"::Order) AND NOT CloseCondition
- Source: AllObjects.txt:2920898
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CloseCondition
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLinesPassed
- Source: AllObjects.txt:2920906
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Document Type" = "Document Type"::Order) AND NOT CloseCondition) = False
    - Unresolved incoming values: ServLinesPassed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Document Type"
- Source: AllObjects.txt:2920909
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.UpdateAll

IF condition: DirectlyFromPosting
- Source: AllObjects.txt:2942064
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DirectlyFromPosting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAnalysisView2.ISEMPTY
- Source: AllObjects.txt:2942067
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.ISEMPTY
  - Incoming path 2: IF (DirectlyFromPosting) = False
    - Unresolved incoming values: ItemAnalysisView2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DirectlyFromPosting
- Source: AllObjects.txt:2942072
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (ItemAnalysisView2.ISEMPTY) = True
    - Unresolved incoming values: DirectlyFromPosting
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (ItemAnalysisView2.ISEMPTY) = True
    - Unresolved incoming values: DirectlyFromPosting
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (ItemAnalysisView2.ISEMPTY) = False
    - Unresolved incoming values: DirectlyFromPosting
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAnalysisView2.FINDSET
- Source: AllObjects.txt:2942076
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (ItemAnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.FINDSET
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (ItemAnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.FINDSET
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (ItemAnalysisView2.ISEMPTY) = False -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5936.ServiceDocument

CASE condition: SalesDocType
- Source: AllObjects.txt:173195
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServDocReg.FINDFIRST
- Source: AllObjects.txt:173202
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SalesDocType IN (SalesDocType::Invoice)
    - Unresolved incoming values: ServDocReg.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ServDocReg."Source Document Type"
- Source: AllObjects.txt:173203
- Table field references:
  - ServDocReg -> Table 5936 (Service Document Register).Source Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServDocReg.FINDFIRST
- Source: AllObjects.txt:173222
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SalesDocType IN (SalesDocType::"Credit Memo")
    - Unresolved incoming values: ServDocReg.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ServDocReg."Source Document Type"
- Source: AllObjects.txt:173223
- Table field references:
  - ServDocReg -> Table 5936 (Service Document Register).Source Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 112 — Sales Invoice Header | READ | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 1 | 0 |
| Table 14 — Location | READ | 1 | 0 |
| Table 17 — G/L Entry | READ | 2 | 1 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 3 | 0 |
| Table 27 — Item | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 1 | 0 |
| Table 325 — VAT Posting Setup | READ | 1 | 0 |
| Table 337 — Reservation Entry | READ | 7 | 0 |
| Table 36 — Sales Header | READ | 2 | 0 |
| Table 363 — Analysis View | READ | 11 | 0 |
| Table 364 — Analysis View Filter | READ | 6 | 0 |
| Table 365 — Analysis View Entry | READ | 2 | 0 |
| Table 366 — Analysis View Budget Entry | READ | 3 | 0 |
| Table 37 — Sales Line | READ | 4 | 0 |
| Table 38 — Purchase Header | READ | 1 | 0 |
| Table 39 — Purchase Line | READ | 4 | 0 |
| Table 480 — Dimension Set Entry | READ | 4 | 0 |
| Table 50 — Accounting Period | READ | 4 | 0 |
| Table 50058 — Eliminated Setup Analys. View | READ | 4 | 1 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 4 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 3 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 0 |
| Table 5900 — Service Header | READ | 3 | 0 |
| Table 5901 — Service Item Line | READ | 7 | 0 |
| Table 5902 — Service Line | READ | 28 | 0 |
| Table 5906 — Service Comment Line | READ | 1 | 0 |
| Table 5907 — Service Ledger Entry | READ | 8 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 2 | 0 |
| Table 5936 — Service Document Register | READ | 13 | 0 |
| Table 5990 — Service Shipment Header | READ | 3 | 0 |
| Table 5991 — Service Shipment Line | READ | 2 | 0 |
| Table 5992 — Service Invoice Header | READ | 3 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 8 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 7134 — Item Budget Entry | READ | 6 | 0 |
| Table 7152 — Item Analysis View | READ | 11 | 0 |
| Table 7153 — Item Analysis View Filter | READ | 5 | 0 |
| Table 7154 — Item Analysis View Entry | READ | 2 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | READ | 4 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 18 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 15 | 1 |
| Table 7322 — Posted Whse. Shipment Header | READ | 1 | 0 |
| Table 77 — Report Selections | READ | 6 | 0 |
| Table 847 — Cash Flow Forecast Entry | READ | 6 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 96 — G/L Budget Entry | READ | 5 | 0 |
| Table 98 — General Ledger Setup | READ | 3 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 1 | 0 |
| Table 167 — Job | REF | 1 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 365 — Analysis View Entry | REF | 2 | 0 |
| Table 366 — Analysis View Budget Entry | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 4 | 0 |
| Table 39 — Purchase Line | REF | 4 | 0 |
| Table 5714 — Responsibility Center | REF | 2 | 0 |
| Table 5741 — Transfer Line | REF | 4 | 0 |
| Table 5900 — Service Header | REF | 3 | 0 |
| Table 5902 — Service Line | REF | 8 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 3 | 0 |
| Table 7154 — Item Analysis View Entry | REF | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | REF | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 1 | 0 |
| Table 363 — Analysis View | SOURCE | 1 | 0 |
| Table 5900 — Service Header | SOURCE | 1 | 0 |
| Table 7152 — Item Analysis View | SOURCE | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | SOURCE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 1 | 0 |
| Table 14 — Location | VAR | 2 | 0 |
| Table 17 — G/L Entry | VAR | 4 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 3 | 0 |
| Table 27 — Item | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 1 | 0 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 3 | 0 |
| Table 337 — Reservation Entry | VAR | 2 | 0 |
| Table 36 — Sales Header | VAR | 2 | 0 |
| Table 363 — Analysis View | VAR | 6 | 0 |
| Table 364 — Analysis View Filter | VAR | 1 | 0 |
| Table 365 — Analysis View Entry | VAR | 1 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 50058 — Eliminated Setup Analys. View | VAR | 1 | 1 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 4 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 19 | 0 |
| Table 5901 — Service Item Line | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 18 | 0 |
| Table 5906 — Service Comment Line | VAR | 1 | 0 |
| Table 5907 — Service Ledger Entry | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 2 | 0 |
| Table 5936 — Service Document Register | VAR | 6 | 0 |
| Table 5990 — Service Shipment Header | VAR | 5 | 0 |
| Table 5991 — Service Shipment Line | VAR | 2 | 0 |
| Table 5992 — Service Invoice Header | VAR | 4 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 3 | 0 |
| Table 5995 — Service Cr.Memo Line | VAR | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 7134 — Item Budget Entry | VAR | 1 | 0 |
| Table 7152 — Item Analysis View | VAR | 6 | 0 |
| Table 7153 — Item Analysis View Filter | VAR | 1 | 0 |
| Table 7154 — Item Analysis View Entry | VAR | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 8 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 19 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 3 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 4 | 0 |
| Table 77 — Report Selections | VAR | 2 | 0 |
| Table 780 — Certificate of Supply | VAR | 1 | 0 |
| Table 847 — Cash Flow Forecast Entry | VAR | 1 | 0 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 96 — G/L Budget Entry | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 36 — Sales Header | WRITE | 3 | 1 |
| Table 363 — Analysis View | WRITE | 2 | 0 |
| Table 365 — Analysis View Entry | WRITE | 3 | 0 |
| Table 366 — Analysis View Budget Entry | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 1 | 0 |
| Table 38 — Purchase Header | WRITE | 1 | 0 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 5740 — Transfer Header | WRITE | 1 | 0 |
| Table 5741 — Transfer Line | WRITE | 1 | 0 |
| Table 5765 — Warehouse Request | WRITE | 4 | 0 |
| Table 5770 — Warehouse Comment Line | WRITE | 1 | 0 |
| Table 5900 — Service Header | WRITE | 2 | 0 |
| Table 5901 — Service Item Line | WRITE | 2 | 0 |
| Table 5902 — Service Line | WRITE | 4 | 0 |
| Table 5906 — Service Comment Line | WRITE | 1 | 0 |
| Table 5907 — Service Ledger Entry | WRITE | 1 | 0 |
| Table 5936 — Service Document Register | WRITE | 3 | 0 |
| Table 5990 — Service Shipment Header | WRITE | 3 | 0 |
| Table 5991 — Service Shipment Line | WRITE | 3 | 0 |
| Table 5992 — Service Invoice Header | WRITE | 1 | 0 |
| Table 5993 — Service Invoice Line | WRITE | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | WRITE | 1 | 0 |
| Table 5995 — Service Cr.Memo Line | WRITE | 1 | 0 |
| Table 7152 — Item Analysis View | WRITE | 2 | 0 |
| Table 7154 — Item Analysis View Entry | WRITE | 3 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | WRITE | 3 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 5 | 1 |
| Table 7321 — Warehouse Shipment Line | WRITE | 2 | 0 |
| Table 7322 — Posted Whse. Shipment Header | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5980.PostWithLines | STANDARD_UNCHANGED | Codeunit 410.UpdateAll | MODIFIED_STANDARD |
| Codeunit 5980.PostWithLines | STANDARD_UNCHANGED | Codeunit 5763.CreatePostedShptHeader | CHANGED |
| Codeunit 5980.PostWithLines | STANDARD_UNCHANGED | Codeunit 5763.CreatePostedShptLine | MODIFIED_STANDARD |
| Codeunit 5980.PostWithLines | STANDARD_UNCHANGED | Codeunit 5763.PostUpdateWhseDocuments | MODIFIED_STANDARD |
| Codeunit 5982.Code | MODIFIED_STANDARD | Codeunit 5980.PostWithLines | STANDARD_UNCHANGED |
| Codeunit 5982.Code | MODIFIED_STANDARD | Codeunit 5982.GetReport | CHANGED |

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

# NAV Business Process: Page 38

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 38`
- Maximum call depth: `5`
- Procedures discovered: `11`
- CALL edges: `11`
- Procedures with condition analysis: `11`
- Table metadata loaded: `96`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 11 |
| Call edges | 11 |
| Tables referenced | 95 |
| Unresolved call targets | 0 |
| Table usage DELETE | 13 |
| Table usage DELETEALL | 10 |
| Table usage INSERT | 7 |
| Table usage MODIFY | 26 |
| Table usage MODIFYALL | 2 |
| Table usage READ | 510 |
| Table usage REF | 227 |
| Table usage RELATION | 3 |
| Table usage SOURCE | 4 |
| Table usage VALIDATE | 9 |
| Table usage VAR | 249 |
| Table usage WRITE | 58 |
| Source effect exit | 3 |
| Source effect record_filter | 9 |
| Source effect record_lookup | 2 |

## 3. Procedure call paths

### Page 38.GetCaption

- Depth: 0
- Call path: Page 38.GetCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 23 | READ | 1 |
| Table 27 | READ | 1 |
| Table 349 | READ | 2 |
| Table 5405 | READ | 2 |
| Table 98 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — CASE (TRUE) = GETFILTER("Global Dimension 1 Code") <> '' (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page38.txt:372` — `GLSetup.GET;`
- **record_lookup** — CASE (TRUE) = GETFILTER("Global Dimension 2 Code") <> '' (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page38.txt:382` — `GLSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page38.txt:397` — `EXIT(STRSUBSTNO('%1 %2 %3',SourceTableName,SourceFilter,Description));`

---

### Page 344.SetDoc

- Depth: 1
- Call path: Page 38 → Page 344.SetDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 521.SetRecordToShow

- Depth: 1
- Call path: Page 38 → Page 521.SetRecordToShow
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 99000822.SetItemLedgEntry

- Depth: 1
- Call path: Page 38 → Page 99000822.SetItemLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 348.GetMLName

- Depth: 1
- Call path: Page 38.GetCaption → Table 348.GetMLName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table348.txt:397` — `EXIT(DimTrans.Name);`

---

### Table 377.TranslateObject

- Depth: 1
- Call path: Page 38.GetCaption → Table 377.TranslateObject
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Object.GET(ObjectType,ObjectID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table377.txt:56` — `EXIT(Object."Object Caption");`

---

### Codeunit 99000778.SetItemLedgEntry

- Depth: 2
- Call path: Page 38 → Page 99000822.SetItemLedgEntry → Codeunit 99000778.SetItemLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 348.GetDimTrans

- Depth: 2
- Call path: Page 38.GetCaption → Table 348.GetMLName → Table 348.GetDimTrans
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 388 | READ | 1 |

---

### Codeunit 99000831.InitFilterAndSortingLookupFor

- Depth: 3
- Call path: Page 38 → Page 99000822.SetItemLedgEntry → Codeunit 99000778.SetItemLedgEntry → Codeunit 99000831.InitFilterAndSortingLookupFor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:448` — `FilterReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:449-452` — `FilterReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — IF (SetFilters) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:454` — `FilterReservEntry.SETRANGE("Reservation Status",FilterReservEntry."Reservation Status"::Reservation);`

---

### Codeunit 99000841.Caption

- Depth: 3
- Call path: Page 38 → Page 99000822.SetItemLedgEntry → Codeunit 99000778.SetItemLedgEntry → Codeunit 99000841.Caption
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000841.FilterReservFor

- Depth: 3
- Call path: Page 38 → Page 99000822.SetItemLedgEntry → Codeunit 99000778.SetItemLedgEntry → Codeunit 99000841.FilterReservFor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 6 |
| Table 32 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000841.txt:21` — `FilterReservEntry.SETRANGE("Source Type",DATABASE::"Item Ledger Entry");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000841.txt:22` — `FilterReservEntry.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000841.txt:23` — `FilterReservEntry.SETRANGE("Source ID",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000841.txt:24` — `FilterReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000841.txt:25` — `FilterReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000841.txt:26` — `FilterReservEntry.SETRANGE("Source Ref. No.",ItemLedgEntry."Entry No.");`

---

## 4. Condition-to-data lineage

### Page 38.GetCaption

CASE condition: TRUE
- Source: Page38.txt:328
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MAXSTRLEN(Item."No.") >= STRLEN(SourceFilter)
- Source: Page38.txt:333
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (GETFILTER("Item No.") <> '')
    - SourceFilter := GETFILTER("Item No.") (source line 332)
    - Unresolved incoming values: Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(SourceFilter)
- Source: Page38.txt:334
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (GETFILTER("Item No.") <> '') -> IF (MAXSTRLEN(Item."No.") >= STRLEN(SourceFilter)) = True
    - SourceFilter := GETFILTER("Item No.") (source line 332)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MAXSTRLEN(ProdOrder."No.") >= STRLEN(SourceFilter)
- Source: Page38.txt:341
- Table field references:
  - ProdOrder -> Table 5405 (Production Order).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((GETFILTER("Order No.") <> '') AND ("Order Type" = "Order Type"::Production))
    - SourceFilter := GETFILTER("Order No.") (source line 340)
    - Unresolved incoming values: ProdOrder."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrder.GET(ProdOrder.Status::Released,SourceFilter) OR                  ProdOrder.GET(ProdOrder.Status::Finished,SourceFilter)
- Source: Page38.txt:342
- Table field references:
  - ProdOrder -> Table 5405 (Production Order).Status [Field 1, Option]
- Option member: Status::Released - resolved; allowed values: Simulated, Planned, Firm Planned, Released, Finished
- Option member: Status::Finished - resolved; allowed values: Simulated, Planned, Firm Planned, Released, Finished
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((GETFILTER("Order No.") <> '') AND ("Order Type" = "Order Type"::Production)) -> IF (MAXSTRLEN(ProdOrder."No.") >= STRLEN(SourceFilter)) = True
    - SourceFilter := GETFILTER("Order No.") (source line 340)
    - Unresolved incoming values: ProdOrder.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Source Type"
- Source: Page38.txt:350
- Table field references:
  - Rec -> Table 32 (Item Ledger Entry).Source Type [Field 41, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MAXSTRLEN(Cust."No.") >= STRLEN(SourceFilter)
- Source: Page38.txt:356
- Table field references:
  - Cust -> Table 18 (Customer).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (GETFILTER("Source No.") <> '') -> CASE "Source Type" IN ("Source Type"::Customer)
    - SourceFilter := GETFILTER("Source No.") (source line 355)
    - Unresolved incoming values: Cust."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(SourceFilter)
- Source: Page38.txt:357
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (GETFILTER("Source No.") <> '') -> CASE "Source Type" IN ("Source Type"::Customer) -> IF (MAXSTRLEN(Cust."No.") >= STRLEN(SourceFilter)) = True
    - SourceFilter := GETFILTER("Source No.") (source line 355)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MAXSTRLEN(Vend."No.") >= STRLEN(SourceFilter)
- Source: Page38.txt:365
- Table field references:
  - Vend -> Table 23 (Vendor).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (GETFILTER("Source No.") <> '') -> CASE "Source Type" IN ("Source Type"::Vendor)
    - SourceFilter := GETFILTER("Source No.") (source line 364)
    - Unresolved incoming values: Vend."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(SourceFilter)
- Source: Page38.txt:366
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (GETFILTER("Source No.") <> '') -> CASE "Source Type" IN ("Source Type"::Vendor) -> IF (MAXSTRLEN(Vend."No.") >= STRLEN(SourceFilter)) = True
    - SourceFilter := GETFILTER("Source No.") (source line 364)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MAXSTRLEN(DimValue.Code) >= STRLEN(SourceFilter)
- Source: Page38.txt:376
- Table field references:
  - DimValue -> Table 349 (Dimension Value).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (GETFILTER("Global Dimension 1 Code") <> '')
    - Unresolved incoming values: DimValue.Code, SourceFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimValue.GET(GLSetup."Global Dimension 1 Code",SourceFilter)
- Source: Page38.txt:377
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Global Dimension 1 Code [Field 79, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (GETFILTER("Global Dimension 1 Code") <> '') -> IF (MAXSTRLEN(DimValue.Code) >= STRLEN(SourceFilter)) = True
    - Unresolved incoming values: GLSetup."Global Dimension 1 Code", SourceFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MAXSTRLEN(DimValue.Code) >= STRLEN(SourceFilter)
- Source: Page38.txt:386
- Table field references:
  - DimValue -> Table 349 (Dimension Value).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (GETFILTER("Global Dimension 2 Code") <> '')
    - Unresolved incoming values: DimValue.Code, SourceFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimValue.GET(GLSetup."Global Dimension 2 Code",SourceFilter)
- Source: Page38.txt:387
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Global Dimension 2 Code [Field 80, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (GETFILTER("Global Dimension 2 Code") <> '') -> IF (MAXSTRLEN(DimValue.Code) >= STRLEN(SourceFilter)) = True
    - Unresolved incoming values: GLSetup."Global Dimension 2 Code", SourceFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 377.TranslateObject

IF condition: Object.GET(ObjectType,ObjectID)
- Source: Table377.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ObjectType, ObjectID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 348.GetDimTrans

IF condition: (DimTrans.Code <> Code) OR (DimTrans."Language ID" <> LanguageID)
- Source: Table348.txt:480
- Table field references:
  - DimTrans -> Table 388 (Dimension Translation).Code [Field 1, Code20]
  - DimTrans -> Table 388 (Dimension Translation).Language ID [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimTrans.Code, Code, DimTrans."Language ID", LanguageID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimTrans.GET(Code,LanguageID)
- Source: Table348.txt:481
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((DimTrans.Code <> Code) OR (DimTrans."Language ID" <> LanguageID)) = True
    - Unresolved incoming values: Code, LanguageID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.InitFilterAndSortingLookupFor

IF condition: SetFilters
- Source: Codeunit99000831.txt:453
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetFilters
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 337 — Reservation Entry | DELETE | 13 | 0 |
| Table 349 — Dimension Value | DELETEALL | 1 | 0 |
| Table 350 — Dimension Combination | DELETEALL | 2 | 0 |
| Table 352 — Default Dimension | DELETEALL | 1 | 0 |
| Table 369 — Selected Dimension | DELETEALL | 1 | 0 |
| Table 388 — Dimension Translation | DELETEALL | 1 | 0 |
| Table 7159 — Analysis Selected Dimension | DELETEALL | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETEALL | 3 | 0 |
| Table 337 — Reservation Entry | INSERT | 5 | 0 |
| Table 388 — Dimension Translation | INSERT | 1 | 0 |
| Table 99000849 — Action Message Entry | INSERT | 1 | 0 |
| Table 27 — Item | MODIFY | 1 | 0 |
| Table 337 — Reservation Entry | MODIFY | 16 | 0 |
| Table 388 — Dimension Translation | MODIFY | 3 | 0 |
| Table 98 — General Ledger Setup | MODIFY | 6 | 0 |
| Table 349 — Dimension Value | MODIFYALL | 2 | 0 |
| Table 1003 — Job Planning Line | READ | 4 | 0 |
| Table 1004 — Job WIP Entry | READ | 3 | 0 |
| Table 1005 — Job WIP G/L Entry | READ | 4 | 0 |
| Table 1020 — Job Usage Link | READ | 5 | 0 |
| Table 110 — Sales Shipment Header | READ | 8 | 0 |
| Table 1104 — Cost Entry | READ | 4 | 0 |
| Table 111 — Sales Shipment Line | READ | 5 | 0 |
| Table 112 — Sales Invoice Header | READ | 8 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 8 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 4 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 5 | 0 |
| Table 122 — Purch. Inv. Header | READ | 4 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 4 | 0 |
| Table 130 — Incoming Document | READ | 3 | 0 |
| Table 1305 — Mini Pages Mapping | READ | 1 | 0 |
| Table 169 — Job Ledger Entry | READ | 5 | 0 |
| Table 17 — G/L Entry | READ | 4 | 0 |
| Table 18 — Customer | READ | 2 | 0 |
| Table 203 — Res. Ledger Entry | READ | 4 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 5 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 246 — Requisition Line | READ | 5 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 10 | 0 |
| Table 254 — VAT Entry | READ | 4 | 0 |
| Table 27 — Item | READ | 4 | 0 |
| Table 271 — Bank Account Ledger Entry | READ | 4 | 0 |
| Table 272 — Check Ledger Entry | READ | 4 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | READ | 4 | 0 |
| Table 297 — Issued Reminder Header | READ | 4 | 0 |
| Table 300 — Reminder/Fin. Charge Entry | READ | 4 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | READ | 4 | 0 |
| Table 32 — Item Ledger Entry | READ | 68 | 0 |
| Table 337 — Reservation Entry | READ | 104 | 0 |
| Table 339 — Item Application Entry | READ | 10 | 0 |
| Table 349 — Dimension Value | READ | 9 | 0 |
| Table 350 — Dimension Combination | READ | 2 | 0 |
| Table 352 — Default Dimension | READ | 1 | 0 |
| Table 36 — Sales Header | READ | 5 | 0 |
| Table 363 — Analysis View | READ | 3 | 0 |
| Table 369 — Selected Dimension | READ | 1 | 0 |
| Table 37 — Sales Line | READ | 2 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 5 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | READ | 5 | 0 |
| Table 388 — Dimension Translation | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 2 | 0 |
| Table 5405 — Production Order | READ | 5 | 0 |
| Table 5406 — Prod. Order Line | READ | 4 | 0 |
| Table 5407 — Prod. Order Component | READ | 2 | 0 |
| Table 5601 — FA Ledger Entry | READ | 4 | 0 |
| Table 5625 — Maintenance Ledger Entry | READ | 4 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | READ | 4 | 0 |
| Table 5740 — Transfer Header | READ | 2 | 1 |
| Table 5741 — Transfer Line | READ | 1 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 4 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 4 | 1 |
| Table 5802 — Value Entry | READ | 4 | 0 |
| Table 5832 — Capacity Ledger Entry | READ | 4 | 0 |
| Table 5900 — Service Header | READ | 4 | 0 |
| Table 5902 — Service Line | READ | 2 | 0 |
| Table 5907 — Service Ledger Entry | READ | 5 | 0 |
| Table 5908 — Warranty Ledger Entry | READ | 5 | 0 |
| Table 5990 — Service Shipment Header | READ | 7 | 0 |
| Table 5991 — Service Shipment Line | READ | 5 | 0 |
| Table 5992 — Service Invoice Header | READ | 7 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 7 | 0 |
| Table 6650 — Return Shipment Header | READ | 4 | 0 |
| Table 6660 — Return Receipt Header | READ | 8 | 0 |
| Table 7132 — Item Budget Name | READ | 4 | 0 |
| Table 7152 — Item Analysis View | READ | 4 | 0 |
| Table 7159 — Analysis Selected Dimension | READ | 1 | 0 |
| Table 7312 — Warehouse Entry | READ | 4 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 5 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 5 | 0 |
| Table 83 — Item Journal Line | READ | 1 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 901 — Assembly Line | READ | 1 | 0 |
| Table 910 — Posted Assembly Header | READ | 2 | 0 |
| Table 95 — G/L Budget Name | READ | 3 | 0 |
| Table 98 — General Ledger Setup | READ | 4 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 3 | 0 |
| Table 99000849 — Action Message Entry | READ | 15 | 0 |
| Table 1003 — Job Planning Line | REF | 4 | 0 |
| Table 1004 — Job WIP Entry | REF | 2 | 0 |
| Table 1005 — Job WIP G/L Entry | REF | 2 | 0 |
| Table 110 — Sales Shipment Header | REF | 5 | 0 |
| Table 1104 — Cost Entry | REF | 2 | 0 |
| Table 112 — Sales Invoice Header | REF | 5 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 5 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 4 | 0 |
| Table 122 — Purch. Inv. Header | REF | 4 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 4 | 0 |
| Table 130 — Incoming Document | REF | 2 | 0 |
| Table 169 — Job Ledger Entry | REF | 2 | 0 |
| Table 17 — G/L Entry | REF | 2 | 0 |
| Table 203 — Res. Ledger Entry | REF | 2 | 0 |
| Table 21 — Cust. Ledger Entry | REF | 4 | 0 |
| Table 210 — Job Journal Line | REF | 2 | 0 |
| Table 246 — Requisition Line | REF | 8 | 0 |
| Table 25 — Vendor Ledger Entry | REF | 4 | 0 |
| Table 254 — VAT Entry | REF | 2 | 0 |
| Table 271 — Bank Account Ledger Entry | REF | 2 | 0 |
| Table 272 — Check Ledger Entry | REF | 2 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | REF | 2 | 0 |
| Table 297 — Issued Reminder Header | REF | 4 | 0 |
| Table 300 — Reminder/Fin. Charge Entry | REF | 2 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | REF | 4 | 0 |
| Table 32 — Item Ledger Entry | REF | 16 | 0 |
| Table 36 — Sales Header | REF | 3 | 0 |
| Table 37 — Sales Line | REF | 6 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | REF | 3 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | REF | 3 | 0 |
| Table 39 — Purchase Line | REF | 7 | 0 |
| Table 5405 — Production Order | REF | 2 | 0 |
| Table 5406 — Prod. Order Line | REF | 9 | 0 |
| Table 5407 — Prod. Order Component | REF | 8 | 0 |
| Table 5601 — FA Ledger Entry | REF | 2 | 0 |
| Table 5625 — Maintenance Ledger Entry | REF | 2 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | REF | 2 | 0 |
| Table 5741 — Transfer Line | REF | 8 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 3 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 3 | 0 |
| Table 5802 — Value Entry | REF | 2 | 0 |
| Table 5832 — Capacity Ledger Entry | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 3 | 0 |
| Table 5902 — Service Line | REF | 5 | 0 |
| Table 5907 — Service Ledger Entry | REF | 3 | 0 |
| Table 5908 — Warranty Ledger Entry | REF | 3 | 0 |
| Table 5990 — Service Shipment Header | REF | 5 | 0 |
| Table 5992 — Service Invoice Header | REF | 5 | 0 |
| Table 5994 — Service Cr.Memo Header | REF | 5 | 0 |
| Table 6650 — Return Shipment Header | REF | 4 | 0 |
| Table 6660 — Return Receipt Header | REF | 5 | 0 |
| Table 7312 — Warehouse Entry | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 3 | 0 |
| Table 7323 — Posted Whse. Shipment Line | REF | 3 | 0 |
| Table 83 — Item Journal Line | REF | 3 | 0 |
| Table 900 — Assembly Header | REF | 3 | 0 |
| Table 901 — Assembly Line | REF | 4 | 0 |
| Table 910 — Posted Assembly Header | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 7 | 0 |
| Table 14 — Location | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 1 | 0 |
| Table 411 — IC Dimension | RELATION | 1 | 0 |
| Table 265 — Document Entry | SOURCE | 1 | 0 |
| Table 32 — Item Ledger Entry | SOURCE | 2 | 0 |
| Table 99000799 — Order Tracking Entry | SOURCE | 1 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 9 | 0 |
| Table 1003 — Job Planning Line | VAR | 3 | 0 |
| Table 1004 — Job WIP Entry | VAR | 1 | 0 |
| Table 1005 — Job WIP G/L Entry | VAR | 1 | 0 |
| Table 1020 — Job Usage Link | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 1104 — Cost Entry | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 1 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 1 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 1305 — Mini Pages Mapping | VAR | 1 | 0 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 1 | 0 |
| Table 169 — Job Ledger Entry | VAR | 2 | 0 |
| Table 17 — G/L Entry | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 203 — Res. Ledger Entry | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 210 — Job Journal Line | VAR | 1 | 0 |
| Table 220 — Business Unit | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 3 | 0 |
| Table 246 — Requisition Line | VAR | 5 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 2 | 0 |
| Table 254 — VAT Entry | VAR | 1 | 0 |
| Table 27 — Item | VAR | 5 | 0 |
| Table 271 — Bank Account Ledger Entry | VAR | 1 | 0 |
| Table 272 — Check Ledger Entry | VAR | 1 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | VAR | 1 | 0 |
| Table 297 — Issued Reminder Header | VAR | 1 | 0 |
| Table 300 — Reminder/Fin. Charge Entry | VAR | 1 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 15 | 0 |
| Table 336 — Tracking Specification | VAR | 7 | 0 |
| Table 337 — Reservation Entry | VAR | 70 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 348 — Dimension | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 3 | 0 |
| Table 350 — Dimension Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 6 | 0 |
| Table 363 — Analysis View | VAR | 1 | 0 |
| Table 369 — Selected Dimension | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 5 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 1 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 1 | 0 |
| Table 388 — Dimension Translation | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 5 | 0 |
| Table 50013 — P2B Header | VAR | 1 | 1 |
| Table 5405 — Production Order | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 5 | 0 |
| Table 5407 — Prod. Order Component | VAR | 4 | 0 |
| Table 5601 — FA Ledger Entry | VAR | 1 | 0 |
| Table 5625 — Maintenance Ledger Entry | VAR | 1 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 1 |
| Table 5741 — Transfer Line | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 1 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5814 — Inventory Period | VAR | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 4 | 0 |
| Table 5902 — Service Line | VAR | 4 | 0 |
| Table 5907 — Service Ledger Entry | VAR | 1 | 0 |
| Table 5908 — Warranty Ledger Entry | VAR | 1 | 0 |
| Table 5990 — Service Shipment Header | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5992 — Service Invoice Header | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7132 — Item Budget Name | VAR | 1 | 0 |
| Table 7152 — Item Analysis View | VAR | 1 | 0 |
| Table 7159 — Analysis Selected Dimension | VAR | 1 | 0 |
| Table 7312 — Warehouse Entry | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 3 | 1 |
| Table 900 — Assembly Header | VAR | 4 | 0 |
| Table 901 — Assembly Line | VAR | 4 | 0 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 95 — G/L Budget Name | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 99000799 — Order Tracking Entry | VAR | 4 | 0 |
| Table 99000829 — Planning Component | VAR | 5 | 0 |
| Table 99000849 — Action Message Entry | VAR | 3 | 0 |
| Table 27 — Item | WRITE | 1 | 0 |
| Table 337 — Reservation Entry | WRITE | 34 | 0 |
| Table 349 — Dimension Value | WRITE | 3 | 0 |
| Table 350 — Dimension Combination | WRITE | 2 | 0 |
| Table 352 — Default Dimension | WRITE | 1 | 0 |
| Table 369 — Selected Dimension | WRITE | 1 | 0 |
| Table 388 — Dimension Translation | WRITE | 5 | 0 |
| Table 7159 — Analysis Selected Dimension | WRITE | 1 | 0 |
| Table 98 — General Ledger Setup | WRITE | 6 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 4 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Page 38.GetCaption | MODIFIED_STANDARD | Table 348.GetMLName | STANDARD_UNCHANGED |
| Page 38.GetCaption | MODIFIED_STANDARD | Table 377.TranslateObject | STANDARD_UNCHANGED |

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

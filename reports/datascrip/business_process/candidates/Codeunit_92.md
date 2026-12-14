# NAV Business Process: Codeunit 92

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 92`
- Maximum call depth: `5`
- Procedures discovered: `5`
- CALL edges: `5`
- Procedures with condition analysis: `5`
- Table metadata loaded: `17`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 5 |
| Call edges | 5 |
| Tables referenced | 17 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 1 |
| Table usage MODIFY | 1 |
| Table usage READ | 102 |
| Table usage SOURCE | 2 |
| Table usage VAR | 34 |
| Table usage WRITE | 2 |
| Source effect error | 2 |
| Source effect exit | 4 |
| Source effect message | 1 |
| Source effect object_run | 7 |
| Source effect record_filter | 18 |
| Source effect record_lookup | 3 |
| Source effect record_validation | 1 |

## 3. Procedure call paths

### Codeunit 92.Code

- Depth: 0
- Call path: Codeunit 92.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 3 |
| Table 312 | READ | 1 |
| Table 39 | READ | 5 |

**Source-level effects by branch**

- **exit** — IF (Selection = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:50` — `EXIT;`
- **exit** — IF (Selection = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:59` — `EXIT;`
- **exit** — IF (NOT
               CONFIRM(
                 Text001,FALSE,
                 "Document Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:69` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:106` — `PurchSetup.GET;`
- **object_run** — IF (PurchSetup."Post & Print with Job Queue") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:110` — `CODEUNIT.RUN(CODEUNIT::"Purch.-Post",PurchHeader);`

---

### Codeunit 92.GetReport

- Depth: 0
- Call path: Codeunit 92.GetReport
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 120 | READ | 1 |
| Table 122 | READ | 2 |
| Table 124 | READ | 2 |
| Table 6650 | READ | 1 |

---

### Codeunit 92.PrintReport

- Depth: 0
- Call path: Codeunit 92.PrintReport
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:169` — `ReportSelection.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:170` — `ReportSelection.SETRANGE(Usage,ReportUsage);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:171` — `ReportSelection.FINDSET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:172-173` — `REPEAT
        ReportSelection.TESTFIELD("Report ID");`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"P.Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:176` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,PurchInvHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"P.Cr.Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:178` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,PurchCrMemoHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"P.Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:180` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,PurchRcptHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"P.Ret.Shpt." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit92.txt:182` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,PurchShptHeader);`

---

### Codeunit 50107.BlockStocktakePurchaseHeader

- Depth: 1
- Call path: Codeunit 92.Code → Codeunit 50107.BlockStocktakePurchaseHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 13 |
| Table 50063 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:29` — `PurchaseLine.RESET;`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:30` — `PurchaseLine.SETRANGE("Document No.", PurchaseHeader."No.");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:31` — `PurchaseLine.SETRANGE("Document Type", PurchaseHeader."Document Type");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:32` — `PurchaseLine.SETRANGE(Type, PurchaseLine.Type::Item);`
- **exit** — IF ((PurchaseHeader."No." <> '')) THEN → IF (NOT PurchaseLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:34` — `EXIT;`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:36` — `tblStocktake.RESET;`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:37` — `tblStocktake.SETFILTER("Start Date", '<=%1', CURRENTDATETIME);`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:38` — `tblStocktake.SETFILTER("End Date", '>=%1', CURRENTDATETIME);`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:41` — `tblStocktake.SETFILTER("Jenis Transaksi", 'IN|ALL')`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document Type"::Invoice]) ELSE → IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."Document Type"::"Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:43` — `tblStocktake.SETFILTER("Jenis Transaksi", 'OUT|ALL');`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (tblStocktake.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:46-47` — `REPEAT
            PurchaseLine.SETRANGE("Item Category Code");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:48` — `PurchaseLine.SETRANGE("Product Group Code");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:49` — `PurchaseLine.SETRANGE("No.");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:51` — `PurchaseLine.SETFILTER("Location Code", tblStocktake."Location Code");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:55` — `PurchaseLine.SETFILTER("Item Category Code", tblStocktake."Item Category Code")`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:57` — `PurchaseLine.SETFILTER("Product Group Code", tblStocktake."Product Group Code")`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:59` — `PurchaseLine.SETFILTER("No.", tblStocktake."Item No.");`
- **error** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF (PurchaseLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:61` — `ERROR(Text001, FORMAT(PurchaseLine."No."));`

---

### Codeunit 98.EnqueuePurchDoc

- Depth: 1
- Call path: Codeunit 92.Code → Codeunit 98.EnqueuePurchDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit98.txt:59` — `PurchSetup.GET;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit98.txt:60-62` — `WITH PurchHeader DO BEGIN
        IF NOT ("Job Queue Status" IN ["Job Queue Status"::" ","Job Queue Status"::Error]) THEN
          ERROR(WrongJobQueueStatus,"Document Type","No.");`
- **object_run** — IF (Status = Status::Open) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit98.txt:67` — `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit98.txt:93` — `CODEUNIT.RUN(CODEUNIT::"Job Queue - Enqueue",JobQueueEntry);`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit98.txt:94` — `MESSAGE(Confirmation,"Document Type","No.");`

---

## 4. Condition-to-data lineage

### Codeunit 92.Code

IF condition: Selection = 0
- Source: Codeunit92.txt:49
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Selection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Selection = 0
- Source: Codeunit92.txt:58
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True
    - Unresolved incoming values: Selection
  - Incoming path 2: IF (Selection = 0) = False
    - Unresolved incoming values: Selection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                CONFIRM(                  Text001,FALSE,                  "Document Type")
- Source: Codeunit92.txt:64
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True -> IF (Selection = 0) = True
    - Unresolved incoming values: Text001
  - Incoming path 2: IF (Selection = 0) = False -> IF (Selection = 0) = True
    - Unresolved incoming values: Text001
  - Incoming path 3: IF (Selection = 0) = True -> IF (Selection = 0) = False
    - Unresolved incoming values: Text001
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ship OR Receive
- Source: Codeunit92.txt:73
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True -> IF (Selection = 0) = True -> IF (NOT                CONFIRM(                  Text001,FALSE,                  "Document Type")) = True
    - Ship := Selection IN [1,3] (source line 60)
      - Upstream Selection has no tracked assignment on this path
    - Unresolved incoming values: Receive
  - Incoming path 2: IF (Selection = 0) = False -> IF (Selection = 0) = True -> IF (NOT                CONFIRM(                  Text001,FALSE,                  "Document Type")) = True
    - Ship := Selection IN [1,3] (source line 60)
      - Upstream Selection has no tracked assignment on this path
    - Unresolved incoming values: Receive
  - Incoming path 3: IF (Selection = 0) = True -> IF (Selection = 0) = False -> IF (NOT                CONFIRM(                  Text001,FALSE,                  "Document Type")) = True
    - Ship := Selection IN [1,3] (source line 60)
      - Upstream Selection has no tracked assignment on this path
    - Unresolved incoming values: Receive
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Post & Print with Job Queue"
- Source: Codeunit92.txt:107
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Post & Print with Job Queue [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True -> IF (Selection = 0) = True -> IF (NOT                CONFIRM(                  Text001,FALSE,                  "Document Type")) = True -> IF (Ship OR Receive) = True
    - Unresolved incoming values: PurchSetup."Post & Print with Job Queue"
  - Incoming path 2: IF (Selection = 0) = False -> IF (Selection = 0) = True -> IF (NOT                CONFIRM(                  Text001,FALSE,                  "Document Type")) = True -> IF (Ship OR Receive) = True
    - Unresolved incoming values: PurchSetup."Post & Print with Job Queue"
  - Incoming path 3: IF (Selection = 0) = True -> IF (Selection = 0) = False -> IF (NOT                CONFIRM(                  Text001,FALSE,                  "Document Type")) = True -> IF (Ship OR Receive) = True
    - Unresolved incoming values: PurchSetup."Post & Print with Job Queue"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 92.GetReport

IF condition: Invoice
- Source: Codeunit92.txt:127
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit92.txt:149
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Invoice) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: IF (Invoice) = False
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 92.PrintReport

CASE condition: ReportUsage
- Source: Codeunit92.txt:174
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50107.BlockStocktakePurchaseHeader

IF condition: (PurchaseHeader."No." <> '')
- Source: Codeunit50107.txt:27
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchaseLine.FINDFIRST
- Source: Codeunit50107.txt:34
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document Type"::Invoice]
- Source: Codeunit50107.txt:40
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True
    - Unresolved incoming values: PurchaseHeader."Document Type"
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False
    - Unresolved incoming values: PurchaseHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."Document Type"::"Return Order"]
- Source: Codeunit50107.txt:42
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False
    - Unresolved incoming values: PurchaseHeader."Document Type"
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False
    - Unresolved incoming values: PurchaseHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake.FINDFIRST
- Source: Codeunit50107.txt:45
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 3: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))
- Source: Codeunit50107.txt:52
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 3: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')
- Source: Codeunit50107.txt:54
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
- Option member: Block Type::Item Category - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 3: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')
- Source: Codeunit50107.txt:56
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
- Option member: Block Type::Product Group - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 3: IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')
- Source: Codeunit50107.txt:58
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Option member: Block Type::Item - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 2: IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 3: IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseLine.FINDFIRST
- Source: Codeunit50107.txt:60
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
  - Incoming path 3: IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 98.EnqueuePurchDoc

IF condition: Status = Status::Open
- Source: Codeunit98.txt:66
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Print Posted Documents"
- Source: Codeunit98.txt:83
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status = Status::Open) = True
  - Incoming path 2: IF (Status = Status::Open) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 472 — Job Queue Entry | DELETEALL | 1 | 0 |
| Table 38 — Purchase Header | MODIFY | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 122 — Purch. Inv. Header | READ | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 27 — Item | READ | 9 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 2 | 0 |
| Table 37 — Sales Line | READ | 16 | 1 |
| Table 38 — Purchase Header | READ | 2 | 0 |
| Table 39 — Purchase Line | READ | 18 | 1 |
| Table 472 — Job Queue Entry | READ | 3 | 0 |
| Table 50063 — Setting Blocked Stocktake | READ | 22 | 1 |
| Table 5740 — Transfer Header | READ | 2 | 1 |
| Table 5741 — Transfer Line | READ | 15 | 1 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 4 | 1 |
| Table 77 — Report Selections | READ | 3 | 0 |
| Table 38 — Purchase Header | SOURCE | 1 | 0 |
| Table 472 — Job Queue Entry | SOURCE | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 1 | 0 |
| Table 27 — Item | VAR | 5 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 2 | 0 |
| Table 36 — Sales Header | VAR | 1 | 1 |
| Table 37 — Sales Line | VAR | 1 | 1 |
| Table 38 — Purchase Header | VAR | 7 | 1 |
| Table 39 — Purchase Line | VAR | 2 | 1 |
| Table 472 — Job Queue Entry | VAR | 2 | 0 |
| Table 50063 — Setting Blocked Stocktake | VAR | 4 | 1 |
| Table 5740 — Transfer Header | VAR | 2 | 1 |
| Table 5741 — Transfer Line | VAR | 1 | 1 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 1 | 1 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 1 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 38 — Purchase Header | WRITE | 1 | 0 |
| Table 472 — Job Queue Entry | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 92.Code | CHANGED | Codeunit 50107.BlockStocktakePurchaseHeader | CUSTOM |
| Codeunit 92.Code | CHANGED | Codeunit 92.GetReport | MODIFIED_STANDARD |
| Codeunit 92.Code | CHANGED | Codeunit 98.EnqueuePurchDoc | STANDARD_UNCHANGED |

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

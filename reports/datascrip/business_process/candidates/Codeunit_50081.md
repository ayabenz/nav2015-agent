# NAV Business Process: Codeunit 50081

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50081`
- Maximum call depth: `5`
- Procedures discovered: `3`
- CALL edges: `3`
- Procedures with condition analysis: `3`
- Table metadata loaded: `11`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 3 |
| Call edges | 3 |
| Tables referenced | 11 |
| Unresolved call targets | 0 |
| Table usage READ | 95 |
| Table usage SOURCE | 1 |
| Table usage VAR | 23 |
| Source effect error | 1 |
| Source effect exit | 2 |
| Source effect record_filter | 22 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Codeunit 50081.AddLotNo

- Depth: 0
- Call path: Codeunit 50081.AddLotNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 27 | READ | 1 |
| Table 37 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50081.txt:113` — `SalesLine.SETRANGE(SalesLine."Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50081.txt:114` — `SalesLine.SETRANGE(SalesLine."Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50081.txt:115` — `SalesLine.SETRANGE(SalesLine.Type,SalesLine.Type::Item);`
- **record_lookup** — IF (SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50081.txt:117-121` — `REPEAT
         IF Location.GET(SalesLine."Location Code") AND (Location."Directed Put-away and Pick"=FALSE) AND
          (SalesLine."Qty. to Ship">0) THEN BEGIN
           IF item.GET(SalesLine."No.") AND (item."Item Tracking Code"<>'')THEN BEGIN
             SalesReserve."CallItemTracking-HSL"(SalesLine)`

---

### Codeunit 50081.Code

- Depth: 0
- Call path: Codeunit 50081.Code
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 3 |
| Table 37 | READ | 7 |

**Source-level effects by branch**

- **exit** — CASE ("Document Type") ELSE → IF (NOT
                 CONFIRM(
                   Text001,FALSE,
                   "Document Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50081.txt:64` — `EXIT;`

---

### Codeunit 50107.BlockStocktakeSalesHeader

- Depth: 1
- Call path: Codeunit 50081 → Codeunit 50107.BlockStocktakeSalesHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 16 |
| Table 50063 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:76` — `SalesLine.RESET;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:77` — `SalesLine.SETRANGE("Document No.", SalesHeader."No.");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:78` — `SalesLine.SETRANGE("Document Type", SalesHeader."Document Type");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:79` — `SalesLine.SETRANGE(Type, SalesLine.Type::Item);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:82` — `SalesLine.SETFILTER("Qty. To Whse. Shipment", '>%1', 0)`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:85` — `SalesLine.SETFILTER("Qty. to Ship", '<>%1', 0)`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:87` — `SalesLine.SETFILTER("Return Qty. to Receive", '<>%1', 0);`
- **exit** — IF ((SalesHeader."No." <> '')) THEN → IF (NOT SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:92` — `EXIT;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:94` — `tblStocktake.RESET;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:95` — `tblStocktake.SETFILTER("Start Date", '<=%1', CURRENTDATETIME);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:96` — `tblStocktake.SETFILTER("End Date", '>=%1', CURRENTDATETIME);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:98` — `tblStocktake.SETFILTER("Jenis Transaksi", 'OUT|ALL')`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]) ELSE → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::"Credit Memo", SalesHeader."Document Type"::"Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:100` — `tblStocktake.SETFILTER("Jenis Transaksi", 'IN|ALL');`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (tblStocktake.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:103-104` — `REPEAT
            SalesLine.SETRANGE("Item Category Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:105` — `SalesLine.SETRANGE("Product Group Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:106` — `SalesLine.SETRANGE("No.");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:108` — `SalesLine.SETFILTER("Location Code", tblStocktake."Location Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:112` — `SalesLine.SETFILTER("Item Category Code", tblStocktake."Item Category Code")`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:114` — `SalesLine.SETFILTER("Product Group Code", tblStocktake."Product Group Code")`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:116` — `SalesLine.SETFILTER("No.", tblStocktake."Item No.");`
- **error** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF (SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:118` — `ERROR(Text001, FORMAT(SalesLine."No."));`

---

## 4. Condition-to-data lineage

### Codeunit 50081.AddLotNo

IF condition: SalesLine.FINDFIRST
- Source: Codeunit50081.txt:116
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50081.Code

CASE condition: "Document Type"
- Source: Codeunit50081.txt:46
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CONFIRM(                    Text001,FALSE,                    "Document Type")
- Source: Codeunit50081.txt:59
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" unmatched
    - Unresolved incoming values: Text001
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50107.BlockStocktakeSalesHeader

IF condition: (SalesHeader."No." <> '')
- Source: Codeunit50107.txt:74
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateWhseShipment
- Source: Codeunit50107.txt:81
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True
    - Unresolved incoming values: CreateWhseShipment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: Codeunit50107.txt:84
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order"
- Source: Codeunit50107.txt:86
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine.FINDFIRST
- Source: Codeunit50107.txt:92
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 3: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]
- Source: Codeunit50107.txt:97
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" IN [SalesHeader."Document Type"::"Credit Memo", SalesHeader."Document Type"::"Return Order"]
- Source: Codeunit50107.txt:99
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake.FINDFIRST
- Source: Codeunit50107.txt:102
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 3: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))
- Source: Codeunit50107.txt:109
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 3: IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')
- Source: Codeunit50107.txt:111
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
- Option member: Block Type::Item Category - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 2: IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 3: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')
- Source: Codeunit50107.txt:113
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
- Option member: Block Type::Product Group - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 2: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 3: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')
- Source: Codeunit50107.txt:115
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Option member: Block Type::Item - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 2: IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 3: IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDFIRST
- Source: Codeunit50107.txt:117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 2: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 3: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 14 — Location | READ | 1 | 1 |
| Table 27 — Item | READ | 10 | 1 |
| Table 37 — Sales Line | READ | 28 | 1 |
| Table 39 — Purchase Line | READ | 13 | 1 |
| Table 50063 — Setting Blocked Stocktake | READ | 22 | 1 |
| Table 5740 — Transfer Header | READ | 2 | 1 |
| Table 5741 — Transfer Line | READ | 15 | 1 |
| Table 7317 — Warehouse Receipt Line | READ | 4 | 1 |
| Table 36 — Sales Header | SOURCE | 1 | 1 |
| Table 14 — Location | VAR | 1 | 1 |
| Table 27 — Item | VAR | 6 | 1 |
| Table 36 — Sales Header | VAR | 2 | 1 |
| Table 37 — Sales Line | VAR | 3 | 1 |
| Table 38 — Purchase Header | VAR | 1 | 1 |
| Table 39 — Purchase Line | VAR | 1 | 1 |
| Table 50063 — Setting Blocked Stocktake | VAR | 4 | 1 |
| Table 5740 — Transfer Header | VAR | 2 | 1 |
| Table 5741 — Transfer Line | VAR | 1 | 1 |
| Table 7316 — Warehouse Receipt Header | VAR | 1 | 1 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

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

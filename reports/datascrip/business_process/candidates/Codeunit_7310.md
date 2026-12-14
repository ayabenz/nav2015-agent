# NAV Business Process: Codeunit 7310

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 7310`
- Maximum call depth: `5`
- Procedures discovered: `8`
- CALL edges: `7`
- Procedures with condition analysis: `8`
- Table metadata loaded: `53`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 8 |
| Call edges | 7 |
| Tables referenced | 53 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 9 |
| Table usage INSERT | 9 |
| Table usage MODIFY | 10 |
| Table usage READ | 230 |
| Table usage REF | 18 |
| Table usage RELATION | 55 |
| Table usage VALIDATE | 21 |
| Table usage VAR | 202 |
| Table usage WRITE | 29 |
| Source effect commit | 1 |
| Source effect error | 3 |
| Source effect exit | 8 |
| Source effect record_filter | 19 |
| Source effect record_lookup | 3 |
| Source effect record_validation | 7 |
| Source effect record_write | 3 |

## 3. Procedure call paths

### Codeunit 7310.CreateWhsePickRqst

- Depth: 0
- Call path: Codeunit 7310.CreateWhsePickRqst
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7325 | INSERT | 1 |
| Table 7325 | MODIFY | 1 |
| Table 7325 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (NOT WhsePickRqst.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:134` — `WhsePickRqst.MODIFY;`

---

### Codeunit 7310.Release

- Depth: 0
- Call path: Codeunit 7310.Release
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7325 | DELETEALL | 1 |
| Table 14 | READ | 1 |
| Table 7321 | READ | 4 |
| Table 7325 | READ | 3 |
| Table 901 | READ | 6 |
| Table 7325 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:31-33` — `WITH WhseShptHeader DO BEGIN
        IF Status = Status::Released THEN
          EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:35` — `WhseShptLine.SETRANGE("No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:36` — `WhseShptLine.SETFILTER(Quantity,'<>0');`
- **error** — IF (NOT WhseShptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:38` — `ERROR(Text000,TABLECAPTION,"No.");`
- **record_lookup** — IF ("Location Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:41` — `Location.GET("Location Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:43-44` — `REPEAT
          WhseShptLine.TESTFIELD("Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:45` — `WhseShptLine.TESTFIELD("Unit of Measure Code");`
- **record_validation** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:47` — `WhseShptLine.TESTFIELD("Zone Code");`
- **record_validation** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:49` — `WhseShptLine.TESTFIELD("Bin Code");`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:52` — `AsmLine.SETCURRENTKEY("Document Type","Document No.",Type);`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:53` — `AsmLine.SETRANGE("Document Type",ATOLink."Assembly Document Type");`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:54` — `AsmLine.SETRANGE("Document No.",ATOLink."Assembly Document No.");`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:55` — `AsmLine.SETRANGE(Type,AsmLine.Type::Item);`
- **record_validation** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN → IF (AsmLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:57-59` — `REPEAT
                  IF AsmLine.CalcQtyToPickBase > 0 THEN
                    AsmLine.TESTFIELD("Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:70` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Shipment);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:71` — `WhsePickRqst.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:72` — `WhsePickRqst.SETRANGE(Status,Status::Open);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:73` — `WhsePickRqst.DELETEALL(TRUE);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:75` — `COMMIT;`

---

### Codeunit 7310.Reopen

- Depth: 0
- Call path: Codeunit 7310.Reopen
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7325 | MODIFY | 1 |
| Table 5767 | READ | 5 |
| Table 7325 | READ | 5 |
| Table 7326 | READ | 4 |
| Table 7325 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:85-87` — `WITH WhseShptHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:89` — `PickWkshLine.SETCURRENTKEY("Whse. Document Type","Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:90` — `PickWkshLine.SETRANGE("Whse. Document Type",PickWkshLine."Whse. Document Type"::Shipment);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:91` — `PickWkshLine.SETRANGE("Whse. Document No.","No.");`
- **error** — IF (PickWkshLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:93` — `ERROR(Text001);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:95` — `WhseActivLine.SETCURRENTKEY("Whse. Document No.","Whse. Document Type","Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:96` — `WhseActivLine.SETRANGE("Whse. Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:97` — `WhseActivLine.SETRANGE("Whse. Document Type",WhseActivLine."Whse. Document Type"::Shipment);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:98` — `WhseActivLine.SETRANGE("Activity Type",WhseActivLine."Activity Type"::Pick);`
- **error** — IF (WhseActivLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:100` — `ERROR(Text002);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:102` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Shipment);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:103` — `WhsePickRqst.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:104` — `WhsePickRqst.SETRANGE(Status,Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:108` — `WhsePickRqst.MODIFY;`

---

### Table 14.RequirePicking

- Depth: 1
- Call path: Codeunit 7310.CreateWhsePickRqst → Table 14.RequirePicking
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
  - Evidence: `Table14.txt:496` — `EXIT(Location."Require Pick");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:497` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:498` — `EXIT(WhseSetup."Require Pick");`

---

### Table 901.CalcQtyToPickBase

- Depth: 1
- Call path: Codeunit 7310.Release → Table 901.CalcQtyToPickBase
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table901.txt:1315` — `EXIT("Remaining Quantity (Base)" - (CalcQtyPickedNotConsumedBase + "Pick Qty. (Base)"));`

---

### Table 904.AsmExistsForWhseShptLine

- Depth: 1
- Call path: Codeunit 7310.Release → Table 904.AsmExistsForWhseShptLine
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

### Table 901.CalcQtyPickedNotConsumedBase

- Depth: 2
- Call path: Codeunit 7310.Release → Table 901.CalcQtyToPickBase → Table 901.CalcQtyPickedNotConsumedBase
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table901.txt:1325` — `EXIT("Qty. Picked (Base)" - "Consumed Quantity (Base)");`

---

### Table 904.AsmExistsForSalesLine

- Depth: 2
- Call path: Codeunit 7310.Release → Table 904.AsmExistsForWhseShptLine → Table 904.AsmExistsForSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:958` — `EXIT(FINDFIRST);`

---

## 4. Condition-to-data lineage

### Codeunit 7310.CreateWhsePickRqst

IF condition: NOT WhsePickRqst.INSERT
- Source: Codeunit7310.txt:133
- Table field references:
  - WhsePickRqst.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhsePickRqst.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7310.Release

IF condition: NOT WhseShptLine.FIND('-')
- Source: Codeunit7310.txt:37
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" <> ''
- Source: Codeunit7310.txt:40
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7310.txt:46
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False -> IF ("Location Code" <> '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit7310.txt:48
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = False -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine."Assemble to Order"
- Source: Codeunit7310.txt:50
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Assemble to Order [Field 900, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseShptLine."Assemble to Order"
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseShptLine."Assemble to Order"
  - Incoming path 3: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = False -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseShptLine."Assemble to Order"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmLine.FINDSET
- Source: Codeunit7310.txt:56
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True -> IF (WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: AsmLine.FINDSET
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True -> IF (WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: AsmLine.FINDSET
  - Incoming path 3: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = False -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True -> IF (WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: AsmLine.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7310.Reopen

IF condition: PickWkshLine.FINDFIRST
- Source: Codeunit7310.txt:92
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PickWkshLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FINDFIRST
- Source: Codeunit7310.txt:99
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PickWkshLine.FINDFIRST) = True
    - Unresolved incoming values: WhseActivLine.FINDFIRST
  - Incoming path 2: IF (PickWkshLine.FINDFIRST) = False
    - Unresolved incoming values: WhseActivLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsePickRqst.FIND('-')
- Source: Codeunit7310.txt:105
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PickWkshLine.FINDFIRST) = True -> IF (WhseActivLine.FINDFIRST) = True
  - Incoming path 2: IF (PickWkshLine.FINDFIRST) = False -> IF (WhseActivLine.FINDFIRST) = True
  - Incoming path 3: IF (PickWkshLine.FINDFIRST) = True -> IF (WhseActivLine.FINDFIRST) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePicking

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:495
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 900 — Assembly Header | DELETE | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 2 | 0 |
| Table 5742 — Transfer Route | DELETEALL | 2 | 0 |
| Table 7300 — Zone | DELETEALL | 1 | 0 |
| Table 7301 — Warehouse Employee | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7325 — Whse. Pick Request | DELETEALL | 1 | 0 |
| Table 7354 — Bin | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 7325 — Whse. Pick Request | INSERT | 1 | 0 |
| Table 900 — Assembly Header | INSERT | 2 | 0 |
| Table 901 — Assembly Line | INSERT | 4 | 0 |
| Table 906 — Assembly Comment Line | INSERT | 1 | 0 |
| Table 37 — Sales Line | MODIFY | 2 | 0 |
| Table 7325 — Whse. Pick Request | MODIFY | 2 | 0 |
| Table 900 — Assembly Header | MODIFY | 5 | 0 |
| Table 99000754 — Work Center | MODIFY | 1 | 0 |
| Table 14 — Location | READ | 8 | 0 |
| Table 156 — Resource | READ | 2 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 3 | 0 |
| Table 32 — Item Ledger Entry | READ | 19 | 0 |
| Table 336 — Tracking Specification | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 4 | 0 |
| Table 36 — Sales Header | READ | 2 | 0 |
| Table 37 — Sales Line | READ | 5 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 17 | 0 |
| Table 5769 — Warehouse Setup | READ | 5 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 1 | 0 |
| Table 7302 — Bin Content | READ | 2 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 17 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 12 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 12 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 4 | 0 |
| Table 7325 — Whse. Pick Request | READ | 8 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 4 | 0 |
| Table 7354 — Bin | READ | 2 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 90 — BOM Component | READ | 5 | 0 |
| Table 900 — Assembly Header | READ | 5 | 0 |
| Table 901 — Assembly Line | READ | 33 | 0 |
| Table 905 — Assembly Setup | READ | 2 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 911 — Posted Assembly Line | READ | 4 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 99000754 — Work Center | READ | 3 | 0 |
| Table 14 — Location | REF | 7 | 0 |
| Table 156 — Resource | REF | 2 | 0 |
| Table 27 — Item | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 4 | 0 |
| Table 900 — Assembly Header | REF | 1 | 0 |
| Table 901 — Assembly Line | REF | 2 | 0 |
| Table 14 — Location | RELATION | 14 | 0 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 4 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 6 | 0 |
| Table 348 — Dimension | RELATION | 2 | 0 |
| Table 349 — Dimension Value | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 1 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 1 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 12 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 2 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 37 — Sales Line | VALIDATE | 4 | 0 |
| Table 900 — Assembly Header | VALIDATE | 13 | 0 |
| Table 901 — Assembly Line | VALIDATE | 3 | 0 |
| Table 99000754 — Work Center | VALIDATE | 1 | 0 |
| Table 14 — Location | VAR | 9 | 0 |
| Table 156 — Resource | VAR | 2 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 10 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 5 | 0 |
| Table 336 — Tracking Specification | VAR | 4 | 0 |
| Table 337 — Reservation Entry | VAR | 6 | 0 |
| Table 36 — Sales Header | VAR | 4 | 0 |
| Table 37 — Sales Line | VAR | 31 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 9 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 2 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 7312 — Warehouse Entry | VAR | 5 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 7 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 3 | 0 |
| Table 79 — Company Information | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 90 — BOM Component | VAR | 4 | 0 |
| Table 900 — Assembly Header | VAR | 25 | 0 |
| Table 901 — Assembly Line | VAR | 23 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 2 | 0 |
| Table 905 — Assembly Setup | VAR | 2 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 910 — Posted Assembly Header | VAR | 2 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 2 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7325 — Whse. Pick Request | WRITE | 4 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 8 | 0 |
| Table 901 — Assembly Line | WRITE | 4 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 7310.CreateWhsePickRqst | CHANGED | Table 14.RequirePicking | MODIFIED_STANDARD |
| Codeunit 7310.Release | MODIFIED_STANDARD | Codeunit 7310.CreateWhsePickRqst | CHANGED |
| Codeunit 7310.Release | MODIFIED_STANDARD | Table 901.CalcQtyToPickBase | STANDARD_UNCHANGED |
| Codeunit 7310.Release | MODIFIED_STANDARD | Table 904.AsmExistsForWhseShptLine | STANDARD_UNCHANGED |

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

# NAV Business Process: Report 50189

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50189`
- Maximum call depth: `5`
- Procedures discovered: `5`
- CALL edges: `5`
- Procedures with condition analysis: `5`
- Table metadata loaded: `66`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 5 |
| Call edges | 5 |
| Tables referenced | 58 |
| Unresolved call targets | 0 |
| Table usage INSERT | 3 |
| Table usage MODIFY | 2 |
| Table usage READ | 270 |
| Table usage REF | 25 |
| Table usage VAR | 151 |
| Table usage WRITE | 5 |
| Source effect error | 2 |
| Source effect exit | 1 |
| Source effect record_filter | 11 |
| Source effect record_lookup | 4 |
| Source effect record_write | 45 |

## 3. Procedure call paths

### Codeunit 50051.EncodeCode39

- Depth: 1
- Call path: Report 50189 → Codeunit 50051.EncodeCode39
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:666` — `lrecTmpAPT.DELETEALL;`
- **error** — IF (NOT (pintSize IN [1,2,3,4,5])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:671` — `ERROR(txcErrorSize);`
- **record_filter** — IF (pblnCheckDigit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:677-679` — `FOR lintCount1 := 1 TO STRLEN(pcodBarcode) DO
        BEGIN
          lrecTmpAPT.RESET;`
- **record_filter** — IF (pblnCheckDigit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:680` — `lrecTmpAPT.SETRANGE(Code10_1, FORMAT(pcodBarcode[lintCount1]));`
- **record_lookup** — IF (pblnCheckDigit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:681` — `lrecTmpAPT.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:692` — `lrecTmpAPT.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:693` — `lrecTmpAPT.SETRANGE(Code10_1, '*');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:694` — `lrecTmpAPT.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:705` — `lrecTmpAPT.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:707` — `lrecTmpAPT.SETFILTER(Code10_1, '=%1', FORMAT(pcodBarcode[lintCount1]));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:708` — `lrecTmpAPT.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:717` — `lrecTmpAPT.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:718` — `lrecTmpAPT.SETRANGE(Code10_1, '*');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:719` — `lrecTmpAPT.FIND('-');`

---

### Codeunit 7302.GetDefaultLocation

- Depth: 1
- Call path: Report 50189 → Codeunit 7302.GetDefaultLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7301 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — IF (USERID <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:821` — `WhseEmployee.SETCURRENTKEY(Default);`
- **record_filter** — IF (USERID <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:822` — `WhseEmployee.SETRANGE(Default,TRUE);`
- **record_filter** — IF (USERID <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:823` — `WhseEmployee.SETRANGE("User ID",USERID);`
- **error** — IF (USERID <> '') THEN → IF (NOT WhseEmployee.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:825` — `ERROR(Text003,USERID);`
- **exit** — IF (USERID <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:826` — `EXIT(WhseEmployee."Location Code");`

---

### Codeunit 50051.CreateBarcodeDetail

- Depth: 2
- Call path: Report 50189 → Codeunit 50051.EncodeCode39 → Codeunit 50051.CreateBarcodeDetail
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50051.CreateBMPHeader

- Depth: 2
- Call path: Report 50189 → Codeunit 50051.EncodeCode39 → Codeunit 50051.CreateBMPHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50051.InitCode39

- Depth: 2
- Call path: Report 50189 → Codeunit 50051.EncodeCode39 → Codeunit 50051.InitCode39
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 44

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:842` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:851` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:860` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:869` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:878` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:887` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:896` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:905` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:914` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:923` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:932` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:941` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:950` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:959` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:968` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:977` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:986` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:995` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1004` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1013` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1022` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1031` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1040` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1049` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1058` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1067` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1076` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1085` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1094` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1103` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1112` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1121` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1130` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1139` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1148` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1157` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1166` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1175` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1184` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1193` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1202` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1211` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1220` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1229` — `_tmpAPT.INSERT;`

---

## 4. Condition-to-data lineage

### Codeunit 50051.EncodeCode39

IF condition: NOT (pintSize IN [1,2,3,4,5])
- Source: Codeunit50051.txt:670
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pintSize
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: pblnCheckDigit
- Source: Codeunit50051.txt:676
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (pintSize IN [1,2,3,4,5])) = True
    - Unresolved incoming values: pblnCheckDigit
  - Incoming path 2: IF (NOT (pintSize IN [1,2,3,4,5])) = False
    - Unresolved incoming values: pblnCheckDigit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetDefaultLocation

IF condition: USERID <> ''
- Source: Codeunit7302.txt:820
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseEmployee.FINDFIRST
- Source: Codeunit7302.txt:824
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (USERID <> '') = True
    - Unresolved incoming values: WhseEmployee.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.CreateBarcodeDetail

IF condition: pblnVertical
- Source: Codeunit50051.txt:782
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pblnVertical
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ltxtByte = '1'
- Source: Codeunit50051.txt:788
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (pblnVertical) = True
    - Unresolved incoming values: ltxtByte
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ltxtByte = '1'
- Source: Codeunit50051.txt:809
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (pblnVertical) = True -> IF (ltxtByte = '1') = True
    - Unresolved incoming values: ltxtByte
  - Incoming path 2: IF (pblnVertical) = True -> IF (ltxtByte = '1') = False
    - Unresolved incoming values: ltxtByte
  - Incoming path 3: IF (pblnVertical) = False
    - Unresolved incoming values: ltxtByte
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.CreateBMPHeader

IF condition: pblnVertical
- Source: Codeunit50051.txt:745
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pblnVertical
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 50023 — All_Purpose_Table | INSERT | 1 | 1 |
| Table 50035 — Ownership Ledger Entry | INSERT | 2 | 1 |
| Table 32 — Item Ledger Entry | MODIFY | 1 | 1 |
| Table 337 — Reservation Entry | MODIFY | 1 | 1 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 6 | 1 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 18 | 1 |
| Table 32 — Item Ledger Entry | READ | 2 | 1 |
| Table 337 — Reservation Entry | READ | 31 | 1 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 5 | 0 |
| Table 37 — Sales Line | READ | 8 | 1 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 50023 — All_Purpose_Table | READ | 3 | 1 |
| Table 50035 — Ownership Ledger Entry | READ | 4 | 1 |
| Table 50036 — Ownership Journal Batch | READ | 6 | 1 |
| Table 50037 — Ownership Transfer | READ | 16 | 1 |
| Table 5404 — Item Unit of Measure | READ | 13 | 1 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 5 | 0 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 13 | 0 |
| Table 6502 — Item Tracking Code | READ | 2 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 11 | 1 |
| Table 7302 — Bin Content | READ | 41 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 5 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 3 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 2 | 0 |
| Table 7354 — Bin | READ | 11 | 0 |
| Table 83 — Item Journal Line | READ | 18 | 1 |
| Table 900 — Assembly Header | READ | 2 | 0 |
| Table 901 — Assembly Line | READ | 6 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 99000754 — Work Center | READ | 1 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 210 — Job Journal Line | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 6 | 0 |
| Table 39 — Purchase Line | REF | 3 | 0 |
| Table 5406 — Prod. Order Line | REF | 1 | 0 |
| Table 5407 — Prod. Order Component | REF | 4 | 0 |
| Table 5741 — Transfer Line | REF | 4 | 0 |
| Table 83 — Item Journal Line | REF | 4 | 0 |
| Table 901 — Assembly Line | REF | 2 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 14 — Location | VAR | 9 | 1 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 6 | 1 |
| Table 32 — Item Ledger Entry | VAR | 1 | 1 |
| Table 336 — Tracking Specification | VAR | 2 | 0 |
| Table 337 — Reservation Entry | VAR | 3 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 4 | 0 |
| Table 37 — Sales Line | VAR | 10 | 1 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 3 | 1 |
| Table 50013 — P2B Header | VAR | 2 | 1 |
| Table 50014 — P2B Line | VAR | 2 | 1 |
| Table 50023 — All_Purpose_Table | VAR | 1 | 1 |
| Table 50035 — Ownership Ledger Entry | VAR | 2 | 1 |
| Table 50036 — Ownership Journal Batch | VAR | 3 | 1 |
| Table 50037 — Ownership Transfer | VAR | 5 | 1 |
| Table 5404 — Item Unit of Measure | VAR | 3 | 1 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 3 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 4 | 1 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 6 | 0 |
| Table 6502 — Item Tracking Code | VAR | 2 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 5 | 1 |
| Table 7302 — Bin Content | VAR | 8 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 8 | 0 |
| Table 7312 — Warehouse Entry | VAR | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 1 | 1 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 3 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 3 | 0 |
| Table 83 — Item Journal Line | VAR | 12 | 1 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 901 — Assembly Line | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 2 | 1 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 1 | 1 |
| Table 337 — Reservation Entry | WRITE | 1 | 1 |
| Table 50023 — All_Purpose_Table | WRITE | 1 | 1 |
| Table 50035 — Ownership Ledger Entry | WRITE | 2 | 1 |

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

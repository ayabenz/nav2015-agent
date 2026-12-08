# NAV Business Process: Report 50261

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50261`
- Maximum call depth: `2`
- Procedures discovered: `2`
- CALL edges: `2`
- Procedures with condition analysis: `2`
- Table metadata loaded: `50`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 2 |
| Call edges | 2 |
| Tables referenced | 51 |
| Unresolved call targets | 0 |
| Table usage READ | 183 |
| Table usage REF | 25 |
| Table usage SOURCE | 1 |
| Table usage VAR | 114 |
| Source effect error | 1 |
| Source effect exit | 1 |
| Source effect record_filter | 9 |
| Source effect record_write | 3 |

## 3. Procedure call paths

### Report 50261.GenerateDetail

- Depth: 0
- Call path: Report 50261.GenerateDetail
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50026 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50261.txt:150` — `tmpAPT.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50261.txt:151` — `tmpAPT.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50261.txt:155` — `tPL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50261.txt:156` — `tPL.SETCURRENTKEY("No.", "No. Karton");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50261.txt:157` — `tPL.SETRANGE("No.", pDocNo);`
- **record_filter** — IF (tPL.FINDSET(FALSE, FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50261.txt:159-160` — `REPEAT
        tmpAPT.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50261.txt:161` — `tmpAPT.SETRANGE(Text50_4, tPL."No. Karton");`
- **record_write** — IF (tmpAPT.FINDFIRST AND (tPL."No. Karton" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50261.txt:174` — `tmpAPT.INSERT;`
- **record_write** — IF (tmpAPT.FINDFIRST AND (tPL."No. Karton" <> '')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50261.txt:199` — `tmpAPT.INSERT;`

---

### Codeunit 7302.GetDefaultLocation

- Depth: 1
- Call path: Report 50261 → Codeunit 7302.GetDefaultLocation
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

## 4. Condition-to-data lineage

### Report 50261.GenerateDetail

IF condition: tPL.FINDSET(FALSE, FALSE)
- Source: Report50261.txt:158
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tmpAPT.FINDFIRST AND (tPL."No. Karton" <> '')
- Source: Report50261.txt:162
- Table field references:
  - tPL -> Table 50026 (Packing List Line).No. Karton [Field 17, Text30]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPL.FINDSET(FALSE, FALSE)) = True
    - Unresolved incoming values: tPL."No. Karton"
  - Incoming path 2: IF (tPL.FINDSET(FALSE, FALSE)) = False
    - Unresolved incoming values: tPL."No. Karton"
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 3 | 1 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 2 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 26 | 0 |
| Table 36 — Sales Header | READ | 5 | 0 |
| Table 37 — Sales Line | READ | 4 | 0 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 50026 — Packing List Line | READ | 4 | 1 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 5 | 0 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 3 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 13 | 0 |
| Table 6502 — Item Tracking Code | READ | 2 | 0 |
| Table 6650 — Return Shipment Header | READ | 3 | 1 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 8 | 0 |
| Table 7302 — Bin Content | READ | 41 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 3 | 0 |
| Table 7322 — Posted Whse. Shipment Header | READ | 2 | 1 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 2 | 0 |
| Table 7354 — Bin | READ | 11 | 0 |
| Table 900 — Assembly Header | READ | 2 | 0 |
| Table 901 — Assembly Line | READ | 6 | 0 |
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
| Table 50025 — Packing List Header | SOURCE | 1 | 1 |
| Table 110 — Sales Shipment Header | VAR | 2 | 1 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 14 — Location | VAR | 4 | 0 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 3 | 0 |
| Table 336 — Tracking Specification | VAR | 2 | 0 |
| Table 337 — Reservation Entry | VAR | 2 | 0 |
| Table 36 — Sales Header | VAR | 4 | 0 |
| Table 37 — Sales Line | VAR | 7 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 50026 — Packing List Line | VAR | 1 | 1 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 3 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 6 | 0 |
| Table 6502 — Item Tracking Code | VAR | 2 | 0 |
| Table 6650 — Return Shipment Header | VAR | 2 | 1 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 4 | 0 |
| Table 7302 — Bin Content | VAR | 8 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 8 | 0 |
| Table 7312 — Warehouse Entry | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 3 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 1 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 3 | 0 |
| Table 83 — Item Journal Line | VAR | 10 | 0 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 901 — Assembly Line | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |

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

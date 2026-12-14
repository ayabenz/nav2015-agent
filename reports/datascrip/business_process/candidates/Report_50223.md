# NAV Business Process: Report 50223

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50223`
- Maximum call depth: `5`
- Procedures discovered: `6`
- CALL edges: `5`
- Procedures with condition analysis: `6`
- Table metadata loaded: `62`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 6 |
| Call edges | 5 |
| Tables referenced | 62 |
| Unresolved call targets | 0 |
| Table usage DELETE | 2 |
| Table usage INSERT | 2 |
| Table usage MODIFY | 17 |
| Table usage READ | 259 |
| Table usage REF | 42 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 29 |
| Table usage VAR | 170 |
| Table usage WRITE | 21 |
| Source effect error | 1 |
| Source effect exit | 1 |
| Source effect record_filter | 3 |

## 3. Procedure call paths

### Report 50223.SetPrint

- Depth: 0
- Call path: Report 50223.SetPrint
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.SetCustomProcess

- Depth: 1
- Call path: Report 50223 → Codeunit 5763.SetCustomProcess
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.SetPostingSettings

- Depth: 1
- Call path: Report 50223 → Codeunit 5763.SetPostingSettings
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.SetPrint

- Depth: 1
- Call path: Report 50223 → Codeunit 5763.SetPrint
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.SetSkipOpenDoc

- Depth: 1
- Call path: Report 50223 → Codeunit 5763.SetSkipOpenDoc
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7302.GetDefaultLocation

- Depth: 1
- Call path: Report 50223 → Codeunit 7302.GetDefaultLocation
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
| Table 7320 — Warehouse Shipment Header | DELETE | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | DELETE | 1 | 0 |
| Table 5770 — Warehouse Comment Line | INSERT | 1 | 0 |
| Table 7322 — Posted Whse. Shipment Header | INSERT | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 3 | 1 |
| Table 37 — Sales Line | MODIFY | 1 | 0 |
| Table 38 — Purchase Header | MODIFY | 1 | 0 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 5740 — Transfer Header | MODIFY | 1 | 0 |
| Table 5741 — Transfer Line | MODIFY | 1 | 0 |
| Table 5900 — Service Header | MODIFY | 2 | 0 |
| Table 5902 — Service Line | MODIFY | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | MODIFY | 4 | 1 |
| Table 7321 — Warehouse Shipment Line | MODIFY | 1 | 0 |
| Table 900 — Assembly Header | MODIFY | 1 | 0 |
| Table 110 — Sales Shipment Header | READ | 4 | 1 |
| Table 112 — Sales Invoice Header | READ | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 1 | 0 |
| Table 14 — Location | READ | 3 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 27 — Item | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 33 | 0 |
| Table 36 — Sales Header | READ | 7 | 0 |
| Table 37 — Sales Line | READ | 8 | 0 |
| Table 38 — Purchase Header | READ | 5 | 0 |
| Table 39 — Purchase Line | READ | 7 | 0 |
| Table 5404 — Item Unit of Measure | READ | 2 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 5 | 0 |
| Table 5740 — Transfer Header | READ | 3 | 0 |
| Table 5741 — Transfer Line | READ | 6 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 4 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 1 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 13 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 0 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 4 | 0 |
| Table 5990 — Service Shipment Header | READ | 1 | 0 |
| Table 5992 — Service Invoice Header | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 2 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 8 | 0 |
| Table 6650 — Return Shipment Header | READ | 4 | 1 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 8 | 0 |
| Table 7302 — Bin Content | READ | 41 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 15 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 12 | 1 |
| Table 7322 — Posted Whse. Shipment Header | READ | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 2 | 0 |
| Table 7354 — Bin | READ | 11 | 0 |
| Table 77 — Report Selections | READ | 3 | 0 |
| Table 900 — Assembly Header | READ | 3 | 0 |
| Table 901 — Assembly Line | READ | 6 | 0 |
| Table 99000754 — Work Center | READ | 1 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 210 — Job Journal Line | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 10 | 0 |
| Table 39 — Purchase Line | REF | 7 | 0 |
| Table 5406 — Prod. Order Line | REF | 1 | 0 |
| Table 5407 — Prod. Order Component | REF | 4 | 0 |
| Table 5741 — Transfer Line | REF | 8 | 0 |
| Table 5902 — Service Line | REF | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 4 | 0 |
| Table 901 — Assembly Line | REF | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | SOURCE | 1 | 1 |
| Table 7321 — Warehouse Shipment Line | SOURCE | 1 | 0 |
| Table 36 — Sales Header | VALIDATE | 2 | 1 |
| Table 37 — Sales Line | VALIDATE | 7 | 0 |
| Table 38 — Purchase Header | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 7 | 0 |
| Table 5740 — Transfer Header | VALIDATE | 1 | 0 |
| Table 5741 — Transfer Line | VALIDATE | 3 | 0 |
| Table 5900 — Service Header | VALIDATE | 1 | 0 |
| Table 5902 — Service Line | VALIDATE | 6 | 0 |
| Table 7321 — Warehouse Shipment Line | VALIDATE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 3 | 1 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 1 | 0 |
| Table 14 — Location | VAR | 5 | 0 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 27 — Item | VAR | 3 | 0 |
| Table 336 — Tracking Specification | VAR | 4 | 0 |
| Table 337 — Reservation Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 6 | 0 |
| Table 37 — Sales Line | VAR | 8 | 0 |
| Table 38 — Purchase Header | VAR | 4 | 0 |
| Table 39 — Purchase Line | VAR | 2 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 3 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 3 | 0 |
| Table 5741 — Transfer Line | VAR | 3 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 3 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 6 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 5990 — Service Shipment Header | VAR | 1 | 0 |
| Table 5992 — Service Invoice Header | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 2 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 1 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 4 | 0 |
| Table 7302 — Bin Content | VAR | 8 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 9 | 0 |
| Table 7312 — Warehouse Entry | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 5 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 20 | 1 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 2 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 4 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 3 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 10 | 0 |
| Table 900 — Assembly Header | VAR | 2 | 0 |
| Table 901 — Assembly Line | VAR | 2 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 36 — Sales Header | WRITE | 3 | 1 |
| Table 37 — Sales Line | WRITE | 1 | 0 |
| Table 38 — Purchase Header | WRITE | 1 | 0 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 5740 — Transfer Header | WRITE | 1 | 0 |
| Table 5741 — Transfer Line | WRITE | 1 | 0 |
| Table 5770 — Warehouse Comment Line | WRITE | 1 | 0 |
| Table 5900 — Service Header | WRITE | 2 | 0 |
| Table 5902 — Service Line | WRITE | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 5 | 1 |
| Table 7321 — Warehouse Shipment Line | WRITE | 2 | 0 |
| Table 7322 — Posted Whse. Shipment Header | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 1 | 0 |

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

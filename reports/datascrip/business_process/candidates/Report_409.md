# NAV Business Process: Report 409

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 409`
- Maximum call depth: `2`
- Procedures discovered: `6`
- CALL edges: `5`
- Procedures with condition analysis: `6`
- Table metadata loaded: `21`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 6 |
| Call edges | 5 |
| Tables referenced | 23 |
| Unresolved call targets | 0 |
| Table usage READ | 155 |
| Table usage REF | 64 |
| Table usage SOURCE | 2 |
| Table usage VAR | 141 |
| Table usage WRITE | 48 |
| Source effect exit | 17 |
| Source effect record_filter | 9 |

## 3. Procedure call paths

### Report 409.InitializeRequest

- Depth: 0
- Call path: Report 409.InitializeRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000831.CreateFromText

- Depth: 1
- Call path: Report 409 → Codeunit 99000831.CreateFromText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (ReservEntry.GET(ReservEntry."Entry No.",TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003192` — `EXIT(CreateText(ReservEntry));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003194` — `EXIT('');`

---

### Codeunit 99000831.InitFilterAndSortingLookupFor

- Depth: 1
- Call path: Report 409 → Codeunit 99000831.InitFilterAndSortingLookupFor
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
  - Evidence: `AllObjects.txt:3003362` — `FilterReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003363-3003366` — `FilterReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — IF (SetFilters) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003368` — `FilterReservEntry.SETRANGE("Reservation Status",FilterReservEntry."Reservation Status"::Reservation);`

---

### Codeunit 99000834.FilterReservFor

- Depth: 1
- Call path: Report 409 → Codeunit 99000834.FilterReservFor
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 6 |
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3005938` — `FilterReservEntry.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3005939` — `FilterReservEntry.SETRANGE("Source Subtype",PurchLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3005940` — `FilterReservEntry.SETRANGE("Source ID",PurchLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3005941` — `FilterReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3005942` — `FilterReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3005943` — `FilterReservEntry.SETRANGE("Source Ref. No.",PurchLine."Line No.");`

---

### Codeunit 99000834.ReservQuantity

- Depth: 1
- Call path: Report 409 → Codeunit 99000834.ReservQuantity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000831.CreateText

- Depth: 2
- Call path: Report 409 → Codeunit 99000831.CreateFromText → Codeunit 99000831.CreateText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003208-3003209` — `EXIT(STRSUBSTNO('%1 %2 %3',SELECTSTR(SourceType,SourceTypeText),
                  CalcSalesLine."Document Type","Source ID"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003215-3003216` — `EXIT(STRSUBSTNO('%1 %2 %3',SELECTSTR(SourceType,SourceTypeText),
                  CalcPurchLine."Document Type","Source ID"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003221-3003222` — `EXIT(STRSUBSTNO('%1 %2 %3',SELECTSTR(SourceType,SourceTypeText),
                  "Source ID","Source Batch Name"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003227-3003228` — `EXIT(STRSUBSTNO('%1 %2 %3',SELECTSTR(SourceType,SourceTypeText),
                  "Source ID","Source Batch Name"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003234-3003235` — `EXIT(STRSUBSTNO('%1 %2 %3 %4',SELECTSTR(SourceType,SourceTypeText),
                  CalcItemJnlLine."Entry Type","Source ID","Source Batch Name"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003240-3003241` — `EXIT(STRSUBSTNO('%1 %2 %3 %4',SELECTSTR(SourceType,SourceTypeText),
                  CalcJobJnlLine."Entry Type","Source ID","Source Batch Name"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003246` — `EXIT(STRSUBSTNO('%1 %2',SELECTSTR(SourceType,SourceTypeText),"Source Ref. No."));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003252-3003253` — `EXIT(STRSUBSTNO('%1 %2 %3',SELECTSTR(SourceType,SourceTypeText),
                  CalcProdOrderLine.Status,"Source ID"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003259-3003260` — `EXIT(STRSUBSTNO('%1 %2 %3',SELECTSTR(SourceType,SourceTypeText),
                  CalcProdOrderLine.Status,"Source ID"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003265-3003266` — `EXIT(STRSUBSTNO('%1 %2, %3',SELECTSTR(SourceType,SourceTypeText),
                  "Source ID",SELECTSTR("Source Subtype" + 1,Text005)));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003271` — `EXIT(STRSUBSTNO('%1 %2',SELECTSTR(SourceType,SourceTypeText),"Source ID"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003276` — `EXIT(STRSUBSTNO('%1 %2',SELECTSTR(SourceType,SourceTypeText),"Source ID"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003283-3003285` — `EXIT(
                STRSUBSTNO('%1 %2 %3',SELECTSTR(SourceType,SourceTypeText),
                  CalcAsmHeader."Document Type","Source ID"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003292-3003294` — `EXIT(
                STRSUBSTNO('%1 %2 %3',SELECTSTR(SourceType,SourceTypeText),
                  CalcAsmLine."Document Type","Source ID"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003298` — `EXIT('');`

---

## 4. Condition-to-data lineage

### Codeunit 99000831.CreateFromText

IF condition: ReservEntry.GET(ReservEntry."Entry No.",TRUE)
- Source: AllObjects.txt:3003191
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.InitFilterAndSortingLookupFor

IF condition: SetFilters
- Source: AllObjects.txt:3003367
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetFilters
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000834.ReservQuantity

CASE condition: PurchLine."Document Type"
- Source: AllObjects.txt:3005948
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 27 — Item | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 30 | 1 |
| Table 337 — Reservation Entry | READ | 92 | 1 |
| Table 37 — Sales Line | READ | 1 | 0 |
| Table 38 — Purchase Header | READ | 1 | 0 |
| Table 39 — Purchase Line | READ | 8 | 1 |
| Table 5406 — Prod. Order Line | READ | 1 | 0 |
| Table 5407 — Prod. Order Component | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 1 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 1 | 0 |
| Table 99000849 — Action Message Entry | READ | 15 | 0 |
| Table 1003 — Job Planning Line | REF | 2 | 0 |
| Table 210 — Job Journal Line | REF | 2 | 0 |
| Table 246 — Requisition Line | REF | 2 | 0 |
| Table 32 — Item Ledger Entry | REF | 13 | 0 |
| Table 37 — Sales Line | REF | 5 | 0 |
| Table 39 — Purchase Line | REF | 14 | 0 |
| Table 5406 — Prod. Order Line | REF | 4 | 0 |
| Table 5407 — Prod. Order Component | REF | 3 | 0 |
| Table 5741 — Transfer Line | REF | 6 | 0 |
| Table 5902 — Service Line | REF | 3 | 0 |
| Table 83 — Item Journal Line | REF | 3 | 0 |
| Table 900 — Assembly Header | REF | 2 | 0 |
| Table 901 — Assembly Line | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 3 | 0 |
| Table 337 — Reservation Entry | SOURCE | 1 | 0 |
| Table 39 — Purchase Line | SOURCE | 1 | 0 |
| Table 210 — Job Journal Line | VAR | 1 | 0 |
| Table 27 — Item | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 17 | 0 |
| Table 337 — Reservation Entry | VAR | 64 | 0 |
| Table 36 — Sales Header | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 2 | 0 |
| Table 38 — Purchase Header | VAR | 4 | 0 |
| Table 39 — Purchase Line | VAR | 34 | 0 |
| Table 5406 — Prod. Order Line | VAR | 2 | 0 |
| Table 5407 — Prod. Order Component | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 901 — Assembly Line | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 99000829 — Planning Component | VAR | 1 | 0 |
| Table 99000849 — Action Message Entry | VAR | 3 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 36 | 0 |
| Table 39 — Purchase Line | WRITE | 6 | 1 |
| Table 99000849 — Action Message Entry | WRITE | 4 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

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

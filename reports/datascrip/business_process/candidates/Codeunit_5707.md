# NAV Business Process: Codeunit 5707

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5707`
- Maximum call depth: `5`
- Procedures discovered: `3`
- CALL edges: `3`
- Procedures with condition analysis: `3`
- Table metadata loaded: `28`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 3 |
| Call edges | 3 |
| Tables referenced | 28 |
| Unresolved call targets | 0 |
| Table usage DELETE | 2 |
| Table usage DELETEALL | 2 |
| Table usage READ | 29 |
| Table usage REF | 4 |
| Table usage RELATION | 72 |
| Table usage SOURCE | 1 |
| Table usage VAR | 14 |
| Table usage WRITE | 4 |
| Source effect error | 1 |
| Source effect exit | 1 |
| Source effect object_run | 2 |
| Source effect record_filter | 5 |
| Source effect record_lookup | 3 |

## 3. Procedure call paths

### Codeunit 5707.Code

- Depth: 0
- Call path: Codeunit 5707.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 3 |
| Table 5741 | READ | 6 |
| Table 5744 | READ | 1 |
| Table 5746 | READ | 1 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5707.txt:38-65` — `WITH TransHeader DO BEGIN


       {IF "No." <> '' THEN BEGIN
          tTL.RESET;
          tTL.SETRANGE("Document No.", "No.");
          IF tTL.FINDFIRST THEN REPEAT
             tItem.RESET;
             tItem.SETRANGE("No.",tTL."Item No.");
             tItem.SETRANGE("Global Dimension 1 Code",'102');
             IF tItem.FINDFIRST THEN
                ERROR('Item ' + FORMAT(tTL."Item No.")
                          + ' sedang tidak dapat digunakan, '
                          + 'karena sedang dalam proses stocktake');

            {
              IF tItem.GET(tTL."Item No.") THEN
                IF tItem."Item Category Code" IN
                  ['104-70000'] THEN
                    ERROR('Item ' + FORMAT(tTL."Item No.")
                        + ' sedang tidak dapat digunakan, '
                        + 'karena sedang dalam proses stocktake');
            }
          UNTIL tTL.NEXT = 0;
        END; }


        TransLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5707.txt:38-65` — `WITH TransHeader DO BEGIN


       {IF "No." <> '' THEN BEGIN
          tTL.RESET;
          tTL.SETRANGE("Document No.", "No.");
          IF tTL.FINDFIRST THEN REPEAT
             tItem.RESET;
             tItem.SETRANGE("No.",tTL."Item No.");
             tItem.SETRANGE("Global Dimension 1 Code",'102');
             IF tItem.FINDFIRST THEN
                ERROR('Item ' + FORMAT(tTL."Item No.")
                          + ' sedang tidak dapat digunakan, '
                          + 'karena sedang dalam proses stocktake');

            {
              IF tItem.GET(tTL."Item No.") THEN
                IF tItem."Item Category Code" IN
                  ['104-70000'] THEN
                    ERROR('Item ' + FORMAT(tTL."Item No.")
                        + ' sedang tidak dapat digunakan, '
                        + 'karena sedang dalam proses stocktake');
            }
          UNTIL tTL.NEXT = 0;
        END; }


        TransLine.SETRANGE("Document No.","No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5707.txt:38-65` — `WITH TransHeader DO BEGIN


       {IF "No." <> '' THEN BEGIN
          tTL.RESET;
          tTL.SETRANGE("Document No.", "No.");
          IF tTL.FINDFIRST THEN REPEAT
             tItem.RESET;
             tItem.SETRANGE("No.",tTL."Item No.");
             tItem.SETRANGE("Global Dimension 1 Code",'102');
             IF tItem.FINDFIRST THEN
                ERROR('Item ' + FORMAT(tTL."Item No.")
                          + ' sedang tidak dapat digunakan, '
                          + 'karena sedang dalam proses stocktake');

            {
              IF tItem.GET(tTL."Item No.") THEN
                IF tItem."Item Category Code" IN
                  ['104-70000'] THEN
                    ERROR('Item ' + FORMAT(tTL."Item No.")
                        + ' sedang tidak dapat digunakan, '
                        + 'karena sedang dalam proses stocktake');
            }
          UNTIL tTL.NEXT = 0;
        END; }


        TransLine.SETRANGE("Document No.","No.");`
- **exit** — CASE (Selection) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5707.txt:83` — `EXIT;`

---

### Table 5744.PrintRecords

- Depth: 1
- Call path: Codeunit 5707.Code → Table 5744.PrintRecords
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

### Table 5746.PrintRecords

- Depth: 1
- Call path: Codeunit 5707.Code → Table 5746.PrintRecords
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
  - Evidence: `Table5746.txt:207` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::Inv3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5746.txt:208` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5746.txt:209` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5746.txt:210-211` — `REPEAT
          REPORT.RUNMODAL(ReportSelection."Report ID",ShowRequestForm,FALSE,TransRcptHeader);`

---

## 4. Condition-to-data lineage

### Codeunit 5707.Code

IF condition: TransLine.FIND('-')
- Source: Codeunit5707.txt:66
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransLine."Quantity Received" < TransLine.Quantity) AND                (DefaultNumber = 0)
- Source: Codeunit5707.txt:72
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Quantity Received [Field 9, Decimal]
  - TransLine -> Table 5741 (Transfer Line).Quantity [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine.FIND('-')) = True
    - Unresolved incoming values: TransLine."Quantity Received", TransLine.Quantity, DefaultNumber
  - Incoming path 2: IF (TransLine.FIND('-')) = False
    - Unresolved incoming values: TransLine."Quantity Received", TransLine.Quantity, DefaultNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultNumber = 0
- Source: Codeunit5707.txt:78
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine.FIND('-')) = True -> IF ((TransLine."Quantity Received" < TransLine.Quantity) AND                (DefaultNumber = 0)) = True
    - Unresolved incoming values: DefaultNumber
  - Incoming path 2: IF (TransLine.FIND('-')) = False -> IF ((TransLine."Quantity Received" < TransLine.Quantity) AND                (DefaultNumber = 0)) = True
    - Unresolved incoming values: DefaultNumber
  - Incoming path 3: IF (TransLine.FIND('-')) = True -> IF ((TransLine."Quantity Received" < TransLine.Quantity) AND                (DefaultNumber = 0)) = False
    - Unresolved incoming values: DefaultNumber
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Selection
- Source: Codeunit5707.txt:81
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 5745 — Transfer Shipment Line | DELETE | 1 | 0 |
| Table 5747 — Transfer Receipt Line | DELETE | 1 | 0 |
| Table 5748 — Inventory Comment Line | DELETEALL | 2 | 0 |
| Table 27 — Item | READ | 3 | 1 |
| Table 5741 — Transfer Line | READ | 6 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5745 — Transfer Shipment Line | READ | 3 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5747 — Transfer Receipt Line | READ | 3 | 0 |
| Table 5748 — Inventory Comment Line | READ | 4 | 0 |
| Table 77 — Report Selections | READ | 8 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 1 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 6 | 0 |
| Table 18 — Customer | RELATION | 8 | 1 |
| Table 222 — Ship-to Address | RELATION | 2 | 1 |
| Table 225 — Post Code | RELATION | 8 | 0 |
| Table 233 — Item Journal Batch | RELATION | 2 | 1 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 1 |
| Table 258 — Transaction Type | RELATION | 2 | 0 |
| Table 259 — Transport Method | RELATION | 2 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 2 | 0 |
| Table 284 — Area | RELATION | 2 | 0 |
| Table 285 — Transaction Specification | RELATION | 2 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 10 | 0 |
| Table 349 — Dimension Value | RELATION | 10 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 0 |
| Table 5740 — Transfer Header | RELATION | 2 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
| Table 82 — Item Journal Template | RELATION | 2 | 1 |
| Table 5740 — Transfer Header | SOURCE | 1 | 0 |
| Table 27 — Item | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 0 |
| Table 5745 — Transfer Shipment Line | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 0 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 2 | 0 |
| Table 77 — Report Selections | VAR | 2 | 0 |
| Table 5745 — Transfer Shipment Line | WRITE | 1 | 0 |
| Table 5747 — Transfer Receipt Line | WRITE | 1 | 0 |
| Table 5748 — Inventory Comment Line | WRITE | 2 | 0 |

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

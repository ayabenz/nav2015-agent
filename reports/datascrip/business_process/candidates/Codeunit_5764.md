# NAV Business Process: Codeunit 5764

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5764`
- Maximum call depth: `5`
- Procedures discovered: `5`
- CALL edges: `6`
- Procedures with condition analysis: `5`
- Table metadata loaded: `33`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 5 |
| Call edges | 6 |
| Tables referenced | 33 |
| Unresolved call targets | 0 |
| Table usage DELETE | 2 |
| Table usage INSERT | 2 |
| Table usage MODIFY | 17 |
| Table usage READ | 87 |
| Table usage REF | 17 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 29 |
| Table usage VAR | 62 |
| Table usage WRITE | 21 |
| Source effect error | 1 |
| Source effect exit | 1 |
| Source effect message | 1 |
| Source effect record_filter | 7 |

## 3. Procedure call paths

### Codeunit 5764.CheckPickIsFinished

- Depth: 0
- Call path: Codeunit 5764.CheckPickIsFinished
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 3 |
| Table 5772 | READ | 3 |
| Table 7320 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5764.txt:57` — `lRec_WhseShipmHeader.RESET;`
- **record_filter** — IF (lRec_WhseShipmHeader.GET(par_WhseShipmLine."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5764.txt:59` — `lRec_Loc.RESET;`
- **record_filter** — IF (lRec_WhseShipmHeader.GET(par_WhseShipmLine."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5764.txt:60` — `lRec_Loc.SETRANGE(Code,lRec_WhseShipmHeader."Location Code");`
- **record_filter** — IF (lRec_WhseShipmHeader.GET(par_WhseShipmLine."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5764.txt:61` — `lRec_Loc.SETRANGE("Require Pick",TRUE);`
- **record_filter** — IF (lRec_WhseShipmHeader.GET(par_WhseShipmLine."No.")) THEN → IF (lRec_Loc.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5764.txt:63` — `lRec_Pick.RESET;`
- **record_filter** — IF (lRec_WhseShipmHeader.GET(par_WhseShipmLine."No.")) THEN → IF (lRec_Loc.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5764.txt:64` — `lRec_Pick.SETRANGE(Type,lRec_Pick.Type::Pick);`
- **record_filter** — IF (lRec_WhseShipmHeader.GET(par_WhseShipmLine."No.")) THEN → IF (lRec_Loc.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5764.txt:65` — `lRec_Pick.SETRANGE("Shipment/Receipt No.",lRec_WhseShipmHeader."No.");`
- **error** — IF (lRec_WhseShipmHeader.GET(par_WhseShipmLine."No.")) THEN → IF (lRec_Loc.FINDFIRST) THEN → IF (lRec_Pick.FINDLAST) THEN → IF (lRec_Pick.Finished = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5764.txt:68` — `ERROR(Text50000);`

---

### Codeunit 5764.Code

- Depth: 0
- Call path: Codeunit 5764.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Selection = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5764.txt:38` — `EXIT;`

---

### Codeunit 5763.GetResultMessage

- Depth: 1
- Call path: Codeunit 5764.Code → Codeunit 5763.GetResultMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5763.txt:575` — `MESSAGE(MessageText,CounterSourceDocOK,CounterSourceDocTotal);`

---

### Codeunit 5763.SetPostingSettings

- Depth: 1
- Call path: Codeunit 5764.Code → Codeunit 5763.SetPostingSettings
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5763.SetPrint

- Depth: 1
- Call path: Codeunit 5764.Code → Codeunit 5763.SetPrint
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 5764.CheckPickIsFinished

IF condition: lRec_WhseShipmHeader.GET(par_WhseShipmLine."No.")
- Source: Codeunit5764.txt:58
- Table field references:
  - par_WhseShipmLine -> Table 7321 (Warehouse Shipment Line).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_WhseShipmLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_Loc.FINDFIRST
- Source: Codeunit5764.txt:62
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseShipmHeader.GET(par_WhseShipmLine."No.")) = True
    - Unresolved incoming values: lRec_Loc.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_Pick.FINDLAST
- Source: Codeunit5764.txt:66
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseShipmHeader.GET(par_WhseShipmLine."No.")) = True -> IF (lRec_Loc.FINDFIRST) = True
    - Unresolved incoming values: lRec_Pick.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_Pick.Finished = FALSE
- Source: Codeunit5764.txt:67
- Table field references:
  - lRec_Pick -> Table 5772 (Registered Whse. Activity Hdr.).Finished [Field 50066, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseShipmHeader.GET(par_WhseShipmLine."No.")) = True -> IF (lRec_Loc.FINDFIRST) = True -> IF (lRec_Pick.FINDLAST) = True
    - Unresolved incoming values: lRec_Pick.Finished
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5764.Code

IF condition: Selection = 0
- Source: Codeunit5764.txt:37
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Selection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5763.GetResultMessage

IF condition: CounterSourceDocOK > 0
- Source: Codeunit5763.txt:571
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CounterSourceDocOK
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CounterSourceDocOK < CounterSourceDocTotal
- Source: Codeunit5763.txt:573
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CounterSourceDocOK > 0) = True
    - Unresolved incoming values: CounterSourceDocOK, CounterSourceDocTotal
  - Incoming path 2: IF (CounterSourceDocOK > 0) = False
    - Unresolved incoming values: CounterSourceDocOK, CounterSourceDocTotal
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
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 112 — Sales Invoice Header | READ | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 1 | 0 |
| Table 14 — Location | READ | 4 | 1 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 337 — Reservation Entry | READ | 7 | 0 |
| Table 36 — Sales Header | READ | 2 | 0 |
| Table 37 — Sales Line | READ | 4 | 0 |
| Table 38 — Purchase Header | READ | 1 | 0 |
| Table 39 — Purchase Line | READ | 4 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 4 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 1 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 0 |
| Table 5772 — Registered Whse. Activity Hdr. | READ | 3 | 1 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 4 | 0 |
| Table 5990 — Service Shipment Header | READ | 1 | 0 |
| Table 5992 — Service Invoice Header | READ | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 8 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 16 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 7 | 1 |
| Table 7322 — Posted Whse. Shipment Header | READ | 1 | 0 |
| Table 77 — Report Selections | READ | 3 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 37 — Sales Line | REF | 4 | 0 |
| Table 39 — Purchase Line | REF | 4 | 0 |
| Table 5741 — Transfer Line | REF | 4 | 0 |
| Table 5902 — Service Line | REF | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | SOURCE | 2 | 0 |
| Table 36 — Sales Header | VALIDATE | 2 | 1 |
| Table 37 — Sales Line | VALIDATE | 7 | 0 |
| Table 38 — Purchase Header | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 7 | 0 |
| Table 5740 — Transfer Header | VALIDATE | 1 | 0 |
| Table 5741 — Transfer Line | VALIDATE | 3 | 0 |
| Table 5900 — Service Header | VALIDATE | 1 | 0 |
| Table 5902 — Service Line | VALIDATE | 6 | 0 |
| Table 7321 — Warehouse Shipment Line | VALIDATE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 1 | 0 |
| Table 14 — Location | VAR | 2 | 1 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 2 | 0 |
| Table 337 — Reservation Entry | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 2 | 0 |
| Table 37 — Sales Line | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 2 | 0 |
| Table 5772 — Registered Whse. Activity Hdr. | VAR | 1 | 1 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 5990 — Service Shipment Header | VAR | 1 | 0 |
| Table 5992 — Service Invoice Header | VAR | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 6 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 18 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 2 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 3 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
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

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5764.CheckPickIsFinished | ADDED | Codeunit 5764.Code | MODIFIED_STANDARD |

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

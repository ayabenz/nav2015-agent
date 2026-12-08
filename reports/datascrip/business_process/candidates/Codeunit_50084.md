# NAV Business Process: Codeunit 50084

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50084`
- Maximum call depth: `2`
- Procedures discovered: `2`
- CALL edges: `2`
- Procedures with condition analysis: `2`
- Table metadata loaded: `6`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 2 |
| Call edges | 2 |
| Tables referenced | 6 |
| Unresolved call targets | 0 |
| Table usage READ | 9 |
| Table usage SOURCE | 1 |
| Table usage VAR | 6 |
| Source effect exit | 3 |
| Source effect object_run | 4 |
| Source effect record_filter | 2 |
| Source effect record_lookup | 1 |
| Source effect record_validation | 1 |

## 3. Procedure call paths

### Codeunit 50084.Code

- Depth: 0
- Call path: Codeunit 50084.Code
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |
| Table 112 | READ | 2 |
| Table 114 | READ | 2 |
| Table 6660 | READ | 1 |

**Source-level effects by branch**

- **exit** — CASE ("Document Type") = "Document Type"::Order → IF (Selection = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50084.txt:57` — `EXIT;`
- **exit** — CASE ("Document Type") = "Document Type"::"Return Order" → IF (Selection = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50084.txt:72` — `EXIT;`
- **exit** — CASE ("Document Type") ELSE → IF (NOT
                 CONFIRM(
                   Text001,FALSE,
                   "Document Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50084.txt:81` — `EXIT;`

---

### Codeunit 50084.PrintReport

- Depth: 0
- Call path: Codeunit 50084.PrintReport
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50084.txt:139` — `ReportSelection.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50084.txt:140` — `ReportSelection.SETRANGE(Usage,ReportUsage);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50084.txt:141` — `ReportSelection.FIND('-');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50084.txt:142-143` — `REPEAT
        ReportSelection.TESTFIELD("Report ID");`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50084.txt:146` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,SalesInvHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Cr.Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50084.txt:148` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,SalesCrMemoHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"SM.Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50084.txt:150` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,SalesShptHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"SM.Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50084.txt:152` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,ReturnRcptHeader);`

---

## 4. Condition-to-data lineage

### Codeunit 50084.Code

CASE condition: "Document Type"
- Source: Codeunit50084.txt:45
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Selection = 0
- Source: Codeunit50084.txt:56
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order)
    - Selection := STRMENU(Text000,1) (source line 55)
      - Upstream Text000 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Selection = 0
- Source: Codeunit50084.txt:71
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::"Return Order")
    - Selection := STRMENU(Text002,1) (source line 70)
      - Upstream Text002 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CONFIRM(                    Text001,FALSE,                    "Document Type")
- Source: Codeunit50084.txt:76
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" unmatched
    - Unresolved incoming values: Text001
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Document Type"
- Source: Codeunit50084.txt:86
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ship
- Source: Codeunit50084.txt:89
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" unmatched -> IF (NOT                  CONFIRM(                    Text001,FALSE,                    "Document Type")) = False -> CASE "Document Type" IN ("Document Type"::Order)
    - Unresolved incoming values: Ship
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit50084.txt:94
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" unmatched -> IF (NOT                  CONFIRM(                    Text001,FALSE,                    "Document Type")) = False -> CASE "Document Type" IN ("Document Type"::Order) -> IF (Ship) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: CASE "Document Type" unmatched -> IF (NOT                  CONFIRM(                    Text001,FALSE,                    "Document Type")) = False -> CASE "Document Type" IN ("Document Type"::Order) -> IF (Ship) = False
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Last Posting No." = ''
- Source: Codeunit50084.txt:102
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" unmatched -> IF (NOT                  CONFIRM(                    Text001,FALSE,                    "Document Type")) = False -> CASE "Document Type" IN ("Document Type"::Invoice)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Receive
- Source: Codeunit50084.txt:111
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" unmatched -> IF (NOT                  CONFIRM(                    Text001,FALSE,                    "Document Type")) = False -> CASE "Document Type" IN ("Document Type"::"Return Order")
    - Unresolved incoming values: Receive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit50084.txt:116
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" unmatched -> IF (NOT                  CONFIRM(                    Text001,FALSE,                    "Document Type")) = False -> CASE "Document Type" IN ("Document Type"::"Return Order") -> IF (Receive) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: CASE "Document Type" unmatched -> IF (NOT                  CONFIRM(                    Text001,FALSE,                    "Document Type")) = False -> CASE "Document Type" IN ("Document Type"::"Return Order") -> IF (Receive) = False
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Last Posting No." = ''
- Source: Codeunit50084.txt:124
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" unmatched -> IF (NOT                  CONFIRM(                    Text001,FALSE,                    "Document Type")) = False -> CASE "Document Type" IN ("Document Type"::"Credit Memo")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50084.PrintReport

CASE condition: ReportUsage
- Source: Codeunit50084.txt:144
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 1 | 1 |
| Table 112 — Sales Invoice Header | READ | 2 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 2 | 1 |
| Table 6660 — Return Receipt Header | READ | 1 | 1 |
| Table 77 — Report Selections | READ | 3 | 1 |
| Table 36 — Sales Header | SOURCE | 1 | 1 |
| Table 110 — Sales Shipment Header | VAR | 1 | 1 |
| Table 112 — Sales Invoice Header | VAR | 1 | 1 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 1 | 1 |
| Table 6660 — Return Receipt Header | VAR | 1 | 1 |
| Table 77 — Report Selections | VAR | 1 | 1 |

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

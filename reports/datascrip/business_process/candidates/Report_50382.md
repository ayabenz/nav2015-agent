# NAV Business Process: Report 50382

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50382`
- Maximum call depth: `2`
- Procedures discovered: `4`
- CALL edges: `3`
- Procedures with condition analysis: `4`
- Table metadata loaded: `3`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 4 |
| Call edges | 3 |
| Tables referenced | 5 |
| Unresolved call targets | 0 |
| Table usage READ | 43 |
| Table usage RELATION | 1 |
| Table usage SOURCE | 1 |
| Table usage VAR | 3 |
| Source effect exit | 12 |
| Source effect record_filter | 6 |

## 3. Procedure call paths

### Report 50382.FilterAnalysisView

- Depth: 0
- Call path: Report 50382.FilterAnalysisView
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 365 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50382.txt:510` — `AnalysisView.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50382.txt:511` — `AnalysisView.SETCURRENTKEY("Analysis View Code","Account No.","Subgroup prefix","Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50382.txt:512` — `AnalysisView.SETRANGE(AnalysisView."Analysis View Code", AnalysisViewName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50382.txt:513` — `AnalysisView.SETFILTER(AnalysisView."Account No.",GLAccount.Totaling);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50382.txt:514` — `AnalysisView.SETFILTER(AnalysisView."Dimension 1 Value Code", "Daily Report Sales"."Dept Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50382.txt:515` — `AnalysisView.SETFILTER(AnalysisView."Dimension 4 Value Code", "Daily Report Sales"."Product Group Code");`

---

### Report 50382.FilterAnalysisViewOther

- Depth: 0
- Call path: Report 50382.FilterAnalysisViewOther
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50382.GetAnalysisAmount

- Depth: 0
- Call path: Report 50382.GetAnalysisAmount
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 365 | READ | 2 |

---

### Report 50382.Month2Text

- Depth: 0
- Call path: Report 50382.Month2Text
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Source-level effects by branch**

- **exit** — CASE (intMonth) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50382.txt:535` — `EXIT('January');`
- **exit** — CASE (intMonth) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50382.txt:536` — `EXIT('February');`
- **exit** — CASE (intMonth) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50382.txt:537` — `EXIT('March');`
- **exit** — CASE (intMonth) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50382.txt:538` — `EXIT('April');`
- **exit** — CASE (intMonth) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50382.txt:539` — `EXIT('May');`
- **exit** — CASE (intMonth) = 6 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50382.txt:540` — `EXIT('June');`
- **exit** — CASE (intMonth) = 7 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50382.txt:541` — `EXIT('July');`
- **exit** — CASE (intMonth) = 8 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50382.txt:542` — `EXIT('August');`
- **exit** — CASE (intMonth) = 9 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50382.txt:543` — `EXIT('September');`
- **exit** — CASE (intMonth) = 10 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50382.txt:544` — `EXIT('October');`
- **exit** — CASE (intMonth) = 11 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50382.txt:545` — `EXIT('November');`
- **exit** — CASE (intMonth) = 12 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50382.txt:546` — `EXIT('December');`

---

## 4. Condition-to-data lineage

### Report 50382.GetAnalysisAmount

IF condition: AnalysisView.FINDFIRST
- Source: Report50382.txt:497
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50382.Month2Text

CASE condition: intMonth
- Source: Report50382.txt:534
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 15 — G/L Account | READ | 14 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 1 |
| Table 365 — Analysis View Entry | READ | 28 | 1 |
| Table 363 — Analysis View | RELATION | 1 | 1 |
| Table 50066 — Daily Report Sales | SOURCE | 1 | 1 |
| Table 15 — G/L Account | VAR | 1 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 1 |
| Table 365 — Analysis View Entry | VAR | 1 | 1 |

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

# NAV Business Process: Report 50094

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50094`
- Maximum call depth: `5`
- Procedures discovered: `6`
- CALL edges: `5`
- Procedures with condition analysis: `6`
- Table metadata loaded: `15`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 6 |
| Call edges | 5 |
| Tables referenced | 14 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 1 |
| Table usage INSERT | 6 |
| Table usage READ | 148 |
| Table usage RELATION | 1 |
| Table usage SOURCE | 1 |
| Table usage VAR | 13 |
| Table usage WRITE | 7 |
| Source effect exit | 16 |
| Source effect record_filter | 18 |
| Source effect record_lookup | 2 |
| Source effect record_validation | 1 |

## 3. Procedure call paths

### Report 50094.FilterAnalysisView

- Depth: 0
- Call path: Report 50094.FilterAnalysisView
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 365 | READ | 12 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50094.txt:789` — `AnalysisView.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50094.txt:790` — `AnalysisView.SETCURRENTKEY("Analysis View Code","Account No.","Subgroup prefix","Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50094.txt:791` — `AnalysisView.SETRANGE(AnalysisView."Analysis View Code",AnalysisViewName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50094.txt:792` — `AnalysisView.SETFILTER(AnalysisView."Account No.",GLAccount.Totaling);`
- **record_filter** — IF ("Dimension Value".Code = '103-A') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:795` — `AnalysisView.SETFILTER(AnalysisView."Dimension 4 Value Code", '103*&<>103-2*')`
- **record_filter** — IF ("Dimension Value".Code = '103-A') ELSE → IF ("Dimension Value".Code = '103-B') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:797` — `AnalysisView.SETFILTER(AnalysisView."Dimension 4 Value Code", '103-2*')`
- **record_filter** — IF ("Dimension Value".Code = '103-A') ELSE → IF ("Dimension Value".Code = '103-B') ELSE → IF ("Dimension Value".Code = '104-A') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:800` — `AnalysisView.SETFILTER(AnalysisView."Dimension 4 Value Code", '104*')`
- **record_filter** — IF ("Dimension Value".Code = '103-A') ELSE → IF ("Dimension Value".Code = '103-B') ELSE → IF ("Dimension Value".Code = '104-A') ELSE → IF ("Dimension Value".Code = '105-A') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:802` — `AnalysisView.SETFILTER(AnalysisView."Dimension 4 Value Code", '105-02*|105-04*|105-05*|105-4*|105-07*|105-09*|105-00*')`
- **record_filter** — IF ("Dimension Value".Code = '103-A') ELSE → IF ("Dimension Value".Code = '103-B') ELSE → IF ("Dimension Value".Code = '104-A') ELSE → IF ("Dimension Value".Code = '105-A') ELSE → IF ("Dimension Value".Code = '105-B') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:804` — `AnalysisView.SETFILTER(AnalysisView."Dimension 4 Value Code", '105-01*|105-03*|105-08*')`
- **record_filter** — IF ("Dimension Value".Code = '103-A') ELSE → IF ("Dimension Value".Code = '103-B') ELSE → IF ("Dimension Value".Code = '104-A') ELSE → IF ("Dimension Value".Code = '105-A') ELSE → IF ("Dimension Value".Code = '105-B') ELSE → IF (("Dimension Value".Code <> '118-A') AND ("Dimension Value".Code <> '118-B')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:806` — `AnalysisView.SETFILTER(AnalysisView."Dimension 4 Value Code", "Dimension Value".Code+'*&<>777')`
- **record_filter** — IF ("Dimension Value".Code = '103-A') ELSE → IF ("Dimension Value".Code = '103-B') ELSE → IF ("Dimension Value".Code = '104-A') ELSE → IF ("Dimension Value".Code = '105-A') ELSE → IF ("Dimension Value".Code = '105-B') ELSE → IF (("Dimension Value".Code <> '118-A') AND ("Dimension Value".Code <> '118-B')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:809` — `AnalysisView.SETFILTER(AnalysisView."Dimension 4 Value Code","Dimension Value".Code+'*&<>777');`
- **record_filter** — IF ("Dimension Value".Code = '103-A') ELSE → IF ("Dimension Value".Code = '103-B') ELSE → IF ("Dimension Value".Code = '104-A') ELSE → IF ("Dimension Value".Code = '105-A') ELSE → IF ("Dimension Value".Code = '105-B') ELSE → IF (("Dimension Value".Code <> '118-A') AND ("Dimension Value".Code <> '118-B')) ELSE → IF ("Dimension Value".Code = '118-A') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:811-812` — `AnalysisView.SETFILTER(AnalysisView."Dimension 3 Value Code",
             '118-10101..118-10808|118-12101..118-17100|118-90000..118-90200');`
- **record_filter** — IF ("Dimension Value".Code = '103-A') ELSE → IF ("Dimension Value".Code = '103-B') ELSE → IF ("Dimension Value".Code = '104-A') ELSE → IF ("Dimension Value".Code = '105-A') ELSE → IF ("Dimension Value".Code = '105-B') ELSE → IF (("Dimension Value".Code <> '118-A') AND ("Dimension Value".Code <> '118-B')) ELSE → IF ("Dimension Value".Code = '118-B') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:814` — `AnalysisView.SETFILTER(AnalysisView."Dimension 3 Value Code",'118-20000..118-89999|118-10901');`

---

### Report 50094.FilterAnalysisViewOther

- Depth: 0
- Call path: Report 50094.FilterAnalysisViewOther
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50094.GetAnalysisAmount

- Depth: 0
- Call path: Report 50094.GetAnalysisAmount
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 365 | READ | 2 |

---

### Report 50094.Month2Text

- Depth: 0
- Call path: Report 50094.Month2Text
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Source-level effects by branch**

- **exit** — CASE (intMonth) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:839` — `EXIT('January');`
- **exit** — CASE (intMonth) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:840` — `EXIT('February');`
- **exit** — CASE (intMonth) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:841` — `EXIT('March');`
- **exit** — CASE (intMonth) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:842` — `EXIT('April');`
- **exit** — CASE (intMonth) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:843` — `EXIT('May');`
- **exit** — CASE (intMonth) = 6 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:844` — `EXIT('June');`
- **exit** — CASE (intMonth) = 7 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:845` — `EXIT('July');`
- **exit** — CASE (intMonth) = 8 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:846` — `EXIT('August');`
- **exit** — CASE (intMonth) = 9 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:847` — `EXIT('September');`
- **exit** — CASE (intMonth) = 10 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:848` — `EXIT('October');`
- **exit** — CASE (intMonth) = 11 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:849` — `EXIT('November');`
- **exit** — CASE (intMonth) = 12 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50094.txt:850` — `EXIT('December');`

---

### Codeunit 50020.FirstWorkingDay

- Depth: 1
- Call path: Report 50094 → Codeunit 50020.FirstWorkingDay
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50020.txt:32` — `CompInfo.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50020.txt:33` — `CompInfo.TESTFIELD("Base Calendar Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50020.txt:37` — `GDate.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50020.txt:38` — `GDate.SETRANGE("Period Type",GDate."Period Type"::Date);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50020.txt:39` — `GDate.SETRANGE("Period Start",StartDate,EndDate);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50020.txt:40` — `GDate.FIND('-');`
- **exit** — IF (NOT LHoliday) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50020.txt:45` — `EXIT(GDate."Period Start");`

---

### Codeunit 7600.CheckDateStatus

- Depth: 2
- Call path: Report 50094 → Codeunit 50020.FirstWorkingDay → Codeunit 7600.CheckDateStatus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7601 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:86` — `BaseCalChange.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:87` — `BaseCalChange.SETRANGE("Base Calendar Code",CalendarCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:94` — `EXIT(BaseCalChange.Nonworking);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:99` — `EXIT(BaseCalChange.Nonworking);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:106` — `EXIT(BaseCalChange.Nonworking);`

---

## 4. Condition-to-data lineage

### Report 50094.FilterAnalysisView

IF condition: "Dimension Value".Code = '103-A'
- Source: Report50094.txt:794
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Dimension Value".Code = '103-B'
- Source: Report50094.txt:796
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Dimension Value".Code = '103-A') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Dimension Value".Code = '104-A'
- Source: Report50094.txt:799
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Dimension Value".Code = '103-A') = False -> IF ("Dimension Value".Code = '103-B') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Dimension Value".Code = '105-A'
- Source: Report50094.txt:801
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Dimension Value".Code = '103-A') = False -> IF ("Dimension Value".Code = '103-B') = False -> IF ("Dimension Value".Code = '104-A') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Dimension Value".Code = '105-B'
- Source: Report50094.txt:803
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Dimension Value".Code = '103-A') = False -> IF ("Dimension Value".Code = '103-B') = False -> IF ("Dimension Value".Code = '104-A') = False -> IF ("Dimension Value".Code = '105-A') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Dimension Value".Code <> '118-A') AND ("Dimension Value".Code <> '118-B')
- Source: Report50094.txt:805
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Dimension Value".Code = '103-A') = False -> IF ("Dimension Value".Code = '103-B') = False -> IF ("Dimension Value".Code = '104-A') = False -> IF ("Dimension Value".Code = '105-A') = False -> IF ("Dimension Value".Code = '105-B') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Dimension Value".Code = '118-A'
- Source: Report50094.txt:810
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Dimension Value".Code = '103-A') = False -> IF ("Dimension Value".Code = '103-B') = False -> IF ("Dimension Value".Code = '104-A') = False -> IF ("Dimension Value".Code = '105-A') = False -> IF ("Dimension Value".Code = '105-B') = False -> IF (("Dimension Value".Code <> '118-A') AND ("Dimension Value".Code <> '118-B')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Dimension Value".Code = '118-B'
- Source: Report50094.txt:813
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Dimension Value".Code = '103-B') = False -> IF ("Dimension Value".Code = '104-A') = False -> IF ("Dimension Value".Code = '105-A') = False -> IF ("Dimension Value".Code = '105-B') = False -> IF (("Dimension Value".Code <> '118-A') AND ("Dimension Value".Code <> '118-B')) = False -> IF ("Dimension Value".Code = '118-A') = True
  - Incoming path 2: IF ("Dimension Value".Code = '103-B') = False -> IF ("Dimension Value".Code = '104-A') = False -> IF ("Dimension Value".Code = '105-A') = False -> IF ("Dimension Value".Code = '105-B') = False -> IF (("Dimension Value".Code <> '118-A') AND ("Dimension Value".Code <> '118-B')) = False -> IF ("Dimension Value".Code = '118-A') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50094.FilterAnalysisViewOther

IF condition: Prefix = 'SCH'
- Source: Report50094.txt:826
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Prefix
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Prefix = '777'
- Source: Report50094.txt:828
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Prefix = 'SCH') = False
    - Unresolved incoming values: Prefix
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50094.GetAnalysisAmount

IF condition: AnalysisView.FIND('-')
- Source: Report50094.txt:778
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50094.Month2Text

CASE condition: intMonth
- Source: Report50094.txt:838
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50020.FirstWorkingDay

IF condition: NOT LHoliday
- Source: Codeunit50020.txt:43
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LHoliday
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7600.CheckDateStatus

IF condition: BaseCalChange.FINDSET
- Source: Codeunit7600.txt:88
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BaseCalChange.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 7604 — Where Used Base Calendar | DELETEALL | 1 | 0 |
| Table 7604 — Where Used Base Calendar | INSERT | 6 | 0 |
| Table 14 — Location | READ | 4 | 0 |
| Table 15 — G/L Account | READ | 28 | 1 |
| Table 18 — Customer | READ | 4 | 0 |
| Table 23 — Vendor | READ | 4 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 1 |
| Table 365 — Analysis View Entry | READ | 75 | 1 |
| Table 5790 — Shipping Agent Services | READ | 4 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 2 | 0 |
| Table 7601 — Base Calendar Change | READ | 6 | 0 |
| Table 7602 — Customized Calendar Change | READ | 11 | 0 |
| Table 79 — Company Information | READ | 9 | 1 |
| Table 363 — Analysis View | RELATION | 1 | 1 |
| Table 349 — Dimension Value | SOURCE | 1 | 1 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 1 | 1 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 1 |
| Table 365 — Analysis View Entry | VAR | 1 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 7601 — Base Calendar Change | VAR | 1 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 7604 — Where Used Base Calendar | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 2 | 1 |
| Table 7604 — Where Used Base Calendar | WRITE | 7 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 50020.FirstWorkingDay | CUSTOM | Codeunit 7600.CheckDateStatus | STANDARD_UNCHANGED |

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

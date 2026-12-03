# NAV Business Process: Report 50347

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50347`
- Maximum call depth: `2`
- Procedures discovered: `6`
- CALL edges: `9`
- Procedures with condition analysis: `6`
- Table metadata loaded: `16`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 6 |
| Call edges | 9 |
| Tables referenced | 19 |
| Unresolved call targets | 0 |
| Table usage READ | 98 |
| Table usage RELATION | 1 |
| Table usage SOURCE | 4 |
| Table usage VAR | 16 |
| Table usage WRITE | 7 |
| Source effect exit | 19 |
| Source effect record_filter | 14 |
| Source effect record_lookup | 8 |
| Source effect record_validation | 4 |

## 3. Procedure call paths

### Report 50347.Month2Text

- Depth: 0
- Call path: Report 50347.Month2Text
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Source-level effects by branch**

- **exit** — CASE (intMonth) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2439354` — `EXIT('January');`
- **exit** — CASE (intMonth) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2439355` — `EXIT('February');`
- **exit** — CASE (intMonth) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2439356` — `EXIT('March');`
- **exit** — CASE (intMonth) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2439357` — `EXIT('April');`
- **exit** — CASE (intMonth) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2439358` — `EXIT('May');`
- **exit** — CASE (intMonth) = 6 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2439359` — `EXIT('June');`
- **exit** — CASE (intMonth) = 7 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2439360` — `EXIT('July');`
- **exit** — CASE (intMonth) = 8 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2439361` — `EXIT('August');`
- **exit** — CASE (intMonth) = 9 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2439362` — `EXIT('September');`
- **exit** — CASE (intMonth) = 10 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2439363` — `EXIT('October');`
- **exit** — CASE (intMonth) = 11 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2439364` — `EXIT('November');`
- **exit** — CASE (intMonth) = 12 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2439365` — `EXIT('December');`

---

### Codeunit 50020.FirstWorkingDay

- Depth: 1
- Call path: Report 50347 → Codeunit 50020.FirstWorkingDay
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
  - Evidence: `AllObjects.txt:2978177` — `CompInfo.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978178` — `CompInfo.TESTFIELD("Base Calendar Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978182` — `GDate.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978183` — `GDate.SETRANGE("Period Type",GDate."Period Type"::Date);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978184` — `GDate.SETRANGE("Period Start",StartDate,EndDate);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978185` — `GDate.FIND('-');`
- **exit** — IF (NOT LHoliday) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978190` — `EXIT(GDate."Period Start");`

---

### Codeunit 50020.GetNumOfWorkingDay

- Depth: 1
- Call path: Report 50347 → Codeunit 50020.GetNumOfWorkingDay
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
  - Evidence: `AllObjects.txt:2978201` — `CompInfo.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978202` — `CompInfo.TESTFIELD("Base Calendar Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978206` — `GDate.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978207` — `GDate.SETRANGE("Period Type",GDate."Period Type"::Date);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978208` — `GDate.SETRANGE("Period Start",StartDate,EndDate);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978209` — `GDate.FIND('-');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978215` — `EXIT(NumOfWorkingDay);`

---

### Codeunit 50020.GetNumOfWorkingDay2

- Depth: 1
- Call path: Report 50347 → Codeunit 50020.GetNumOfWorkingDay2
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
  - Evidence: `AllObjects.txt:2978223` — `CompInfo.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978224` — `CompInfo.TESTFIELD("Base Calendar Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978226` — `GDate.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978227` — `GDate.SETRANGE("Period Type",GDate."Period Type"::Date);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978228` — `GDate.SETRANGE("Period Start",Date1,Date2);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978229` — `GDate.FIND('-');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978235` — `EXIT(NumOfWorkingDay);`

---

### Codeunit 50020.GetNumOfWorkingDay3

- Depth: 1
- Call path: Report 50347 → Codeunit 50020.GetNumOfWorkingDay3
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
  - Evidence: `AllObjects.txt:2978244` — `CompInfo.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978245` — `CompInfo.TESTFIELD("Base Calendar Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978249` — `GDate.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978250` — `GDate.SETRANGE("Period Type",GDate."Period Type"::Date);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978251` — `GDate.SETRANGE("Period Start",StartDate,EndDate);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978252` — `GDate.FIND('-');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978259` — `EXIT(NumOfWorkingDay);`

---

### Codeunit 7600.CheckDateStatus

- Depth: 2
- Call path: Report 50347 → Codeunit 50020.FirstWorkingDay → Codeunit 7600.CheckDateStatus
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
  - Evidence: `AllObjects.txt:2961291` — `BaseCalChange.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961292` — `BaseCalChange.SETRANGE("Base Calendar Code",CalendarCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961299` — `EXIT(BaseCalChange.Nonworking);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961304` — `EXIT(BaseCalChange.Nonworking);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961311` — `EXIT(BaseCalChange.Nonworking);`

---

## 4. Condition-to-data lineage

### Report 50347.Month2Text

CASE condition: intMonth
- Source: AllObjects.txt:2439353
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50020.FirstWorkingDay

IF condition: NOT LHoliday
- Source: AllObjects.txt:2978188
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LHoliday
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50020.GetNumOfWorkingDay

IF condition: NOT LHoliday
- Source: AllObjects.txt:2978212
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LHoliday
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50020.GetNumOfWorkingDay2

IF condition: NOT LHoliday
- Source: AllObjects.txt:2978232
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LHoliday
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50020.GetNumOfWorkingDay3

IF condition: NOT LHoliday
- Source: AllObjects.txt:2978255
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LHoliday
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7600.CheckDateStatus

IF condition: BaseCalChange.FINDSET
- Source: AllObjects.txt:2961293
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BaseCalChange.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 14 — Location | READ | 4 | 0 |
| Table 15 — G/L Account | READ | 13 | 1 |
| Table 17 — G/L Entry | READ | 15 | 1 |
| Table 18 — Customer | READ | 4 | 0 |
| Table 23 — Vendor | READ | 4 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 1 |
| Table 365 — Analysis View Entry | READ | 20 | 1 |
| Table 5790 — Shipping Agent Services | READ | 4 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 2 | 0 |
| Table 7601 — Base Calendar Change | READ | 6 | 0 |
| Table 7602 — Customized Calendar Change | READ | 11 | 0 |
| Table 79 — Company Information | READ | 9 | 1 |
| Table 96 — G/L Budget Entry | READ | 5 | 1 |
| Table 363 — Analysis View | RELATION | 1 | 1 |
| Table 17 — G/L Entry | SOURCE | 1 | 1 |
| Table 349 — Dimension Value | SOURCE | 1 | 1 |
| Table 480 — Dimension Set Entry | SOURCE | 1 | 1 |
| Table 50005 — Daily Report Sales Row | SOURCE | 1 | 1 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 1 | 1 |
| Table 17 — G/L Entry | VAR | 1 | 1 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 1 |
| Table 365 — Analysis View Entry | VAR | 1 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5909 — Service Shipment Buffer | VAR | 1 | 1 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 7601 — Base Calendar Change | VAR | 1 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 7604 — Where Used Base Calendar | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 2 | 1 |
| Table 96 — G/L Budget Entry | VAR | 1 | 1 |
| Table 7604 — Where Used Base Calendar | WRITE | 7 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 50020.FirstWorkingDay | CUSTOM | Codeunit 7600.CheckDateStatus | STANDARD_UNCHANGED |
| Codeunit 50020.GetNumOfWorkingDay | CUSTOM | Codeunit 7600.CheckDateStatus | STANDARD_UNCHANGED |
| Codeunit 50020.GetNumOfWorkingDay2 | CUSTOM | Codeunit 7600.CheckDateStatus | STANDARD_UNCHANGED |
| Codeunit 50020.GetNumOfWorkingDay3 | CUSTOM | Codeunit 7600.CheckDateStatus | STANDARD_UNCHANGED |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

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

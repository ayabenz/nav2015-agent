# NAV Business Process: Page 1

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 1`
- Maximum call depth: `5`
- Procedures discovered: `8`
- CALL edges: `10`
- Procedures with condition analysis: `8`
- Table metadata loaded: `20`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 8 |
| Call edges | 10 |
| Tables referenced | 20 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 3 |
| Table usage INSERT | 8 |
| Table usage READ | 51 |
| Table usage REF | 24 |
| Table usage SOURCE | 1 |
| Table usage VAR | 25 |
| Table usage WRITE | 11 |
| Source effect exit | 4 |
| Source effect object_run | 1 |
| Source effect record_filter | 5 |
| Source effect record_write | 2 |

## 3. Procedure call paths

### Page 1.SetShowMandatoryConditions

- Depth: 0
- Call path: Page 1.SetShowMandatoryConditions
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 1.SystemIndicatorOnAfterValidate

- Depth: 0
- Call path: Page 1.SystemIndicatorOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 1.SystemIndicatorTextOnAfterVali

- Depth: 0
- Call path: Page 1.SystemIndicatorTextOnAfterVali
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 1.UpdateSystemIndicator

- Depth: 0
- Call path: Page 1.UpdateSystemIndicator
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7600.CustomizedCalendarExistText

- Depth: 1
- Call path: Page 1 → Codeunit 7600.CustomizedCalendarExistText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CustomizedChangesExist(SourceType,SourceCode,AdditionalSourceCode,BaseCalendarCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:308` — `EXIT(Text001);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:309` — `EXIT(Text002);`

---

### Codeunit 7600.ShowCustomizedCalendar

- Depth: 1
- Call path: Page 1 → Codeunit 7600.ShowCustomizedCalendar
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:40` — `TempCustomizedCalEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:46` — `TempCustomizedCalEntry.INSERT;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:47` — `PAGE.RUN(PAGE::"Customized Calendar Entries",TempCustomizedCalEntry);`

---

### Codeunit 802.TestSetup

- Depth: 1
- Call path: Page 1 → Codeunit 802.TestSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 800 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit802.txt:331` — `EXIT(NOT OnlineMapSetup.ISEMPTY);`

---

### Codeunit 7600.CustomizedChangesExist

- Depth: 2
- Call path: Page 1 → Codeunit 7600.CustomizedCalendarExistText → Codeunit 7600.CustomizedChangesExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7602 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:296` — `CustCalChange.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:297` — `CustCalChange.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:298` — `CustCalChange.SETRANGE("Source Code",SourceCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:299` — `CustCalChange.SETRANGE("Additional Source Code",AdditionalSourceCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:300` — `CustCalChange.SETRANGE("Base Calendar Code",BaseCalendarCode);`
- **exit** — IF (CustCalChange.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:302` — `EXIT(TRUE);`

---

## 4. Condition-to-data lineage

### Codeunit 7600.CustomizedCalendarExistText

IF condition: CustomizedChangesExist(SourceType,SourceCode,AdditionalSourceCode,BaseCalendarCode)
- Source: Codeunit7600.txt:307
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, SourceCode, AdditionalSourceCode, BaseCalendarCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7600.CustomizedChangesExist

IF condition: CustCalChange.FINDFIRST
- Source: Codeunit7600.txt:301
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CustCalChange.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 7604 — Where Used Base Calendar | DELETEALL | 1 | 0 |
| Table 800 — Online Map Setup | DELETEALL | 1 | 0 |
| Table 801 — Online Map Parameter Setup | DELETEALL | 1 | 0 |
| Table 7604 — Where Used Base Calendar | INSERT | 6 | 0 |
| Table 800 — Online Map Setup | INSERT | 1 | 0 |
| Table 801 — Online Map Parameter Setup | INSERT | 1 | 0 |
| Table 14 — Location | READ | 4 | 0 |
| Table 18 — Customer | READ | 4 | 0 |
| Table 23 — Vendor | READ | 4 | 0 |
| Table 5790 — Shipping Agent Services | READ | 4 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 2 | 0 |
| Table 7601 — Base Calendar Change | READ | 6 | 0 |
| Table 7602 — Customized Calendar Change | READ | 11 | 0 |
| Table 79 — Company Information | READ | 7 | 0 |
| Table 800 — Online Map Setup | READ | 6 | 0 |
| Table 801 — Online Map Parameter Setup | READ | 2 | 0 |
| Table 9 — Country/Region | READ | 1 | 0 |
| Table 14 — Location | REF | 2 | 0 |
| Table 156 — Resource | REF | 2 | 0 |
| Table 167 — Job | REF | 2 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 222 — Ship-to Address | REF | 2 | 0 |
| Table 224 — Order Address | REF | 2 | 0 |
| Table 23 — Vendor | REF | 2 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 5050 — Contact | REF | 2 | 0 |
| Table 5200 — Employee | REF | 2 | 0 |
| Table 79 — Company Information | REF | 4 | 0 |
| Table 79 — Company Information | SOURCE | 1 | 0 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 7601 — Base Calendar Change | VAR | 1 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 2 | 0 |
| Table 7603 — Customized Calendar Entry | VAR | 1 | 0 |
| Table 7604 — Where Used Base Calendar | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 3 | 0 |
| Table 800 — Online Map Setup | VAR | 7 | 0 |
| Table 801 — Online Map Parameter Setup | VAR | 4 | 0 |
| Table 9 — Country/Region | VAR | 1 | 0 |
| Table 7604 — Where Used Base Calendar | WRITE | 7 | 0 |
| Table 800 — Online Map Setup | WRITE | 2 | 0 |
| Table 801 — Online Map Parameter Setup | WRITE | 2 | 0 |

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

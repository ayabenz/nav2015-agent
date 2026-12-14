# NAV Business Process: Report 50271

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50271`
- Maximum call depth: `5`
- Procedures discovered: `11`
- CALL edges: `15`
- Procedures with condition analysis: `11`
- Table metadata loaded: `22`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 11 |
| Call edges | 15 |
| Tables referenced | 22 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 1 |
| Table usage INSERT | 2 |
| Table usage MODIFY | 1 |
| Table usage READ | 64 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 1 |
| Table usage VAR | 66 |
| Table usage WRITE | 5 |
| Source effect exit | 13 |
| Source effect record_filter | 11 |
| Source effect record_lookup | 2 |

## 3. Procedure call paths

### Report 50271.CalcNeed

- Depth: 0
- Call path: Report 50271.CalcNeed
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50271.GetQtyItemJournal

- Depth: 0
- Call path: Report 50271.GetQtyItemJournal
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | READ | 10 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50271.txt:413` — `tmpIJL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50271.txt:414` — `tmpIJL.SETCURRENTKEY("Journal Template Name","Entry Type","Quantity (Base)","Item No.","Location Code");`
- **record_filter** — IF (cuUSM.GetUserKpcStatus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50271.txt:422` — `tmpIJL.SETFILTER("Location Code", cuUSM.SetLocationFilterUserKpc);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50271.txt:426` — `tmpIJL.SETFILTER("Journal Template Name",'<>%1', 'PHYS. INVE');`
- **record_filter** — IF (PMinusValue) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50271.txt:428` — `tmpIJL.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — IF (PMinusValue) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50271.txt:430` — `tmpIJL.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50271.txt:431` — `tmpIJL.SETFILTER("Entry Type", '=%1', tmpIJL."Entry Type"::"Negative Adjmt.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50271.txt:432` — `tmpIJL.SETFILTER("Item No.", PItemNo);`
- **record_filter** — IF (PLocationCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50271.txt:434` — `tmpIJL.SETFILTER("Location Code", PLocationCode)`
- **record_filter** — IF (PLocationCode <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50271.txt:436` — `tmpIJL.SETRANGE("Location Code");`

---

### Report 50271.InitializeRequest

- Depth: 0
- Call path: Report 50271.InitializeRequest
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5700.GetUserKpcStatus

- Depth: 1
- Call path: Report 50271.CalcNeed → Codeunit 5700.GetUserKpcStatus
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((GetSalesFilter = SetRespCtrFilterUserKpc)) THEN → IF ((GetUserKpcZone <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:177` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:179` — `EXIT(FALSE);`

---

### Codeunit 5700.SetLocationFilterUserKpc

- Depth: 1
- Call path: Report 50271.CalcNeed → Codeunit 5700.SetLocationFilterUserKpc
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (GetUserKpcZone='S202') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:203` — `EXIT('DUNEX|BN|BP|KC|MDO|MK|MN|PB|PG|PL|SBY|UP|CCB|CISMKS|JB|JD|RC|MO')`
- **exit** — IF (GetUserKpcZone='S202') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:205` — `EXIT('DUNEX|BN|BP|KC|MDO|MK|MN|PB|PG|PL|SBY|UP|CISMKS|JB|JD|RC|MO');`

---

### Codeunit 5700.SetLocationFilterUserKpcForRpt

- Depth: 1
- Call path: Report 50271 → Codeunit 5700.SetLocationFilterUserKpcForRpt
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (GetUserKpcZone='S202') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:211` — `EXIT('BN|BP|KC|MDO|MK|MN|PB|PG|PL|SBY|UP|CCB|CISMKS|SR*|LKPP|JD|RC|PLG-RC|STR-RC|MO')`
- **exit** — IF (GetUserKpcZone='S202') ELSE → IF (GetUserKpcZone='S207') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:214` — `EXIT('BLI|BN|BP|KC|MDO|MK|MN|PB|PG|PL|SBY|UP|JB|CISMKS|SR*|LKPP|JD|RC|PLG-RC|STR-RC|MO')`
- **exit** — IF (GetUserKpcZone='S202') ELSE → IF (GetUserKpcZone='S207') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:217` — `EXIT('BLI|BN|BP|KC|MDO|MK|MN|PB|PG|PL|SBY|UP|CISMKS|SR*|LKPP|JD|RC|PLG-RC|STR-RC|MO');`

---

### Codeunit 5790.CalcScheduledReceipt

- Depth: 1
- Call path: Report 50271.CalcNeed → Codeunit 5790.CalcScheduledReceipt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:111-120` — `EXIT(
          "Scheduled Receipt (Qty.)" +
          "Planned Order Receipt (Qty.)" +
          "Purch. Req. Receipt (Qty.)" +
          "Qty. on Purch. Order" +
          "Trans. Ord. Receipt (Qty.)" +
          "Qty. in Transit" +
          "Qty. on Assembly Order" +
          "Planning Worksheet (Qty.)" +
          "Qty. on Sales Return");`

---

### Codeunit 5700.GetSalesFilter

- Depth: 2
- Call path: Report 50271.CalcNeed → Codeunit 5700.GetUserKpcStatus → Codeunit 5700.GetSalesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:39` — `EXIT(GetSalesFilter2(USERID));`

---

### Codeunit 5700.GetUserKpcZone

- Depth: 2
- Call path: Report 50271.CalcNeed → Codeunit 5700.GetUserKpcStatus → Codeunit 5700.GetUserKpcZone
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 349 | READ | 2 |
| Table 50022 | READ | 2 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:192` — `tUser.GET(USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:193` — `tKpcZone.SETRANGE(Code, tUser."Area KPC Filter");`
- **exit** — IF (tKpcZone.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:195` — `EXIT(tUser."Area KPC Filter");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:197` — `EXIT('');`

---

### Codeunit 5700.SetRespCtrFilterUserKpc

- Depth: 2
- Call path: Report 50271.CalcNeed → Codeunit 5700.GetUserKpcStatus → Codeunit 5700.SetRespCtrFilterUserKpc
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:184` — `EXIT('KPC DAERAH');`

---

### Codeunit 5700.GetSalesFilter2

- Depth: 3
- Call path: Report 50271.CalcNeed → Codeunit 5700.GetUserKpcStatus → Codeunit 5700.GetSalesFilter → Codeunit 5700.GetSalesFilter2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotSalesUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:55` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:63` — `EXIT(SalesUserRespCenter);`

---

## 4. Condition-to-data lineage

### Report 50271.GetQtyItemJournal

IF condition: cuUSM.GetUserKpcStatus
- Source: Report50271.txt:417
- Table field references:
  - cuUSM.GetUserKpcStatus: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: cuUSM.GetUserKpcStatus
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PMinusValue
- Source: Report50271.txt:427
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (cuUSM.GetUserKpcStatus) = True
    - Unresolved incoming values: PMinusValue
  - Incoming path 2: IF (cuUSM.GetUserKpcStatus) = False
    - Unresolved incoming values: PMinusValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PLocationCode <> ''
- Source: Report50271.txt:433
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (cuUSM.GetUserKpcStatus) = True -> IF (PMinusValue) = True
    - Unresolved incoming values: PLocationCode
  - Incoming path 2: IF (cuUSM.GetUserKpcStatus) = False -> IF (PMinusValue) = True
    - Unresolved incoming values: PLocationCode
  - Incoming path 3: IF (cuUSM.GetUserKpcStatus) = True -> IF (PMinusValue) = False
    - Unresolved incoming values: PLocationCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tmpIJL.CALCSUMS("Quantity (Base)")
- Source: Report50271.txt:437
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (cuUSM.GetUserKpcStatus) = True -> IF (PMinusValue) = True -> IF (PLocationCode <> '') = True
  - Incoming path 2: IF (cuUSM.GetUserKpcStatus) = False -> IF (PMinusValue) = True -> IF (PLocationCode <> '') = True
  - Incoming path 3: IF (cuUSM.GetUserKpcStatus) = True -> IF (PMinusValue) = False -> IF (PLocationCode <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PMinusValue
- Source: Report50271.txt:439
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (cuUSM.GetUserKpcStatus) = True -> IF (PMinusValue) = True -> IF (PLocationCode <> '') = True -> IF (tmpIJL.CALCSUMS("Quantity (Base)")) = True
    - Unresolved incoming values: PMinusValue
  - Incoming path 2: IF (cuUSM.GetUserKpcStatus) = False -> IF (PMinusValue) = True -> IF (PLocationCode <> '') = True -> IF (tmpIJL.CALCSUMS("Quantity (Base)")) = True
    - Unresolved incoming values: PMinusValue
  - Incoming path 3: IF (cuUSM.GetUserKpcStatus) = True -> IF (PMinusValue) = False -> IF (PLocationCode <> '') = True -> IF (tmpIJL.CALCSUMS("Quantity (Base)")) = True
    - Unresolved incoming values: PMinusValue
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetUserKpcStatus

IF condition: (GetSalesFilter = SetRespCtrFilterUserKpc)
- Source: Codeunit5700.txt:175
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GetSalesFilter, SetRespCtrFilterUserKpc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GetUserKpcZone <> '')
- Source: Codeunit5700.txt:176
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GetSalesFilter = SetRespCtrFilterUserKpc)) = True
    - Unresolved incoming values: GetUserKpcZone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.SetLocationFilterUserKpc

IF condition: GetUserKpcZone='S202'
- Source: Codeunit5700.txt:202
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GetUserKpcZone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.SetLocationFilterUserKpcForRpt

IF condition: GetUserKpcZone='S202'
- Source: Codeunit5700.txt:210
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GetUserKpcZone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetUserKpcZone='S207'
- Source: Codeunit5700.txt:213
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GetUserKpcZone='S202') = False
    - Unresolved incoming values: GetUserKpcZone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetUserKpcZone

IF condition: tKpcZone.FINDFIRST
- Source: Codeunit5700.txt:194
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tKpcZone.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetSalesFilter2

IF condition: NOT HasGotSalesUserSetup
- Source: Codeunit5700.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotSalesUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:58
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Sales Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:59
- Table field references:
  - UserSetup -> Table 91 (User Setup).Sales Resp. Ctr. Filter [Field 5700, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Sales Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 390 — Availability at Date | DELETE | 1 | 0 |
| Table 390 — Availability at Date | DELETEALL | 1 | 0 |
| Table 390 — Availability at Date | INSERT | 2 | 0 |
| Table 390 — Availability at Date | MODIFY | 1 | 0 |
| Table 27 — Item | READ | 8 | 0 |
| Table 349 — Dimension Value | READ | 4 | 1 |
| Table 390 — Availability at Date | READ | 23 | 0 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 5714 — Responsibility Center | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 79 — Company Information | READ | 4 | 1 |
| Table 83 — Item Journal Line | READ | 10 | 1 |
| Table 91 — User Setup | READ | 7 | 1 |
| Table 27 — Item | SOURCE | 1 | 1 |
| Table 5700 — Stockkeeping Unit | SOURCE | 1 | 1 |
| Table 37 — Sales Line | VALIDATE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 1 | 0 |
| Table 27 — Item | VAR | 25 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 37 — Sales Line | VAR | 2 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 390 — Availability at Date | VAR | 18 | 0 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 1 | 1 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 901 — Assembly Line | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 3 | 0 |
| Table 99000829 — Planning Component | VAR | 1 | 0 |
| Table 99000880 — Order Promising Line | VAR | 1 | 0 |
| Table 390 — Availability at Date | WRITE | 5 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5700.GetUserKpcStatus | ADDED | Codeunit 5700.GetSalesFilter | MODIFIED_STANDARD |
| Report 50271.CalcNeed | CUSTOM | Codeunit 5700.GetUserKpcStatus | ADDED |
| Report 50271.CalcNeed | CUSTOM | Codeunit 5700.SetLocationFilterUserKpc | ADDED |
| Report 50271.CalcNeed | CUSTOM | Codeunit 5790.CalcScheduledReceipt | STANDARD_UNCHANGED |
| Report 50271.GetQtyItemJournal | CUSTOM | Codeunit 5700.GetUserKpcStatus | ADDED |
| Report 50271.GetQtyItemJournal | CUSTOM | Codeunit 5700.SetLocationFilterUserKpc | ADDED |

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

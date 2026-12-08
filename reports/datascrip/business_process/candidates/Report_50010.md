# NAV Business Process: Report 50010

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50010`
- Maximum call depth: `2`
- Procedures discovered: `9`
- CALL edges: `6`
- Procedures with condition analysis: `9`
- Table metadata loaded: `15`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 9 |
| Call edges | 6 |
| Tables referenced | 17 |
| Unresolved call targets | 0 |
| Table usage READ | 70 |
| Table usage RELATION | 2 |
| Table usage SOURCE | 4 |
| Table usage VAR | 19 |
| Source effect error | 1 |
| Source effect exit | 4 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Report 50010.CalcProfitPct

- Depth: 0
- Call path: Report 50010.CalcProfitPct
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50010.CreateExcelbook

- Depth: 0
- Call path: Report 50010.CreateExcelbook
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50010.txt:911` — `ERROR('');`

---

### Report 50010.GetColumnStr

- Depth: 0
- Call path: Report 50010.GetColumnStr
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ColunmNo <=0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50010.txt:928` — `EXIT(ColumnStr);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50010.txt:935` — `EXIT(ColumnStr);`

---

### Report 50010.InitializeRequest

- Depth: 0
- Call path: Report 50010.InitializeRequest
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50010.MakeExcelDataBody

- Depth: 0
- Call path: Report 50010.MakeExcelDataBody
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5723 | READ | 1 |

---

### Report 50010.MakeExcelDataHeader

- Depth: 0
- Call path: Report 50010.MakeExcelDataHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50010.MakeExcelInfo

- Depth: 0
- Call path: Report 50010.MakeExcelInfo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5700.GetSalesFilter

- Depth: 1
- Call path: Report 50010 → Codeunit 5700.GetSalesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:39` — `EXIT(GetSalesFilter2(USERID));`

---

### Codeunit 5700.GetSalesFilter2

- Depth: 2
- Call path: Report 50010 → Codeunit 5700.GetSalesFilter → Codeunit 5700.GetSalesFilter2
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

### Report 50010.GetColumnStr

IF condition: ColunmNo <=0
- Source: Report50010.txt:927
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ColunmNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DivInt > 1)
- Source: Report50010.txt:932
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ColunmNo <=0) = True
    - DivInt := ColunmNo DIV 26 (source line 931)
      - Depends on ColunmNo assigned ColunmNo + 25 at line 929
  - Incoming path 2: IF (ColunmNo <=0) = False
    - DivInt := ColunmNo DIV 26 (source line 931)
      - Depends on ColunmNo assigned ColunmNo + 25 at line 929
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50010.MakeExcelDataBody

IF condition: recSubGroup.GET(ItemGroupTotBuffer."Item Category Code",ItemGroupTotBuffer."Product Group Code")
- Source: Report50010.txt:893
- Table field references:
  - ItemGroupTotBuffer -> Table 50000 (Item Group Total Buffer).Item Category Code [Field 2, Code10]
  - ItemGroupTotBuffer -> Table 50000 (Item Group Total Buffer).Product Group Code [Field 3, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemGroupTotBuffer."Item Category Code", ItemGroupTotBuffer."Product Group Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50010.MakeExcelDataHeader

IF condition: NOT ShowOnlyProdGroup
- Source: Report50010.txt:862
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShowOnlyProdGroup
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
| Table 112 — Sales Invoice Header | READ | 4 | 1 |
| Table 156 — Resource | READ | 9 | 1 |
| Table 18 — Customer | READ | 2 | 1 |
| Table 27 — Item | READ | 9 | 1 |
| Table 349 — Dimension Value | READ | 4 | 1 |
| Table 480 — Dimension Set Entry | READ | 11 | 1 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 5714 — Responsibility Center | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 3 | 1 |
| Table 5802 — Value Entry | READ | 9 | 1 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 79 — Company Information | READ | 4 | 1 |
| Table 91 — User Setup | READ | 7 | 1 |
| Table 348 — Dimension | RELATION | 1 | 1 |
| Table 349 — Dimension Value | RELATION | 1 | 1 |
| Table 18 — Customer | SOURCE | 1 | 1 |
| Table 203 — Res. Ledger Entry | SOURCE | 1 | 1 |
| Table 21 — Cust. Ledger Entry | SOURCE | 1 | 1 |
| Table 5802 — Value Entry | SOURCE | 1 | 1 |
| Table 112 — Sales Invoice Header | VAR | 1 | 1 |
| Table 156 — Resource | VAR | 2 | 1 |
| Table 18 — Customer | VAR | 1 | 1 |
| Table 27 — Item | VAR | 1 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 480 — Dimension Set Entry | VAR | 1 | 1 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 5714 — Responsibility Center | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 1 |
| Table 5723 — Product Group | VAR | 3 | 1 |
| Table 5802 — Value Entry | VAR | 1 | 1 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 3 | 0 |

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

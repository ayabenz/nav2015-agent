# NAV Business Process: Report 50350

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50350`
- Maximum call depth: `2`
- Procedures discovered: `1`
- CALL edges: `1`
- Procedures with condition analysis: `1`
- Table metadata loaded: `5`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 1 |
| Call edges | 1 |
| Tables referenced | 6 |
| Unresolved call targets | 0 |
| Table usage READ | 10 |
| Table usage SOURCE | 2 |
| Table usage VAR | 5 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Report 50350.GetCust

- Depth: 0
- Call path: Report 50350.GetCust
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT (CustNo = '')) THEN → IF (CustNo <> Cust."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50350.txt:262` — `Cust.GET(CustNo);`

---

## 4. Condition-to-data lineage

### Report 50350.GetCust

IF condition: NOT (CustNo = '')
- Source: Report50350.txt:260
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CustNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustNo <> Cust."No."
- Source: Report50350.txt:261
- Table field references:
  - Cust -> Table 18 (Customer).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (CustNo = '')) = True
    - Unresolved incoming values: CustNo, Cust."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 18 — Customer | READ | 1 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 1 |
| Table 50004 — Proforma Inv. Line | READ | 3 | 1 |
| Table 79 — Company Information | READ | 2 | 1 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 50003 — Proforma Inv. Header | SOURCE | 1 | 1 |
| Table 50004 — Proforma Inv. Line | SOURCE | 1 | 1 |
| Table 18 — Customer | VAR | 1 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 1 | 1 |
| Table 79 — Company Information | VAR | 1 | 1 |
| Table 91 — User Setup | VAR | 1 | 1 |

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

# NAV Business Process: Report 50190

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50190`
- Maximum call depth: `2`
- Procedures discovered: `3`
- CALL edges: `2`
- Procedures with condition analysis: `2`
- Table metadata loaded: `10`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 3 |
| Call edges | 2 |
| Tables referenced | 10 |
| Unresolved call targets | 0 |
| Table usage READ | 56 |
| Table usage SOURCE | 3 |
| Table usage VAR | 14 |
| Source effect exit | 2 |
| Source effect record_filter | 2 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Report 50190.@5

- Depth: 0
- Call path: Report 50190.@5
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: procedure_not_found
- Effects inventoried: 0

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

### Report 50190.cek_owner

- Depth: 0
- Call path: Report 50190.cek_owner
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50190.txt:418` — `recOwner.SETRANGE(Ownership,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50190.txt:419` — `recOwner.SETFILTER(Code,pLoc);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50190.txt:421` — `EXIT(recOwner.FINDFIRST);`

---

### Codeunit 5700.GetSalesFilter2

- Depth: 1
- Call path: Report 50190 → Codeunit 5700.GetSalesFilter2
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
| Table 14 — Location | READ | 3 | 1 |
| Table 27 — Item | READ | 15 | 1 |
| Table 349 — Dimension Value | READ | 18 | 1 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 5714 — Responsibility Center | READ | 2 | 1 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 79 — Company Information | READ | 4 | 1 |
| Table 91 — User Setup | READ | 7 | 1 |
| Table 27 — Item | SOURCE | 1 | 1 |
| Table 32 — Item Ledger Entry | SOURCE | 1 | 1 |
| Table 50035 — Ownership Ledger Entry | SOURCE | 1 | 1 |
| Table 14 — Location | VAR | 2 | 1 |
| Table 27 — Item | VAR | 2 | 1 |
| Table 349 — Dimension Value | VAR | 2 | 1 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 5714 — Responsibility Center | VAR | 2 | 1 |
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

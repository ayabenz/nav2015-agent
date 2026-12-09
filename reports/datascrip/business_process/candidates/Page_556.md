# NAV Business Process: Page 556

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 556`
- Maximum call depth: `5`
- Procedures discovered: `1`
- CALL edges: `1`
- Procedures with condition analysis: `1`
- Table metadata loaded: `14`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 1 |
| Call edges | 1 |
| Tables referenced | 12 |
| Unresolved call targets | 0 |
| Table usage READ | 54 |
| Table usage REF | 1 |
| Table usage RELATION | 3 |
| Table usage SOURCE | 1 |
| Table usage VAR | 37 |

## 3. Procedure call paths

### Page 554.SetAnalysisViewCode

- Depth: 1
- Call path: Page 556 → Page 554.SetAnalysisViewCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

No parsed IF/CASE conditions with provenance metadata were available in this trace.

This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 15 — G/L Account | READ | 5 | 0 |
| Table 220 — Business Unit | READ | 4 | 0 |
| Table 349 — Dimension Value | READ | 25 | 0 |
| Table 363 — Analysis View | READ | 3 | 0 |
| Table 364 — Analysis View Filter | READ | 4 | 0 |
| Table 365 — Analysis View Entry | READ | 3 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 840 — Cash Flow Forecast | READ | 4 | 0 |
| Table 841 — Cash Flow Account | READ | 4 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 15 — G/L Account | REF | 1 | 0 |
| Table 363 — Analysis View | RELATION | 1 | 0 |
| Table 840 — Cash Flow Forecast | RELATION | 1 | 0 |
| Table 95 — G/L Budget Name | RELATION | 1 | 0 |
| Table 367 — Dimension Code Buffer | SOURCE | 1 | 0 |
| Table 15 — G/L Account | VAR | 6 | 0 |
| Table 220 — Business Unit | VAR | 4 | 0 |
| Table 349 — Dimension Value | VAR | 4 | 0 |
| Table 363 — Analysis View | VAR | 1 | 0 |
| Table 364 — Analysis View Filter | VAR | 1 | 0 |
| Table 365 — Analysis View Entry | VAR | 1 | 0 |
| Table 367 — Dimension Code Buffer | VAR | 9 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 840 — Cash Flow Forecast | VAR | 4 | 0 |
| Table 841 — Cash Flow Account | VAR | 5 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |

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

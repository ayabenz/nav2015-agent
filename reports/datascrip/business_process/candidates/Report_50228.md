# NAV Business Process: Report 50228

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50228`
- Maximum call depth: `5`
- Procedures discovered: `1`
- CALL edges: `0`
- Procedures with condition analysis: `1`
- Table metadata loaded: `5`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 1 |
| Call edges | 0 |
| Tables referenced | 5 |
| Unresolved call targets | 0 |
| Table usage INSERT | 2 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 6 |
| Table usage VAR | 3 |
| Table usage WRITE | 2 |

## 3. Procedure call paths

### Report 50228.SetPnbNo

- Depth: 0
- Call path: Report 50228.SetPnbNo
- Object origin: CUSTOM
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
| Table 50032 — Penerimaan Barang Line | INSERT | 2 | 1 |
| Table 111 — Sales Shipment Line | SOURCE | 1 | 1 |
| Table 5745 — Transfer Shipment Line | SOURCE | 1 | 1 |
| Table 50032 — Penerimaan Barang Line | VALIDATE | 6 | 1 |
| Table 110 — Sales Shipment Header | VAR | 1 | 1 |
| Table 50032 — Penerimaan Barang Line | VAR | 1 | 1 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 1 |
| Table 50032 — Penerimaan Barang Line | WRITE | 2 | 1 |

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

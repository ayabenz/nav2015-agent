# NAV Business Process: Report 50131

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50131`
- Maximum call depth: `2`
- Procedures discovered: `5`
- CALL edges: `5`
- Procedures with condition analysis: `5`
- Table metadata loaded: `8`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 5 |
| Call edges | 5 |
| Tables referenced | 8 |
| Unresolved call targets | 0 |
| Table usage READ | 16 |
| Table usage SOURCE | 1 |
| Table usage VAR | 7 |

## 3. Procedure call paths

### Report 50131.CreateExcelbook

- Depth: 0
- Call path: Report 50131.CreateExcelbook
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50131.MakeExcelDataBody

- Depth: 0
- Call path: Report 50131.MakeExcelDataBody
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50131.MakeExcelDataHeader

- Depth: 0
- Call path: Report 50131.MakeExcelDataHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50131.MakeExcelFooter

- Depth: 0
- Call path: Report 50131.MakeExcelFooter
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50131.MakeExcelInfo

- Depth: 0
- Call path: Report 50131.MakeExcelInfo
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
| Table 111 — Sales Shipment Line | READ | 6 | 1 |
| Table 225 — Post Code | READ | 2 | 1 |
| Table 50025 — Packing List Header | READ | 2 | 1 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | READ | 2 | 1 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 110 — Sales Shipment Header | SOURCE | 1 | 1 |
| Table 111 — Sales Shipment Line | VAR | 1 | 1 |
| Table 225 — Post Code | VAR | 1 | 1 |
| Table 50025 — Packing List Header | VAR | 1 | 1 |
| Table 5722 — Item Category | VAR | 1 | 1 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | VAR | 1 | 1 |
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

# NAV Business Process: Codeunit 50003

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50003`
- Maximum call depth: `5`
- Procedures discovered: `4`
- CALL edges: `0`
- Procedures with condition analysis: `3`
- Table metadata loaded: `1`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 4 |
| Call edges | 0 |
| Tables referenced | 1 |
| Unresolved call targets | 0 |
| Table usage MODIFY | 1 |
| Table usage READ | 3 |
| Table usage VAR | 1 |
| Table usage WRITE | 1 |
| Source effect exit | 1 |

## 3. Procedure call paths

### Codeunit 50003.StatusTruck

- Depth: 0
- Call path: Codeunit 50003.StatusTruck
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50003.txt:25` — `EXIT(userid + ' jelek');`

---

### Codeunit 50003.Test

- Depth: 0
- Call path: Codeunit 50003.Test
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50003.UpdateStatusTruck

- Depth: 0
- Call path: Codeunit 50003.UpdateStatusTruck
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50003.UpdateSTBULine

- Depth: 0
- Call path: Codeunit 50003.UpdateSTBULine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: unavailable
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50050 | MODIFY | 1 |
| Table 50050 | READ | 3 |
| Table 50050 | WRITE | 1 |

No branch effects were inventoried because source/condition analysis was unavailable or not requested.

---

## 4. Condition-to-data lineage

No parsed IF/CASE conditions with provenance metadata were available in this trace.

This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 50050 — STBU Line | MODIFY | 1 | 1 |
| Table 50050 — STBU Line | READ | 3 | 1 |
| Table 50050 — STBU Line | VAR | 1 | 1 |
| Table 50050 — STBU Line | WRITE | 1 | 1 |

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

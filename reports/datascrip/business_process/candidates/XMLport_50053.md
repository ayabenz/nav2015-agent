# NAV Business Process: XMLport 50053

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `XMLport 50053`
- Maximum call depth: `5`
- Procedures discovered: `3`
- CALL edges: `2`
- Procedures with condition analysis: `3`
- Table metadata loaded: `2`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 3 |
| Call edges | 2 |
| Tables referenced | 2 |
| Unresolved call targets | 0 |
| Table usage MODIFY | 1 |
| Table usage READ | 6 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 8 |
| Table usage VAR | 2 |
| Table usage WRITE | 1 |
| Source effect exit | 2 |

## 3. Procedure call paths

### XMLport 50053.SelectStr

- Depth: 0
- Call path: XMLport 50053.SelectStr
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (SplitCounter = number) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50053.txt:165` — `ExitValue += FORMAT(options[i]);`

---

### XMLport 50053.SetNomorSO

- Depth: 0
- Call path: XMLport 50053.SetNomorSO
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50053.strReplace

- Depth: 0
- Call path: XMLport 50053.strReplace
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50053.txt:150` — `EXIT (st)`

---

## 4. Condition-to-data lineage

### XMLport 50053.SelectStr

IF condition: SplitCounter = number
- Source: XMLPort50053.txt:164
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SplitCounter, number
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 36 — Sales Header | MODIFY | 1 | 1 |
| Table 36 — Sales Header | READ | 3 | 1 |
| Table 37 — Sales Line | READ | 3 | 1 |
| Table 37 — Sales Line | SOURCE | 1 | 1 |
| Table 36 — Sales Header | VALIDATE | 8 | 1 |
| Table 36 — Sales Header | VAR | 1 | 1 |
| Table 37 — Sales Line | VAR | 1 | 1 |
| Table 36 — Sales Header | WRITE | 1 | 1 |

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

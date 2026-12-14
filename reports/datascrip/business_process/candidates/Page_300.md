# NAV Business Process: Page 300

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 300`
- Maximum call depth: `5`
- Procedures discovered: `1`
- CALL edges: `1`
- Procedures with condition analysis: `1`
- Table metadata loaded: `15`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 1 |
| Call edges | 1 |
| Tables referenced | 14 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 2 |
| Table usage INSERT | 2 |
| Table usage READ | 11 |
| Table usage REF | 24 |
| Table usage VAR | 14 |
| Table usage WRITE | 4 |
| Source effect exit | 1 |

## 3. Procedure call paths

### Codeunit 802.TestSetup

- Depth: 1
- Call path: Page 300 → Codeunit 802.TestSetup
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

## 4. Condition-to-data lineage

No parsed IF/CASE conditions with provenance metadata were available in this trace.

This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 800 — Online Map Setup | DELETEALL | 1 | 0 |
| Table 801 — Online Map Parameter Setup | DELETEALL | 1 | 0 |
| Table 800 — Online Map Setup | INSERT | 1 | 0 |
| Table 801 — Online Map Parameter Setup | INSERT | 1 | 0 |
| Table 79 — Company Information | READ | 2 | 0 |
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
| Table 79 — Company Information | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 7 | 0 |
| Table 801 — Online Map Parameter Setup | VAR | 4 | 0 |
| Table 9 — Country/Region | VAR | 1 | 0 |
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

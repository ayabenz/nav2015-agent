# NAV Business Process: Report 50137

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50137`
- Maximum call depth: `5`
- Procedures discovered: `2`
- CALL edges: `2`
- Procedures with condition analysis: `2`
- Table metadata loaded: `35`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 2 |
| Call edges | 2 |
| Tables referenced | 34 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 3 |
| Table usage INSERT | 16 |
| Table usage MODIFY | 7 |
| Table usage MODIFYALL | 1 |
| Table usage READ | 397 |
| Table usage REF | 1 |
| Table usage VALIDATE | 131 |
| Table usage VAR | 136 |
| Table usage WRITE | 27 |
| Source effect exit | 3 |

## 3. Procedure call paths

### Codeunit 50100.ExistCurrentApproval

- Depth: 1
- Call path: Report 50137 → Codeunit 50100.ExistCurrentApproval
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:791-793` — `FOR LVi_Counter := 1 TO LVi_Count DO
         IF SELECTSTR(LVi_Counter,PCurrentApprovals) = PUserID THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:794` — `EXIT(FALSE);`

---

### Codeunit 50100.GetCountSeparator

- Depth: 2
- Call path: Report 50137 → Codeunit 50100.ExistCurrentApproval → Codeunit 50100.GetCountSeparator
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:232` — `EXIT(Result);`

---

## 4. Condition-to-data lineage

No parsed IF/CASE conditions with provenance metadata were available in this trace.

This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 50037 — Ownership Transfer | DELETEALL | 1 | 1 |
| Table 50054 — P2B Approval Log | DELETEALL | 1 | 1 |
| Table 83 — Item Journal Line | DELETEALL | 1 | 1 |
| Table 50037 — Ownership Transfer | INSERT | 2 | 1 |
| Table 50054 — P2B Approval Log | INSERT | 2 | 1 |
| Table 5740 — Transfer Header | INSERT | 3 | 1 |
| Table 5741 — Transfer Line | INSERT | 3 | 1 |
| Table 5748 — Inventory Comment Line | INSERT | 1 | 1 |
| Table 83 — Item Journal Line | INSERT | 1 | 1 |
| Table 97 — Comment Line | INSERT | 4 | 1 |
| Table 5740 — Transfer Header | MODIFY | 3 | 1 |
| Table 5741 — Transfer Line | MODIFY | 3 | 1 |
| Table 83 — Item Journal Line | MODIFY | 1 | 1 |
| Table 50014 — P2B Line | MODIFYALL | 1 | 1 |
| Table 13 — Salesperson/Purchaser | READ | 3 | 1 |
| Table 14 — Location | READ | 9 | 1 |
| Table 18 — Customer | READ | 1 | 1 |
| Table 2000000110 — Active Session | READ | 2 | 1 |
| Table 2000000120 — User | READ | 2 | 1 |
| Table 233 — Item Journal Batch | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 5 | 1 |
| Table 32 — Item Ledger Entry | READ | 5 | 1 |
| Table 349 — Dimension Value | READ | 2 | 1 |
| Table 352 — Default Dimension | READ | 1 | 1 |
| Table 37 — Sales Line | READ | 6 | 1 |
| Table 39 — Purchase Line | READ | 6 | 1 |
| Table 409 — SMTP Mail Setup | READ | 3 | 1 |
| Table 50013 — P2B Header | READ | 25 | 1 |
| Table 50014 — P2B Line | READ | 73 | 1 |
| Table 50017 — P2B Item | READ | 1 | 1 |
| Table 50036 — Ownership Journal Batch | READ | 2 | 1 |
| Table 50037 — Ownership Transfer | READ | 10 | 1 |
| Table 50052 — P2B Setup | READ | 3 | 1 |
| Table 50054 — P2B Approval Log | READ | 36 | 1 |
| Table 50055 — P2B Workflow Setup Header | READ | 12 | 1 |
| Table 50056 — P2B Workflow Setup Line | READ | 24 | 1 |
| Table 50057 — P2B MEX Approval Setup | READ | 4 | 1 |
| Table 5714 — Responsibility Center | READ | 15 | 1 |
| Table 5740 — Transfer Header | READ | 3 | 1 |
| Table 5741 — Transfer Line | READ | 24 | 1 |
| Table 5902 — Service Line | READ | 5 | 1 |
| Table 5913 — Loaner | READ | 5 | 1 |
| Table 83 — Item Journal Line | READ | 17 | 1 |
| Table 91 — User Setup | READ | 70 | 1 |
| Table 97 — Comment Line | READ | 21 | 1 |
| Table 98 — General Ledger Setup | READ | 1 | 1 |
| Table 5741 — Transfer Line | REF | 1 | 1 |
| Table 50037 — Ownership Transfer | VALIDATE | 16 | 1 |
| Table 5740 — Transfer Header | VALIDATE | 72 | 1 |
| Table 5741 — Transfer Line | VALIDATE | 29 | 1 |
| Table 83 — Item Journal Line | VALIDATE | 14 | 1 |
| Table 13 — Salesperson/Purchaser | VAR | 2 | 1 |
| Table 14 — Location | VAR | 4 | 1 |
| Table 18 — Customer | VAR | 1 | 1 |
| Table 2000000110 — Active Session | VAR | 1 | 1 |
| Table 2000000120 — User | VAR | 1 | 1 |
| Table 233 — Item Journal Batch | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 1 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 352 — Default Dimension | VAR | 1 | 1 |
| Table 37 — Sales Line | VAR | 1 | 1 |
| Table 39 — Purchase Line | VAR | 1 | 1 |
| Table 409 — SMTP Mail Setup | VAR | 3 | 1 |
| Table 50013 — P2B Header | VAR | 24 | 1 |
| Table 50014 — P2B Line | VAR | 14 | 1 |
| Table 50017 — P2B Item | VAR | 1 | 1 |
| Table 50036 — Ownership Journal Batch | VAR | 2 | 1 |
| Table 50037 — Ownership Transfer | VAR | 3 | 1 |
| Table 50052 — P2B Setup | VAR | 1 | 1 |
| Table 50054 — P2B Approval Log | VAR | 10 | 1 |
| Table 50055 — P2B Workflow Setup Header | VAR | 4 | 1 |
| Table 50056 — P2B Workflow Setup Line | VAR | 6 | 1 |
| Table 50057 — P2B MEX Approval Setup | VAR | 2 | 1 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 1 |
| Table 5714 — Responsibility Center | VAR | 12 | 1 |
| Table 5740 — Transfer Header | VAR | 4 | 1 |
| Table 5741 — Transfer Line | VAR | 7 | 1 |
| Table 5748 — Inventory Comment Line | VAR | 1 | 1 |
| Table 5902 — Service Line | VAR | 1 | 1 |
| Table 5913 — Loaner | VAR | 1 | 1 |
| Table 83 — Item Journal Line | VAR | 3 | 1 |
| Table 91 — User Setup | VAR | 13 | 1 |
| Table 97 — Comment Line | VAR | 6 | 1 |
| Table 98 — General Ledger Setup | VAR | 1 | 1 |
| Table 50014 — P2B Line | WRITE | 1 | 1 |
| Table 50037 — Ownership Transfer | WRITE | 3 | 1 |
| Table 50054 — P2B Approval Log | WRITE | 3 | 1 |
| Table 5740 — Transfer Header | WRITE | 6 | 1 |
| Table 5741 — Transfer Line | WRITE | 6 | 1 |
| Table 5748 — Inventory Comment Line | WRITE | 1 | 1 |
| Table 83 — Item Journal Line | WRITE | 3 | 1 |
| Table 97 — Comment Line | WRITE | 4 | 1 |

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

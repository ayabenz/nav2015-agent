# NAV Business Process: Report 50034

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50034`
- Maximum call depth: `5`
- Procedures discovered: `2`
- CALL edges: `0`
- Procedures with condition analysis: `2`
- Table metadata loaded: `13`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 2 |
| Call edges | 0 |
| Tables referenced | 13 |
| Unresolved call targets | 0 |
| Table usage READ | 35 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 1 |
| Table usage VAR | 15 |
| Source effect exit | 2 |

## 3. Procedure call paths

### Report 50034.GetCurrency

- Depth: 0
- Call path: Report 50034.GetCurrency
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (UseAmtsInAddCurr) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50034.txt:434` — `EXIT(GLSetup."Additional Reporting Currency")`
- **exit** — IF (UseAmtsInAddCurr) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50034.txt:436` — `EXIT('');`

---

### Report 50034.InitializeRequest

- Depth: 0
- Call path: Report 50034.InitializeRequest
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Report 50034.GetCurrency

IF condition: UseAmtsInAddCurr
- Source: Report50034.txt:433
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseAmtsInAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 112 — Sales Invoice Header | READ | 2 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 1 | 1 |
| Table 17 — G/L Entry | READ | 1 | 1 |
| Table 18 — Customer | READ | 1 | 1 |
| Table 242 — Source Code Setup | READ | 1 | 1 |
| Table 254 — VAT Entry | READ | 27 | 1 |
| Table 325 — VAT Posting Setup | READ | 1 | 1 |
| Table 98 — General Ledger Setup | READ | 1 | 1 |
| Table 254 — VAT Entry | SOURCE | 1 | 1 |
| Table 325 — VAT Posting Setup | SOURCE | 1 | 1 |
| Table 81 — Gen. Journal Line | VALIDATE | 1 | 1 |
| Table 112 — Sales Invoice Header | VAR | 1 | 1 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 1 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 1 |
| Table 15 — G/L Account | VAR | 1 | 1 |
| Table 17 — G/L Entry | VAR | 1 | 1 |
| Table 18 — Customer | VAR | 1 | 1 |
| Table 23 — Vendor | VAR | 1 | 1 |
| Table 242 — Source Code Setup | VAR | 1 | 1 |
| Table 254 — VAT Entry | VAR | 2 | 1 |
| Table 320 — Tax Jurisdiction | VAR | 1 | 1 |
| Table 325 — VAT Posting Setup | VAR | 1 | 1 |
| Table 81 — Gen. Journal Line | VAR | 2 | 1 |
| Table 98 — General Ledger Setup | VAR | 1 | 1 |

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

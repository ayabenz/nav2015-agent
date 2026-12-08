# NAV Business Process: Report 50383

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50383`
- Maximum call depth: `2`
- Procedures discovered: `3`
- CALL edges: `2`
- Procedures with condition analysis: `3`
- Table metadata loaded: `5`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 3 |
| Call edges | 2 |
| Tables referenced | 5 |
| Unresolved call targets | 0 |
| Table usage READ | 16 |
| Table usage SOURCE | 7 |
| Table usage VAR | 5 |
| Source effect record_write | 2 |

## 3. Procedure call paths

### Report 50383.AddFromBALE

- Depth: 0
- Call path: Report 50383.AddFromBALE
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50383.CreateGLEntryFromBALE

- Depth: 0
- Call path: Report 50383.CreateGLEntryFromBALE
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50383.txt:1211` — `GLE.INSERT;`

---

### Report 50383.CreateGLEntryTrace

- Depth: 0
- Call path: Report 50383.CreateGLEntryTrace
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50383.txt:1224` — `GLE.INSERT;`

---

## 4. Condition-to-data lineage

### Report 50383.AddFromBALE

IF condition: BankAccountLedgerEntry."Posting Date" = EndDate
- Source: Report50383.txt:1229
- Table field references:
  - BankAccountLedgerEntry -> Table 271 (Bank Account Ledger Entry).Posting Date [Field 4, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BankAccountLedgerEntry."Posting Date", EndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: isPemasukan
- Source: Report50383.txt:1231
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (BankAccountLedgerEntry."Posting Date" = EndDate) = True
    - Unresolved incoming values: isPemasukan
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: isPemasukan
- Source: Report50383.txt:1242
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (BankAccountLedgerEntry."Posting Date" = EndDate) = False
    - Unresolved incoming values: isPemasukan
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Show Detail Transaksi"
- Source: Report50383.txt:1251
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BankAccountLedgerEntry."Posting Date" = EndDate) = True -> IF (isPemasukan) = True
  - Incoming path 2: IF (BankAccountLedgerEntry."Posting Date" = EndDate) = True -> IF (isPemasukan) = False
  - Incoming path 3: IF (BankAccountLedgerEntry."Posting Date" = EndDate) = False -> IF (isPemasukan) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 15 — G/L Account | READ | 16 | 1 |
| Table 15 — G/L Account | SOURCE | 3 | 1 |
| Table 270 — Bank Account | SOURCE | 3 | 1 |
| Table 271 — Bank Account Ledger Entry | SOURCE | 1 | 1 |
| Table 15 — G/L Account | VAR | 1 | 1 |
| Table 17 — G/L Entry | VAR | 1 | 1 |
| Table 23 — Vendor | VAR | 1 | 1 |
| Table 270 — Bank Account | VAR | 1 | 1 |
| Table 271 — Bank Account Ledger Entry | VAR | 1 | 1 |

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

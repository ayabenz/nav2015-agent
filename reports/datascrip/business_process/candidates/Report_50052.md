# NAV Business Process: Report 50052

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50052`
- Maximum call depth: `5`
- Procedures discovered: `2`
- CALL edges: `1`
- Procedures with condition analysis: `2`
- Table metadata loaded: `4`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 2 |
| Call edges | 1 |
| Tables referenced | 4 |
| Unresolved call targets | 0 |
| Table usage INSERT | 1 |
| Table usage READ | 13 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 7 |
| Table usage VAR | 6 |
| Table usage WRITE | 1 |
| Source effect record_calculation | 1 |
| Source effect record_filter | 6 |

## 3. Procedure call paths

### Report 50052.CalAmtExcVAT

- Depth: 0
- Call path: Report 50052.CalAmtExcVAT
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 123 | READ | 3 |
| Table 25 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — IF (TempPostDatedCheck."Account Type" = TempPostDatedCheck."Account Type"::Vendor) THEN → IF ((TempPostDatedCheck."Applies-to Doc. Type" = TempPostDatedCheck."Applies-to Doc. Type"::Invoice) AND
           (TempPostDatedCheck."Applies-to Doc. No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50052.txt:153` — `VendorLedgerEntry.RESET;`
- **record_filter** — IF (TempPostDatedCheck."Account Type" = TempPostDatedCheck."Account Type"::Vendor) THEN → IF ((TempPostDatedCheck."Applies-to Doc. Type" = TempPostDatedCheck."Applies-to Doc. Type"::Invoice) AND
           (TempPostDatedCheck."Applies-to Doc. No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50052.txt:154` — `VendorLedgerEntry.SETRANGE(Open,TRUE);`
- **record_filter** — IF (TempPostDatedCheck."Account Type" = TempPostDatedCheck."Account Type"::Vendor) THEN → IF ((TempPostDatedCheck."Applies-to Doc. Type" = TempPostDatedCheck."Applies-to Doc. Type"::Invoice) AND
           (TempPostDatedCheck."Applies-to Doc. No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50052.txt:155` — `VendorLedgerEntry.SETRANGE("Document Type",TempPostDatedCheck."Applies-to Doc. Type");`
- **record_filter** — IF (TempPostDatedCheck."Account Type" = TempPostDatedCheck."Account Type"::Vendor) THEN → IF ((TempPostDatedCheck."Applies-to Doc. Type" = TempPostDatedCheck."Applies-to Doc. Type"::Invoice) AND
           (TempPostDatedCheck."Applies-to Doc. No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50052.txt:156` — `VendorLedgerEntry.SETRANGE("Document No.",TempPostDatedCheck."Applies-to Doc. No.");`
- **record_calculation** — IF (TempPostDatedCheck."Account Type" = TempPostDatedCheck."Account Type"::Vendor) THEN → IF ((TempPostDatedCheck."Applies-to Doc. Type" = TempPostDatedCheck."Applies-to Doc. Type"::Invoice) AND
           (TempPostDatedCheck."Applies-to Doc. No." <> '')) THEN → IF (VendorLedgerEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50052.txt:158-159` — `REPEAT
              VendorLedgerEntry.CALCFIELDS(Amount);`
- **record_filter** — IF (TempPostDatedCheck."Account Type" = TempPostDatedCheck."Account Type"::Vendor) THEN → IF ((TempPostDatedCheck."Applies-to Doc. Type" = TempPostDatedCheck."Applies-to Doc. Type"::Invoice) AND
           (TempPostDatedCheck."Applies-to Doc. No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50052.txt:160` — `PurchInvLine.RESET;`
- **record_filter** — IF (TempPostDatedCheck."Account Type" = TempPostDatedCheck."Account Type"::Vendor) THEN → IF ((TempPostDatedCheck."Applies-to Doc. Type" = TempPostDatedCheck."Applies-to Doc. Type"::Invoice) AND
           (TempPostDatedCheck."Applies-to Doc. No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50052.txt:161` — `PurchInvLine.SETRANGE("Document No.",VendorLedgerEntry."Document No.");`

---

### Report 50052.SetPostDatedCheckLine

- Depth: 0
- Call path: Report 50052.SetPostDatedCheckLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Report 50052.CalAmtExcVAT

IF condition: TempPostDatedCheck."Account Type" = TempPostDatedCheck."Account Type"::Vendor
- Source: Report50052.txt:149
- Table field references:
  - TempPostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Vendor - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempPostDatedCheck."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempPostDatedCheck."Applies-to Doc. Type" = TempPostDatedCheck."Applies-to Doc. Type"::Invoice) AND            (TempPostDatedCheck."Applies-to Doc. No." <> '')
- Source: Report50052.txt:150
- Table field references:
  - TempPostDatedCheck -> Table 50008 (Post Dated Check Line).Applies-to Doc. Type [Field 42, Option]
  - TempPostDatedCheck -> Table 50008 (Post Dated Check Line).Applies-to Doc. No. [Field 43, Code20]
- Option member: Applies-to Doc. Type::Invoice - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempPostDatedCheck."Account Type" = TempPostDatedCheck."Account Type"::Vendor) = True
    - Unresolved incoming values: TempPostDatedCheck."Applies-to Doc. Type", TempPostDatedCheck."Applies-to Doc. No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendorLedgerEntry.FINDSET
- Source: Report50052.txt:157
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempPostDatedCheck."Account Type" = TempPostDatedCheck."Account Type"::Vendor) = True -> IF ((TempPostDatedCheck."Applies-to Doc. Type" = TempPostDatedCheck."Applies-to Doc. Type"::Invoice) AN…) = True
    - Unresolved incoming values: VendorLedgerEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchInvLine.FIND('-')
- Source: Report50052.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempPostDatedCheck."Account Type" = TempPostDatedCheck."Account Type"::Vendor) = True -> IF ((TempPostDatedCheck."Applies-to Doc. Type" = TempPostDatedCheck."Applies-to Doc. Type"::Invoice) AN…) = True -> IF (VendorLedgerEntry.FINDSET) = True
  - Incoming path 2: IF (TempPostDatedCheck."Account Type" = TempPostDatedCheck."Account Type"::Vendor) = True -> IF ((TempPostDatedCheck."Applies-to Doc. Type" = TempPostDatedCheck."Applies-to Doc. Type"::Invoice) AN…) = True -> IF (VendorLedgerEntry.FINDSET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 50008 — Post Dated Check Line | INSERT | 1 | 1 |
| Table 123 — Purch. Inv. Line | READ | 3 | 1 |
| Table 25 — Vendor Ledger Entry | READ | 6 | 1 |
| Table 50008 — Post Dated Check Line | READ | 3 | 1 |
| Table 98 — General Ledger Setup | READ | 1 | 1 |
| Table 50008 — Post Dated Check Line | SOURCE | 1 | 1 |
| Table 50008 — Post Dated Check Line | VALIDATE | 7 | 1 |
| Table 123 — Purch. Inv. Line | VAR | 1 | 1 |
| Table 25 — Vendor Ledger Entry | VAR | 1 | 1 |
| Table 50008 — Post Dated Check Line | VAR | 3 | 1 |
| Table 98 — General Ledger Setup | VAR | 1 | 1 |
| Table 50008 — Post Dated Check Line | WRITE | 1 | 1 |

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

# NAV Business Process: Page 143

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 143`
- Maximum call depth: `5`
- Procedures discovered: `9`
- CALL edges: `10`
- Procedures with condition analysis: `9`
- Table metadata loaded: `54`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 9 |
| Call edges | 10 |
| Tables referenced | 53 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 2 |
| Table usage INSERT | 2 |
| Table usage MODIFY | 3 |
| Table usage READ | 33 |
| Table usage REF | 1 |
| Table usage RELATION | 60 |
| Table usage SOURCE | 1 |
| Table usage VAR | 35 |
| Table usage WRITE | 7 |
| Source effect commit | 1 |
| Source effect error | 1 |
| Source effect object_run | 1 |
| Source effect record_filter | 2 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Page 143.CheckInvBayangan

- Depth: 0
- Call path: Page 143.CheckInvBayangan
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page143.txt:412` — `ERROR('Document hanya bisa dicetak di Form Invoice Bayangan');`

---

### Table 112.EmailRecords

- Depth: 1
- Call path: Page 143 → Table 112.EmailRecords
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 112.PrintRecords

- Depth: 1
- Call path: Page 143 → Table 112.PrintRecords
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 112.SendRecords

- Depth: 2
- Call path: Page 143 → Table 112.EmailRecords → Table 112.SendRecords
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table112.txt:556` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"S.Invoice");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table112.txt:557` — `ReportSelections.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table112.txt:558` — `ReportSelections.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table112.txt:559-561` — `REPEAT
          IF NOT SendAsEmail THEN
            REPORT.RUNMODAL(ReportSelections."Report ID",ShowRequestForm,FALSE,SalesInvoiceHeader)`

---

### Table 112.SendReport

- Depth: 3
- Call path: Page 143 → Table 112.EmailRecords → Table 112.SendRecords → Table 112.SendReport
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table112.txt:576` — `COMMIT;`

---

### Codeunit 260.EmailFileFromSalesInvoiceHeader

- Depth: 4
- Call path: Page 143 → Table 112.EmailRecords → Table 112.SendRecords → Table 112.SendReport → Codeunit 260.EmailFileFromSalesInvoiceHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.ServerTempFileName

- Depth: 4
- Call path: Page 143 → Table 112.EmailRecords → Table 112.SendRecords → Table 112.SendReport → Codeunit 419.ServerTempFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 260.EmailFile

- Depth: 5
- Call path: Page 143 → Table 112.EmailRecords → Table 112.SendRecords → Table 112.SendReport → Codeunit 260.EmailFileFromSalesInvoiceHeader → Codeunit 260.EmailFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.CreateFileNameWithExtension

- Depth: 5
- Call path: Page 143 → Table 112.EmailRecords → Table 112.SendRecords → Table 112.SendReport → Codeunit 419.ServerTempFileName → Codeunit 419.CreateFileNameWithExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Page 143.CheckInvBayangan

IF condition: FlagInvBayangan
- Source: Page143.txt:411
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FlagInvBayangan
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.CreateFileNameWithExtension

IF condition: Extension <> ''
- Source: Codeunit419.txt:690
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Extension
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Extension[1] <> '.'
- Source: Codeunit419.txt:691
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Extension <> '') = True
    - Unresolved incoming values: Extension
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 44 — Sales Comment Line | DELETEALL | 1 | 0 |
| Table 823 — Name/Value Buffer | DELETEALL | 1 | 0 |
| Table 823 — Name/Value Buffer | INSERT | 1 | 0 |
| Table 97 — Comment Line | INSERT | 1 | 1 |
| Table 112 — Sales Invoice Header | MODIFY | 1 | 1 |
| Table 18 — Customer | MODIFY | 2 | 1 |
| Table 110 — Sales Shipment Header | READ | 4 | 1 |
| Table 112 — Sales Invoice Header | READ | 3 | 1 |
| Table 18 — Customer | READ | 3 | 1 |
| Table 2000000110 — Active Session | READ | 3 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 3 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 0 |
| Table 44 — Sales Comment Line | READ | 2 | 0 |
| Table 50001 — TTF Line | READ | 2 | 1 |
| Table 5802 — Value Entry | READ | 4 | 0 |
| Table 77 — Report Selections | READ | 4 | 0 |
| Table 91 — User Setup | READ | 1 | 1 |
| Table 97 — Comment Line | READ | 3 | 1 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | RELATION | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 1 | 0 |
| Table 15 — G/L Account | RELATION | 1 | 0 |
| Table 167 — Job | RELATION | 1 | 1 |
| Table 18 — Customer | RELATION | 8 | 0 |
| Table 2000000120 — User | RELATION | 1 | 0 |
| Table 21 — Cust. Ledger Entry | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 6 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 4 | 0 |
| Table 318 — Tax Area | RELATION | 1 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 4 | 0 |
| Table 349 — Dimension Value | RELATION | 4 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 2 | 0 |
| Table 5071 — Campaign | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 827 — DO Payment Credit Card | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 112 — Sales Invoice Header | SOURCE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 2 | 1 |
| Table 112 — Sales Invoice Header | VAR | 7 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 3 | 1 |
| Table 2000000110 — Active Session | VAR | 3 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 297 — Issued Reminder Header | VAR | 1 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 44 — Sales Comment Line | VAR | 1 | 0 |
| Table 50001 — TTF Line | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 97 — Comment Line | VAR | 2 | 1 |
| Table 99008535 — TempBlob | VAR | 3 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 1 | 1 |
| Table 18 — Customer | WRITE | 2 | 1 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |
| Table 823 — Name/Value Buffer | WRITE | 2 | 0 |
| Table 97 — Comment Line | WRITE | 1 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Table 112.SendReport | MODIFIED_STANDARD | Codeunit 260.EmailFileFromSalesInvoiceHeader | STANDARD_UNCHANGED |
| Table 112.SendReport | MODIFIED_STANDARD | Codeunit 419.ServerTempFileName | STANDARD_UNCHANGED |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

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

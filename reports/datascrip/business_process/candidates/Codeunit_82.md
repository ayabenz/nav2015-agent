# NAV Business Process: Codeunit 82

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 82`
- Maximum call depth: `5`
- Procedures discovered: `15`
- CALL edges: `17`
- Procedures with condition analysis: `15`
- Table metadata loaded: `15`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 15 |
| Call edges | 17 |
| Tables referenced | 14 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 2 |
| Table usage INSERT | 1 |
| Table usage MODIFY | 1 |
| Table usage READ | 24 |
| Table usage SOURCE | 2 |
| Table usage VAR | 33 |
| Table usage WRITE | 4 |
| Source effect commit | 1 |
| Source effect error | 2 |
| Source effect exit | 7 |
| Source effect message | 1 |
| Source effect object_run | 9 |
| Source effect record_filter | 4 |
| Source effect record_lookup | 5 |
| Source effect record_validation | 1 |

## 3. Procedure call paths

### Codeunit 82.Code

- Depth: 0
- Call path: Codeunit 82.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Selection = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:55` — `EXIT;`
- **exit** — IF (Selection = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:63` — `EXIT;`
- **exit** — IF (NOT CONFIRM(ConfirmationMessage,FALSE,"Document Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:69` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:74` — `SalesSetup.GET;`
- **object_run** — IF (SalesSetup."Post & Print with Job Queue" AND NOT SendReportAsEmail) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:78` — `CODEUNIT.RUN(CODEUNIT::"Sales-Post",SalesHeader);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:81` — `COMMIT;`

---

### Codeunit 82.ConfirmationMessage

- Depth: 0
- Call path: Codeunit 82.ConfirmationMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (SendReportAsEmail) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:209` — `EXIT(PostAndEmailMsg);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:210` — `EXIT(Text001);`

---

### Codeunit 82.DoSendReportAsEmail

- Depth: 0
- Call path: Codeunit 82.DoSendReportAsEmail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 82.GetReport

- Depth: 0
- Call path: Codeunit 82.GetReport
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |
| Table 112 | READ | 2 |
| Table 114 | READ | 2 |
| Table 6660 | READ | 1 |

---

### Codeunit 82.PostAndEmail

- Depth: 0
- Call path: Codeunit 82.PostAndEmail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 82.PrintReport

- Depth: 0
- Call path: Codeunit 82.PrintReport
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:138` — `ReportSelection.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:139` — `ReportSelection.SETRANGE(Usage,ReportUsage);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:140` — `ReportSelection.FINDSET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:141-142` — `REPEAT
        ReportSelection.TESTFIELD("Report ID");`
- **object_run** — IF (SendReportAsEmail) ELSE → CASE (ReportUsage) = ReportSelection.Usage::Inv6 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:148` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,SalesInvHeader);`
- **object_run** — IF (SendReportAsEmail) ELSE → CASE (ReportUsage) = ReportSelection.Usage::Inv7 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:150` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,SalesCrMemoHeader);`
- **object_run** — IF (SendReportAsEmail) ELSE → CASE (ReportUsage) = ReportSelection.Usage::"S.Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:152` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,SalesInvHeader);`
- **object_run** — IF (SendReportAsEmail) ELSE → CASE (ReportUsage) = ReportSelection.Usage::"S.Cr.Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:154` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,SalesCrMemoHeader);`
- **object_run** — IF (SendReportAsEmail) ELSE → CASE (ReportUsage) = ReportSelection.Usage::"SM.Contract" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:156` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,SalesShptHeader);`
- **object_run** — IF (SendReportAsEmail) ELSE → CASE (ReportUsage) = ReportSelection.Usage::"SM.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:158` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,ReturnRcptHeader);`

---

### Codeunit 82.SaveReportAsPdf

- Depth: 0
- Call path: Codeunit 82.SaveReportAsPdf
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (NOT EXISTS(ServerAttachmentFilePath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:201` — `ERROR(ServerSaveAsPdfFailedErr);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:203` — `EXIT(ServerAttachmentFilePath);`

---

### Codeunit 260.EmailFileFromSalesHeader

- Depth: 1
- Call path: Codeunit 82.DoSendReportAsEmail → Codeunit 260.EmailFileFromSalesHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 260.EmailSalesInvoiceFileFromOrderHeader

- Depth: 1
- Call path: Codeunit 82.DoSendReportAsEmail → Codeunit 260.EmailSalesInvoiceFileFromOrderHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit260.txt:56` — `SalesInvoiceHeader.SETRANGE("Order No.",SalesHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit260.txt:57` — `SalesInvoiceHeader.FINDLAST;`

---

### Codeunit 260.EmailSalesShipmentFileFromOrderHeader

- Depth: 1
- Call path: Codeunit 82.DoSendReportAsEmail → Codeunit 260.EmailSalesShipmentFileFromOrderHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit260.txt:66` — `SalesShipmentHeader.SETRANGE("Order No.",SalesHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit260.txt:67` — `SalesShipmentHeader.FINDLAST;`

---

### Codeunit 419.ServerTempFileName

- Depth: 1
- Call path: Codeunit 82.SaveReportAsPdf → Codeunit 419.ServerTempFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 88.EnqueueSalesDoc

- Depth: 1
- Call path: Codeunit 82.Code → Codeunit 88.EnqueueSalesDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit88.txt:61` — `SalesSetup.GET;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit88.txt:62-64` — `WITH SalesHeader DO BEGIN
        IF NOT ("Job Queue Status" IN ["Job Queue Status"::" ","Job Queue Status"::Error]) THEN
          ERROR(WrongJobQueueStatus,"Document Type","No.");`
- **object_run** — IF (Status = Status::Open) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit88.txt:69` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit88.txt:95` — `CODEUNIT.RUN(CODEUNIT::"Job Queue - Enqueue",JobQueueEntry);`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit88.txt:96` — `MESSAGE(Confirmation,"Document Type","No.");`

---

### Codeunit 260.EmailFile

- Depth: 2
- Call path: Codeunit 82.DoSendReportAsEmail → Codeunit 260.EmailFileFromSalesHeader → Codeunit 260.EmailFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.CreateFileNameWithExtension

- Depth: 2
- Call path: Codeunit 82.SaveReportAsPdf → Codeunit 419.ServerTempFileName → Codeunit 419.CreateFileNameWithExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 260.GetToAddressFromCustomer

- Depth: 3
- Call path: Codeunit 82.DoSendReportAsEmail → Codeunit 260.EmailFileFromSalesHeader → Codeunit 260.EmailFile → Codeunit 260.GetToAddressFromCustomer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit260.txt:105` — `EXIT(ToAddress);`

---

## 4. Condition-to-data lineage

### Codeunit 82.Code

IF condition: Selection = 0
- Source: Codeunit82.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Selection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Selection = 0
- Source: Codeunit82.txt:62
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True
    - Unresolved incoming values: Selection
  - Incoming path 2: IF (Selection = 0) = False
    - Unresolved incoming values: Selection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(ConfirmationMessage,FALSE,"Document Type")
- Source: Codeunit82.txt:68
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True -> IF (Selection = 0) = True
    - Unresolved incoming values: ConfirmationMessage
  - Incoming path 2: IF (Selection = 0) = False -> IF (Selection = 0) = True
    - Unresolved incoming values: ConfirmationMessage
  - Incoming path 3: IF (Selection = 0) = True -> IF (Selection = 0) = False
    - Unresolved incoming values: ConfirmationMessage
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Post & Print with Job Queue" AND NOT SendReportAsEmail
- Source: Codeunit82.txt:75
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Post & Print with Job Queue [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True -> IF (Selection = 0) = True -> IF (NOT CONFIRM(ConfirmationMessage,FALSE,"Document Type")) = True
    - Unresolved incoming values: SalesSetup."Post & Print with Job Queue", SendReportAsEmail
  - Incoming path 2: IF (Selection = 0) = False -> IF (Selection = 0) = True -> IF (NOT CONFIRM(ConfirmationMessage,FALSE,"Document Type")) = True
    - Unresolved incoming values: SalesSetup."Post & Print with Job Queue", SendReportAsEmail
  - Incoming path 3: IF (Selection = 0) = True -> IF (Selection = 0) = False -> IF (NOT CONFIRM(ConfirmationMessage,FALSE,"Document Type")) = True
    - Unresolved incoming values: SalesSetup."Post & Print with Job Queue", SendReportAsEmail
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 82.ConfirmationMessage

IF condition: SendReportAsEmail
- Source: Codeunit82.txt:208
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SendReportAsEmail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 82.DoSendReportAsEmail

CASE condition: ReportId
- Source: Codeunit82.txt:169
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 82.GetReport

IF condition: Invoice
- Source: Codeunit82.txt:96
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit82.txt:118
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Invoice) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: IF (Invoice) = False
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 82.PrintReport

IF condition: SendReportAsEmail
- Source: Codeunit82.txt:143
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SendReportAsEmail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReportUsage
- Source: Codeunit82.txt:146
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 82.SaveReportAsPdf

CASE condition: ReportUsage
- Source: Codeunit82.txt:186
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT EXISTS(ServerAttachmentFilePath)
- Source: Codeunit82.txt:200
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ReportUsage IN (ReportSelection.Usage::Inv6)
    - Unresolved incoming values: ServerAttachmentFilePath
  - Incoming path 2: CASE ReportUsage IN (ReportSelection.Usage::Inv7)
    - Unresolved incoming values: ServerAttachmentFilePath
  - Incoming path 3: CASE ReportUsage IN (ReportSelection.Usage::"S.Invoice")
    - Unresolved incoming values: ServerAttachmentFilePath
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 88.EnqueueSalesDoc

IF condition: Status = Status::Open
- Source: Codeunit88.txt:68
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Print Posted Documents"
- Source: Codeunit88.txt:85
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status = Status::Open) = True
  - Incoming path 2: IF (Status = Status::Open) = False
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

### Codeunit 260.GetToAddressFromCustomer

IF condition: Customer.GET(BillToCustomerNo)
- Source: Codeunit260.txt:102
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BillToCustomerNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 472 — Job Queue Entry | DELETEALL | 1 | 0 |
| Table 823 — Name/Value Buffer | DELETEALL | 1 | 0 |
| Table 823 — Name/Value Buffer | INSERT | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 1 | 0 |
| Table 110 — Sales Shipment Header | READ | 3 | 0 |
| Table 112 — Sales Invoice Header | READ | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 2 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 2000000110 — Active Session | READ | 3 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 0 |
| Table 36 — Sales Header | READ | 2 | 0 |
| Table 472 — Job Queue Entry | READ | 3 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 77 — Report Selections | READ | 3 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 472 — Job Queue Entry | SOURCE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 2 | 0 |
| Table 112 — Sales Invoice Header | VAR | 3 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 2000000110 — Active Session | VAR | 3 | 0 |
| Table 297 — Issued Reminder Header | VAR | 1 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 0 |
| Table 36 — Sales Header | VAR | 10 | 0 |
| Table 472 — Job Queue Entry | VAR | 2 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 99008535 — TempBlob | VAR | 3 | 0 |
| Table 36 — Sales Header | WRITE | 1 | 0 |
| Table 472 — Job Queue Entry | WRITE | 1 | 0 |
| Table 823 — Name/Value Buffer | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 82.Code | MODIFIED_STANDARD | Codeunit 82.GetReport | CHANGED |
| Codeunit 82.Code | MODIFIED_STANDARD | Codeunit 88.EnqueueSalesDoc | STANDARD_UNCHANGED |
| Codeunit 82.DoSendReportAsEmail | MODIFIED_STANDARD | Codeunit 260.EmailFileFromSalesHeader | STANDARD_UNCHANGED |
| Codeunit 82.DoSendReportAsEmail | MODIFIED_STANDARD | Codeunit 260.EmailSalesInvoiceFileFromOrderHeader | STANDARD_UNCHANGED |
| Codeunit 82.DoSendReportAsEmail | MODIFIED_STANDARD | Codeunit 260.EmailSalesShipmentFileFromOrderHeader | STANDARD_UNCHANGED |
| Codeunit 82.DoSendReportAsEmail | MODIFIED_STANDARD | Codeunit 82.SaveReportAsPdf | CHANGED |
| Codeunit 82.PrintReport | CHANGED | Codeunit 82.DoSendReportAsEmail | MODIFIED_STANDARD |
| Codeunit 82.SaveReportAsPdf | CHANGED | Codeunit 419.ServerTempFileName | STANDARD_UNCHANGED |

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

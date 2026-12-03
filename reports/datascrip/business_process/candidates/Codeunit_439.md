# NAV Business Process: Codeunit 439

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 439`
- Maximum call depth: `2`
- Procedures discovered: `82`
- CALL edges: `129`
- Procedures with condition analysis: `82`
- Table metadata loaded: `144`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 82 |
| Call edges | 129 |
| Tables referenced | 187 |
| Unresolved call targets | 2 |
| Table usage READ | 2128 |
| Table usage REF | 150 |
| Table usage RELATION | 146 |
| Table usage SOURCE | 4 |
| Table usage VAR | 1079 |
| Table usage WRITE | 295 |
| Source effect commit | 2 |
| Source effect error | 51 |
| Source effect exit | 42 |
| Source effect message | 19 |
| Source effect record_calculation | 6 |
| Source effect record_filter | 183 |
| Source effect record_lookup | 28 |
| Source effect record_validation | 25 |
| Source effect record_write | 56 |

## 3. Procedure call paths

### Codeunit 439.ApproveApprovalRequest

- Depth: 0
- Call path: Codeunit 439.ApproveApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 3 |
| Table 38 | READ | 2 |
| Table 452 | READ | 1 |
| Table 454 | READ | 6 |
| Table 36 | REF | 3 |
| Table 454 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") THEN → IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) THEN → IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814916` — `EXIT(FALSE);`
- **record_write** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814920` — `ApprovalEntry.MODIFY;`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814921` — `NextApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814922` — `NextApprovalEntry.SETRANGE("Table ID",ApprovalEntry."Table ID");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814923` — `NextApprovalEntry.SETRANGE("Document Type",ApprovalEntry."Document Type");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814924` — `NextApprovalEntry.SETRANGE("Document No.",ApprovalEntry."Document No.");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814925` — `NextApprovalEntry.SETFILTER(Status,'%1|%2',NextApprovalEntry.Status::Created,NextApprovalEntry.Status::Open);`
- **exit** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (NextApprovalEntry.FINDFIRST) THEN → IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814928` — `EXIT(FALSE);`
- **record_write** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (NextApprovalEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814934` — `NextApprovalEntry.MODIFY;`
- **exit** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (NextApprovalEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814944` — `EXIT(FALSE);`
- **exit** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814952` — `EXIT(TRUE);`

---

### Codeunit 439.CalcPurchaseDocAmount

- Depth: 0
- Call path: Codeunit 439.CalcPurchaseDocAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 439.CalcSalesDocAmount

- Depth: 0
- Call path: Codeunit 439.CalcSalesDocAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 439.CancelPurchaseApprovalRequest

- Depth: 0
- Call path: Codeunit 439.CancelPurchaseApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |
| Table 454 | READ | 7 |
| Table 38 | REF | 1 |
| Table 454 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN → IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814236` — `ERROR(Text004);`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814238-2814239` — `WITH PurchaseHeader DO BEGIN
          ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814240` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814241` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814242` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814243` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **record_write** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN → IF (ApprovalEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814254` — `ApprovalEntry.MODIFY;`
- **message** — IF (ShowMessage) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814272` — `MESSAGE(Text002,PurchaseHeader."Document Type",PurchaseHeader."No.");`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814275` — `MESSAGE(Text130)`

---

### Codeunit 439.CancelSalesApprovalRequest

- Depth: 0
- Call path: Codeunit 439.CancelSalesApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |
| Table 454 | READ | 7 |
| Table 36 | REF | 1 |
| Table 454 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN → IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814119` — `ERROR(Text004);`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814121-2814122` — `WITH SalesHeader DO BEGIN
          ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814123` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814124` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814125` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814126` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **record_write** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN → IF (ApprovalEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814137` — `ApprovalEntry.MODIFY;`
- **message** — IF (ShowMessage) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814155` — `MESSAGE(Text002,SalesHeader."Document Type",SalesHeader."No.");`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814158` — `MESSAGE(Text130);`

---

### Codeunit 439.CheckAddApprovers

- Depth: 0
- Call path: Codeunit 439.CheckAddApprovers
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 464 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815281` — `AppTemplate.CALCFIELDS("Additional Approvers");`

---

### Codeunit 439.CheckApprPurchaseDocument

- Depth: 0
- Call path: Codeunit 439.CheckApprPurchaseDocument
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 464 | READ | 6 |
| Table 38 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814300` — `ApprovalTemplate.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814303` — `ApprovalTemplate.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814304` — `ApprovalTemplate.SETRANGE("Document Type",PurchaseHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814305` — `ApprovalTemplate.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814307` — `ApprovalTemplate.SETRANGE("Department Code",PurchaseHeader."Shortcut Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814309` — `EXIT(NOT ApprovalTemplate.ISEMPTY);`

---

### Codeunit 439.CheckApprSalesDocument

- Depth: 0
- Call path: Codeunit 439.CheckApprSalesDocument
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 464 | READ | 6 |
| Table 36 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814283` — `ApprovalTemplate.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814286` — `ApprovalTemplate.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814287` — `ApprovalTemplate.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814288` — `ApprovalTemplate.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814290` — `ApprovalTemplate.SETRANGE("Department Code",SalesHeader."Shortcut Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814292` — `EXIT(NOT ApprovalTemplate.ISEMPTY);`

---

### Codeunit 439.CheckCreditLimit

- Depth: 0
- Call path: Codeunit 439.CheckCreditLimit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT Customer.GET(SalesHeader."Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815275` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815276` — `EXIT(Customer.CalcAvailableCredit);`

---

### Codeunit 439.CopyApprovalEntryQuoteToOrder

- Depth: 0
- Call path: Codeunit 439.CopyApprovalEntryQuoteToOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 454 | READ | 5 |
| Table 455 | READ | 6 |
| Table 454 | WRITE | 1 |
| Table 455 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815116` — `FromApprovalEntry.SETRANGE("Table ID",TableID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815117` — `FromApprovalEntry.SETRANGE("Document Type",FromApprovalEntry."Document Type"::Quote);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815118` — `FromApprovalEntry.SETRANGE("Document No.",FromDocNo);`
- **record_write** — IF (FromApprovalEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815124` — `ToApprovalEntry.INSERT;`
- **record_filter** — IF (FromApprovalEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815127` — `FromApprovalCommentLine.SETRANGE("Table ID",TableID);`
- **record_filter** — IF (FromApprovalEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815128` — `FromApprovalCommentLine.SETRANGE("Document Type",FromApprovalCommentLine."Document Type"::Quote);`
- **record_filter** — IF (FromApprovalEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815129` — `FromApprovalCommentLine.SETRANGE("Document No.",FromDocNo);`
- **record_lookup** — IF (FromApprovalEntry.FINDSET) THEN → IF (FromApprovalCommentLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815131` — `ToApprovalCommentLine.FINDLAST;`
- **record_write** — IF (FromApprovalEntry.FINDSET) THEN → IF (FromApprovalCommentLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815138` — `ToApprovalCommentLine.INSERT;`

---

### Codeunit 439.DelegateApprovalRequest

- Depth: 0
- Call path: Codeunit 439.DelegateApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 38 | READ | 1 |
| Table 452 | READ | 1 |
| Table 91 | READ | 4 |
| Table 36 | REF | 1 |
| Table 38 | REF | 1 |
| Table 454 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815020` — `UserSetup.SETRANGE("User ID",ApprovalEntry."Approver ID");`
- **error** — IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815022` — `ERROR(Text005,ApprovalEntry."Approver ID");`
- **error** — IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815024` — `ERROR(Text004);`
- **record_filter** — IF (UserSetup.Substitute <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815027` — `UserSetup.SETRANGE("User ID",UserSetup.Substitute);`
- **record_write** — IF (UserSetup.Substitute <> '') THEN → IF (UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815032` — `ApprovalEntry.MODIFY;`
- **error** — IF (UserSetup.Substitute <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815050` — `ERROR(Text007,UserSetup.FIELDCAPTION(Substitute),UserSetup."User ID");`

---

### Codeunit 439.DeleteApprovalCommentLine

- Depth: 0
- Call path: Codeunit 439.DeleteApprovalCommentLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 455 | READ | 4 |
| Table 455 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815161` — `ApprovalCommentLine.SETRANGE("Table ID",TableId);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815162` — `ApprovalCommentLine.SETRANGE("Document Type",DocumentType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815163` — `ApprovalCommentLine.SETRANGE("Document No.",DocumentNo);`
- **record_write** — IF (ApprovalCommentLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815165` — `ApprovalCommentLine.DELETEALL;`

---

### Codeunit 439.DeleteApprovalEntry

- Depth: 0
- Call path: Codeunit 439.DeleteApprovalEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 454 | READ | 4 |
| Table 454 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815149` — `ApprovalEntry.SETRANGE("Table ID",TableId);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815150` — `ApprovalEntry.SETRANGE("Document Type",DocumentType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815151` — `ApprovalEntry.SETRANGE("Document No.",DocumentNo);`
- **record_write** — IF (ApprovalEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815154` — `ApprovalEntry.DELETEALL;`

---

### Codeunit 439.DeletePostedApprovalEntry

- Depth: 0
- Call path: Codeunit 439.DeletePostedApprovalEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 456 | READ | 3 |
| Table 456 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815172` — `PostedApprovalEntry.SETRANGE("Table ID",TableId);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815173` — `PostedApprovalEntry.SETRANGE("Document No.",DocumentNo);`
- **record_write** — IF (PostedApprovalEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815176` — `PostedApprovalEntry.DELETEALL;`

---

### Codeunit 439.DeletePostedApprvlCommentLine

- Depth: 0
- Call path: Codeunit 439.DeletePostedApprvlCommentLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 457 | READ | 3 |
| Table 457 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815183` — `PostedApprovalCommentLine.SETRANGE("Entry No.",TableId);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815184` — `PostedApprovalCommentLine.SETRANGE("Document No.",DocumentNo);`
- **record_write** — IF (PostedApprovalCommentLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815186` — `PostedApprovalCommentLine.DELETEALL;`

---

### Codeunit 439.DisablePurchaseApproval

- Depth: 0
- Call path: Codeunit 439.DisablePurchaseApproval
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815207` — `PurchaseHeader.RESET;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815214` — `MESSAGE(Text014,SELECTSTR(1 + DocType,Text028));`

---

### Codeunit 439.DisableSalesApproval

- Depth: 0
- Call path: Codeunit 439.DisableSalesApproval
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815193` — `SalesHeader.RESET;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815200` — `MESSAGE(Text014,SELECTSTR(1 + DocType,Text028));`

---

### Codeunit 439.FindApproverPurchase

- Depth: 0
- Call path: Codeunit 439.FindApproverPurchase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 41

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 25 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814605` — `AddApproversTemp.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814606` — `AddApproversTemp.DELETEALL;`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → IF (PurchaseHeader."Purchaser Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814614-2814615` — `ERROR(STRSUBSTNO(Text022,PurchaseHeader.FIELDCAPTION("Purchaser Code"),
                  FORMAT(PurchaseHeader."Document Type"),PurchaseHeader."No."));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814620` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814621` — `UserSetup.SETRANGE("Salespers./Purch. Code",PurchaseHeader."Purchaser Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814623-2814624` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814634` — `UserSetup.RESET;`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814635` — `UserSetup.SETCURRENTKEY("User ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814636` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814637-2814639` — `REPEAT
                      IF NOT UserSetup.FINDFIRST THEN
                        ERROR(Text006,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814644` — `UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814653` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814664` — `ERROR(GetQuoteErrorText(ApprovalTemplates,PurchaseHeader));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814666` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814667` — `UserSetup.SETRANGE("Salespers./Purch. Code",PurchaseHeader."Purchaser Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814669-2814670` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814671` — `UserSetup.RESET;`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814672` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814674` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup."Unlimited Request Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Request Amount Approval Limit") OR
                      (UserSetup."Request Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814684-2814685` — `REPEAT
                      UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814687` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814699` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814709` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814710` — `UserSetup.SETRANGE("Salespers./Purch. Code",PurchaseHeader."Purchaser Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814712-2814713` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814720` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814732` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814734` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814749` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814751` — `ERROR(Text005,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814762` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814773` — `ERROR(GetQuoteErrorText(ApprovalTemplates,PurchaseHeader));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814775` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814777` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814788` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814790` — `ERROR(Text005,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814801` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814819` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814832` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814840` — `ERROR(Text027);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814844` — `EXIT(TRUE);`

---

### Codeunit 439.FindApproverSales

- Depth: 0
- Call path: Codeunit 439.FindApproverSales
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 42

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 3 |
| Table 464 | READ | 2 |
| Table 91 | READ | 21 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814339` — `AddApproversTemp.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814340` — `AddApproversTemp.DELETEALL;`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → IF (SalesHeader."Salesperson Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814348-2814349` — `ERROR(STRSUBSTNO(Text022,SalesHeader.FIELDCAPTION("Salesperson Code"),
                  FORMAT(SalesHeader."Document Type"),SalesHeader."No."));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814355` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814356` — `UserSetup.SETRANGE("Salespers./Purch. Code",SalesHeader."Salesperson Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814358-2814359` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814370` — `UserSetup.RESET;`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814371` — `UserSetup.SETCURRENTKEY("User ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814372` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814373-2814375` — `REPEAT
                      IF NOT UserSetup.FINDFIRST THEN
                        ERROR(Text006,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814380` — `UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814390` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_lookup** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814401` — `Cust.GET(SalesHeader."Bill-to Customer No.");`
- **record_calculation** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814402` — `ApprovalTemplates.CALCFIELDS("Additional Approvers");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF (NOT ApprovalTemplates."Additional Approvers") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814404` — `ERROR(Text023);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814413` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814414` — `UserSetup.SETRANGE("Salespers./Purch. Code",SalesHeader."Salesperson Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814416-2814417` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                        UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814423` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814433` — `ERROR(STRSUBSTNO(Text024,FORMAT(ApprovalTemplates."Limit Type")));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814437` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814438` — `UserSetup.SETRANGE("Salespers./Purch. Code",SalesHeader."Salesperson Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814440-2814441` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814449` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814465` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814467` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                   ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                    (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814476-2814477` — `REPEAT
                    UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814479` — `ERROR(Text005,UserSetup."Approver ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814491` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_lookup** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814502` — `Cust.GET(SalesHeader."Bill-to Customer No.");`
- **record_calculation** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814504` — `ApprovalTemplates.CALCFIELDS("Additional Approvers");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF (NOT ApprovalTemplates."Additional Approvers") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814506` — `ERROR(Text023);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814515` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814517` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814523` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814533` — `ERROR(STRSUBSTNO(Text024,FORMAT(ApprovalTemplates."Limit Type")));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814537` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814539` — `ERROR(Text005,USERID);`
- **record_lookup** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814552` — `Cust.GET(SalesHeader."Bill-to Customer No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " → IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814564` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " → IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814572` — `ERROR(Text027);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814577` — `EXIT(TRUE);`

---

### Codeunit 439.FinishApprovalEntryPurchase

- Depth: 0
- Call path: Codeunit 439.FinishApprovalEntryPurchase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |
| Table 38 | REF | 1 |
| Table 38 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT IsOpenStatusSet) THEN → IF (DocReleased) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815675` — `PurchHeader.GET(PurchHeader."Document Type",PurchHeader."No.");`
- **record_write** — IF (DocReleased) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815688` — `PurchHeader.MODIFY(TRUE);`

---

### Codeunit 439.FinishApprovalEntrySales

- Depth: 0
- Call path: Codeunit 439.FinishApprovalEntrySales
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 36 | REF | 1 |
| Table 36 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT IsOpenStatusSet) THEN → IF (DocReleased) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815623` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **record_write** — IF (DocReleased) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815636` — `SalesHeader.MODIFY(TRUE);`

---

### Codeunit 439.GetQuoteErrorText

- Depth: 0
- Call path: Codeunit 439.GetQuoteErrorText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 439.InsertAddApprovers

- Depth: 0
- Call path: Codeunit 439.InsertAddApprovers
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 465 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815258` — `AddApprovers.SETCURRENTKEY("Sequence No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815259` — `AddApprovers.SETRANGE("Approval Code",AppTemplate."Approval Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815260` — `AddApprovers.SETRANGE("Approval Type",AppTemplate."Approval Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815261` — `AddApprovers.SETRANGE("Document Type",AppTemplate."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815262` — `AddApprovers.SETRANGE("Limit Type",AppTemplate."Limit Type");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815266` — `AddApproversTemp.INSERT;`

---

### Codeunit 439.InsertDefaultApprovalCode

- Depth: 0
- Call path: Codeunit 439.InsertDefaultApprovalCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 453 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815328` — `ApprovalCodeRec.INSERT;`

---

### Codeunit 439.InsertDefaultApprovalTemplate

- Depth: 0
- Call path: Codeunit 439.InsertDefaultApprovalTemplate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 464 | WRITE | 14 |

**Source-level effects by branch**

- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text100 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815342` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text102 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815352` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text104 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815362` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text106 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815372` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text108 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815382` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text110 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815392` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text112 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815402` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text114 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815412` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text116 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815422` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text118 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815432` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text120 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815442` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text122 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815452` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text124 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815462` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text126 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815472` — `ApprovalTemplate.INSERT;`

---

### Codeunit 439.IsCreditLimits

- Depth: 0
- Call path: Codeunit 439.IsCreditLimits
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815705` — `EXIT(ApprovalTemplates."Limit Type" = ApprovalTemplates."Limit Type"::"Credit Limits")`

---

### Codeunit 439.MakeApprovalEntry

- Depth: 0
- Call path: Codeunit 439.MakeApprovalEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 439.MakePurchHeaderApprovalEntry

- Depth: 0
- Call path: Codeunit 439.MakePurchHeaderApprovalEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | REF | 1 |

---

### Codeunit 439.MakeSalesHeaderApprovalEntry

- Depth: 0
- Call path: Codeunit 439.MakeSalesHeaderApprovalEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | REF | 1 |

---

### Codeunit 439.MoveApprvalEntryToPosted

- Depth: 0
- Call path: Codeunit 439.MoveApprvalEntryToPosted
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 455 | READ | 5 |
| Table 456 | WRITE | 1 |
| Table 457 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815091` — `PostedApprvlEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815093` — `ApprovalCommentLine.SETRANGE("Table ID","Table ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815094` — `ApprovalCommentLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815095` — `ApprovalCommentLine.SETRANGE("Document No.","Document No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815103` — `PostedApprovalCommentLine.INSERT(TRUE);`

---

### Codeunit 439.PrePostApprovalCheck

- Depth: 0
- Call path: Codeunit 439.PrePostApprovalCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (SalesHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815056` — `EXIT(PrePostApprovalCheckSales(SalesHeader));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815057` — `EXIT(PrePostApprovalCheckPurch(PurchaseHeader));`

---

### Codeunit 439.PrePostApprovalCheckPurch

- Depth: 0
- Call path: Codeunit 439.PrePostApprovalCheckPurch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT CheckApprPurchaseDocument(PurchaseHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815072` — `EXIT(TRUE);`
- **error** — IF (NOT (PurchaseHeader.Status IN [PurchaseHeader.Status::Released,PurchaseHeader.Status::"Pending Prepayment"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815074` — `ERROR(Text013,PurchaseHeader."Document Type",PurchaseHeader."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815075` — `EXIT(TRUE);`

---

### Codeunit 439.PrePostApprovalCheckSales

- Depth: 0
- Call path: Codeunit 439.PrePostApprovalCheckSales
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT CheckApprSalesDocument(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815063` — `EXIT(TRUE);`
- **error** — IF (NOT (SalesHeader.Status IN [SalesHeader.Status::Released,SalesHeader.Status::"Pending Prepayment"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815065` — `ERROR(Text013,SalesHeader."Document Type",SalesHeader."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815066` — `EXIT(TRUE);`

---

### Codeunit 439.PurchaseLines

- Depth: 0
- Call path: Codeunit 439.PurchaseLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814589-2814591` — `REPEAT
            IF (Quantity <> 0) AND ("Line Amount" <> 0) THEN
              EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814594` — `EXIT(FALSE);`

---

### Codeunit 439.RejectApprovalRequest

- Depth: 0
- Call path: Codeunit 439.RejectApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 4 |
| Table 38 | READ | 4 |
| Table 452 | READ | 1 |
| Table 454 | READ | 7 |
| Table 36 | REF | 1 |
| Table 454 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814967` — `ApprovalSetup.GET;`
- **record_write** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814971` — `ApprovalEntry.MODIFY;`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814974` — `ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814975` — `ApprovalEntry.SETRANGE("Table ID",ApprovalEntry."Table ID");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814976` — `ApprovalEntry.SETRANGE("Document Type",ApprovalEntry."Document Type");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814977` — `ApprovalEntry.SETRANGE("Document No.",ApprovalEntry."Document No.");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814978` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Canceled,ApprovalEntry.Status::Rejected);`
- **record_write** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814990` — `ApprovalEntry.MODIFY;`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814997` — `SalesHeader.SETCURRENTKEY("Document Type","No.");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814998` — `SalesHeader.SETRANGE("Document Type",ApprovalEntry."Document Type");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814999` — `SalesHeader.SETRANGE("No.",ApprovalEntry."Document No.");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815003` — `PurchaseHeader.SETCURRENTKEY("Document Type","No.");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815004` — `PurchaseHeader.SETRANGE("Document Type",ApprovalEntry."Document Type");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815005` — `PurchaseHeader.SETRANGE("No.",ApprovalEntry."Document No.");`

---

### Codeunit 439.SalesLines

- Depth: 0
- Call path: Codeunit 439.SalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814316` — `SalesLines.SETCURRENTKEY("Document Type","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814317` — `SalesLines.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814318` — `SalesLines.SETRANGE("Document No.",SalesHeader."No.");`
- **exit** — IF (SalesLines.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814320-2814322` — `REPEAT
          IF (SalesLines.Quantity <> 0) AND (SalesLines."Line Amount" <> 0) THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814325` — `EXIT(FALSE);`

---

### Codeunit 439.SendPurchaseApprovalRequest

- Depth: 0
- Call path: Codeunit 439.SendPurchaseApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |
| Table 464 | READ | 6 |
| Table 38 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814168-2814170` — `WITH PurchaseHeader DO BEGIN
        IF Status <> Status::Open THEN
          EXIT(FALSE);`
- **error** — IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814173` — `ERROR(Text004);`
- **error** — IF (NOT PurchLinesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814176` — `ERROR(Text015,FORMAT("Document Type"),"No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814180` — `TemplateRec.SETCURRENTKEY("Table ID","Document Type",Enabled);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814181` — `TemplateRec.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814182` — `TemplateRec.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814183` — `TemplateRec.SETRANGE(Enabled,TRUE);`
- **error** — IF (TemplateRec.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814185-2814188` — `REPEAT
            IF TemplateRec."Limit Type" = TemplateRec."Limit Type"::"Credit Limits" THEN BEGIN
              ERROR(STRSUBSTNO(Text025,FORMAT(TemplateRec."Limit Type"),FORMAT("Document Type"),
                  "No."));`
- **error** — IF (TemplateRec.FIND('-')) ELSE → IF (NOT FindApproverPurchase(PurchaseHeader,ApprovalSetup,TemplateRec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814191` — `ERROR(Text010);`
- **message** — CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestPurchasePrepayment(PurchaseHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814198-2814202` — `MESSAGE(
                  UnpostedPrepaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestPurchasePrepayment(PurchaseHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814204` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — CASE (MessageType) = MessageType::AutomaticPayment → IF (TestPurchasePayment(PurchaseHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814207-2814211` — `MESSAGE(
                  UnpostedPaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — CASE (MessageType) = MessageType::AutomaticPayment → IF (TestPurchasePayment(PurchaseHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814213` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — CASE (MessageType) = MessageType::AutomaticRelease (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814215` — `MESSAGE(Text003,"Document Type","No.");`
- **message** — CASE (MessageType) = MessageType::RequiresApproval (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814217` — `MESSAGE(Text001,"Document Type","No.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814220` — `ERROR(STRSUBSTNO(Text129,"Document Type"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814221` — `EXIT(TRUE);`

---

### Codeunit 439.SendRejectionMail

- Depth: 0
- Call path: Codeunit 439.SendRejectionMail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 38 | READ | 1 |
| Table 36 | REF | 1 |
| Table 38 | REF | 1 |

---

### Codeunit 439.SendSalesApprovalRequest

- Depth: 0
- Call path: Codeunit 439.SendSalesApprovalRequest
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |
| Table 464 | READ | 7 |
| Table 36 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814050-2814052` — `WITH SalesHeader DO BEGIN
        IF Status <> Status::Open THEN
          EXIT(FALSE);`
- **error** — IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814055` — `ERROR(Text004);`
- **error** — IF (NOT SalesLinesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814058` — `ERROR(Text015,FORMAT("Document Type"),"No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814063` — `TemplateRec.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814066` — `TemplateRec.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814067` — `TemplateRec.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814068` — `TemplateRec.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814070` — `TemplateRec.SETRANGE(TemplateRec."Department Code","Shortcut Dimension 1 Code");`
- **error** — IF (TemplateRec.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814073-2814075` — `REPEAT
            IF NOT FindApproverSales(SalesHeader,ApprovalSetup,TemplateRec) THEN
              ERROR(Text010);`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestSalesPrepayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814081-2814085` — `MESSAGE(
                  UnpostedPrepaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestSalesPrepayment(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814087` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPayment → IF (TestSalesPayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814090-2814094` — `MESSAGE(
                  UnpostedPaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPayment → IF (TestSalesPayment(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814096` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticRelease (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814098` — `MESSAGE(Text003,"Document Type","No.");`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::RequiresApproval (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814100` — `MESSAGE(Text001,"Document Type","No.");`
- **error** — IF (TemplateRec.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814103` — `ERROR(STRSUBSTNO(Text129,"Document Type"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814104` — `EXIT(TRUE);`

---

### Codeunit 439.SetupDefualtApprovals

- Depth: 0
- Call path: Codeunit 439.SetupDefualtApprovals
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 453 | READ | 3 |
| Table 464 | READ | 1 |
| Table 36 | REF | 1 |
| Table 38 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — IF (NOT ApprovalCode.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815293` — `Object.SETRANGE(Type,Object.Type::Table);`
- **record_filter** — IF (NOT ApprovalCode.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815294` — `Object.SETRANGE(ID,DATABASE::"Sales Header");`
- **record_filter** — IF (NOT ApprovalCode.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815305` — `Object.SETRANGE(ID,DATABASE::"Purchase Header");`

---

### Codeunit 439.TestPurchasePayment

- Depth: 0
- Call path: Codeunit 439.TestPurchasePayment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 122 | READ | 5 |
| Table 25 | READ | 5 |
| Table 312 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815550` — `PurchaseSetup.GET;`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815552` — `PurchaseInvHeader.SETCURRENTKEY("Prepayment Order No.","Prepayment Invoice");`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815553` — `PurchaseInvHeader.SETRANGE("Prepayment Order No.",PurchaseHeader."No.");`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815554` — `PurchaseInvHeader.SETRANGE("Prepayment Invoice",TRUE);`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN → IF (PurchaseInvHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815556-2815557` — `REPEAT
            VendLedgerEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815558` — `VendLedgerEntry.SETRANGE("Document Type",VendLedgerEntry."Document Type"::Invoice);`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815559` — `VendLedgerEntry.SETRANGE("Document No.",PurchaseInvHeader."No.");`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815560` — `VendLedgerEntry.SETFILTER("Remaining Amt. (LCY)",'<>%1',0);`
- **exit** — IF (EntryFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815566` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815568` — `EXIT(FALSE);`

---

### Codeunit 439.TestPurchasePrepayment

- Depth: 0
- Call path: Codeunit 439.TestPurchasePrepayment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815495` — `PurchaseLines.SETRANGE("Document Type",PurchaseHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815496` — `PurchaseLines.SETRANGE("Document No.",PurchaseHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815497` — `PurchaseLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- **exit** — IF (PurchaseLines.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815499-2815501` — `REPEAT
          IF PurchaseLines."Prepmt. Amt. Inv." <> PurchaseLines."Prepmt. Line Amount" THEN
            EXIT(TRUE);`

---

### Codeunit 439.TestSalesPayment

- Depth: 0
- Call path: Codeunit 439.TestSalesPayment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 5 |
| Table 21 | READ | 5 |
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815521` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815523` — `SalesInvHeader.SETCURRENTKEY("Prepayment Order No.","Prepayment Invoice");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815524` — `SalesInvHeader.SETRANGE("Prepayment Order No.",SalesHeader."No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815525` — `SalesInvHeader.SETRANGE("Prepayment Invoice",TRUE);`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN → IF (SalesInvHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815527-2815528` — `REPEAT
            CustLedgerEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815529` — `CustLedgerEntry.SETRANGE("Document Type",CustLedgerEntry."Document Type"::Invoice);`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815530` — `CustLedgerEntry.SETRANGE("Document No.",SalesInvHeader."No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815531` — `CustLedgerEntry.SETFILTER("Remaining Amt. (LCY)",'<>%1',0);`
- **exit** — IF (EntryFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815537` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815539` — `EXIT(FALSE);`

---

### Codeunit 439.TestSalesPrepayment

- Depth: 0
- Call path: Codeunit 439.TestSalesPrepayment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815481` — `SalesLines.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815482` — `SalesLines.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815483` — `SalesLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- **exit** — IF (SalesLines.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815485-2815487` — `REPEAT
          IF SalesLines."Prepmt. Amt. Inv." <> SalesLines."Prepmt. Line Amount" THEN
            EXIT(TRUE);`

---

### Codeunit 439.TestSetup

- Depth: 0
- Call path: Codeunit 439.TestSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |

**Source-level effects by branch**

- **error** — IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815510` — `ERROR(Text004);`

---

### Codeunit 414.Reopen

- Depth: 1
- Call path: Codeunit 439.RejectApprovalRequest → Codeunit 414.Reopen
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802361-2802363` — `WITH SalesHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`

---

### Codeunit 415.Reopen

- Depth: 1
- Call path: Codeunit 439.RejectApprovalRequest → Codeunit 415.Reopen
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802799-2802801` — `WITH PurchHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`
- **error** — IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802805` — `ERROR('Untuk reopen PO ini silakan terlebih dahulu minta reject kepada %1',PurchHeader."Approval Now" );`

---

### Codeunit 440.SendMail

- Depth: 1
- Call path: Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SendPurchaseApprovalsMail

- Depth: 1
- Call path: Codeunit 439.ApproveApprovalRequest → Codeunit 440.SendPurchaseApprovalsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SendPurchaseCancellationsMail

- Depth: 1
- Call path: Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SendPurchaseDelegationsMail

- Depth: 1
- Call path: Codeunit 439.DelegateApprovalRequest → Codeunit 440.SendPurchaseDelegationsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SendPurchaseRejectionsMail

- Depth: 1
- Call path: Codeunit 439.SendRejectionMail → Codeunit 440.SendPurchaseRejectionsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 454 | READ | 1 |
| Table 455 | READ | 6 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816075` — `ApprovalEntry.CALCFIELDS(Comment);`
- **record_filter** — IF (ApprovalEntry.Comment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816077` — `AppCommentLine.SETCURRENTKEY("Table ID","Document Type","Document No.");`
- **record_filter** — IF (ApprovalEntry.Comment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816078` — `AppCommentLine.SETRANGE("Table ID",ApprovalEntry."Table ID");`
- **record_filter** — IF (ApprovalEntry.Comment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816079` — `AppCommentLine.SETRANGE("Document Type",ApprovalEntry."Document Type");`
- **record_filter** — IF (ApprovalEntry.Comment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816080` — `AppCommentLine.SETRANGE("Document No.",ApprovalEntry."Document No.");`

---

### Codeunit 440.SendSalesApprovalsMail

- Depth: 1
- Call path: Codeunit 439.ApproveApprovalRequest → Codeunit 440.SendSalesApprovalsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SendSalesCancellationsMail

- Depth: 1
- Call path: Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SendSalesDelegationsMail

- Depth: 1
- Call path: Codeunit 439.DelegateApprovalRequest → Codeunit 440.SendSalesDelegationsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SendSalesRejectionsMail

- Depth: 1
- Call path: Codeunit 439.SendRejectionMail → Codeunit 440.SendSalesRejectionsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 454 | READ | 1 |
| Table 455 | READ | 6 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816008` — `ApprovalEntry.CALCFIELDS(Comment);`
- **record_filter** — IF (ApprovalEntry.Comment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816010` — `AppCommentLine.SETCURRENTKEY("Table ID","Document Type","Document No.");`
- **record_filter** — IF (ApprovalEntry.Comment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816011` — `AppCommentLine.SETRANGE("Table ID",ApprovalEntry."Table ID");`
- **record_filter** — IF (ApprovalEntry.Comment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816012` — `AppCommentLine.SETRANGE("Document Type",ApprovalEntry."Document Type");`
- **record_filter** — IF (ApprovalEntry.Comment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816013` — `AppCommentLine.SETRANGE("Document No.",ApprovalEntry."Document No.");`

---

### Codeunit 80.GetSalesLines

- Depth: 1
- Call path: Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.SumSalesLinesTemp

- Depth: 1
- Call path: Codeunit 439.CalcSalesDocAmount → Codeunit 80.SumSalesLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.GetPurchLines

- Depth: 1
- Call path: Codeunit 439.CalcPurchaseDocAmount → Codeunit 90.GetPurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.SumPurchLinesTemp

- Depth: 1
- Call path: Codeunit 439.CalcPurchaseDocAmount → Codeunit 90.SumPurchLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 18.CalcAvailableCredit

- Depth: 1
- Call path: Codeunit 439.CheckCreditLimit → Table 18.CalcAvailableCredit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:4329` — `EXIT(CalcAvailableCreditCommon(FALSE));`

---

### Table 36.CheckCustomerCreated

- Depth: 1
- Call path: Codeunit 439.ApproveApprovalRequest → Table 36.CheckCustomerCreated
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5050 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:13442` — `EXIT(TRUE);`
- **exit** — IF (Prompt) THEN → IF (NOT CONFIRM(Text035,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:13446` — `EXIT(FALSE);`
- **record_lookup** — IF ("Sell-to Customer No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:13451` — `Cont.GET("Sell-to Contact No.");`
- **commit** — IF ("Sell-to Customer No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:13453` — `COMMIT;`
- **record_lookup** — IF ("Bill-to Customer No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:13460` — `Cont.GET("Bill-to Contact No.");`
- **commit** — IF ("Bill-to Customer No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:13462` — `COMMIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:13466` — `EXIT(("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> ''));`

---

### Codeunit 400.AddCC

- Depth: 2
- Call path: Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 400.AddCC
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798381` — `ERROR(Text003,Result);`

---

### Codeunit 400.AppendBody

- Depth: 2
- Call path: Codeunit 439.ApproveApprovalRequest → Codeunit 440.SendPurchaseApprovalsMail → Codeunit 400.AppendBody
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798400` — `ERROR(Text003,Result);`

---

### Codeunit 400.CreateMessage

- Depth: 2
- Call path: Codeunit 439.ApproveApprovalRequest → Codeunit 440.SendPurchaseApprovalsMail → Codeunit 400.CreateMessage
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 409 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798321` — `SMTPMailSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798322` — `SMTPMailSetup.TESTFIELD("SMTP Server");`

---

### Codeunit 400.Send

- Depth: 2
- Call path: Codeunit 439.ApproveApprovalRequest → Codeunit 440.SendPurchaseApprovalsMail → Codeunit 400.Send
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT TrySend) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798361` — `ERROR(Text003,SendResult+' : '+RecipientList);`

---

### Codeunit 414.ReopenATOs

- Depth: 2
- Call path: Codeunit 439.RejectApprovalRequest → Codeunit 414.Reopen → Codeunit 414.ReopenATOs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802521` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802522` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`

---

### Codeunit 440.BuildCommentLine

- Depth: 2
- Call path: Codeunit 439.SendRejectionMail → Codeunit 440.SendPurchaseRejectionsMail → Codeunit 440.BuildCommentLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.FillPurchaseTemplate

- Depth: 2
- Call path: Codeunit 439.ApproveApprovalRequest → Codeunit 440.SendPurchaseApprovalsMail → Codeunit 440.FillPurchaseTemplate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.FillSalesTemplate

- Depth: 2
- Call path: Codeunit 439.ApproveApprovalRequest → Codeunit 440.SendSalesApprovalsMail → Codeunit 440.FillSalesTemplate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.GetEmailAddress

- Depth: 2
- Call path: Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 440.GetEmailAddress
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816278` — `UserSetup.GET(AppEntry."Sender ID");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816279` — `UserSetup.TESTFIELD("E-Mail");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816281` — `UserSetup.GET(AppEntry."Approver ID");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816282` — `UserSetup.TESTFIELD("E-Mail");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816284` — `UserSetup.GET(USERID);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816285` — `UserSetup.TESTFIELD("E-Mail");`

---

### Codeunit 440.SetTemplate

- Depth: 2
- Call path: Codeunit 439.ApproveApprovalRequest → Codeunit 440.SendPurchaseApprovalsMail → Codeunit 440.SetTemplate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816457` — `AppSetup.GET;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816458` — `AppSetup.CALCFIELDS("Approval Template");`
- **error** — IF (NOT AppSetup."Approval Template".HASVALUE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2816460` — `ERROR(Text040);`

---

### Codeunit 5771.Reopen

- Depth: 2
- Call path: Codeunit 439.RejectApprovalRequest → Codeunit 414.Reopen → Codeunit 5771.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 8 |
| Table 37 | REF | 1 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889698` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889699` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889700` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889701` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889702` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889703` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889704` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889709` — `WhseRqst.MODIFY;`

---

### Codeunit 5772.Reopen

- Depth: 2
- Call path: Codeunit 439.RejectApprovalRequest → Codeunit 415.Reopen → Codeunit 5772.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 8 |
| Table 39 | REF | 1 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889848` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889849` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889850` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889851` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889852` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889853` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889854` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889858` — `WhseRqst.MODIFY;`

---

### Codeunit 80.CreatePrepaymentLines

- Depth: 2
- Call path: Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 252 | READ | 1 |
| Table 37 | READ | 3 |
| Table 113 | REF | 1 |
| Table 37 | WRITE | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770377` — `EXIT;`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770423` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770424` — `GenPostingSetup.TESTFIELD("Sales Prepayments Account");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770426` — `GLAcc.GET(GenPostingSetup."Sales Prepayments Account");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770429` — `TempPrepmtSalesLine.SETRANGE("No.",GLAcc."No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770430` — `TempPrepmtSalesLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770431` — `TempLineFound := TempPrepmtSalesLine.FINDFIRST;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770438-2770439` — `TempPrepmtSalesLine.VALIDATE(
                  "Unit Price",TempPrepmtSalesLine."Unit Price" + "Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770440` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770444` — `TempPrepmtSalesLine.MODIFY;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE → IF (CompleteFunctionality) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770452` — `TempPrepmtSalesLine.VALIDATE(Type,TempPrepmtSalesLine.Type::"G/L Account")`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770455` — `TempPrepmtSalesLine.VALIDATE("No.",GenPostingSetup."Sales Prepayments Account");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770457` — `TempPrepmtSalesLine.VALIDATE(Quantity,-1);`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770461` — `TempPrepmtSalesLine.VALIDATE("Unit Price","Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770462` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770471` — `TempPrepmtSalesLine.INSERT;`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770484` — `TempPrepmtSalesLine.INSERT;`

---

### Codeunit 80.MergeSaleslines

- Depth: 2
- Call path: Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.MergeSaleslines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770808` — `MergedSalesline.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770817` — `MergedSalesline.INSERT;`

---

### Codeunit 80.SumSalesLines2

- Depth: 2
- Call path: Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 37 | READ | 4 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768856` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768860` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768862` — `OldSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768863` — `OldSalesLine.SETRANGE("Document No.","No.");`
- **record_write** — IF (InsertSalesLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768904` — `NewSalesLine.INSERT;`

---

### Codeunit 90.CreatePrepmtLines

- Depth: 2
- Call path: Codeunit 439.CalcPurchaseDocAmount → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 252 | READ | 1 |
| Table 39 | READ | 4 |
| Table 123 | REF | 1 |
| Table 39 | WRITE | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779273` — `EXIT;`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779322` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779323` — `GenPostingSetup.TESTFIELD("Purch. Prepayments Account");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779325` — `GLAcc.GET(GenPostingSetup."Purch. Prepayments Account");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779328` — `TempPrepmtPurchLine.SETRANGE("No.",GLAcc."No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779329` — `TempPrepmtPurchLine.SETRANGE("Job No.","Job No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779330` — `TempPrepmtPurchLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779331` — `TempLineFound := TempPrepmtPurchLine.FINDFIRST;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779338-2779339` — `TempPrepmtPurchLine.VALIDATE(
                  "Direct Unit Cost",TempPrepmtPurchLine."Direct Unit Cost" + "Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779340` — `TempPrepmtPurchLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779344` — `TempPrepmtPurchLine.MODIFY;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE → IF (CompleteFunctionality) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779352` — `TempPrepmtPurchLine.VALIDATE(Type,TempPrepmtPurchLine.Type::"G/L Account")`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779355` — `TempPrepmtPurchLine.VALIDATE("No.",GenPostingSetup."Purch. Prepayments Account");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779356` — `TempPrepmtPurchLine.VALIDATE(Quantity,-1);`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779360` — `TempPrepmtPurchLine.VALIDATE("Direct Unit Cost","Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779361` — `TempPrepmtPurchLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779373` — `TempPrepmtPurchLine.INSERT;`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779386` — `TempPrepmtPurchLine.INSERT;`

---

### Codeunit 90.MergePurchLines

- Depth: 2
- Call path: Codeunit 439.CalcPurchaseDocAmount → Codeunit 90.GetPurchLines → Codeunit 90.MergePurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779710` — `MergedPurchLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779719` — `MergedPurchLine.INSERT;`

---

### Codeunit 90.SumPurchLines2

- Depth: 2
- Call path: Codeunit 439.CalcPurchaseDocAmount → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |
| Table 39 | READ | 4 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777819` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777823` — `PurchSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777825` — `OldPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777826` — `OldPurchLine.SETRANGE("Document No.","No.");`
- **record_write** — IF (InsertPurchLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777859` — `NewPurchLine.INSERT;`

---

### Table 18.CalcAvailableCreditCommon

- Depth: 2
- Call path: Codeunit 439.CheckCreditLimit → Table 18.CalcAvailableCredit → Table 18.CalcAvailableCreditCommon
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF ("Credit Limit (LCY)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:4340` — `EXIT(0);`
- **exit** — IF (CalledFromUI) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:4342` — `EXIT("Credit Limit (LCY)" - GetTotalAmountLCYUI);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:4343` — `EXIT("Credit Limit (LCY)" - GetTotalAmountLCY);`

---

### Table 5050.CreateCustomer

- Depth: 2
- Call path: Codeunit 439.ApproveApprovalRequest → Table 36.CheckCustomerCreated → Table 5050.CreateCustomer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 352 | READ | 4 |
| Table 5050 | READ | 1 |
| Table 5054 | READ | 3 |
| Table 5079 | READ | 1 |
| Table 5105 | READ | 1 |
| Table 18 | REF | 1 |
| Table 5105 | REF | 1 |
| Table 18 | WRITE | 3 |
| Table 352 | WRITE | 1 |
| Table 5054 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114964` — `RMSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114965` — `RMSetup.TESTFIELD("Bus. Rel. Code for Customers");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114967` — `ContBusRel.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114968` — `ContBusRel.SETRANGE("Contact No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114969` — `ContBusRel.SETRANGE("Link to Table",ContBusRel."Link to Table"::Customer);`
- **error** — IF (ContBusRel.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114971-114973` — `ERROR(
          Text019,
          TABLECAPTION,"No.",ContBusRel.TABLECAPTION,ContBusRel."Link to Table",ContBusRel."No.");`
- **record_lookup** — IF (CustomerTemplate <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114976` — `CustTemplate.GET(CustomerTemplate);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114980` — `Cust.INSERT(TRUE);`
- **record_lookup** — IF (Type = Type::Company) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114986` — `ContComp.GET("Company No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114992` — `ContBusRel.INSERT(TRUE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114996` — `Cust.GET(ContBusRel."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114997` — `Cust.VALIDATE(Name,"Company Name");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114998` — `Cust.MODIFY;`
- **record_write** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:115014` — `Cust.MODIFY;`
- **record_filter** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:115016` — `DefaultDim.SETRANGE("Table ID",DATABASE::"Customer Template");`
- **record_filter** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:115017` — `DefaultDim.SETRANGE("No.",CustTemplate.Code);`
- **record_validation** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:115022` — `DefaultDim2.VALIDATE("Table ID",DATABASE::Customer);`
- **record_validation** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:115024` — `DefaultDim2.VALIDATE("Dimension Code",DefaultDim."Dimension Code");`
- **record_validation** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:115025` — `DefaultDim2.VALIDATE("Dimension Value Code",DefaultDim."Dimension Value Code");`
- **record_write** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:115027` — `DefaultDim2.INSERT(TRUE);`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:115033` — `MESSAGE(Text009,Cust.TABLECAPTION,Cust."No.");`

---

## 4. Condition-to-data lineage

### Codeunit 439.ApproveApprovalRequest

IF condition: ApprovalEntry."Table ID" <> 0
- Source: AllObjects.txt:2814912
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalEntry."Table ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry."Table ID" = DATABASE::"Sales Header"
- Source: AllObjects.txt:2814913
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: AllObjects.txt:2814914
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesHeader.CheckCustomerCreated(TRUE)
- Source: AllObjects.txt:2814915
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextApprovalEntry.FINDFIRST
- Source: AllObjects.txt:2814926
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True
    - Unresolved incoming values: NextApprovalEntry.FINDFIRST
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False
    - Unresolved incoming values: NextApprovalEntry.FINDFIRST
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False
    - Unresolved incoming values: NextApprovalEntry.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextApprovalEntry.Status = NextApprovalEntry.Status::Open
- Source: AllObjects.txt:2814927
- Table field references:
  - NextApprovalEntry -> Table 454 (Approval Entry).Status [Field 9, Option]
- Option member: Status::Open - resolved; allowed values: Created, Open, Canceled, Rejected, Approved
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True
    - Unresolved incoming values: NextApprovalEntry.Status
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True
    - Unresolved incoming values: NextApprovalEntry.Status
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True
    - Unresolved incoming values: NextApprovalEntry.Status
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.GET
- Source: AllObjects.txt:2814935
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True
    - Unresolved incoming values: ApprovalSetup.GET
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True
    - Unresolved incoming values: ApprovalSetup.GET
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True
    - Unresolved incoming values: ApprovalSetup.GET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Approvals
- Source: AllObjects.txt:2814936
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Approvals [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 2: IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry."Table ID" = DATABASE::"Sales Header"
- Source: AllObjects.txt:2814937
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 2: IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 3: IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")
- Source: AllObjects.txt:2814938
- Table field references:
  - NextApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - NextApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - Incoming path 2: IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - Incoming path 3: IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")
- Source: AllObjects.txt:2814941
- Table field references:
  - NextApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - NextApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - Incoming path 2: IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - Incoming path 3: IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry."Table ID" = DATABASE::"Sales Header"
- Source: AllObjects.txt:2814946
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 2: IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 3: IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - 49 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: AllObjects.txt:2814947
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - Incoming path 2: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - Incoming path 3: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - 49 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: AllObjects.txt:2814950
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - Incoming path 2: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - Incoming path 3: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - 49 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.CancelPurchaseApprovalRequest

IF condition: PurchaseHeader.Status <> PurchaseHeader.Status::Released
- Source: AllObjects.txt:2814234
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalSetup.GET
- Source: AllObjects.txt:2814235
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FIND('-')
- Source: AllObjects.txt:2814245
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Source: AllObjects.txt:2814255
- Table field references:
  - ApprovalSetup.Cancellations AND ShowMessage AND SendMail: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MailCreated
- Source: AllObjects.txt:2814261
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 2814257)
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 2814257)
  - Incoming path 3: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False
    - Unresolved incoming values: MailCreated
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))
- Source: AllObjects.txt:2814267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - Incoming path 3: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowMessage
- Source: AllObjects.txt:2814271
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - Incoming path 3: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - 18 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.CancelSalesApprovalRequest

IF condition: SalesHeader.Status <> SalesHeader.Status::Released
- Source: AllObjects.txt:2814117
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalSetup.GET
- Source: AllObjects.txt:2814118
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FIND('-')
- Source: AllObjects.txt:2814128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Source: AllObjects.txt:2814138
- Table field references:
  - ApprovalSetup.Cancellations AND ShowMessage AND SendMail: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MailCreated
- Source: AllObjects.txt:2814144
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 2814140)
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 2814140)
  - Incoming path 3: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False
    - Unresolved incoming values: MailCreated
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))
- Source: AllObjects.txt:2814150
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - Incoming path 3: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowMessage
- Source: AllObjects.txt:2814154
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - Incoming path 3: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - 18 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.CheckAddApprovers

IF condition: AppTemplate."Additional Approvers"
- Source: AllObjects.txt:2815282
- Table field references:
  - AppTemplate -> Table 464 (Approval Templates).Additional Approvers [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AppTemplate."Additional Approvers"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.CheckCreditLimit

IF condition: NOT Customer.GET(SalesHeader."Bill-to Customer No.")
- Source: AllObjects.txt:2815274
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Bill-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.CopyApprovalEntryQuoteToOrder

IF condition: FromApprovalEntry.FINDSET
- Source: AllObjects.txt:2815119
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromApprovalEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromApprovalCommentLine.FINDSET
- Source: AllObjects.txt:2815130
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromApprovalEntry.FINDSET) = True
    - Unresolved incoming values: FromApprovalCommentLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.DelegateApprovalRequest

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2815021
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalSetup.GET
- Source: AllObjects.txt:2815023
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: ApprovalSetup.GET
  - Incoming path 2: IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.Substitute <> ''
- Source: AllObjects.txt:2815026
- Table field references:
  - UserSetup -> Table 91 (User Setup).Substitute [Field 16, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT ApprovalSetup.GET) = True
    - Unresolved incoming values: UserSetup.Substitute
  - Incoming path 2: IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT ApprovalSetup.GET) = True
    - Unresolved incoming values: UserSetup.Substitute
  - Incoming path 3: IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT ApprovalSetup.GET) = False
    - Unresolved incoming values: UserSetup.Substitute
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.FINDFIRST
- Source: AllObjects.txt:2815028
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (UserSetup.Substitute <> '') = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT ApprovalSetup.GET) = True -> IF (UserSetup.Substitute <> '') = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 3: IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (UserSetup.Substitute <> '') = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalEntry."Table ID"
- Source: AllObjects.txt:2815034
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Delegations
- Source: AllObjects.txt:2815037
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Delegations [Field 9, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT ApprovalSetup.GET) = False -> IF (UserSetup.Substitute <> '') = True -> IF (UserSetup.FINDFIRST) = True -> CASE ApprovalEntry."Table ID" IN (DATABASE::"Sales Header")
    - Unresolved incoming values: ApprovalSetup.Delegations
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: AllObjects.txt:2815038
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT ApprovalSetup.GET) = False -> IF (UserSetup.Substitute <> '') = True -> IF (UserSetup.FINDFIRST) = True -> CASE ApprovalEntry."Table ID" IN (DATABASE::"Sales Header") -> IF (ApprovalSetup.Delegations) = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Delegations
- Source: AllObjects.txt:2815043
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Delegations [Field 9, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT ApprovalSetup.GET) = False -> IF (UserSetup.Substitute <> '') = True -> IF (UserSetup.FINDFIRST) = True -> CASE ApprovalEntry."Table ID" IN (DATABASE::"Purchase Header")
    - Unresolved incoming values: ApprovalSetup.Delegations
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: AllObjects.txt:2815044
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT ApprovalSetup.GET) = False -> IF (UserSetup.Substitute <> '') = True -> IF (UserSetup.FINDFIRST) = True -> CASE ApprovalEntry."Table ID" IN (DATABASE::"Purchase Header") -> IF (ApprovalSetup.Delegations) = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.DeleteApprovalCommentLine

IF condition: ApprovalCommentLine.FINDFIRST
- Source: AllObjects.txt:2815164
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalCommentLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.DeleteApprovalEntry

IF condition: ApprovalEntry.FINDFIRST
- Source: AllObjects.txt:2815153
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.DeletePostedApprovalEntry

IF condition: PostedApprovalEntry.FINDFIRST
- Source: AllObjects.txt:2815175
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedApprovalEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.DeletePostedApprvlCommentLine

IF condition: PostedApprovalCommentLine.FINDFIRST
- Source: AllObjects.txt:2815185
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedApprovalCommentLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.FindApproverPurchase

CASE condition: ApprovalTemplates."Approval Type"
- Source: AllObjects.txt:2814610
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Approval Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Purchaser Code" = ''
- Source: AllObjects.txt:2814613
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Purchaser Code [Field 43, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser")
    - Unresolved incoming values: PurchaseHeader."Purchaser Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: AllObjects.txt:2814617
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814622
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR                       (UserSetup."Purchase Amount Approval Limit" = 0))
- Source: AllObjects.txt:2814630
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Purchase Approval [Field 15, Boolean]
  - UserSetup -> Table 91 (User Setup).Purchase Amount Approval Limit [Field 13, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Purchase Approval", ApprovalAmountLCY, UserSetup."Purchase Amount Approval Limit"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserSetup."Unlimited Purchase Approval", ApprovalAmountLCY, UserSetup."Purchase Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814654
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote
- Source: AllObjects.txt:2814663
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Quote - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits")
    - Unresolved incoming values: PurchaseHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814668
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814673
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup."Request Amount Approval Limit") OR                       (UserSetup."Request Amount Approval Limit" = 0))
- Source: AllObjects.txt:2814680
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Request Approval [Field 20, Boolean]
  - UserSetup -> Table 91 (User Setup).Request Amount Approval Limit [Field 19, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Request Approval", ApprovalAmountLCY, UserSetup."Request Amount Approval Limit"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Request Approval", ApprovalAmountLCY, UserSetup."Request Amount Approval Limit"
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Request Approval", ApprovalAmountLCY, UserSetup."Request Amount Approval Limit"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814686
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 3: IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814700
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814711
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814721
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814733
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver)
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: AllObjects.txt:2814736
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR                       (UserSetup."Purchase Amount Approval Limit" = 0))
- Source: AllObjects.txt:2814743
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Purchase Approval [Field 15, Boolean]
  - UserSetup -> Table 91 (User Setup).Purchase Amount Approval Limit [Field 13, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup."Unlimited Purchase Approval", ApprovalAmountLCY, UserSetup."Purchase Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814750
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814763
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = True -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote
- Source: AllObjects.txt:2814772
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Quote - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits")
    - Unresolved incoming values: PurchaseHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814776
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup."Request Amount Approval Limit") OR                       (UserSetup."Request Amount Approval Limit" = 0))
- Source: AllObjects.txt:2814782
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Request Approval [Field 20, Boolean]
  - UserSetup -> Table 91 (User Setup).Request Amount Approval Limit [Field 19, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Request Approval", ApprovalAmountLCY, UserSetup."Request Amount Approval Limit"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Request Approval", ApprovalAmountLCY, UserSetup."Request Amount Approval Limit"
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserSetup."Unlimited Request Approval", ApprovalAmountLCY, UserSetup."Request Amount Approval Limit"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814789
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814802
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApproverId = ''
- Source: AllObjects.txt:2814812
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - ApproverId := UserSetup."Approver ID" (source line 2814811)
      - Upstream UserSetup."Approver ID" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814820
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (ApproverId = '') = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (ApproverId = '') = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814833
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ")
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.FindApproverSales

CASE condition: ApprovalTemplates."Approval Type"
- Source: AllObjects.txt:2814344
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Approval Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Salesperson Code" = ''
- Source: AllObjects.txt:2814347
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Salesperson Code [Field 43, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser")
    - Unresolved incoming values: SalesHeader."Salesperson Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: AllObjects.txt:2814351
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814357
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR                       (UserSetup."Sales Amount Approval Limit" = 0))
- Source: AllObjects.txt:2814366
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Sales Approval [Field 14, Boolean]
  - UserSetup -> Table 91 (User Setup).Sales Amount Approval Limit [Field 12, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval", ApprovalAmountLCY, UserSetup."Sales Amount Approval Limit"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval", ApprovalAmountLCY, UserSetup."Sales Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814391
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."…) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."…) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."…) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalTemplates."Additional Approvers"
- Source: AllObjects.txt:2814403
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Additional Approvers [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits")
    - Unresolved incoming values: ApprovalTemplates."Additional Approvers"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)
- Source: AllObjects.txt:2814407
- Table field references:
  - Cust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814424
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814439
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814450
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: AllObjects.txt:2814461
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814466
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR                     (UserSetup."Sales Amount Approval Limit" = 0))
- Source: AllObjects.txt:2814472
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Sales Approval [Field 14, Boolean]
  - UserSetup -> Table 91 (User Setup).Sales Amount Approval Limit [Field 12, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval", ApprovalAmountLCY, UserSetup."Sales Amount Approval Limit"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval", ApprovalAmountLCY, UserSetup."Sales Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814478
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814492
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalTemplates."Additional Approvers"
- Source: AllObjects.txt:2814505
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Additional Approvers [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits")
    - Unresolved incoming values: ApprovalTemplates."Additional Approvers"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)
- Source: AllObjects.txt:2814509
- Table field references:
  - Cust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814516
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814524
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814538
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApproverId = ''
- Source: AllObjects.txt:2814541
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - ApproverId := UserSetup."Approver ID" (source line 2814540)
      - Upstream UserSetup."Approver ID" has no tracked assignment on this path
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - ApproverId := UserSetup."Approver ID" (source line 2814540)
      - Upstream UserSetup."Approver ID" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCreditLimits(ApprovalTemplates)
- Source: AllObjects.txt:2814553
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ")
    - Unresolved incoming values: ApprovalTemplates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)
- Source: AllObjects.txt:2814554
- Table field references:
  - Cust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True
    - AboveCreditLimitAmountLCY := CheckCreditLimit(SalesHeader) (source line 2814550)
      - Upstream SalesHeader has no tracked assignment on this path
    - Unresolved incoming values: Cust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries
- Source: AllObjects.txt:2814562
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = True
    - Unresolved incoming values: ApprovalTemplates, InsertEntries
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - InsertEntries := TRUE (source line 2814560)
    - Unresolved incoming values: ApprovalTemplates
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = False
    - InsertEntries := FALSE (source line 2814551)
    - Unresolved incoming values: ApprovalTemplates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814565
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = True -> IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = False -> IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.FinishApprovalEntryPurchase

IF condition: FINDSET(TRUE,FALSE)
- Source: AllObjects.txt:2815655
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: AllObjects.txt:2815661
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False
    - Unresolved incoming values: IsOpenStatusSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Approvals
- Source: AllObjects.txt:2815665
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Approvals [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: AllObjects.txt:2815670
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False
    - IsOpenStatusSet := TRUE (source line 2815664)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: AllObjects.txt:2815674
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815673)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815673)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815673)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: AllObjects.txt:2815678
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815673)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815673)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815673)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" = PurchHeader."Document Type"::Order
- Source: AllObjects.txt:2815680
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestPurchasePrepayment(PurchHeader)
- Source: AllObjects.txt:2815681
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True
    - Unresolved incoming values: PurchHeader
  - Incoming path 2: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True
    - Unresolved incoming values: PurchHeader
  - Incoming path 3: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True
    - Unresolved incoming values: PurchHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestPurchasePayment(PurchHeader)
- Source: AllObjects.txt:2815684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True -> IF (TestPurchasePrepayment(PurchHeader)) = False
    - Unresolved incoming values: PurchHeader
  - Incoming path 2: IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True -> IF (TestPurchasePrepayment(PurchHeader)) = False
    - Unresolved incoming values: PurchHeader
  - Incoming path 3: IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True -> IF (TestPurchasePrepayment(PurchHeader)) = False
    - Unresolved incoming values: PurchHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.FinishApprovalEntrySales

IF condition: FINDSET(TRUE,FALSE)
- Source: AllObjects.txt:2815603
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: AllObjects.txt:2815609
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False
    - Unresolved incoming values: IsOpenStatusSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Approvals
- Source: AllObjects.txt:2815613
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Approvals [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: AllObjects.txt:2815618
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False
    - IsOpenStatusSet := TRUE (source line 2815612)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: AllObjects.txt:2815622
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815621)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815621)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815621)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: AllObjects.txt:2815626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815621)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815621)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815621)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: AllObjects.txt:2815628
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPrepayment(SalesHeader)
- Source: AllObjects.txt:2815629
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPayment(SalesHeader)
- Source: AllObjects.txt:2815632
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (TestSalesPrepayment(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (TestSalesPrepayment(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (TestSalesPrepayment(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.InsertAddApprovers

IF condition: AddApprovers.FIND('-')
- Source: AllObjects.txt:2815263
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.InsertDefaultApprovalTemplate

CASE condition: TRUE
- Source: AllObjects.txt:2815333
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.MakeApprovalEntry

IF condition: FINDLAST
- Source: AllObjects.txt:2814872
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApproverId = USERID
- Source: AllObjects.txt:2814887
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: ApproverId, USERID
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: ApproverId, USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.MoveApprvalEntryToPosted

IF condition: ApprovalCommentLine.FIND('-')
- Source: AllObjects.txt:2815096
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.PrePostApprovalCheck

IF condition: SalesHeader."No." <> ''
- Source: AllObjects.txt:2815055
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.PrePostApprovalCheckPurch

IF condition: NOT CheckApprPurchaseDocument(PurchaseHeader)
- Source: AllObjects.txt:2815071
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (PurchaseHeader.Status IN [PurchaseHeader.Status::Released,PurchaseHeader.Status::"Pending Prepayment"])
- Source: AllObjects.txt:2815073
- Table field references:
  - PurchaseHeader.Status IN: unresolved (field_not_found)
  - PurchaseHeader -> Table 38 (Purchase Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Option member: Status::Pending Prepayment - unverified; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckApprPurchaseDocument(PurchaseHeader)) = True
    - Unresolved incoming values: PurchaseHeader.Status IN, PurchaseHeader.Status
  - Incoming path 2: IF (NOT CheckApprPurchaseDocument(PurchaseHeader)) = False
    - Unresolved incoming values: PurchaseHeader.Status IN, PurchaseHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.PrePostApprovalCheckSales

IF condition: NOT CheckApprSalesDocument(SalesHeader)
- Source: AllObjects.txt:2815062
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SalesHeader.Status IN [SalesHeader.Status::Released,SalesHeader.Status::"Pending Prepayment"])
- Source: AllObjects.txt:2815064
- Table field references:
  - SalesHeader.Status IN: unresolved (field_not_found)
  - SalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Option member: Status::Pending Prepayment - unverified; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckApprSalesDocument(SalesHeader)) = True
    - Unresolved incoming values: SalesHeader.Status IN, SalesHeader.Status
  - Incoming path 2: IF (NOT CheckApprSalesDocument(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader.Status IN, SalesHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.PurchaseLines

IF condition: FINDSET
- Source: AllObjects.txt:2814588
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.RejectApprovalRequest

IF condition: ApprovalEntry."Table ID" <> 0
- Source: AllObjects.txt:2814966
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalEntry."Table ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Rejections
- Source: AllObjects.txt:2814972
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Rejections [Field 8, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True
    - Unresolved incoming values: ApprovalSetup.Rejections
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FIND('-')
- Source: AllObjects.txt:2814979
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = True
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = ApprovalEntry.Status::Approved)
- Source: AllObjects.txt:2814982
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Status [Field 9, Option]
- Option member: Status::Open - resolved; allowed values: Created, Open, Canceled, Rejected, Approved
- Option member: Status::Approved - resolved; allowed values: Created, Open, Canceled, Rejected, Approved
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalEntry.Status
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = False -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalEntry.Status
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry.FIND('-')) = False
    - Unresolved incoming values: ApprovalEntry.Status
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Rejections AND SendMail
- Source: AllObjects.txt:2814991
- Table field references:
  - ApprovalSetup.Rejections AND SendMail: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True
    - Unresolved incoming values: ApprovalSetup.Rejections AND SendMail
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True
    - Unresolved incoming values: ApprovalSetup.Rejections AND SendMail
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry.FIND('-')) = False -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True
    - Unresolved incoming values: ApprovalSetup.Rejections AND SendMail
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Rejections
- Source: AllObjects.txt:2814994
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Rejections [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True -> IF (ApprovalSetup.Rejections AND SendMail) = True
    - Unresolved incoming values: ApprovalSetup.Rejections
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True -> IF (ApprovalSetup.Rejections AND SendMail) = True
    - Unresolved incoming values: ApprovalSetup.Rejections
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry.FIND('-')) = False -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True -> IF (ApprovalSetup.Rejections AND SendMail) = True
    - Unresolved incoming values: ApprovalSetup.Rejections
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry."Table ID" = DATABASE::"Sales Header"
- Source: AllObjects.txt:2814996
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True -> IF (ApprovalSetup.Rejections AND SendMail) = True -> IF (ApprovalSetup.Rejections) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True -> IF (ApprovalSetup.Rejections AND SendMail) = True -> IF (ApprovalSetup.Rejections) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry.FIND('-')) = False -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True -> IF (ApprovalSetup.Rejections AND SendMail) = True -> IF (ApprovalSetup.Rejections) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.FINDFIRST
- Source: AllObjects.txt:2815000
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True -> IF (ApprovalSetup.Rejections AND SendMail) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: SalesHeader.FINDFIRST
  - Incoming path 2: IF (ApprovalSetup.Rejections) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True -> IF (ApprovalSetup.Rejections AND SendMail) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: SalesHeader.FINDFIRST
  - Incoming path 3: IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry.FIND('-')) = False -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True -> IF (ApprovalSetup.Rejections AND SendMail) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: SalesHeader.FINDFIRST
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader.FINDFIRST
- Source: AllObjects.txt:2815006
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True -> IF (ApprovalSetup.Rejections AND SendMail) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: PurchaseHeader.FINDFIRST
  - Incoming path 2: IF (ApprovalSetup.Rejections) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True -> IF (ApprovalSetup.Rejections AND SendMail) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: PurchaseHeader.FINDFIRST
  - Incoming path 3: IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry.FIND('-')) = False -> IF ((ApprovalEntry.Status = ApprovalEntry.Status::Open) OR                (ApprovalEntry.Status = Appro…) = True -> IF (ApprovalSetup.Rejections AND SendMail) = True -> IF (ApprovalSetup.Rejections) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: PurchaseHeader.FINDFIRST
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SalesLines

IF condition: SalesLines.FINDSET
- Source: AllObjects.txt:2814319
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLines.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SendPurchaseApprovalRequest

IF condition: NOT ApprovalSetup.GET
- Source: AllObjects.txt:2814172
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchLinesExist
- Source: AllObjects.txt:2814175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True
    - Unresolved incoming values: PurchLinesExist
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False
    - Unresolved incoming values: PurchLinesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TemplateRec.FIND('-')
- Source: AllObjects.txt:2814184
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True -> IF (NOT PurchLinesExist) = True
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False -> IF (NOT PurchLinesExist) = True
  - Incoming path 3: IF (NOT ApprovalSetup.GET) = True -> IF (NOT PurchLinesExist) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FindApproverPurchase(PurchaseHeader,ApprovalSetup,TemplateRec)
- Source: AllObjects.txt:2814190
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True -> IF (NOT PurchLinesExist) = True -> IF (TemplateRec.FIND('-')) = False
    - Unresolved incoming values: PurchaseHeader, ApprovalSetup, TemplateRec
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False -> IF (NOT PurchLinesExist) = True -> IF (TemplateRec.FIND('-')) = False
    - Unresolved incoming values: PurchaseHeader, ApprovalSetup, TemplateRec
  - Incoming path 3: IF (NOT ApprovalSetup.GET) = True -> IF (NOT PurchLinesExist) = False -> IF (TemplateRec.FIND('-')) = False
    - Unresolved incoming values: PurchaseHeader, ApprovalSetup, TemplateRec
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: MessageType
- Source: AllObjects.txt:2814195
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestPurchasePrepayment(PurchaseHeader)
- Source: AllObjects.txt:2814197
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT PurchLinesExist) = False -> IF (TemplateRec.FIND('-')) = False -> IF (NOT FindApproverPurchase(PurchaseHeader,ApprovalSetup,TemplateRec)) = False -> CASE MessageType IN (MessageType::AutomaticPrePayment)
    - Unresolved incoming values: PurchaseHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestPurchasePayment(PurchaseHeader)
- Source: AllObjects.txt:2814206
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT PurchLinesExist) = False -> IF (TemplateRec.FIND('-')) = False -> IF (NOT FindApproverPurchase(PurchaseHeader,ApprovalSetup,TemplateRec)) = False -> CASE MessageType IN (MessageType::AutomaticPayment)
    - Unresolved incoming values: PurchaseHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SendRejectionMail

CASE condition: ApprovalEntry."Table ID"
- Source: AllObjects.txt:2815576
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: AllObjects.txt:2815579
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalEntry."Table ID" IN (DATABASE::"Sales Header")
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: AllObjects.txt:2815584
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalEntry."Table ID" IN (DATABASE::"Purchase Header")
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SendSalesApprovalRequest

IF condition: NOT ApprovalSetup.GET
- Source: AllObjects.txt:2814054
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLinesExist
- Source: AllObjects.txt:2814057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True
    - Unresolved incoming values: SalesLinesExist
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False
    - Unresolved incoming values: SalesLinesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TemplateRec.FIND('-')
- Source: AllObjects.txt:2814072
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True -> IF (NOT SalesLinesExist) = True
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False -> IF (NOT SalesLinesExist) = True
  - Incoming path 3: IF (NOT ApprovalSetup.GET) = True -> IF (NOT SalesLinesExist) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: MessageType
- Source: AllObjects.txt:2814078
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPrepayment(SalesHeader)
- Source: AllObjects.txt:2814080
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT SalesLinesExist) = False -> IF (TemplateRec.FIND('-')) = True -> CASE MessageType IN (MessageType::AutomaticPrePayment)
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPayment(SalesHeader)
- Source: AllObjects.txt:2814089
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT SalesLinesExist) = False -> IF (TemplateRec.FIND('-')) = True -> CASE MessageType IN (MessageType::AutomaticPayment)
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SetupDefualtApprovals

IF condition: NOT ApprovalCode.FIND('-')
- Source: AllObjects.txt:2815292
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Object.FINDFIRST
- Source: AllObjects.txt:2815295
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalCode.FIND('-')) = True
    - Unresolved incoming values: Object.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Object.FINDFIRST
- Source: AllObjects.txt:2815306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalCode.FIND('-')) = True -> IF (Object.FINDFIRST) = True
    - Unresolved incoming values: Object.FINDFIRST
  - Incoming path 2: IF (NOT ApprovalCode.FIND('-')) = True -> IF (Object.FINDFIRST) = False
    - Unresolved incoming values: Object.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalTemplate.FINDFIRST AND ApprovalCode.FIND('-')
- Source: AllObjects.txt:2815315
- Table field references:
  - ApprovalTemplate.FINDFIRST AND ApprovalCode: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalCode.FIND('-')) = True -> IF (Object.FINDFIRST) = True -> IF (Object.FINDFIRST) = True
    - Unresolved incoming values: ApprovalTemplate.FINDFIRST AND ApprovalCode
  - Incoming path 2: IF (NOT ApprovalCode.FIND('-')) = True -> IF (Object.FINDFIRST) = False -> IF (Object.FINDFIRST) = True
    - Unresolved incoming values: ApprovalTemplate.FINDFIRST AND ApprovalCode
  - Incoming path 3: IF (NOT ApprovalCode.FIND('-')) = True -> IF (Object.FINDFIRST) = True -> IF (Object.FINDFIRST) = False
    - Unresolved incoming values: ApprovalTemplate.FINDFIRST AND ApprovalCode
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestPurchasePayment

IF condition: PurchaseSetup."Check Prepmt. when Posting"
- Source: AllObjects.txt:2815551
- Table field references:
  - PurchaseSetup -> Table 312 (Purchases & Payables Setup).Check Prepmt. when Posting [Field 29, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseSetup."Check Prepmt. when Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseInvHeader.FIND('-')
- Source: AllObjects.txt:2815555
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseSetup."Check Prepmt. when Posting") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgerEntry.FINDFIRST
- Source: AllObjects.txt:2815561
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseSetup."Check Prepmt. when Posting") = True -> IF (PurchaseInvHeader.FIND('-')) = True
    - Unresolved incoming values: VendLedgerEntry.FINDFIRST
  - Incoming path 2: IF (PurchaseSetup."Check Prepmt. when Posting") = True -> IF (PurchaseInvHeader.FIND('-')) = False
    - Unresolved incoming values: VendLedgerEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryFound
- Source: AllObjects.txt:2815565
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseSetup."Check Prepmt. when Posting") = True -> IF (PurchaseInvHeader.FIND('-')) = True -> IF (VendLedgerEntry.FINDFIRST) = True
    - Unresolved incoming values: EntryFound
  - Incoming path 2: IF (PurchaseSetup."Check Prepmt. when Posting") = True -> IF (PurchaseInvHeader.FIND('-')) = False -> IF (VendLedgerEntry.FINDFIRST) = True
    - Unresolved incoming values: EntryFound
  - Incoming path 3: IF (PurchaseSetup."Check Prepmt. when Posting") = True -> IF (PurchaseInvHeader.FIND('-')) = True -> IF (VendLedgerEntry.FINDFIRST) = False
    - Unresolved incoming values: EntryFound
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestPurchasePrepayment

IF condition: PurchaseLines.FIND('-')
- Source: AllObjects.txt:2815498
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSalesPayment

IF condition: SalesSetup."Check Prepmt. when Posting"
- Source: AllObjects.txt:2815522
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Check Prepmt. when Posting [Field 32, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Check Prepmt. when Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvHeader.FIND('-')
- Source: AllObjects.txt:2815526
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgerEntry.FINDFIRST
- Source: AllObjects.txt:2815532
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = True
    - Unresolved incoming values: CustLedgerEntry.FINDFIRST
  - Incoming path 2: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = False
    - Unresolved incoming values: CustLedgerEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryFound
- Source: AllObjects.txt:2815536
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = True -> IF (CustLedgerEntry.FINDFIRST) = True
    - Unresolved incoming values: EntryFound
  - Incoming path 2: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = False -> IF (CustLedgerEntry.FINDFIRST) = True
    - Unresolved incoming values: EntryFound
  - Incoming path 3: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = True -> IF (CustLedgerEntry.FINDFIRST) = False
    - Unresolved incoming values: EntryFound
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSalesPrepayment

IF condition: SalesLines.FIND('-')
- Source: AllObjects.txt:2815484
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSetup

IF condition: NOT ApprovalSetup.GET
- Source: AllObjects.txt:2815509
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.Reopen

IF condition: "Document Type" <> "Document Type"::Order
- Source: AllObjects.txt:2802366
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: AllObjects.txt:2802374
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" <> "Document Type"::Order) = True
  - Incoming path 2: IF ("Document Type" <> "Document Type"::Order) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 415.Reopen

IF condition: (PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')
- Source: AllObjects.txt:2802804
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Approval Now [Field 50056, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Approval Now"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: AllObjects.txt:2802808
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) = True
  - Incoming path 2: IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendPurchaseApprovalsMail

IF condition: InSReadChar = '%'
- Source: AllObjects.txt:2815827
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: AllObjects.txt:2815830
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815831
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815836
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: AllObjects.txt:2815847
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2815846)
      - Depends on I assigned I + 1 at line 2815846
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2815846)
      - Depends on I assigned I + 1 at line 2815846
  - Incoming path 3: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = False
    - I := I + 1 (source line 2815846)
      - Depends on I assigned I + 1 at line 2815846
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendPurchaseCancellationsMail

IF condition: MailCreated
- Source: AllObjects.txt:2815911
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MailCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: AllObjects.txt:2815913
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: AllObjects.txt:2815921
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InSReadChar = '%'
- Source: AllObjects.txt:2815927
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: AllObjects.txt:2815930
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815931
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815936
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: AllObjects.txt:2815947
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True
    - I := I + 1 (source line 2815946)
      - Depends on I assigned I + 1 at line 2815946
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False
    - I := I + 1 (source line 2815946)
      - Depends on I assigned I + 1 at line 2815946
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2815946)
      - Depends on I assigned I + 1 at line 2815946
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendPurchaseDelegationsMail

IF condition: InSReadChar = '%'
- Source: AllObjects.txt:2816150
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: AllObjects.txt:2816153
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2816154
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2816159
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: AllObjects.txt:2816170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2816169)
      - Depends on I assigned I + 1 at line 2816169
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2816169)
      - Depends on I assigned I + 1 at line 2816169
  - Incoming path 3: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = False
    - I := I + 1 (source line 2816169)
      - Depends on I assigned I + 1 at line 2816169
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendPurchaseRejectionsMail

IF condition: MailCreated
- Source: AllObjects.txt:2816030
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MailCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: AllObjects.txt:2816032
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InSReadChar = '%'
- Source: AllObjects.txt:2816045
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: AllObjects.txt:2816048
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2816049
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2816054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: AllObjects.txt:2816065
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True
    - I := I + 1 (source line 2816064)
      - Depends on I assigned I + 1 at line 2816064
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False
    - I := I + 1 (source line 2816064)
      - Depends on I assigned I + 1 at line 2816064
  - Incoming path 3: IF (MailCreated) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2816064)
      - Depends on I assigned I + 1 at line 2816064
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.Comment
- Source: AllObjects.txt:2816076
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Comment [Field 13, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True -> IF (I = 500) = True
    - Unresolved incoming values: ApprovalEntry.Comment
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False -> IF (I = 500) = True
    - Unresolved incoming values: ApprovalEntry.Comment
  - Incoming path 3: IF (MailCreated) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF (I = 500) = True
    - Unresolved incoming values: ApprovalEntry.Comment
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppCommentLine.FIND('-')
- Source: AllObjects.txt:2816081
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True -> IF (I = 500) = True -> IF (ApprovalEntry.Comment) = True
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False -> IF (I = 500) = True -> IF (ApprovalEntry.Comment) = True
  - Incoming path 3: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF (I = 500) = True -> IF (ApprovalEntry.Comment) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendSalesApprovalsMail

IF condition: InSReadChar = '%'
- Source: AllObjects.txt:2815785
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: AllObjects.txt:2815788
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815789
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815794
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: AllObjects.txt:2815805
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2815804)
      - Depends on I assigned I + 1 at line 2815804
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2815804)
      - Depends on I assigned I + 1 at line 2815804
  - Incoming path 3: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = False
    - I := I + 1 (source line 2815804)
      - Depends on I assigned I + 1 at line 2815804
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendSalesCancellationsMail

IF condition: MailCreated
- Source: AllObjects.txt:2815860
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MailCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: AllObjects.txt:2815862
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: AllObjects.txt:2815870
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InSReadChar = '%'
- Source: AllObjects.txt:2815877
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: AllObjects.txt:2815880
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815881
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815886
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: AllObjects.txt:2815897
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True
    - I := I + 1 (source line 2815896)
      - Depends on I assigned I + 1 at line 2815896
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False
    - I := I + 1 (source line 2815896)
      - Depends on I assigned I + 1 at line 2815896
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2815896)
      - Depends on I assigned I + 1 at line 2815896
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendSalesDelegationsMail

IF condition: InSReadChar = '%'
- Source: AllObjects.txt:2816107
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: AllObjects.txt:2816110
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2816111
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2816116
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: AllObjects.txt:2816127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2816126)
      - Depends on I assigned I + 1 at line 2816126
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2816126)
      - Depends on I assigned I + 1 at line 2816126
  - Incoming path 3: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = False
    - I := I + 1 (source line 2816126)
      - Depends on I assigned I + 1 at line 2816126
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendSalesRejectionsMail

IF condition: MailCreated
- Source: AllObjects.txt:2815963
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MailCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: AllObjects.txt:2815965
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InSReadChar = '%'
- Source: AllObjects.txt:2815978
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: AllObjects.txt:2815981
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815982
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815987
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: AllObjects.txt:2815998
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True
    - I := I + 1 (source line 2815997)
      - Depends on I assigned I + 1 at line 2815997
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False
    - I := I + 1 (source line 2815997)
      - Depends on I assigned I + 1 at line 2815997
  - Incoming path 3: IF (MailCreated) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2815997)
      - Depends on I assigned I + 1 at line 2815997
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.Comment
- Source: AllObjects.txt:2816009
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Comment [Field 13, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True -> IF (I = 500) = True
    - Unresolved incoming values: ApprovalEntry.Comment
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False -> IF (I = 500) = True
    - Unresolved incoming values: ApprovalEntry.Comment
  - Incoming path 3: IF (MailCreated) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF (I = 500) = True
    - Unresolved incoming values: ApprovalEntry.Comment
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppCommentLine.FIND('-')
- Source: AllObjects.txt:2816014
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True -> IF (I = 500) = True -> IF (ApprovalEntry.Comment) = True
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False -> IF (I = 500) = True -> IF (ApprovalEntry.Comment) = True
  - Incoming path 3: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF (I = 500) = True -> IF (ApprovalEntry.Comment) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetSalesLines

IF condition: QtyType = QtyType::Invoicing
- Source: AllObjects.txt:2768801
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLinesTemp

IF condition: TotalSalesLineLCY.Amount = 0
- Source: AllObjects.txt:2768835
- Table field references:
  - TotalSalesLineLCY -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalSalesLineLCY.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine."VAT %" = 0
- Source: AllObjects.txt:2768840
- Table field references:
  - TotalSalesLine -> Table 37 (Sales Line).VAT % [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalSalesLineLCY.Amount = 0) = True
    - Unresolved incoming values: TotalSalesLine."VAT %"
  - Incoming path 2: IF (TotalSalesLineLCY.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetPurchLines

IF condition: QtyType = QtyType::Invoicing
- Source: AllObjects.txt:2777780
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SumPurchLinesTemp

IF condition: TotalPurchLine."VAT %" = 0
- Source: AllObjects.txt:2777805
- Table field references:
  - TotalPurchLine -> Table 39 (Purchase Line).VAT % [Field 25, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalPurchLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 36.CheckCustomerCreated

IF condition: ("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')
- Source: AllObjects.txt:13441
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Prompt
- Source: AllObjects.txt:13444
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True
    - Unresolved incoming values: Prompt
  - Incoming path 2: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = False
    - Unresolved incoming values: Prompt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text035,TRUE)
- Source: AllObjects.txt:13445
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True
    - Unresolved incoming values: Text035
  - Incoming path 2: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = False -> IF (Prompt) = True
    - Unresolved incoming values: Text035
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Sell-to Customer No." = ''
- Source: AllObjects.txt:13448
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = True
  - Incoming path 2: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = False -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = True
  - Incoming path 3: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bill-to Customer No." = ''
- Source: AllObjects.txt:13457
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = True -> IF ("Sell-to Customer No." = '') = True
  - Incoming path 2: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = False -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = True -> IF ("Sell-to Customer No." = '') = True
  - Incoming path 3: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = False -> IF ("Sell-to Customer No." = '') = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AddCC

IF condition: Result <> ''
- Source: AllObjects.txt:2798380
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AddCC(Recipients) (source line 2798379)
      - Upstream Recipients has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AppendBody

IF condition: Result <> ''
- Source: AllObjects.txt:2798399
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AppendBody(BodyPart) (source line 2798398)
      - Upstream BodyPart has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.CreateMessage

IF condition: Recipients <> ''
- Source: AllObjects.txt:2798318
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Recipients
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(Mail)
- Source: AllObjects.txt:2798323
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Recipients <> '') = True
    - Unresolved incoming values: Mail
  - Incoming path 2: IF (Recipients <> '') = False
    - Unresolved incoming values: Mail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HtmlFormatted
- Source: AllObjects.txt:2798333
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Recipients <> '') = True -> IF (NOT ISNULL(Mail)) = True
    - Unresolved incoming values: HtmlFormatted
  - Incoming path 2: IF (Recipients <> '') = False -> IF (NOT ISNULL(Mail)) = True
    - Unresolved incoming values: HtmlFormatted
  - Incoming path 3: IF (Recipients <> '') = True -> IF (NOT ISNULL(Mail)) = False
    - Unresolved incoming values: HtmlFormatted
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.Send

IF condition: NOT TrySend
- Source: AllObjects.txt:2798360
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrySend
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.ReopenATOs

IF condition: SalesLine.FINDSET
- Source: AllObjects.txt:2802523
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.FillPurchaseTemplate

CASE condition: FieldNo
- Source: AllObjects.txt:2816387
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CalledFrom
- Source: AllObjects.txt:2816393
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFrom IN [CalledFrom::Approve,CalledFrom::Cancel,CalledFrom::Reject,CalledFrom::Delegate]
- Source: AllObjects.txt:2816404
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNo IN ('4')
    - Unresolved incoming values: CalledFrom
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppEntry."Limit Type" = AppEntry."Limit Type"::"Request Limits"
- Source: AllObjects.txt:2816432
- Table field references:
  - AppEntry -> Table 454 (Approval Entry).Limit Type [Field 19, Option]
- Option member: Limit Type::Request Limits - resolved; allowed values: Approval Limits, Credit Limits, Request Limits, No Limits
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNo IN ('17')
    - Unresolved incoming values: AppEntry."Limit Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppEntry."Limit Type" = AppEntry."Limit Type"::"Request Limits"
- Source: AllObjects.txt:2816439
- Table field references:
  - AppEntry -> Table 454 (Approval Entry).Limit Type [Field 19, Option]
- Option member: Limit Type::Request Limits - resolved; allowed values: Approval Limits, Credit Limits, Request Limits, No Limits
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNo IN ('18')
    - Unresolved incoming values: AppEntry."Limit Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.FillSalesTemplate

CASE condition: FieldNo
- Source: AllObjects.txt:2816327
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CalledFrom
- Source: AllObjects.txt:2816333
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFrom IN [CalledFrom::Approve,CalledFrom::Cancel,CalledFrom::Reject,CalledFrom::Delegate]
- Source: AllObjects.txt:2816344
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNo IN ('4')
    - Unresolved incoming values: CalledFrom
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SetTemplate

IF condition: NOT AppSetup."Approval Template".HASVALUE
- Source: AllObjects.txt:2816459
- Table field references:
  - AppSetup -> Table 452 (Approval Setup).Approval Template [Field 13, BLOB]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5771.Reopen

IF condition: WhseRqst.FINDSET
- Source: AllObjects.txt:2889706
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5772.Reopen

IF condition: WhseRqst.FIND('-')
- Source: AllObjects.txt:2889855
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CreatePrepaymentLines

IF condition: NOT FIND('+')
- Source: AllObjects.txt:2770376
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2770382
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" <> 100
- Source: AllObjects.txt:2770391
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2770392
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrePmtTestRun
- Source: AllObjects.txt:2770414
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched
    - Unresolved incoming values: PrePmtTestRun
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt Amt to Deduct" <> 0
- Source: AllObjects.txt:2770419
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: AllObjects.txt:2770420
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Compress Prepayment"
- Source: AllObjects.txt:2770428
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Compress Prepayment [Field 132, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - Incoming path 2: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempLineFound
- Source: AllObjects.txt:2770433
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 2770431)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 2770431)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 2770431)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" < TempPrepmtSalesLine."Prepayment %"
- Source: AllObjects.txt:2770442
- Table field references:
  - TempPrepmtSalesLine -> Table 37 (Sales Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompleteFunctionality
- Source: AllObjects.txt:2770451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempExtTextLine.FIND('-')
- Source: AllObjects.txt:2770476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.MergeSaleslines

IF condition: FIND('-')
- Source: AllObjects.txt:2770805
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2770814
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLines2

IF condition: OldSalesLine.FINDSET
- Source: AllObjects.txt:2768865
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldSalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: AllObjects.txt:2768869
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2768876
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineQty <> 0
- Source: AllObjects.txt:2768884
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General)
    - Unresolved incoming values: SalesLineQty
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing)
    - Unresolved incoming values: SalesLineQty
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesLineQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine.Amount <> 0) AND NOT RoundingLineInserted
- Source: AllObjects.txt:2768885
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine.Amount = 0
- Source: AllObjects.txt:2768886
- Table field references:
  - TotalSalesLine -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine."VAT %" <> SalesLine."VAT %"
- Source: AllObjects.txt:2768889
- Table field references:
  - TotalSalesLine.VAT % VAT %: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND CalcAdCostLCY
- Source: AllObjects.txt:2768893
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertSalesLine
- Source: AllObjects.txt:2768902
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - Incoming path 3: CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: AllObjects.txt:2768906
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: CASE 
    - Unresolved incoming values: RoundingLineInserted
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLineRetrieved AND SalesSetup."Invoice Rounding"
- Source: AllObjects.txt:2768911
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 2768910)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 2768910)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 3: CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 2768910)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CreatePrepmtLines

IF condition: NOT FIND('+')
- Source: AllObjects.txt:2779272
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2779277
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" <> 100
- Source: AllObjects.txt:2779286
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2779287
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrePmtTestRun
- Source: AllObjects.txt:2779312
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched
    - Unresolved incoming values: PrePmtTestRun
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt Amt to Deduct" <> 0
- Source: AllObjects.txt:2779318
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: AllObjects.txt:2779319
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Compress Prepayment"
- Source: AllObjects.txt:2779327
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Compress Prepayment [Field 136, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
  - Incoming path 2: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempLineFound
- Source: AllObjects.txt:2779333
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 2779331)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 2779331)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 2779331)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" < TempPrepmtPurchLine."Prepayment %"
- Source: AllObjects.txt:2779342
- Table field references:
  - TempPrepmtPurchLine -> Table 39 (Purchase Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtPurchLine."Prepayment %"
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtPurchLine."Prepayment %"
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtPurchLine."Prepayment %"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompleteFunctionality
- Source: AllObjects.txt:2779351
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempExtTextLine.FIND('-')
- Source: AllObjects.txt:2779378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.MergePurchLines

IF condition: FIND('-')
- Source: AllObjects.txt:2779707
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2779716
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SumPurchLines2

IF condition: OldPurchLine.FINDSET
- Source: AllObjects.txt:2777828
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldPurchLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: AllObjects.txt:2777832
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2777839
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLineQty <> 0
- Source: AllObjects.txt:2777847
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General)
    - Unresolved incoming values: PurchLineQty
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing)
    - Unresolved incoming values: PurchLineQty
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: PurchLineQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchLine.Amount <> 0) AND NOT RoundingLineInserted
- Source: AllObjects.txt:2777848
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True
    - Unresolved incoming values: PurchLine.Amount, RoundingLineInserted
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True
    - Unresolved incoming values: PurchLine.Amount, RoundingLineInserted
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True
    - Unresolved incoming values: PurchLine.Amount, RoundingLineInserted
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalPurchLine.Amount = 0
- Source: AllObjects.txt:2777849
- Table field references:
  - TotalPurchLine -> Table 39 (Purchase Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalPurchLine.Amount
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalPurchLine.Amount
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalPurchLine.Amount
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalPurchLine."VAT %" <> PurchLine."VAT %"
- Source: AllObjects.txt:2777852
- Table field references:
  - TotalPurchLine.VAT % VAT %: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = False
    - Unresolved incoming values: TotalPurchLine."VAT %", PurchLine."VAT %"
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = False
    - Unresolved incoming values: TotalPurchLine."VAT %", PurchLine."VAT %"
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = False
    - Unresolved incoming values: TotalPurchLine."VAT %", PurchLine."VAT %"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertPurchLine
- Source: AllObjects.txt:2777857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True
    - Unresolved incoming values: InsertPurchLine
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True
    - Unresolved incoming values: InsertPurchLine
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True
    - Unresolved incoming values: InsertPurchLine
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: AllObjects.txt:2777861
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True
    - Unresolved incoming values: RoundingLineInserted
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLineRetrieved AND PurchSetup."Invoice Rounding"
- Source: AllObjects.txt:2777866
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 2777865)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 2: CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 2777865)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 2777865)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 18.CalcAvailableCreditCommon

IF condition: "Credit Limit (LCY)" = 0
- Source: AllObjects.txt:4339
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFromUI
- Source: AllObjects.txt:4341
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Credit Limit (LCY)" = 0) = True
    - Unresolved incoming values: CalledFromUI
  - Incoming path 2: IF ("Credit Limit (LCY)" = 0) = False
    - Unresolved incoming values: CalledFromUI
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5050.CreateCustomer

IF condition: ContBusRel.FINDFIRST
- Source: AllObjects.txt:114970
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ContBusRel.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustomerTemplate <> ''
- Source: AllObjects.txt:114975
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContBusRel.FINDFIRST) = True
    - Unresolved incoming values: CustomerTemplate
  - Incoming path 2: IF (ContBusRel.FINDFIRST) = False
    - Unresolved incoming values: CustomerTemplate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::Company
- Source: AllObjects.txt:114983
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (ContBusRel.FINDFIRST) = False -> IF (CustomerTemplate <> '') = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = False
    - Unresolved incoming values: Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustTemplate.Code <> ''
- Source: AllObjects.txt:115000
- Table field references:
  - CustTemplate -> Table 5105 (Customer Template).Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = True -> IF (Type = Type::Company) = True
    - Unresolved incoming values: CustTemplate.Code
  - Incoming path 2: IF (ContBusRel.FINDFIRST) = False -> IF (CustomerTemplate <> '') = True -> IF (Type = Type::Company) = True
    - Unresolved incoming values: CustTemplate.Code
  - Incoming path 3: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = False -> IF (Type = Type::Company) = True
    - Unresolved incoming values: CustTemplate.Code
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FIND('-')
- Source: AllObjects.txt:115018
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = True -> IF (Type = Type::Company) = True -> IF (CustTemplate.Code <> '') = True
  - Incoming path 2: IF (ContBusRel.FINDFIRST) = False -> IF (CustomerTemplate <> '') = True -> IF (Type = Type::Company) = True -> IF (CustTemplate.Code <> '') = True
  - Incoming path 3: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = False -> IF (Type = Type::Company) = True -> IF (CustTemplate.Code <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 6 | 1 |
| Table 111 — Sales Shipment Line | READ | 19 | 0 |
| Table 112 — Sales Invoice Header | READ | 13 | 1 |
| Table 113 — Sales Invoice Line | READ | 10 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 5 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 10 | 1 |
| Table 121 — Purch. Rcpt. Line | READ | 15 | 0 |
| Table 122 — Purch. Inv. Header | READ | 9 | 0 |
| Table 13 — Salesperson/Purchaser | READ | 4 | 1 |
| Table 14 — Location | READ | 6 | 1 |
| Table 15 — G/L Account | READ | 5 | 0 |
| Table 156 — Resource | READ | 1 | 1 |
| Table 167 — Job | READ | 3 | 0 |
| Table 17 — G/L Entry | READ | 17 | 1 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 67 | 1 |
| Table 2000000120 — User | READ | 2 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 43 | 0 |
| Table 222 — Ship-to Address | READ | 4 | 0 |
| Table 225 — Post Code | READ | 5 | 1 |
| Table 23 — Vendor | READ | 11 | 1 |
| Table 230 — Source Code | READ | 2 | 0 |
| Table 242 — Source Code Setup | READ | 5 | 0 |
| Table 246 — Requisition Line | READ | 5 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 16 | 0 |
| Table 252 — General Posting Setup | READ | 5 | 0 |
| Table 27 — Item | READ | 12 | 1 |
| Table 270 — Bank Account | READ | 2 | 0 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 2 | 0 |
| Table 3 — Payment Terms | READ | 3 | 0 |
| Table 308 — No. Series | READ | 5 | 1 |
| Table 309 — No. Series Line | READ | 8 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 38 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 6 | 0 |
| Table 313 — Inventory Setup | READ | 7 | 0 |
| Table 32 — Item Ledger Entry | READ | 36 | 1 |
| Table 323 — VAT Business Posting Group | READ | 6 | 1 |
| Table 325 — VAT Posting Setup | READ | 4 | 0 |
| Table 336 — Tracking Specification | READ | 5 | 0 |
| Table 337 — Reservation Entry | READ | 33 | 0 |
| Table 339 — Item Application Entry | READ | 6 | 0 |
| Table 352 — Default Dimension | READ | 11 | 1 |
| Table 36 — Sales Header | READ | 83 | 1 |
| Table 37 — Sales Line | READ | 429 | 1 |
| Table 38 — Purchase Header | READ | 21 | 0 |
| Table 39 — Purchase Line | READ | 200 | 1 |
| Table 4 — Currency | READ | 5 | 0 |
| Table 409 — SMTP Mail Setup | READ | 3 | 1 |
| Table 410 — IC G/L Account | READ | 2 | 0 |
| Table 413 — IC Partner | READ | 8 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 9 | 0 |
| Table 43 — Purch. Comment Line | READ | 11 | 0 |
| Table 436 — IC Inbox Purchase Header | READ | 6 | 0 |
| Table 44 — Sales Comment Line | READ | 13 | 0 |
| Table 452 — Approval Setup | READ | 13 | 0 |
| Table 453 — Approval Code | READ | 3 | 0 |
| Table 454 — Approval Entry | READ | 78 | 0 |
| Table 455 — Approval Comment Line | READ | 27 | 0 |
| Table 456 — Posted Approval Entry | READ | 3 | 0 |
| Table 457 — Posted Approval Comment Line | READ | 3 | 0 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 464 — Approval Templates | READ | 29 | 0 |
| Table 465 — Additional Approvers | READ | 7 | 0 |
| Table 480 — Dimension Set Entry | READ | 9 | 1 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 5050 — Contact | READ | 52 | 0 |
| Table 5051 — Contact Alt. Address | READ | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 77 | 0 |
| Table 5056 — Contact Mailing Group | READ | 1 | 0 |
| Table 5058 — Contact Industry Group | READ | 1 | 0 |
| Table 5060 — Contact Web Source | READ | 1 | 0 |
| Table 5061 — Rlshp. Mgt. Comment Line | READ | 3 | 0 |
| Table 5065 — Interaction Log Entry | READ | 17 | 0 |
| Table 5067 — Contact Job Responsibility | READ | 1 | 0 |
| Table 5069 — Salutation Formula | READ | 1 | 0 |
| Table 5077 — Segment Line | READ | 6 | 0 |
| Table 5079 — Marketing Setup | READ | 14 | 0 |
| Table 5080 — To-do | READ | 22 | 0 |
| Table 5089 — Contact Profile Answer | READ | 1 | 0 |
| Table 5092 — Opportunity | READ | 33 | 0 |
| Table 5093 — Opportunity Entry | READ | 10 | 0 |
| Table 5105 — Customer Template | READ | 10 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 3 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 2 | 0 |
| Table 5714 — Responsibility Center | READ | 6 | 1 |
| Table 5717 — Item Cross Reference | READ | 3 | 0 |
| Table 5747 — Transfer Receipt Line | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 46 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 5 | 0 |
| Table 5769 — Warehouse Setup | READ | 2 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 1 |
| Table 5790 — Shipping Agent Services | READ | 2 | 0 |
| Table 5802 — Value Entry | READ | 10 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 27 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 43 | 0 |
| Table 5900 — Service Header | READ | 5 | 0 |
| Table 5940 — Service Item | READ | 2 | 0 |
| Table 5941 — Service Item Component | READ | 1 | 0 |
| Table 5965 — Service Contract Header | READ | 8 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 6507 — Item Entry Relation | READ | 4 | 0 |
| Table 6651 — Return Shipment Line | READ | 12 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 6661 — Return Receipt Line | READ | 14 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 40 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 5 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 33 | 0 |
| Table 7601 — Base Calendar Change | READ | 4 | 1 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 800 — Online Map Setup | READ | 2 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | READ | 4 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 9 — Country/Region | READ | 2 | 1 |
| Table 900 — Assembly Header | READ | 2 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 7 | 0 |
| Table 91 — User Setup | READ | 70 | 1 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 7 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 97 — Comment Line | READ | 9 | 0 |
| Table 98 — General Ledger Setup | READ | 9 | 1 |
| Table 110 — Sales Shipment Header | REF | 2 | 0 |
| Table 111 — Sales Shipment Line | REF | 3 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 9 | 1 |
| Table 15 — G/L Account | REF | 2 | 0 |
| Table 167 — Job | REF | 3 | 0 |
| Table 18 — Customer | REF | 12 | 0 |
| Table 23 — Vendor | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 18 | 0 |
| Table 37 — Sales Line | REF | 27 | 0 |
| Table 38 — Purchase Header | REF | 11 | 0 |
| Table 39 — Purchase Line | REF | 22 | 0 |
| Table 5050 — Contact | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 7 | 0 |
| Table 5105 — Customer Template | REF | 6 | 0 |
| Table 5714 — Responsibility Center | REF | 8 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 1 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 2 | 0 |
| Table 99000754 — Work Center | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 110 — Sales Shipment Header | RELATION | 1 | 0 |
| Table 112 — Sales Invoice Header | RELATION | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | RELATION | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 130 — Incoming Document | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 3 | 0 |
| Table 15 — G/L Account | RELATION | 1 | 0 |
| Table 167 — Job | RELATION | 2 | 1 |
| Table 18 — Customer | RELATION | 13 | 0 |
| Table 2000000006 — Company | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 2 | 0 |
| Table 225 — Post Code | RELATION | 15 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 286 — Territory | RELATION | 2 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 2 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 4 | 0 |
| Table 308 — No. Series | RELATION | 9 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 340 — Customer Discount Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 8 | 0 |
| Table 349 — Dimension Value | RELATION | 8 | 0 |
| Table 4 — Currency | RELATION | 4 | 0 |
| Table 413 — IC Partner | RELATION | 3 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 9 | 0 |
| Table 5068 — Salutation | RELATION | 1 | 0 |
| Table 5070 — Organizational Level | RELATION | 1 | 0 |
| Table 5071 — Campaign | RELATION | 2 | 0 |
| Table 5083 — Team | RELATION | 1 | 0 |
| Table 5090 — Sales Cycle | RELATION | 1 | 0 |
| Table 5091 — Sales Cycle Stage | RELATION | 1 | 0 |
| Table 5092 — Opportunity | RELATION | 2 | 0 |
| Table 5094 — Close Opportunity Code | RELATION | 1 | 0 |
| Table 5105 — Customer Template | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 2 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
| Table 5957 — Service Zone | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 2 | 0 |
| Table 6635 — Return Reason | RELATION | 3 | 1 |
| Table 6660 — Return Receipt Header | RELATION | 1 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 3 | 0 |
| Table 827 — DO Payment Credit Card | RELATION | 1 | 0 |
| Table 91 — User Setup | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 2 | 0 |
| Table 36 — Sales Header | SOURCE | 2 | 0 |
| Table 38 — Purchase Header | SOURCE | 2 | 0 |
| Table 110 — Sales Shipment Header | VAR | 10 | 0 |
| Table 111 — Sales Shipment Line | VAR | 17 | 0 |
| Table 112 — Sales Invoice Header | VAR | 14 | 0 |
| Table 113 — Sales Invoice Line | VAR | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 9 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 4 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 9 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 7 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 5 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 1 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 1 | 1 |
| Table 130 — Incoming Document | VAR | 3 | 0 |
| Table 14 — Location | VAR | 6 | 0 |
| Table 15 — G/L Account | VAR | 5 | 0 |
| Table 156 — Resource | VAR | 1 | 1 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 17 — G/L Entry | VAR | 4 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 32 | 0 |
| Table 2000000120 — User | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 10 | 0 |
| Table 222 — Ship-to Address | VAR | 4 | 0 |
| Table 225 — Post Code | VAR | 3 | 0 |
| Table 23 — Vendor | VAR | 8 | 1 |
| Table 230 — Source Code | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 3 | 0 |
| Table 246 — Requisition Line | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 4 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 252 — General Posting Setup | VAR | 3 | 0 |
| Table 27 — Item | VAR | 7 | 1 |
| Table 270 — Bank Account | VAR | 3 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 2 | 0 |
| Table 3 — Payment Terms | VAR | 2 | 0 |
| Table 308 — No. Series | VAR | 4 | 1 |
| Table 309 — No. Series Line | VAR | 2 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 8 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 4 | 0 |
| Table 313 — Inventory Setup | VAR | 5 | 0 |
| Table 32 — Item Ledger Entry | VAR | 11 | 0 |
| Table 323 — VAT Business Posting Group | VAR | 1 | 1 |
| Table 325 — VAT Posting Setup | VAR | 4 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 3 | 0 |
| Table 336 — Tracking Specification | VAR | 16 | 0 |
| Table 337 — Reservation Entry | VAR | 9 | 0 |
| Table 339 — Item Application Entry | VAR | 2 | 0 |
| Table 352 — Default Dimension | VAR | 4 | 0 |
| Table 36 — Sales Header | VAR | 89 | 0 |
| Table 37 — Sales Line | VAR | 155 | 0 |
| Table 38 — Purchase Header | VAR | 50 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 2 | 0 |
| Table 39 — Purchase Line | VAR | 107 | 0 |
| Table 4 — Currency | VAR | 4 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 3 | 1 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 5 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 2 | 0 |
| Table 43 — Purch. Comment Line | VAR | 5 | 0 |
| Table 436 — IC Inbox Purchase Header | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 7 | 0 |
| Table 452 — Approval Setup | VAR | 17 | 0 |
| Table 453 — Approval Code | VAR | 3 | 0 |
| Table 454 — Approval Entry | VAR | 37 | 0 |
| Table 455 — Approval Comment Line | VAR | 7 | 0 |
| Table 456 — Posted Approval Entry | VAR | 2 | 0 |
| Table 457 — Posted Approval Comment Line | VAR | 2 | 0 |
| Table 458 — Overdue Notification Entry | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 464 — Approval Templates | VAR | 15 | 0 |
| Table 465 — Additional Approvers | VAR | 1 | 0 |
| Table 472 — Job Queue Entry | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 1 | 1 |
| Table 49 — Invoice Post. Buffer | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 24 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | VAR | 2 | 0 |
| Table 5054 — Contact Business Relation | VAR | 17 | 0 |
| Table 5056 — Contact Mailing Group | VAR | 1 | 0 |
| Table 5058 — Contact Industry Group | VAR | 1 | 0 |
| Table 5060 — Contact Web Source | VAR | 1 | 0 |
| Table 5061 — Rlshp. Mgt. Comment Line | VAR | 1 | 0 |
| Table 5065 — Interaction Log Entry | VAR | 3 | 0 |
| Table 5067 — Contact Job Responsibility | VAR | 1 | 0 |
| Table 5069 — Salutation Formula | VAR | 1 | 0 |
| Table 5077 — Segment Line | VAR | 2 | 0 |
| Table 5079 — Marketing Setup | VAR | 2 | 0 |
| Table 5080 — To-do | VAR | 3 | 0 |
| Table 5089 — Contact Profile Answer | VAR | 1 | 0 |
| Table 5092 — Opportunity | VAR | 8 | 0 |
| Table 5093 — Opportunity Entry | VAR | 2 | 0 |
| Table 5105 — Customer Template | VAR | 7 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 2 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 2 | 0 |
| Table 5714 — Responsibility Center | VAR | 4 | 1 |
| Table 5717 — Item Cross Reference | VAR | 1 | 0 |
| Table 5747 — Transfer Receipt Line | VAR | 2 | 0 |
| Table 5765 — Warehouse Request | VAR | 7 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 2 | 0 |
| Table 5769 — Warehouse Setup | VAR | 2 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 2 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 7 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 11 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 3 | 0 |
| Table 6507 — Item Entry Relation | VAR | 9 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6650 — Return Shipment Header | VAR | 4 | 0 |
| Table 6651 — Return Shipment Line | VAR | 4 | 0 |
| Table 6660 — Return Receipt Header | VAR | 4 | 0 |
| Table 6661 — Return Receipt Line | VAR | 6 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 3 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 6 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 2 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 2 | 0 |
| Table 7601 — Base Calendar Change | VAR | 1 | 1 |
| Table 780 — Certificate of Supply | VAR | 3 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 800 — Online Map Setup | VAR | 2 | 0 |
| Table 81 — Gen. Journal Line | VAR | 8 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 3 | 0 |
| Table 829 — DO Payment Trans. Log Entry | VAR | 6 | 0 |
| Table 83 — Item Journal Line | VAR | 15 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 9 — Country/Region | VAR | 2 | 1 |
| Table 900 — Assembly Header | VAR | 10 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 6 | 0 |
| Table 91 — User Setup | VAR | 18 | 1 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 3 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 3 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 4 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 7 | 0 |
| Table 113 — Sales Invoice Line | WRITE | 7 | 0 |
| Table 114 — Sales Cr.Memo Header | WRITE | 7 | 0 |
| Table 115 — Sales Cr.Memo Line | WRITE | 7 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 3 | 0 |
| Table 122 — Purch. Inv. Header | WRITE | 4 | 0 |
| Table 123 — Purch. Inv. Line | WRITE | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | WRITE | 4 | 0 |
| Table 125 — Purch. Cr. Memo Line | WRITE | 3 | 0 |
| Table 17 — G/L Entry | WRITE | 1 | 1 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 10 | 1 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 23 — Vendor | WRITE | 2 | 0 |
| Table 246 — Requisition Line | WRITE | 2 | 0 |
| Table 270 — Bank Account | WRITE | 1 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 336 — Tracking Specification | WRITE | 4 | 0 |
| Table 337 — Reservation Entry | WRITE | 4 | 0 |
| Table 352 — Default Dimension | WRITE | 3 | 1 |
| Table 36 — Sales Header | WRITE | 17 | 1 |
| Table 37 — Sales Line | WRITE | 32 | 1 |
| Table 38 — Purchase Header | WRITE | 3 | 0 |
| Table 39 — Purchase Line | WRITE | 17 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 2 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 3 | 0 |
| Table 44 — Sales Comment Line | WRITE | 5 | 0 |
| Table 453 — Approval Code | WRITE | 1 | 0 |
| Table 454 — Approval Entry | WRITE | 9 | 0 |
| Table 455 — Approval Comment Line | WRITE | 2 | 0 |
| Table 456 — Posted Approval Entry | WRITE | 2 | 0 |
| Table 457 — Posted Approval Comment Line | WRITE | 2 | 0 |
| Table 458 — Overdue Notification Entry | WRITE | 1 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 464 — Approval Templates | WRITE | 14 | 0 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 5050 — Contact | WRITE | 2 | 0 |
| Table 5051 — Contact Alt. Address | WRITE | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | WRITE | 1 | 0 |
| Table 5054 — Contact Business Relation | WRITE | 4 | 0 |
| Table 5056 — Contact Mailing Group | WRITE | 1 | 0 |
| Table 5058 — Contact Industry Group | WRITE | 1 | 0 |
| Table 5060 — Contact Web Source | WRITE | 1 | 0 |
| Table 5061 — Rlshp. Mgt. Comment Line | WRITE | 1 | 0 |
| Table 5065 — Interaction Log Entry | WRITE | 4 | 0 |
| Table 5067 — Contact Job Responsibility | WRITE | 1 | 0 |
| Table 5080 — To-do | WRITE | 4 | 0 |
| Table 5089 — Contact Profile Answer | WRITE | 1 | 0 |
| Table 5092 — Opportunity | WRITE | 8 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 3 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5765 — Warehouse Request | WRITE | 11 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | WRITE | 4 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 9 | 0 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 5965 — Service Contract Header | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 6 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 2 | 0 |
| Table 6650 — Return Shipment Header | WRITE | 2 | 0 |
| Table 6651 — Return Shipment Line | WRITE | 3 | 0 |
| Table 6660 — Return Receipt Header | WRITE | 2 | 0 |
| Table 6661 — Return Receipt Line | WRITE | 3 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 2 | 0 |
| Table 904 — Assemble-to-Order Link | WRITE | 3 | 0 |
| Table 914 — Posted Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 2 | 0 |

## 6. Unresolved call targets

- `Codeunit 439.ApproveApprovalRequest` → `Codeunit 414`: CALL edge targets an object/non-procedure graph node
- `Codeunit 439.ApproveApprovalRequest` → `Codeunit 415`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 414.Reopen | CHANGED | Codeunit 414.ReopenATOs | MODIFIED_STANDARD |
| Codeunit 414.Reopen | CHANGED | Codeunit 5771.Reopen | STANDARD_UNCHANGED |
| Codeunit 415.Reopen | CHANGED | Codeunit 5772.Reopen | STANDARD_UNCHANGED |
| Codeunit 439.ApproveApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED |
| Codeunit 439.ApproveApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED |
| Codeunit 439.CancelPurchaseApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendMail | STANDARD_UNCHANGED |
| Codeunit 439.CancelPurchaseApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendPurchaseCancellationsMail | STANDARD_UNCHANGED |
| Codeunit 439.CancelSalesApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendMail | STANDARD_UNCHANGED |
| Codeunit 439.CancelSalesApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendSalesCancellationsMail | STANDARD_UNCHANGED |
| Codeunit 439.DelegateApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendPurchaseDelegationsMail | STANDARD_UNCHANGED |
| Codeunit 439.DelegateApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendSalesDelegationsMail | STANDARD_UNCHANGED |
| Codeunit 439.FinishApprovalEntryPurchase | MODIFIED_STANDARD | Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED |
| Codeunit 439.FinishApprovalEntrySales | MODIFIED_STANDARD | Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED |
| Codeunit 439.PrePostApprovalCheckPurch | MODIFIED_STANDARD | Codeunit 439.CheckApprPurchaseDocument | CHANGED |
| Codeunit 439.PrePostApprovalCheckSales | MODIFIED_STANDARD | Codeunit 439.CheckApprSalesDocument | CHANGED |
| Codeunit 439.RejectApprovalRequest | MODIFIED_STANDARD | Codeunit 414.Reopen | CHANGED |
| Codeunit 439.RejectApprovalRequest | MODIFIED_STANDARD | Codeunit 415.Reopen | CHANGED |
| Codeunit 439.RejectApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendMail | STANDARD_UNCHANGED |
| Codeunit 439.SendRejectionMail | MODIFIED_STANDARD | Codeunit 440.SendPurchaseRejectionsMail | STANDARD_UNCHANGED |
| Codeunit 439.SendRejectionMail | MODIFIED_STANDARD | Codeunit 440.SendSalesRejectionsMail | STANDARD_UNCHANGED |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.FindApproverSales | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.FinishApprovalEntrySales | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.TestSalesPayment | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.TestSalesPrepayment | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.TestSetup | MODIFIED_STANDARD |
| Codeunit 440.BuildCommentLine | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendMail | STANDARD_UNCHANGED | Codeunit 400.Send | CHANGED |
| Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.Send | CHANGED |
| Codeunit 440.SendPurchaseCancellationsMail | STANDARD_UNCHANGED | Codeunit 400.AddCC | MODIFIED_STANDARD |
| Codeunit 440.SendPurchaseCancellationsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendPurchaseCancellationsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 440.SendPurchaseDelegationsMail | STANDARD_UNCHANGED | Codeunit 400.AddCC | MODIFIED_STANDARD |
| Codeunit 440.SendPurchaseDelegationsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendPurchaseDelegationsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 440.SendPurchaseDelegationsMail | STANDARD_UNCHANGED | Codeunit 400.Send | CHANGED |
| Codeunit 440.SendPurchaseRejectionsMail | STANDARD_UNCHANGED | Codeunit 400.AddCC | MODIFIED_STANDARD |
| Codeunit 440.SendPurchaseRejectionsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendPurchaseRejectionsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.Send | CHANGED |
| Codeunit 440.SendSalesCancellationsMail | STANDARD_UNCHANGED | Codeunit 400.AddCC | MODIFIED_STANDARD |
| Codeunit 440.SendSalesCancellationsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendSalesCancellationsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 440.SendSalesDelegationsMail | STANDARD_UNCHANGED | Codeunit 400.AddCC | MODIFIED_STANDARD |
| Codeunit 440.SendSalesDelegationsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendSalesDelegationsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 440.SendSalesDelegationsMail | STANDARD_UNCHANGED | Codeunit 400.Send | CHANGED |
| Codeunit 440.SendSalesRejectionsMail | STANDARD_UNCHANGED | Codeunit 400.AddCC | MODIFIED_STANDARD |
| Codeunit 440.SendSalesRejectionsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendSalesRejectionsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 80.GetSalesLines | MODIFIED_STANDARD | Codeunit 80.CreatePrepaymentLines | CHANGED |
| Table 36.CheckCustomerCreated | MODIFIED_STANDARD | Table 5050.CreateCustomer | STANDARD_UNCHANGED |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

## 8. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting object nodes (for example Var.RUN) are reported as unresolved targets, not expanded into guessed procedures.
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

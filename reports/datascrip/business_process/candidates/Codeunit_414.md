# NAV Business Process: Codeunit 414

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 414`
- Maximum call depth: `5`
- Procedures discovered: `75`
- CALL edges: `89`
- Procedures with condition analysis: `75`
- Table metadata loaded: `195`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 75 |
| Call edges | 89 |
| Tables referenced | 193 |
| Unresolved call targets | 0 |
| Table usage DELETE | 7 |
| Table usage DELETEALL | 29 |
| Table usage INSERT | 76 |
| Table usage MODIFY | 79 |
| Table usage READ | 1520 |
| Table usage REF | 101 |
| Table usage RELATION | 145 |
| Table usage SOURCE | 3 |
| Table usage VALIDATE | 34 |
| Table usage VAR | 924 |
| Table usage WRITE | 191 |
| Source effect commit | 1 |
| Source effect confirmation | 1 |
| Source effect error | 15 |
| Source effect exit | 71 |
| Source effect object_run | 4 |
| Source effect record_calculation | 2 |
| Source effect record_filter | 123 |
| Source effect record_lookup | 33 |
| Source effect record_validation | 16 |
| Source effect record_write | 32 |

## 3. Procedure call paths

### Codeunit 414.CheckDept

- Depth: 0
- Call path: Codeunit 414.CheckDept
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF ((recSalesHeader."Shortcut Dimension 1 Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:417` — `ERROR('Dept. Code masih kosong');`

---

### Codeunit 414.CheckSO

- Depth: 0
- Call path: Codeunit 414.CheckSO
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 3 |

**Source-level effects by branch**

- **confirmation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:383-387` — `WITH SalesHeader DO BEGIN
        //----- 27 Juli 2018 HSL---------
        IF "Document Type" = "Document Type"::"Return Order" THEN
          IF CONFIRM('Apakah RSO ini memiliki COS Pengganti ?') THEN BEGIN
            SalesHeader1.SETRANGE(SalesHeader1."Document Type",SalesHeader1."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:383-387` — `WITH SalesHeader DO BEGIN
        //----- 27 Juli 2018 HSL---------
        IF "Document Type" = "Document Type"::"Return Order" THEN
          IF CONFIRM('Apakah RSO ini memiliki COS Pengganti ?') THEN BEGIN
            SalesHeader1.SETRANGE(SalesHeader1."Document Type",SalesHeader1."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:388` — `SalesHeader1.SETRANGE(SalesHeader1."Responsibility Center","Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:391` — `SalesHeader1.SETRANGE(SalesHeader1."Ex.Faktur Pengganti",TRUE);`
- **exit** — IF (PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:395` — `EXIT;`

---

### Codeunit 414.PerformManualRelease

- Depth: 0
- Call path: Codeunit 414.PerformManualRelease
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |
| Table 454 | READ | 7 |
| Table 36 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:234-239` — `WITH SalesHeader DO BEGIN
        //T32.2
        IF "End User Information" = '' THEN
          IF  "Responsibility Center" IN ['MAS JKT','KPC DAERAH'] THEN
          BEGIN
            SlsLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:240` — `SlsLine.SETRANGE(SlsLine."Document Type", "Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:241` — `SlsLine.SETFILTER(SlsLine."Document No.", "No.");`
- **error** — IF (SlsLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:243-245` — `REPEAT
                IF COPYSTR(SlsLine."Item Category Code",1,3) = '103' THEN
                  ERROR('End User Information must be filled');`
- **error** — IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:250` — `ERROR(STRSUBSTNO(Text004,"Document Type","No."));`
- **commit** — IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) THEN → IF (Status <> Status::"Pending Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:255` — `COMMIT;`
- **error** — IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:257` — `ERROR(STRSUBSTNO(Text005,"Document Type","No."));`
- **error** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::"Pending Approval" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:263` — `ERROR(Text002);`
- **object_run** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Released,Status::"Pending Prepayment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:265` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:269` — `ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:270` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:271` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:272` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:273` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **object_run** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) THEN → IF (ApprovedOnly AND TestApprovalLimit(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:283` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader)`
- **error** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) THEN → IF (ApprovedOnly AND TestApprovalLimit(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:286` — `ERROR(Text002);`
- **error** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:288` — `ERROR(Text002);`
- **object_run** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:295` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);`

---

### Codeunit 414.PerformManualReopen

- Depth: 0
- Call path: Codeunit 414.PerformManualReopen
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:304-308` — `WITH SalesHeader DO BEGIN
        IF ApprovalManagement.CheckApprSalesDocument(SalesHeader) THEN BEGIN
          CASE Status OF
            Status::"Pending Approval":
              ERROR(Text003);`

---

### Codeunit 414.ReleaseATOs

- Depth: 0
- Call path: Codeunit 414.ReleaseATOs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:354` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:355` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **object_run** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:357-359` — `REPEAT
          IF SalesLine.AsmToOrderExists(AsmHeader) THEN
            CODEUNIT.RUN(CODEUNIT::"Release Assembly Document",AsmHeader);`

---

### Codeunit 414.Reopen

- Depth: 0
- Call path: Codeunit 414.Reopen
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:209-211` — `WITH SalesHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`

---

### Codeunit 414.ReopenATOs

- Depth: 0
- Call path: Codeunit 414.ReopenATOs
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
  - Evidence: `Codeunit414.txt:369` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:370` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`

---

### Codeunit 414.TestApprovalLimit

- Depth: 0
- Call path: Codeunit 414.TestApprovalLimit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:339` — `UserSetup.GET(USERID);`
- **exit** — IF (UserSetup."Unlimited Sales Approval") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:341` — `EXIT(TRUE);`
- **error** — IF (AppAmountLCY > UserSetup."Sales Amount Approval Limit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:344` — `ERROR(Text002);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:346` — `EXIT(TRUE);`

---

### Codeunit 414.TestPrepayment

- Depth: 0
- Call path: Codeunit 414.TestPrepayment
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
  - Evidence: `Codeunit414.txt:321` — `SalesLines.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:322` — `SalesLines.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:323` — `SalesLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- **exit** — IF (SalesLines.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:325-327` — `REPEAT
          IF SalesLines."Prepmt. Amt. Inv." <> SalesLines."Prepmt. Line Amount" THEN
            EXIT(TRUE);`

---

### Codeunit 439.CalcSalesDocAmount

- Depth: 1
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 439.CheckApprSalesDocument

- Depth: 1
- Call path: Codeunit 414.PerformManualRelease → Codeunit 439.CheckApprSalesDocument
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
  - Evidence: `Codeunit439.txt:319` — `ApprovalTemplate.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:322` — `ApprovalTemplate.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:323` — `ApprovalTemplate.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:324` — `ApprovalTemplate.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:326` — `ApprovalTemplate.SETRANGE("Department Code",SalesHeader."Shortcut Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:328` — `EXIT(NOT ApprovalTemplate.ISEMPTY);`

---

### Codeunit 439.TestSalesPayment

- Depth: 1
- Call path: Codeunit 414.PerformManualRelease → Codeunit 439.TestSalesPayment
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
  - Evidence: `Codeunit439.txt:1557` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1559` — `SalesInvHeader.SETCURRENTKEY("Prepayment Order No.","Prepayment Invoice");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1560` — `SalesInvHeader.SETRANGE("Prepayment Order No.",SalesHeader."No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1561` — `SalesInvHeader.SETRANGE("Prepayment Invoice",TRUE);`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN → IF (SalesInvHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1563-1564` — `REPEAT
            CustLedgerEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1565` — `CustLedgerEntry.SETRANGE("Document Type",CustLedgerEntry."Document Type"::Invoice);`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1566` — `CustLedgerEntry.SETRANGE("Document No.",SalesInvHeader."No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1567` — `CustLedgerEntry.SETFILTER("Remaining Amt. (LCY)",'<>%1',0);`
- **exit** — IF (EntryFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1573` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1575` — `EXIT(FALSE);`

---

### Codeunit 439.TestSalesPrepayment

- Depth: 1
- Call path: Codeunit 414.PerformManualRelease → Codeunit 439.TestSalesPrepayment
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
  - Evidence: `Codeunit439.txt:1517` — `SalesLines.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1518` — `SalesLines.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1519` — `SalesLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- **exit** — IF (SalesLines.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1521-1523` — `REPEAT
          IF SalesLines."Prepmt. Amt. Inv." <> SalesLines."Prepmt. Line Amount" THEN
            EXIT(TRUE);`

---

### Codeunit 5771.Release

- Depth: 1
- Call path: Codeunit 414 → Codeunit 5771.Release
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | DELETEALL | 1 |
| Table 37 | READ | 8 |
| Table 5765 | READ | 6 |
| Table 37 | REF | 1 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:36` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:39` — `SalesLine.SETCURRENTKEY("Document Type","Document No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:40` — `SalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:41` — `SalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:42` — `SalesLine.SETRANGE(Type,SalesLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:43` — `SalesLine.SETRANGE("Drop Shipment",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:44` — `SalesLine.SETRANGE("Job No.",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:68` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:69` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:70` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:71` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:72` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:73` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:74` — `WhseRqst.SETRANGE("Document Status",Status::Open);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:75` — `WhseRqst.DELETEALL(TRUE);`

---

### Codeunit 5771.Reopen

- Depth: 1
- Call path: Codeunit 414.Reopen → Codeunit 5771.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | MODIFY | 1 |
| Table 5765 | READ | 8 |
| Table 37 | REF | 1 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:91` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:92` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:93` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:94` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:95` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:96` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:97` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:102` — `WhseRqst.MODIFY;`

---

### Codeunit 903.Reopen

- Depth: 1
- Call path: Codeunit 414.ReopenATOs → Codeunit 903.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit903.txt:54-56` — `WITH AssemblyHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`

---

### Table 37.AsmToOrderExists

- Depth: 1
- Call path: Codeunit 414.ReleaseATOs → Table 37.AsmToOrderExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ATOLink.AsmExistsForSalesLine(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4902` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`

---

### Table 37.CalcVATAmountLines

- Depth: 1
- Call path: Codeunit 414 → Table 37.CalcVATAmountLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | DELETEALL | 1 |
| Table 290 | INSERT | 1 |
| Table 290 | MODIFY | 4 |
| Table 290 | READ | 2 |
| Table 4 | READ | 1 |
| Table 290 | WRITE | 6 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3976` — `Currency.GET(SalesHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3978` — `VATAmountLine.DELETEALL;`
- **record_write** — IF (NOT VATAmountLine.GET(
                   "VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4002` — `VATAmountLine.INSERT;`
- **record_write** — CASE (QtyType) = QtyType::General (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4017` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Invoicing (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4067` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Shipping (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4091` — `VATAmountLine.MODIFY;`
- **record_write** — IF (RoundingLineInserted AND (TotalVATAmount <> 0)) THEN → IF (VATAmountLine.GET(SalesLine."VAT Identifier",SalesLine."VAT Calculation Type",
             SalesLine."Tax Group Code",FALSE,SalesLine."Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4221` — `VATAmountLine.MODIFY;`

---

### Table 37.IsServiceItem

- Depth: 1
- Call path: Codeunit 414 → Table 37.IsServiceItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Type <> Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:5185` — `EXIT(FALSE);`
- **exit** — IF ("No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:5187` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:5189` — `EXIT(Item.Type = Item.Type::Service);`

---

### Table 37.SetSalesHeader

- Depth: 1
- Call path: Codeunit 414 → Table 37.SetSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2977` — `SalesHeader.TESTFIELD("Currency Factor");`
- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2978` — `Currency.GET(SalesHeader."Currency Code");`
- **record_validation** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2979` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Table 37.UpdateVATOnLines

- Depth: 1
- Call path: Codeunit 414 → Table 37.UpdateVATOnLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | READ | 1 |
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (QtyType = QtyType::Shipping) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3830` — `EXIT;`
- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3834` — `Currency.GET(SalesHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3836` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3843-3845` — `REPEAT
            IF NOT ZeroAmountLine(QtyType) THEN BEGIN
              VATAmountLine.GET("VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0);`
- **record_write** — IF (VATAmountLine.Modified) THEN → IF (NOT TempVATAmountLineRemainder.GET(
                     "VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3852` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — IF (VATAmountLine.Modified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3957` — `TempVATAmountLineRemainder.MODIFY;`

---

### Codeunit 398.CalculateTax

- Depth: 2
- Call path: Codeunit 414 → Table 37.CalcVATAmountLines → Codeunit 398.CalculateTax
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 319 | READ | 4 |
| Table 322 | READ | 9 |

**Source-level effects by branch**

- **exit** — IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR
         ((Amount = 0) AND (Quantity = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:46` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:55` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:56` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:66` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:67` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:69` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:71` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:73` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:75` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:76` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:94` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:111-114` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`

---

### Codeunit 398.ReverseCalculateTax

- Depth: 2
- Call path: Codeunit 414 → Table 37.CalcVATAmountLines → Codeunit 398.ReverseCalculateTax
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 319 | READ | 4 |
| Table 322 | READ | 9 |

**Source-level effects by branch**

- **exit** — IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR
         ((Amount = 0) AND (Quantity = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:140` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:149` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:150` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:164` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:165` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:167` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:169` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:171` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:173` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:174` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:266` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:286-289` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`

---

### Codeunit 439.SalesLines

- Depth: 2
- Call path: Codeunit 414.PerformManualRelease → Codeunit 439.TestSalesPrepayment → Codeunit 439.SalesLines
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
  - Evidence: `Codeunit439.txt:352` — `SalesLines.SETCURRENTKEY("Document Type","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:353` — `SalesLines.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:354` — `SalesLines.SETRANGE("Document No.",SalesHeader."No.");`
- **exit** — IF (SalesLines.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:356-358` — `REPEAT
          IF (SalesLines.Quantity <> 0) AND (SalesLines."Line Amount" <> 0) THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:361` — `EXIT(FALSE);`

---

### Codeunit 5771.CreateWhseRqst

- Depth: 2
- Call path: Codeunit 414 → Codeunit 5771.Release → Codeunit 5771.CreateWhseRqst
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | INSERT | 1 |
| Table 5765 | MODIFY | 1 |
| Table 36 | READ | 2 |
| Table 37 | READ | 3 |
| Table 37 | REF | 1 |
| Table 5765 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (((WhseType = WhseType::Outbound) AND
          (Location.RequireShipment(SalesLine."Location Code") OR
           Location.RequirePicking(SalesLine."Location Code"))) OR
         ((WhseType = WhseType::Inbound) AND
          (Location.RequireReceive(SalesLine."Location Code") OR
           Location.RequirePutaway(SalesLine."Location Code")))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:119` — `SalesLine2.SETRANGE("Location Code",SalesLine."Location Code");`
- **record_filter** — IF (((WhseType = WhseType::Outbound) AND
          (Location.RequireShipment(SalesLine."Location Code") OR
           Location.RequirePicking(SalesLine."Location Code"))) OR
         ((WhseType = WhseType::Inbound) AND
          (Location.RequireReceive(SalesLine."Location Code") OR
           Location.RequirePutaway(SalesLine."Location Code")))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:120` — `SalesLine2.SETRANGE("Unit of Measure Code",'');`
- **record_validation** — IF (((WhseType = WhseType::Outbound) AND
          (Location.RequireShipment(SalesLine."Location Code") OR
           Location.RequirePicking(SalesLine."Location Code"))) OR
         ((WhseType = WhseType::Inbound) AND
          (Location.RequireReceive(SalesLine."Location Code") OR
           Location.RequirePutaway(SalesLine."Location Code")))) THEN → IF (SalesLine2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:122` — `SalesLine2.TESTFIELD("Unit of Measure Code");`
- **record_filter** — IF (((WhseType = WhseType::Outbound) AND
          (Location.RequireShipment(SalesLine."Location Code") OR
           Location.RequirePicking(SalesLine."Location Code"))) OR
         ((WhseType = WhseType::Inbound) AND
          (Location.RequireReceive(SalesLine."Location Code") OR
           Location.RequirePutaway(SalesLine."Location Code")))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:140` — `SalesHeader.SETRANGE("Location Filter",SalesLine."Location Code");`
- **record_calculation** — IF (((WhseType = WhseType::Outbound) AND
          (Location.RequireShipment(SalesLine."Location Code") OR
           Location.RequirePicking(SalesLine."Location Code"))) OR
         ((WhseType = WhseType::Inbound) AND
          (Location.RequireReceive(SalesLine."Location Code") OR
           Location.RequirePutaway(SalesLine."Location Code")))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:141` — `SalesHeader.CALCFIELDS("Completely Shipped");`
- **record_write** — IF (((WhseType = WhseType::Outbound) AND
          (Location.RequireShipment(SalesLine."Location Code") OR
           Location.RequirePicking(SalesLine."Location Code"))) OR
         ((WhseType = WhseType::Inbound) AND
          (Location.RequireReceive(SalesLine."Location Code") OR
           Location.RequirePutaway(SalesLine."Location Code")))) THEN → IF (NOT WhseRqst.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:144` — `WhseRqst.MODIFY;`

---

### Codeunit 80.GetSalesLines

- Depth: 2
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.SumSalesLinesTemp

- Depth: 2
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.SumSalesLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 904.Reopen

- Depth: 2
- Call path: Codeunit 414.ReopenATOs → Codeunit 903.Reopen → Codeunit 904.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | MODIFY | 1 |
| Table 7325 | MODIFY | 1 |
| Table 5765 | READ | 8 |
| Table 7325 | READ | 5 |
| Table 901 | REF | 1 |
| Table 5765 | WRITE | 1 |
| Table 7325 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:57` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:58` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:59` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:60` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Assembly Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:61` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:62` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:63` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:68` — `WhseRqst.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:71` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Assembly);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:72` — `WhsePickRqst.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:73` — `WhsePickRqst.SETRANGE(Status,Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:77` — `WhsePickRqst.MODIFY;`

---

### Table 37.CalcInvDiscToInvoice

- Depth: 2
- Call path: Codeunit 414 → Table 37.UpdateVATOnLines → Table 37.CalcInvDiscToInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.GetAbsMin

- Depth: 2
- Call path: Codeunit 414 → Table 37.CalcVATAmountLines → Table 37.GetAbsMin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ABS(QtyHandled) < ABS(QtyToHandle)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4610` — `EXIT(QtyHandled);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4612` — `EXIT(QtyToHandle);`

---

### Table 37.GetCPGInvRoundAcc

- Depth: 2
- Call path: Codeunit 414 → Table 37.CalcVATAmountLines → Table 37.GetCPGInvRoundAcc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 5105 | READ | 1 |
| Table 92 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesSetup."Invoice Rounding") THEN → IF (Cust.GET(SalesHeader."Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4234` — `CustPostingGroup.GET(Cust."Customer Posting Group")`
- **record_lookup** — IF (SalesSetup."Invoice Rounding") THEN → IF (Cust.GET(SalesHeader."Bill-to Customer No.")) ELSE → IF (CustTemplate.GET(SalesHeader."Sell-to Customer Template Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4237` — `CustPostingGroup.GET(CustTemplate."Customer Posting Group");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4239` — `EXIT(CustPostingGroup."Invoice Rounding Account");`

---

### Table 37.GetItem

- Depth: 2
- Call path: Codeunit 414 → Table 37.IsServiceItem → Table 37.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ("No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3002` — `Item.GET("No.");`

---

### Table 37.GetLineAmountToHandle

- Depth: 2
- Call path: Codeunit 414 → Table 37.CalcVATAmountLines → Table 37.GetLineAmountToHandle
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Line Discount %" = 100) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4700` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4705` — `EXIT(LineAmount - LineDiscAmount);`

---

### Table 37.InitOutstanding

- Depth: 2
- Call path: Codeunit 414 → Table 37.UpdateVATOnLines → Table 37.InitOutstanding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.UpdateItemChargeAssgnt

- Depth: 2
- Call path: Codeunit 414 → Table 37.UpdateVATOnLines → Table 37.UpdateItemChargeAssgnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5809 | MODIFY | 1 |
| Table 5809 | READ | 9 |
| Table 5809 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3707` — `ERROR(Text055,FIELDCAPTION("Quantity Invoiced"),FIELDCAPTION("Qty. Assigned"),FIELDCAPTION("Qty. to Assign"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3709` — `ItemChargeAssgntSales.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3710` — `ItemChargeAssgntSales.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3711` — `ItemChargeAssgntSales.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3712` — `ItemChargeAssgntSales.SETRANGE("Document Line No.","Line No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3713` — `ItemChargeAssgntSales.CALCSUMS("Qty. to Assign");`
- **record_filter** — IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3716` — `ItemChargeAssgntSales.SETFILTER("Qty. Assigned",'<>0');`
- **error** — IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) THEN → IF (NOT ItemChargeAssgntSales.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3718-3719` — `ERROR(Text026,
            FIELDCAPTION(Amount));`
- **record_filter** — IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3720` — `ItemChargeAssgntSales.SETRANGE("Qty. Assigned");`
- **record_write** — IF (ItemChargeAssgntSales.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3750` — `ItemChargeAssgntSales.MODIFY;`

---

### Table 37.ZeroAmountLine

- Depth: 2
- Call path: Codeunit 414 → Table 37.CalcVATAmountLines → Table 37.ZeroAmountLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF (Type = Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4830` — `EXIT(TRUE);`
- **exit** — IF (Quantity = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4832` — `EXIT(TRUE);`
- **exit** — IF ("Unit Price" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4834` — `EXIT(TRUE);`
- **exit** — IF (QtyType = QtyType::Invoicing) THEN → IF ("Qty. to Invoice" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4837` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4838` — `EXIT(FALSE);`

---

### Table 4.InitRoundingPrecision

- Depth: 2
- Call path: Codeunit 414 → Table 37.CalcVATAmountLines → Table 4.InitRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table4.txt:324` — `GLSetup.GET;`

---

### Table 4.VATRoundingDirection

- Depth: 2
- Call path: Codeunit 414 → Table 37.CalcVATAmountLines → Table 4.VATRoundingDirection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Nearest (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:353` — `EXIT('=');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Up (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:355` — `EXIT('>');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Down (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:357` — `EXIT('<');`

---

### Table 904.AsmExistsForSalesLine

- Depth: 2
- Call path: Codeunit 414.ReleaseATOs → Table 37.AsmToOrderExists → Table 904.AsmExistsForSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:958` — `EXIT(FINDFIRST);`

---

### Codeunit 80.CreatePrepaymentLines

- Depth: 3
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 2 |
| Table 37 | MODIFY | 1 |
| Table 15 | READ | 1 |
| Table 252 | READ | 1 |
| Table 37 | READ | 3 |
| Table 113 | REF | 1 |
| Table 37 | VALIDATE | 7 |
| Table 37 | WRITE | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5420` — `EXIT;`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5466` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5467` — `GenPostingSetup.TESTFIELD("Sales Prepayments Account");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5469` — `GLAcc.GET(GenPostingSetup."Sales Prepayments Account");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5472` — `TempPrepmtSalesLine.SETRANGE("No.",GLAcc."No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5473` — `TempPrepmtSalesLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5474` — `TempLineFound := TempPrepmtSalesLine.FINDFIRST;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5481-5482` — `TempPrepmtSalesLine.VALIDATE(
                  "Unit Price",TempPrepmtSalesLine."Unit Price" + "Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5483` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5487` — `TempPrepmtSalesLine.MODIFY;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE → IF (CompleteFunctionality) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5495` — `TempPrepmtSalesLine.VALIDATE(Type,TempPrepmtSalesLine.Type::"G/L Account")`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5498` — `TempPrepmtSalesLine.VALIDATE("No.",GenPostingSetup."Sales Prepayments Account");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5500` — `TempPrepmtSalesLine.VALIDATE(Quantity,-1);`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5504` — `TempPrepmtSalesLine.VALIDATE("Unit Price","Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5505` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5514` — `TempPrepmtSalesLine.INSERT;`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5527` — `TempPrepmtSalesLine.INSERT;`

---

### Codeunit 80.MergeSaleslines

- Depth: 3
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.MergeSaleslines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 2 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5851` — `MergedSalesline.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5860` — `MergedSalesline.INSERT;`

---

### Codeunit 80.SumSalesLines2

- Depth: 3
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 311 | READ | 1 |
| Table 37 | READ | 4 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3899` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3903` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3905` — `OldSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3906` — `OldSalesLine.SETRANGE("Document No.","No.");`
- **record_write** — IF (InsertSalesLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3947` — `NewSalesLine.INSERT;`

---

### Table 14.RequirePicking

- Depth: 3
- Call path: Codeunit 414 → Codeunit 5771.Release → Codeunit 5771.CreateWhseRqst → Table 14.RequirePicking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:496` — `EXIT(Location."Require Pick");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:497` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:498` — `EXIT(WhseSetup."Require Pick");`

---

### Table 14.RequirePutaway

- Depth: 3
- Call path: Codeunit 414 → Codeunit 5771.Release → Codeunit 5771.CreateWhseRqst → Table 14.RequirePutaway
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:512` — `EXIT(Location."Require Put-away");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:513` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:514` — `EXIT(WhseSetup."Require Put-away");`

---

### Table 14.RequireReceive

- Depth: 3
- Call path: Codeunit 414 → Codeunit 5771.Release → Codeunit 5771.CreateWhseRqst → Table 14.RequireReceive
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:504` — `EXIT(Location."Require Receive");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:505` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:506` — `EXIT(WhseSetup."Require Receive");`

---

### Table 14.RequireShipment

- Depth: 3
- Call path: Codeunit 414 → Codeunit 5771.Release → Codeunit 5771.CreateWhseRqst → Table 14.RequireShipment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:488` — `EXIT(Location."Require Shipment");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:489` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:490` — `EXIT(WhseSetup."Require Shipment");`

---

### Table 37.GetSalesHeader

- Depth: 3
- Call path: Codeunit 414 → Table 37.CalcVATAmountLines → Table 37.GetLineAmountToHandle → Table 37.GetSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (("Document Type" <> SalesHeader."Document Type") OR ("Document No." <> SalesHeader."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2987` — `SalesHeader.GET("Document Type","Document No.");`
- **record_validation** — IF (("Document Type" <> SalesHeader."Document Type") OR ("Document No." <> SalesHeader."No.")) THEN → IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2991` — `SalesHeader.TESTFIELD("Currency Factor");`
- **record_lookup** — IF (("Document Type" <> SalesHeader."Document Type") OR ("Document No." <> SalesHeader."No.")) THEN → IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2992` — `Currency.GET(SalesHeader."Currency Code");`
- **record_validation** — IF (("Document Type" <> SalesHeader."Document Type") OR ("Document No." <> SalesHeader."No.")) THEN → IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2993` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Table 37.GetSalesSetup

- Depth: 3
- Call path: Codeunit 414 → Table 37.CalcVATAmountLines → Table 37.GetCPGInvRoundAcc → Table 37.GetSalesSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT SalesSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3540` — `SalesSetup.GET;`

---

### Table 37.InitOutstandingAmount

- Depth: 3
- Call path: Codeunit 414 → Table 37.UpdateVATOnLines → Table 37.InitOutstanding → Table 37.InitOutstandingAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 378.PrepmtGetAnyExtText

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 378.PrepmtGetAnyExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 280 | DELETEALL | 1 |
| Table 280 | INSERT | 1 |
| Table 15 | READ | 1 |
| Table 279 | READ | 6 |
| Table 113 | REF | 1 |
| Table 115 | REF | 1 |
| Table 123 | REF | 1 |
| Table 125 | REF | 1 |
| Table 280 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:202` — `ExtTextLine.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:204` — `GLAcc.GET(GLAccNo);`
- **exit** — IF (NOT GLAcc."Automatic Ext. Texts") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:206` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:208` — `ExtTextHeader.SETRANGE("Table Name",ExtTextHeader."Table Name"::"G/L Account");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:209` — `ExtTextHeader.SETRANGE("No.",GLAccNo);`
- **record_filter** — CASE (TabNo) = DATABASE::"Sales Invoice Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:212` — `ExtTextHeader.SETRANGE("Prepmt. Sales Invoice",TRUE);`
- **record_filter** — CASE (TabNo) = DATABASE::"Sales Cr.Memo Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:214` — `ExtTextHeader.SETRANGE("Prepmt. Sales Credit Memo",TRUE);`
- **record_filter** — CASE (TabNo) = DATABASE::"Purch. Inv. Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:216` — `ExtTextHeader.SETRANGE("Prepmt. Purchase Invoice",TRUE);`
- **record_filter** — CASE (TabNo) = DATABASE::"Purch. Cr. Memo Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:218` — `ExtTextHeader.SETRANGE("Prepmt. Purchase Credit Memo",TRUE);`
- **record_lookup** — IF (ReadLines(ExtTextHeader,DocumentDate,LanguageCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:221` — `TmpExtTextLine.FIND('-');`
- **record_write** — IF (ReadLines(ExtTextHeader,DocumentDate,LanguageCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:224` — `ExtTextLine.INSERT;`

---

### Codeunit 5836.CalcSalesLineCostLCY

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.DivideAmount

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.DivideAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3542` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3552` — `TempVATAmountLine.GET("VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0);`
- **record_write** — IF (NOT TempVATAmountLineRemainder.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3558` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3644` — `TempVATAmountLineRemainder.MODIFY;`

---

### Codeunit 80.DividePrepmtAmountLCY

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.DividePrepmtAmountLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.GetCurrency

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.GetCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3534` — `Currency.GET("Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3535` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Codeunit 80.GetGLSetup

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6175` — `GLSetup.GET;`

---

### Codeunit 80.GetSalesLineAdjCostLCY

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.GetSalesLineAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — CASE (TRUE) = "Shipment No." <> '',"Return Receipt No." <> '' (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3969` — `EXIT(AdjCostLCY);`
- **exit** — CASE (TRUE) = QtyType = QtyType::General (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3971` — `EXIT(ROUND("Outstanding Quantity" * "Unit Cost (LCY)") + AdjCostLCY);`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] → IF ("Qty. to Invoice" > "Qty. to Ship") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3975` — `EXIT(ROUND("Qty. to Ship" * "Unit Cost (LCY)") + AdjCostLCY);`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3976` — `EXIT(ROUND("Qty. to Invoice" * "Unit Cost (LCY)"));`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] → IF ("Qty. to Invoice" > "Return Qty. to Receive") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3981` — `EXIT(ROUND("Return Qty. to Receive" * "Unit Cost (LCY)") + AdjCostLCY);`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3982` — `EXIT(ROUND("Qty. to Invoice" * "Unit Cost (LCY)"));`

---

### Codeunit 80.InsertedPrepmtVATBaseToDeduct

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.InsertedPrepmtVATBaseToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5564` — `EXIT(PrepmtVATBaseToDeduct);`

---

### Codeunit 80.InvoiceRounding

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.InvoiceRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 92 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3759` — `Currency.TESTFIELD("Invoice Rounding Precision");`
- **record_lookup** — IF (InvoiceRoundingAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3769` — `CustPostingGr.GET(SalesHeader."Customer Posting Group");`
- **record_validation** — IF (InvoiceRoundingAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3770` — `CustPostingGr.TESTFIELD("Invoice Rounding Account");`

---

### Codeunit 80.MAX

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.MAX
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (number1 > number2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6304` — `EXIT(number1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6305` — `EXIT(number2);`

---

### Codeunit 80.RoundAmount

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.TestGetShipmentPPmtAmtToDeduct

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.TestGetShipmentPPmtAmtToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 1 |
| Table 37 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5989` — `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5990` — `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5991` — `SalesLine2.SETFILTER(Quantity,'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5992` — `SalesLine2.SETFILTER("Qty. to Invoice",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5993` — `SalesLine2.SETFILTER("Shipment No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5994` — `SalesLine2.SETFILTER("Prepmt Amt to Deduct",'<>0');`
- **exit** — IF (SalesLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5996` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5997` — `SalesLine2.SETRANGE("Prepmt Amt to Deduct");`
- **record_lookup** — IF (SalesLine2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6000-6002` — `REPEAT
          IF SalesShptLine.GET(SalesLine2."Shipment No.",SalesLine2."Shipment Line No.") THEN BEGIN
            TempSalesLine3 := SalesLine2;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6003` — `TempSalesLine3.INSERT;`
- **record_write** — IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLine."Order Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6012` — `TempTotalSalesLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6017` — `TempTotalSalesLine.MODIFY;`
- **record_lookup** — IF (TempSalesLine3.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6022-6028` — `REPEAT
          IF TempSalesShptLine.GET(TempSalesLine3."Shipment No.",TempSalesLine3."Shipment Line No.") THEN BEGIN
            IF SalesLine2.GET(TempSalesLine3."Document Type"::Order,TempSalesShptLine."Order No.",TempSalesShptLine."Order Line No.") THEN
              IF TempTotalSalesLine.GET(
                   TempSalesLine3."Document Type"::Order,TempSalesShptLine."Order No.",TempSalesShptLine."Order Line No.")
              THEN BEGIN
                MaxAmtToDeduct := SalesLine2."Prepmt. Amt. Inv." - SalesLine2."Prepmt Amt Deducted";`
- **error** — IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6031` — `ERROR(STRSUBSTNO(Text050,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`
- **error** — IF ((TempTotalSalesLine."Qty. to Invoice" = SalesLine2.Quantity - SalesLine2."Quantity Invoiced") AND
                   (TempTotalSalesLine."Prepmt Amt to Deduct" <> MaxAmtToDeduct)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6036` — `ERROR(STRSUBSTNO(Text051,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`

---

### Table 37.SetHasBeenShown

- Depth: 4
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Table 37.SetHasBeenShown
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 378.ReadLines

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 378.PrepmtGetAnyExtText → Codeunit 378.ReadLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 279 | READ | 10 |
| Table 280 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:444-445` — `ExtTextHeader.SETCURRENTKEY(
        "Table Name","No.","Language Code","All Language Codes","Starting Date","Ending Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:446` — `ExtTextHeader.SETRANGE("Starting Date",0D,DocDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:447` — `ExtTextHeader.SETFILTER("Ending Date",'%1..|%2',DocDate,0D);`
- **record_filter** — IF (LanguageCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:449` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:451` — `EXIT;`
- **record_filter** — IF (LanguageCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:453` — `ExtTextHeader.SETRANGE("Language Code",LanguageCode);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:455` — `ExtTextHeader.SETRANGE("All Language Codes",TRUE);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:456` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:458` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:462` — `ExtTextLine.SETRANGE("Table Name",ExtTextHeader."Table Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:463` — `ExtTextLine.SETRANGE("No.",ExtTextHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:464` — `ExtTextLine.SETRANGE("Language Code",ExtTextHeader."Language Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:465` — `ExtTextLine.SETRANGE("Text No.",ExtTextHeader."Text No.");`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:467` — `TmpExtTextLine.DELETEALL;`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:470` — `TmpExtTextLine.INSERT;`
- **exit** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:472` — `EXIT(TRUE);`

---

### Codeunit 5836.CalcSalesLineRcptAdjCostLCY

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY → Codeunit 5836.CalcSalesLineRcptAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcSalesLineShptAdjCostLCY

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY → Codeunit 5836.CalcSalesLineShptAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.AdjustInvLineWith100PctPrepmt

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.TestGetShipmentPPmtAmtToDeduct → Codeunit 80.AdjustInvLineWith100PctPrepmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | MODIFY | 1 |
| Table 37 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesInvoiceLine."Prepayment %" = 100) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6049` — `SalesOrderLine.FIND;`
- **record_write** — IF (SalesInvoiceLine."Prepayment %" = 100) THEN → IF (TempTotalSalesLine."Qty. to Invoice" = SalesOrderLine.Quantity - SalesOrderLine."Quantity Invoiced") THEN → IF (DiffAmtToDeduct <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6057` — `SalesInvoiceLine.MODIFY;`

---

### Codeunit 80.GetLineDataFromOrder

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.InsertedPrepmtVATBaseToDeduct → Codeunit 80.GetLineDataFromOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 1 |
| Table 37 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5698-5699` — `WITH SalesLine DO BEGIN
        SalesShptLine.GET("Shipment No.","Shipment Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5700` — `SalesOrderLine.GET("Document Type"::Order,SalesShptLine."Order No.",SalesShptLine."Order Line No.");`

---

### Codeunit 80.GetPrepmtDiffToLineAmount

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.DivideAmount → Codeunit 80.GetPrepmtDiffToLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5836-5839` — `WITH TempPrepmtDeductLCYSalesLine DO
        IF SalesLine."Prepayment %" = 100 THEN
          IF GET(SalesLine."Document Type",SalesLine."Document No.",SalesLine."Line No.") THEN
            EXIT("Prepmt Amt to Deduct" - "Line Amount");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5840` — `EXIT(0);`

---

### Codeunit 80.GetQtyToInvoice

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.InsertedPrepmtVATBaseToDeduct → Codeunit 80.GetQtyToInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Qty. to Invoice" > AllowedQtyToInvoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5688` — `EXIT(AllowedQtyToInvoice);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5689` — `EXIT("Qty. to Invoice");`

---

### Codeunit 80.IncrAmount

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount → Codeunit 80.IncrAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.Increment

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount → Codeunit 80.Increment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.UpdatePrepmtAmountInvBuf

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.DividePrepmtAmountLCY → Codeunit 80.UpdatePrepmtAmountInvBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.ExchangeAmtFCYToLCY

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.DividePrepmtAmountLCY → Table 330.ExchangeAmtFCYToLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:184` — `EXIT(Amount);`
- **exit** — IF ("Relational Currency Code" = '') ELSE → CASE (FixExchangeRateAmt) = "Fix Exchange Rate Amount"::Both → CASE ("Fix Exchange Rate Amount") = "Fix Exchange Rate Amount"::Both (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:238` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:245` — `EXIT(Amount);`

---

### Table 330.VATExchangeAmtFCYToLCY

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount → Table 330.VATExchangeAmtFCYToLCY
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:582` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:587` — `EXIT(Amount);`

---

### Table 4.InvoiceRoundingDirection

- Depth: 5
- Call path: Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.InvoiceRounding → Table 4.InvoiceRoundingDirection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE ("Invoice Rounding Type") = "Invoice Rounding Type"::Nearest (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:365` — `EXIT('=');`
- **exit** — CASE ("Invoice Rounding Type") = "Invoice Rounding Type"::Up (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:367` — `EXIT('>');`
- **exit** — CASE ("Invoice Rounding Type") = "Invoice Rounding Type"::Down (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:369` — `EXIT('<');`

---

## 4. Condition-to-data lineage

### Codeunit 414.CheckDept

IF condition: (recSalesHeader."Shortcut Dimension 1 Code" = '')
- Source: Codeunit414.txt:416
- Table field references:
  - recSalesHeader -> Table 36 (Sales Header).Shortcut Dimension 1 Code [Field 29, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: recSalesHeader."Shortcut Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.CheckSO

IF condition: PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK
- Source: Codeunit414.txt:392
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PAGE, SalesHeader1, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Flag
- Source: Codeunit414.txt:399
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK) = True
    - Flag := TRUE (source line 393)
  - Incoming path 2: IF (PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK) = False
    - Unresolved incoming values: Flag
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.PerformManualRelease

IF condition: SlsLine.FIND('-')
- Source: Codeunit414.txt:242
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalManagement.TestSalesPrepayment(SalesHeader)
- Source: Codeunit414.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (SlsLine.FIND('-')) = False
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)
- Source: Codeunit414.txt:251
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status <> Status::"Pending Prepayment"
- Source: Codeunit414.txt:252
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True
    - Unresolved incoming values: Status
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalManagement.CheckApprSalesDocument(SalesHeader)
- Source: Codeunit414.txt:260
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True
    - Unresolved incoming values: SalesHeader
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Status
- Source: Codeunit414.txt:261
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FINDSET
- Source: Codeunit414.txt:274
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = False -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = True -> CASE Status IN (Status::Open)
    - Unresolved incoming values: ApprovalEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovedOnly AND TestApprovalLimit(SalesHeader)
- Source: Codeunit414.txt:280
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = False -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = True -> CASE Status IN (Status::Open) -> IF (ApprovalEntry.FINDSET) = True
    - Unresolved incoming values: ApprovedOnly, SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status<>Status::Released
- Source: Codeunit414.txt:293
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = False
    - Unresolved incoming values: Status
  - Incoming path 2: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = False
    - Unresolved incoming values: Status
  - Incoming path 3: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = False
    - Unresolved incoming values: Status
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.ReleaseATOs

IF condition: SalesLine.FINDSET
- Source: Codeunit414.txt:356
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.Reopen

IF condition: "Document Type" <> "Document Type"::Order
- Source: Codeunit414.txt:214
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: Codeunit414.txt:222
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" <> "Document Type"::Order) = True
  - Incoming path 2: IF ("Document Type" <> "Document Type"::Order) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.ReopenATOs

IF condition: SalesLine.FINDSET
- Source: Codeunit414.txt:371
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.TestApprovalLimit

IF condition: UserSetup."Unlimited Sales Approval"
- Source: Codeunit414.txt:340
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Sales Approval [Field 14, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppAmountLCY > UserSetup."Sales Amount Approval Limit"
- Source: Codeunit414.txt:343
- Table field references:
  - UserSetup -> Table 91 (User Setup).Sales Amount Approval Limit [Field 12, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup."Unlimited Sales Approval") = True
    - Unresolved incoming values: AppAmountLCY, UserSetup."Sales Amount Approval Limit"
  - Incoming path 2: IF (UserSetup."Unlimited Sales Approval") = False
    - AppAmountLCY := TotalSalesLineLCY.Amount (source line 338)
      - Upstream TotalSalesLineLCY.Amount has no tracked assignment on this path
    - Unresolved incoming values: UserSetup."Sales Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.TestPrepayment

IF condition: SalesLines.FIND('-')
- Source: Codeunit414.txt:324
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSalesPayment

IF condition: SalesSetup."Check Prepmt. when Posting"
- Source: Codeunit439.txt:1558
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Check Prepmt. when Posting [Field 32, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Check Prepmt. when Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvHeader.FIND('-')
- Source: Codeunit439.txt:1562
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgerEntry.FINDFIRST
- Source: Codeunit439.txt:1568
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = True
    - Unresolved incoming values: CustLedgerEntry.FINDFIRST
  - Incoming path 2: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = False
    - Unresolved incoming values: CustLedgerEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryFound
- Source: Codeunit439.txt:1572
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
- Source: Codeunit439.txt:1520
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5771.Release

IF condition: SalesLine.FINDSET
- Source: Codeunit5771.txt:45
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: First OR (SalesLine."Location Code" <> OldLocationCode) OR                (WhseType <> OldWhseType)
- Source: Codeunit5771.txt:57
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True
    - WhseType := WhseType::Inbound (source line 55)
      - Depends on WhseType assigned WhseType::Inbound at line 55
    - Unresolved incoming values: First, SalesLine."Location Code", OldLocationCode, OldWhseType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5771.Reopen

IF condition: WhseRqst.FINDSET
- Source: Codeunit5771.txt:99
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 903.Reopen

IF condition: "Document Type" = "Document Type"::Order
- Source: Codeunit903.txt:61
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: Table37.txt:4901
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.CalcVATAmountLines

IF condition: SalesHeader."Currency Code" = ''
- Source: Table37.txt:3973
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Table37.txt:3983
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calculation Type"::"Sales Tax"]
- Source: Table37.txt:3988
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0)
- Source: Table37.txt:3992
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: Table37.txt:4004
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table37.txt:4009
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table37.txt:4015
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General) -> IF ("Allow Invoice Disc.") = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General) -> IF ("Allow Invoice Disc.") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Table37.txt:4021
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipment No." = ''
- Source: Table37.txt:4025
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Return Receipt No." = ''
- Source: Table37.txt:4037
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table37.txt:4054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = True
  - Incoming path 2: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = False
  - Incoming path 3: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Receipt No." = '') = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Invoice Discount Calculation" <> SalesHeader."Invoice Discount Calculation"::Amount
- Source: Table37.txt:4057
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Invoice Discount Calculation [Field 121, Option]
- Option member: Invoice Discount Calculation::Amount - unverified; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = True -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation"
  - Incoming path 2: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = False -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation"
  - Incoming path 3: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Receipt No." = '') = True -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table37.txt:4065
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = True -> IF ("Allow Invoice Disc.") = True -> IF (SalesHeader."Invoice Discount Calculation" <> SalesHeader."Invoice Discount Calculation"::Amount) = True
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = False -> IF ("Allow Invoice Disc.") = True -> IF (SalesHeader."Invoice Discount Calculation" <> SalesHeader."Invoice Discount Calculation"::Amount) = True
  - Incoming path 3: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Receipt No." = '') = True -> IF ("Allow Invoice Disc.") = True -> IF (SalesHeader."Invoice Discount Calculation" <> SalesHeader."Invoice Discount Calculation"::Amount) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table37.txt:4071
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table37.txt:4082
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table37.txt:4089
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True -> IF ("Allow Invoice Disc.") = True
  - Incoming path 2: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = False -> IF ("Allow Invoice Disc.") = True
  - Incoming path 3: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True -> IF ("Allow Invoice Disc.") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table37.txt:4108
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE 
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE 
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Table37.txt:4109
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Table37.txt:4125
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Table37.txt:4153
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Table37.txt:4160
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Table37.txt:4172
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Includes Prepayment"
- Source: Table37.txt:4175
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T… -> IF (Positive) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Table37.txt:4197
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: Table37.txt:4208
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE  -> IF (SalesHeader."Prices Including VAT") = True -> CASE  -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE  -> IF (SalesHeader."Prices Including VAT") = True -> CASE  -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted AND (TotalVATAmount <> 0)
- Source: Table37.txt:4214
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4209)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4209
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4209)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4209
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4209)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4209
    - Unresolved incoming values: RoundingLineInserted
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.GET(SalesLine."VAT Identifier",SalesLine."VAT Calculation Type",              SalesLine."Tax Group Code",FALSE,SalesLine."Line Amount" >= 0)
- Source: Table37.txt:4215
- Table field references:
  - SalesLine -> Table 37 (Sales Line).VAT Identifier [Field 106, Code10]
  - SalesLine -> Table 37 (Sales Line).VAT Calculation Type [Field 77, Option]
  - SalesLine -> Table 37 (Sales Line).Tax Group Code [Field 87, Code10]
  - SalesLine -> Table 37 (Sales Line).Line Amount [Field 103, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: SalesLine."VAT Identifier", SalesLine."VAT Calculation Type", SalesLine."Tax Group Code", SalesLine."Line Amount"
  - Incoming path 2: CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: SalesLine."VAT Identifier", SalesLine."VAT Calculation Type", SalesLine."Tax Group Code", SalesLine."Line Amount"
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: SalesLine."VAT Identifier", SalesLine."VAT Calculation Type", SalesLine."Tax Group Code", SalesLine."Line Amount"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.IsServiceItem

IF condition: Type <> Type::Item
- Source: Table37.txt:5184
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "No." = ''
- Source: Table37.txt:5186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type <> Type::Item) = True
  - Incoming path 2: IF (Type <> Type::Item) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.SetSalesHeader

IF condition: SalesHeader."Currency Code" = ''
- Source: Table37.txt:2974
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.UpdateVATOnLines

IF condition: QtyType = QtyType::Shipping
- Source: Table37.txt:3829
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" = ''
- Source: Table37.txt:3831
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Table37.txt:3842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.Modified
- Source: Table37.txt:3846
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Modified [Field 12, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0)
- Source: Table37.txt:3847
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table37.txt:3855
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True
    - Unresolved incoming values: QtyType
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table37.txt:3861
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)
- Source: Table37.txt:3862
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Inv. Disc. Base Amount [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 3856)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 3856)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 3856)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table37.txt:3876
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = True
    - Unresolved incoming values: QtyType
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table37.txt:3884
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 2: CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 3: CASE 
    - Unresolved incoming values: QtyType
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table37.txt:3885
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                        ("Line Amount" = 0)
- Source: Table37.txt:3886
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - VATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Table37.txt:3911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = False
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine."VAT Base" = 0
- Source: Table37.txt:3921
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).VAT Base [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0
- Source: Table37.txt:3931
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - VATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = False
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = False
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = False
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineAmountToInvoice = 0
- Source: Table37.txt:3938
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 3856)
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 3856)
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 3856)
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table37.txt:3943
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyType
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::"Charge (Item)"
- Source: Table37.txt:3949
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE 
    - Unresolved incoming values: Type
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.CalculateTax

IF condition: NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity = 0))
- Source: Codeunit398.txt:43
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Amount, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: Codeunit398.txt:48
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: Codeunit398.txt:57
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: Codeunit398.txt:68
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Codeunit398.txt:72
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:79
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:83
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:95
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:96
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: Codeunit398.txt:110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.ReverseCalculateTax

IF condition: NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity = 0))
- Source: Codeunit398.txt:137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Amount := TotalAmount (source line 135)
      - Upstream TotalAmount has no tracked assignment on this path
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: Codeunit398.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: Codeunit398.txt:155
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: Codeunit398.txt:166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Codeunit398.txt:170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Maximum Amount/Qty." = 0
- Source: Codeunit398.txt:180
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:188
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount
- Source: Codeunit398.txt:196
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Codeunit398.txt:205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:252
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:268
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: Codeunit398.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 2: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 3: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TotalAmount) < MaxTaxAmount
- Source: Codeunit398.txt:296
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - Incoming path 2: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - Incoming path 3: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAmount = 0
- Source: Codeunit398.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 2: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 3: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Codeunit398.txt:309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True -> IF (TotalAmount = 0) = True -> CASE  -> CASE 
    - Found := TRUE (source line 304)
  - Incoming path 2: CASE  -> CASE 
    - Found := TRUE (source line 304)
  - Incoming path 3: CASE  -> CASE 
    - Found := TRUE (source line 304)
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAmount = 0
- Source: Codeunit398.txt:310
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True -> IF (TotalAmount = 0) = True -> CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 2: CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 3: CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SalesLines

IF condition: SalesLines.FINDSET
- Source: Codeunit439.txt:355
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLines.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5771.CreateWhseRqst

IF condition: ((WhseType = WhseType::Outbound) AND           (Location.RequireShipment(SalesLine."Location Code") OR            Location.RequirePicking(SalesLine."Location Code"))) OR          ((WhseType = WhseType::Inbound) AND           (Location.Requ…
- Source: Codeunit5771.txt:111
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseType, SalesLine."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2.FINDFIRST
- Source: Codeunit5771.txt:121
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((WhseType = WhseType::Outbound) AND           (Location.RequireShipment(SalesLine."Location Code")…) = True
    - Unresolved incoming values: SalesLine2.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseType = WhseType::Inbound
- Source: Codeunit5771.txt:136
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((WhseType = WhseType::Outbound) AND           (Location.RequireShipment(SalesLine."Location Code")…) = True -> IF (SalesLine2.FINDFIRST) = True
    - Unresolved incoming values: WhseType
  - Incoming path 2: IF (((WhseType = WhseType::Outbound) AND           (Location.RequireShipment(SalesLine."Location Code")…) = True -> IF (SalesLine2.FINDFIRST) = False
    - Unresolved incoming values: WhseType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseRqst.INSERT
- Source: Codeunit5771.txt:143
- Table field references:
  - WhseRqst.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((WhseType = WhseType::Outbound) AND           (Location.RequireShipment(SalesLine."Location Code")…) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (WhseType = WhseType::Inbound) = True
    - Unresolved incoming values: WhseRqst.INSERT
  - Incoming path 2: IF (((WhseType = WhseType::Outbound) AND           (Location.RequireShipment(SalesLine."Location Code")…) = True -> IF (SalesLine2.FINDFIRST) = False -> IF (WhseType = WhseType::Inbound) = True
    - Unresolved incoming values: WhseRqst.INSERT
  - Incoming path 3: IF (((WhseType = WhseType::Outbound) AND           (Location.RequireShipment(SalesLine."Location Code")…) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (WhseType = WhseType::Inbound) = False
    - Unresolved incoming values: WhseRqst.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetSalesLines

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit80.txt:3844
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLinesTemp

IF condition: TotalSalesLineLCY.Amount = 0
- Source: Codeunit80.txt:3878
- Table field references:
  - TotalSalesLineLCY -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalSalesLineLCY.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine."VAT %" = 0
- Source: Codeunit80.txt:3883
- Table field references:
  - TotalSalesLine -> Table 37 (Sales Line).VAT % [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalSalesLineLCY.Amount = 0) = True
    - Unresolved incoming values: TotalSalesLine."VAT %"
  - Incoming path 2: IF (TotalSalesLineLCY.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 904.Reopen

IF condition: WhseRqst.FINDSET
- Source: Codeunit904.txt:65
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsePickRqst.FIND('-')
- Source: Codeunit904.txt:74
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRqst.FINDSET) = True
  - Incoming path 2: IF (WhseRqst.FINDSET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.CalcInvDiscToInvoice

IF condition: Quantity = 0
- Source: Table37.txt:4248
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldInvDiscAmtToInv <> "Inv. Disc. Amount to Invoice"
- Source: Table37.txt:4257
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True
    - Unresolved incoming values: OldInvDiscAmtToInv
  - Incoming path 2: IF (Quantity = 0) = False
    - Unresolved incoming values: OldInvDiscAmtToInv
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetAbsMin

IF condition: ABS(QtyHandled) < ABS(QtyToHandle)
- Source: Table37.txt:4609
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyHandled, QtyToHandle
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetCPGInvRoundAcc

IF condition: SalesSetup."Invoice Rounding"
- Source: Table37.txt:4232
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(SalesHeader."Bill-to Customer No.")
- Source: Table37.txt:4233
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesHeader."Bill-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustTemplate.GET(SalesHeader."Sell-to Customer Template Code")
- Source: Table37.txt:4236
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Sell-to Customer Template Code [Field 5051, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Invoice Rounding") = True -> IF (Cust.GET(SalesHeader."Bill-to Customer No.")) = False
    - Unresolved incoming values: SalesHeader."Sell-to Customer Template Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetItem

IF condition: "No." <> Item."No."
- Source: Table37.txt:3001
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetLineAmountToHandle

IF condition: "Line Discount %" = 100
- Source: Table37.txt:4699
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.InitOutstanding

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table37.txt:2787
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.UpdateItemChargeAssgnt

IF condition: ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))
- Source: Table37.txt:3706
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrFieldNo <> 0) AND (Amount <> xRec.Amount)
- Source: Table37.txt:3715
- Table field references:
  - xRec.Amount: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True
    - Unresolved incoming values: CurrFieldNo, Amount, xRec.Amount
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False
    - Unresolved incoming values: CurrFieldNo, Amount, xRec.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemChargeAssgntSales.ISEMPTY
- Source: Table37.txt:3717
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True
    - Unresolved incoming values: ItemChargeAssgntSales.ISEMPTY
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True
    - Unresolved incoming values: ItemChargeAssgntSales.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntSales.FINDSET
- Source: Table37.txt:3723
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True
    - Unresolved incoming values: ItemChargeAssgntSales.FINDSET
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True
    - Unresolved incoming values: ItemChargeAssgntSales.FINDSET
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = False
    - Unresolved incoming values: ItemChargeAssgntSales.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table37.txt:3725
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table37.txt:3733
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <> 0
- Source: Table37.txt:3735
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: Quantity
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntSales."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount") / Quantity / ShareOfVAT,                  Currency."Unit-Amount Rounding Precision")
- Source: Table37.txt:3736
- Table field references:
  - ItemChargeAssgntSales -> Table 5809 (Item Charge Assignment (Sales)).Unit Cost [Field 10, Decimal]
  - Currency -> Table 4 (Currency).Unit-Amount Rounding Precision [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 3734)
    - Unresolved incoming values: ItemChargeAssgntSales."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - Incoming path 2: IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 3734)
    - Unresolved incoming values: ItemChargeAssgntSales."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - Incoming path 3: IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 3734)
    - Unresolved incoming values: ItemChargeAssgntSales."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtyToAssign > 0
- Source: Table37.txt:3743
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True -> IF (ItemChargeAssgntSales."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount…) = True
    - Unresolved incoming values: TotalQtyToAssign
  - Incoming path 2: IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True -> IF (ItemChargeAssgntSales."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount…) = True
    - Unresolved incoming values: TotalQtyToAssign
  - Incoming path 3: IF (NOT ItemChargeAssgntSales.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True -> IF (ItemChargeAssgntSales."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount…) = True
    - Unresolved incoming values: TotalQtyToAssign
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.ZeroAmountLine

IF condition: Type = Type::" "
- Source: Table37.txt:4829
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity = 0
- Source: Table37.txt:4831
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (Type = Type::" ") = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Unit Price" = 0
- Source: Table37.txt:4833
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Table37.txt:4835
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True -> IF ("Unit Price" = 0) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True -> IF ("Unit Price" = 0) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False -> IF ("Unit Price" = 0) = True
    - Unresolved incoming values: QtyType
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" = 0
- Source: Table37.txt:4836
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True -> IF ("Unit Price" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True -> IF ("Unit Price" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False -> IF ("Unit Price" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.InitRoundingPrecision

IF condition: GLSetup."Amount Rounding Precision" <> 0
- Source: Table4.txt:325
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unit-Amount Rounding Precision" <> 0
- Source: Table4.txt:329
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unit-Amount Rounding Precision [Field 74, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Amount Rounding Precision" <> 0) = True
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
  - Incoming path 2: IF (GLSetup."Amount Rounding Precision" <> 0) = False
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.VATRoundingDirection

CASE condition: "VAT Rounding Type"
- Source: Table4.txt:351
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CreatePrepaymentLines

IF condition: NOT FIND('+')
- Source: Codeunit80.txt:5419
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit80.txt:5425
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" <> 100
- Source: Codeunit80.txt:5434
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit80.txt:5435
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrePmtTestRun
- Source: Codeunit80.txt:5457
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
- Source: Codeunit80.txt:5462
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: Codeunit80.txt:5463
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
- Source: Codeunit80.txt:5471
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
- Source: Codeunit80.txt:5476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 5474)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 5474)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 5474)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" < TempPrepmtSalesLine."Prepayment %"
- Source: Codeunit80.txt:5485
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
- Source: Codeunit80.txt:5494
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
- Source: Codeunit80.txt:5519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.MergeSaleslines

IF condition: FIND('-')
- Source: Codeunit80.txt:5848
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit80.txt:5857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLines2

IF condition: OldSalesLine.FINDSET
- Source: Codeunit80.txt:3908
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldSalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: Codeunit80.txt:3912
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit80.txt:3919
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineQty <> 0
- Source: Codeunit80.txt:3927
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
- Source: Codeunit80.txt:3928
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
- Source: Codeunit80.txt:3929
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
- Source: Codeunit80.txt:3932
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
- Source: Codeunit80.txt:3936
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
- Source: Codeunit80.txt:3945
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
- Source: Codeunit80.txt:3949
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
- Source: Codeunit80.txt:3954
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 3953)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 3953)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 3: CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 3953)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePicking

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:495
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePutaway

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:511
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireReceive

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:503
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireShipment

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:487
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetSalesHeader

IF condition: ("Document Type" <> SalesHeader."Document Type") OR ("Document No." <> SalesHeader."No.")
- Source: Table37.txt:2986
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" = ''
- Source: Table37.txt:2988
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Document Type" <> SalesHeader."Document Type") OR ("Document No." <> SalesHeader."No.")) = True
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetSalesSetup

IF condition: NOT SalesSetupRead
- Source: Table37.txt:3539
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.InitOutstandingAmount

IF condition: Quantity = 0
- Source: Table37.txt:2808
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.Status = SalesHeader.Status::Released
- Source: Table37.txt:2817
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False
    - Unresolved incoming values: SalesHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table37.txt:2820
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: Table37.txt:2823
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = False -> IF (SalesHeader."Prices Including VAT") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table37.txt:2842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = True
  - Incoming path 2: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = False -> IF (SalesHeader."Prices Including VAT") = True
  - Incoming path 3: IF (Quantity = 0) = False -> IF (SalesHeader.Status = SalesHeader.Status::Released) = False -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.PrepmtGetAnyExtText

IF condition: NOT GLAcc."Automatic Ext. Texts"
- Source: Codeunit378.txt:205
- Table field references:
  - GLAcc -> Table 15 (G/L Account).Automatic Ext. Texts [Field 49, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLAcc."Automatic Ext. Texts"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TabNo
- Source: Codeunit378.txt:210
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadLines(ExtTextHeader,DocumentDate,LanguageCode)
- Source: Codeunit378.txt:220
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLAcc."Automatic Ext. Texts") = True -> CASE TabNo IN (DATABASE::"Sales Invoice Line")
    - Unresolved incoming values: ExtTextHeader, DocumentDate, LanguageCode
  - Incoming path 2: IF (NOT GLAcc."Automatic Ext. Texts") = True -> CASE TabNo IN (DATABASE::"Sales Cr.Memo Line")
    - Unresolved incoming values: ExtTextHeader, DocumentDate, LanguageCode
  - Incoming path 3: IF (NOT GLAcc."Automatic Ext. Texts") = True -> CASE TabNo IN (DATABASE::"Purch. Inv. Line")
    - Unresolved incoming values: ExtTextHeader, DocumentDate, LanguageCode
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesLineCostLCY

CASE condition: SalesLine."Document Type"
- Source: Codeunit5836.txt:607
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((SalesLine."Quantity Shipped" <> 0) OR (SalesLine."Shipment No." <> '')) AND              ((QtyType = QtyType::General) OR (SalesLine."Qty. to Invoice" > SalesLine."Qty. to Ship"))
- Source: Codeunit5836.txt:609
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity Shipped [Field 60, Decimal]
  - SalesLine -> Table 37 (Sales Line).Shipment No. [Field 63, Code20]
  - SalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine -> Table 37 (Sales Line).Qty. to Ship [Field 18, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SalesLine."Document Type" IN (SalesLine."Document Type"::Order,SalesLine."Document Type"::Invoice)
    - Unresolved incoming values: SalesLine."Quantity Shipped", SalesLine."Shipment No.", QtyType, SalesLine."Qty. to Invoice", SalesLine."Qty. to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((SalesLine."Return Qty. Received" <> 0) OR (SalesLine."Return Receipt No." <> '')) AND              ((QtyType = QtyType::General) OR (SalesLine."Qty. to Invoice" > SalesLine."Return Qty. to Receive"))
- Source: Codeunit5836.txt:614
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Return Qty. Received [Field 5809, Decimal]
  - SalesLine -> Table 37 (Sales Line).Return Receipt No. [Field 6600, Code20]
  - SalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine -> Table 37 (Sales Line).Return Qty. to Receive [Field 5803, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SalesLine."Document Type" IN (SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…
    - Unresolved incoming values: SalesLine."Return Qty. Received", SalesLine."Return Receipt No.", QtyType, SalesLine."Qty. to Invoice", SalesLine."Return Qty. to Receive"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.DivideAmount

IF condition: RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")
- Source: Codeunit80.txt:3541
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RoundingLineInserted, RoundingLineNo, SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: Codeunit80.txt:3553
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.FIND
- Source: Codeunit80.txt:3556
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineQty <> Quantity
- Source: Codeunit80.txt:3561
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: SalesLineQty, Quantity
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: SalesLineQty, Quantity
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: SalesLineQty, Quantity
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)
- Source: Codeunit80.txt:3565
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Inv. Disc. Base Amount [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit80.txt:3566
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Codeunit80.txt:3580
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR                ("Line Amount" = 0)
- Source: Codeunit80.txt:3581
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: Codeunit80.txt:3598
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Codeunit80.txt:3614
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: Codeunit80.txt:3615
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine."VAT Base" = 0
- Source: Codeunit80.txt:3626
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).VAT Base [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: Codeunit80.txt:3634
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - Incoming path 2: IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - Incoming path 3: IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.DividePrepmtAmountLCY

IF condition: FINDSET
- Source: Codeunit80.txt:5574
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Codeunit80.txt:6174
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetSalesLineAdjCostLCY

CASE condition: TRUE
- Source: Codeunit80.txt:3967
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > "Qty. to Ship"
- Source: Codeunit80.txt:3974
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice])
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > "Return Qty. to Receive"
- Source: Codeunit80.txt:3980
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InsertedPrepmtVATBaseToDeduct

IF condition: "Document Type" = "Document Type"::Order
- Source: Codeunit80.txt:5554
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InvoiceRounding

IF condition: InvoiceRoundingAmount <> 0
- Source: Codeunit80.txt:3768
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvoiceRoundingAmount := -ROUND(           TotalSalesLine."Amount Including VAT" -           ROUND(             TotalSalesLine."Amount Including VAT",             Currency."Invoice Rounding Precision",             Currency.InvoiceRoundingDirection),           Curr… (source line 3760)
      - Upstream TotalSalesLine."Amount Including VAT" has no tracked assignment on this path
      - Upstream Currency."Invoice Rounding Precision" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseTempData
- Source: Codeunit80.txt:3775
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True
    - Unresolved incoming values: UseTempData
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit80.txt:3784
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Codeunit80.txt:3788
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseTempData
- Source: Codeunit80.txt:3799
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: UseTempData
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: UseTempData
  - Incoming path 3: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: UseTempData
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.MAX

IF condition: number1 > number2
- Source: Codeunit80.txt:6303
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: number1, number2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.RoundAmount

IF condition: "Units per Parcel" > 0
- Source: Codeunit80.txt:3658
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" <> ''
- Source: Codeunit80.txt:3666
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF ("Units per Parcel" > 0) = False
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Posting Date" = 0D
- Source: Codeunit80.txt:3667
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Posting Date"
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::" "
- Source: Codeunit80.txt:3682
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = False
    - Unresolved incoming values: Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No." <> '')
- Source: Codeunit80.txt:3683
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = False -> IF (Type <> Type::" ") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoVAT
- Source: Codeunit80.txt:3696
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = False -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.TestGetShipmentPPmtAmtToDeduct

IF condition: SalesLine2.ISEMPTY
- Source: Codeunit80.txt:5995
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2.FINDSET
- Source: Codeunit80.txt:5999
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True
    - Unresolved incoming values: SalesLine2.FINDSET
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False
    - Unresolved incoming values: SalesLine2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSalesShptLine.INSERT
- Source: Codeunit80.txt:6005
- Table field references:
  - TempSalesShptLine.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True
    - Unresolved incoming values: TempSalesShptLine.INSERT
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True
    - Unresolved incoming values: TempSalesShptLine.INSERT
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False
    - Unresolved incoming values: TempSalesShptLine.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLine."Order Line No.")
- Source: Codeunit80.txt:6007
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - SalesShptLine -> Table 111 (Sales Shipment Line).Order No. [Field 65, Code20]
  - SalesShptLine -> Table 111 (Sales Shipment Line).Order Line No. [Field 66, Integer]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True
    - Unresolved incoming values: SalesLine2."Document Type", SalesShptLine."Order No.", SalesShptLine."Order Line No."
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True
    - Unresolved incoming values: SalesLine2."Document Type", SalesShptLine."Order No.", SalesShptLine."Order Line No."
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False -> IF (TempSalesShptLine.INSERT) = True
    - Unresolved incoming values: SalesLine2."Document Type", SalesShptLine."Order No.", SalesShptLine."Order Line No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSalesLine3.FINDSET
- Source: Codeunit80.txt:6021
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True
    - Unresolved incoming values: TempSalesLine3.FINDSET
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True
    - Unresolved incoming values: TempSalesLine3.FINDSET
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True
    - Unresolved incoming values: TempSalesLine3.FINDSET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct
- Source: Codeunit80.txt:6030
- Table field references:
  - TempTotalSalesLine -> Table 37 (Sales Line).Prepmt Amt to Deduct [Field 121, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempTotalSalesLine."Qty. to Invoice" = SalesLine2.Quantity - SalesLine2."Quantity Invoiced") AND                    (TempTotalSalesLine."Prepmt Amt to Deduct" <> MaxAmtToDeduct)
- Source: Codeunit80.txt:6033
- Table field references:
  - TempTotalSalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
  - TempTotalSalesLine -> Table 37 (Sales Line).Prepmt Amt to Deduct [Field 121, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True -> IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalSalesLine."Qty. to Invoice", SalesLine2.Quantity, SalesLine2."Quantity Invoiced", TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True -> IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalSalesLine."Qty. to Invoice", SalesLine2.Quantity, SalesLine2."Quantity Invoiced", TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True -> IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalSalesLine."Qty. to Invoice", SalesLine2.Quantity, SalesLine2."Quantity Invoiced", TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.ReadLines

IF condition: LanguageCode = ''
- Source: Codeunit378.txt:448
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LanguageCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:450
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:454
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:457
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = False -> IF (NOT ExtTextHeader.FIND('+')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExtTextLine.FIND('-')
- Source: Codeunit378.txt:466
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = True -> IF (NOT ExtTextHeader.FIND('+')) = True
  - Incoming path 2: IF (LanguageCode = '') = True -> IF (NOT ExtTextHeader.FIND('+')) = False
  - Incoming path 3: IF (LanguageCode = '') = False -> IF (NOT ExtTextHeader.FIND('+')) = True -> IF (NOT ExtTextHeader.FIND('+')) = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesLineRcptAdjCostLCY

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit5836.txt:697
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit5836.txt:704
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (QtyType = QtyType::Invoicing) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit5836.txt:714
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToCalcBase > RtrnQtyRcvdNotInvcdBase
- Source: Codeunit5836.txt:716
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = False -> IF (FINDSET) = False -> CASE TRUE IN (QtyType = QtyType::Invoicing)
    - Unresolved incoming values: RemQtyToCalcBase, RtrnQtyRcvdNotInvcdBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesLineShptAdjCostLCY

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit5836.txt:637
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit5836.txt:643
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (QtyType = QtyType::Invoicing) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit5836.txt:653
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToCalcBase > QtyShippedNotInvcdBase
- Source: Codeunit5836.txt:655
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = False -> IF (FINDSET) = False -> CASE TRUE IN (QtyType = QtyType::Invoicing)
    - Unresolved incoming values: RemQtyToCalcBase, QtyShippedNotInvcdBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.AdjustInvLineWith100PctPrepmt

IF condition: SalesInvoiceLine."Prepayment %" = 100
- Source: Codeunit80.txt:6047
- Table field references:
  - SalesInvoiceLine -> Table 37 (Sales Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesInvoiceLine."Prepayment %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTotalSalesLine."Qty. to Invoice" = SalesOrderLine.Quantity - SalesOrderLine."Quantity Invoiced"
- Source: Codeunit80.txt:6050
- Table field references:
  - TempTotalSalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesOrderLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - SalesOrderLine -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesInvoiceLine."Prepayment %" = 100) = True
    - Unresolved incoming values: TempTotalSalesLine."Qty. to Invoice", SalesOrderLine.Quantity, SalesOrderLine."Quantity Invoiced"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DiffAmtToDeduct <> 0
- Source: Codeunit80.txt:6053
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesInvoiceLine."Prepayment %" = 100) = True -> IF (TempTotalSalesLine."Qty. to Invoice" = SalesOrderLine.Quantity - SalesOrderLine."Quantity Invoiced") = True
    - DiffAmtToDeduct := SalesOrderLine."Prepmt. Amt. Inv." - SalesOrderLine."Prepmt Amt Deducted" - TempTotalSalesLine."Prepmt Amt to Deduct" (source line 6051)
      - Upstream SalesOrderLine."Prepmt. Amt. Inv." has no tracked assignment on this path
      - Upstream SalesOrderLine."Prepmt Amt Deducted" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetQtyToInvoice

IF condition: SalesHeader.Ship
- Source: Codeunit80.txt:5685
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Ship [Field 57, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader.Ship
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > AllowedQtyToInvoice
- Source: Codeunit80.txt:5687
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Ship) = True
    - AllowedQtyToInvoice := AllowedQtyToInvoice + "Qty. to Ship" (source line 5686)
      - Depends on AllowedQtyToInvoice assigned AllowedQtyToInvoice + "Qty. to Ship" at line 5686
  - Incoming path 2: IF (SalesHeader.Ship) = False
    - Unresolved incoming values: AllowedQtyToInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdatePrepmtAmountInvBuf

IF condition: FINDSET(TRUE)
- Source: Codeunit80.txt:5600
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtFCYToLCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:183
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:195
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: Table330.txt:196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:206
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: Table330.txt:215
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: Table330.txt:225
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.VATExchangeAmtFCYToLCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:581
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.InvoiceRoundingDirection

CASE condition: "Invoice Rounding Type"
- Source: Table4.txt:363
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 296 — Reminder Line | DELETE | 1 | 0 |
| Table 303 — Finance Charge Memo Line | DELETE | 1 | 0 |
| Table 37 — Sales Line | DELETE | 1 | 0 |
| Table 39 — Purchase Line | DELETE | 1 | 0 |
| Table 5902 — Service Line | DELETE | 1 | 0 |
| Table 900 — Assembly Header | DELETE | 1 | 0 |
| Table 904 — Assemble-to-Order Link | DELETE | 1 | 0 |
| Table 280 — Extended Text Line | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 1 | 0 |
| Table 32 — Item Ledger Entry | DELETEALL | 1 | 0 |
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 2 | 0 |
| Table 37 — Sales Line | DELETEALL | 2 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 2 | 0 |
| Table 454 — Approval Entry | DELETEALL | 1 | 0 |
| Table 455 — Approval Comment Line | DELETEALL | 1 | 0 |
| Table 456 — Posted Approval Entry | DELETEALL | 1 | 0 |
| Table 457 — Posted Approval Comment Line | DELETEALL | 1 | 0 |
| Table 50010 — External Document Line | DELETEALL | 1 | 1 |
| Table 5742 — Transfer Route | DELETEALL | 2 | 0 |
| Table 5765 — Warehouse Request | DELETEALL | 4 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 3 | 0 |
| Table 7300 — Zone | DELETEALL | 1 | 0 |
| Table 7301 — Warehouse Employee | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7325 — Whse. Pick Request | DELETEALL | 1 | 0 |
| Table 7354 — Bin | DELETEALL | 1 | 0 |
| Table 110 — Sales Shipment Header | INSERT | 2 | 0 |
| Table 111 — Sales Shipment Line | INSERT | 2 | 0 |
| Table 112 — Sales Invoice Header | INSERT | 3 | 0 |
| Table 113 — Sales Invoice Line | INSERT | 3 | 0 |
| Table 114 — Sales Cr.Memo Header | INSERT | 3 | 0 |
| Table 115 — Sales Cr.Memo Line | INSERT | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | INSERT | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | INSERT | 1 | 0 |
| Table 280 — Extended Text Line | INSERT | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 1 | 0 |
| Table 296 — Reminder Line | INSERT | 1 | 0 |
| Table 303 — Finance Charge Memo Line | INSERT | 1 | 0 |
| Table 32 — Item Ledger Entry | INSERT | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 2 | 0 |
| Table 37 — Sales Line | INSERT | 6 | 0 |
| Table 39 — Purchase Line | INSERT | 1 | 0 |
| Table 43 — Purch. Comment Line | INSERT | 1 | 0 |
| Table 44 — Sales Comment Line | INSERT | 2 | 1 |
| Table 453 — Approval Code | INSERT | 1 | 0 |
| Table 454 — Approval Entry | INSERT | 1 | 0 |
| Table 455 — Approval Comment Line | INSERT | 1 | 0 |
| Table 456 — Posted Approval Entry | INSERT | 1 | 0 |
| Table 457 — Posted Approval Comment Line | INSERT | 1 | 0 |
| Table 464 — Approval Templates | INSERT | 14 | 0 |
| Table 50010 — External Document Line | INSERT | 1 | 1 |
| Table 50016 — Sales Item Customer Register | INSERT | 1 | 1 |
| Table 5765 — Warehouse Request | INSERT | 2 | 0 |
| Table 5902 — Service Line | INSERT | 1 | 0 |
| Table 6507 — Item Entry Relation | INSERT | 3 | 0 |
| Table 6508 — Value Entry Relation | INSERT | 1 | 0 |
| Table 6660 — Return Receipt Header | INSERT | 2 | 0 |
| Table 6661 — Return Receipt Line | INSERT | 2 | 0 |
| Table 7325 — Whse. Pick Request | INSERT | 1 | 0 |
| Table 900 — Assembly Header | INSERT | 2 | 0 |
| Table 901 — Assembly Line | INSERT | 4 | 0 |
| Table 906 — Assembly Comment Line | INSERT | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | INSERT | 1 | 0 |
| Table 112 — Sales Invoice Header | MODIFY | 4 | 1 |
| Table 113 — Sales Invoice Line | MODIFY | 4 | 1 |
| Table 114 — Sales Cr.Memo Header | MODIFY | 4 | 1 |
| Table 115 — Sales Cr.Memo Line | MODIFY | 4 | 1 |
| Table 290 — VAT Amount Line | MODIFY | 4 | 0 |
| Table 336 — Tracking Specification | MODIFY | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 7 | 1 |
| Table 37 — Sales Line | MODIFY | 16 | 1 |
| Table 38 — Purchase Header | MODIFY | 3 | 0 |
| Table 39 — Purchase Line | MODIFY | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | MODIFY | 1 | 0 |
| Table 454 — Approval Entry | MODIFY | 7 | 0 |
| Table 50016 — Sales Item Customer Register | MODIFY | 1 | 1 |
| Table 5092 — Opportunity | MODIFY | 1 | 0 |
| Table 5093 — Opportunity Entry | MODIFY | 1 | 0 |
| Table 5765 — Warehouse Request | MODIFY | 4 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 4 | 0 |
| Table 5941 — Service Item Component | MODIFY | 1 | 0 |
| Table 6661 — Return Receipt Line | MODIFY | 1 | 0 |
| Table 7325 — Whse. Pick Request | MODIFY | 2 | 0 |
| Table 900 — Assembly Header | MODIFY | 6 | 0 |
| Table 99000754 — Work Center | MODIFY | 1 | 0 |
| Table 1003 — Job Planning Line | READ | 3 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 20 | 0 |
| Table 112 — Sales Invoice Header | READ | 10 | 1 |
| Table 113 — Sales Invoice Line | READ | 10 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 3 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 10 | 1 |
| Table 122 — Purch. Inv. Header | READ | 5 | 0 |
| Table 14 — Location | READ | 16 | 0 |
| Table 15 — G/L Account | READ | 13 | 0 |
| Table 156 — Resource | READ | 8 | 1 |
| Table 17 — G/L Entry | READ | 13 | 1 |
| Table 18 — Customer | READ | 11 | 0 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 12 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 3 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 8 | 0 |
| Table 252 — General Posting Setup | READ | 3 | 0 |
| Table 27 — Item | READ | 18 | 1 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 308 — No. Series | READ | 2 | 1 |
| Table 309 — No. Series Line | READ | 8 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 11 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 2 | 0 |
| Table 313 — Inventory Setup | READ | 5 | 0 |
| Table 319 — Tax Area Line | READ | 12 | 0 |
| Table 32 — Item Ledger Entry | READ | 61 | 1 |
| Table 322 — Tax Detail | READ | 27 | 0 |
| Table 325 — VAT Posting Setup | READ | 3 | 0 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 5 | 0 |
| Table 337 — Reservation Entry | READ | 20 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 57 | 1 |
| Table 37 — Sales Line | READ | 323 | 1 |
| Table 38 — Purchase Header | READ | 14 | 0 |
| Table 39 — Purchase Line | READ | 17 | 0 |
| Table 4 — Currency | READ | 10 | 0 |
| Table 409 — SMTP Mail Setup | READ | 1 | 1 |
| Table 410 — IC G/L Account | READ | 2 | 0 |
| Table 413 — IC Partner | READ | 5 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 3 | 0 |
| Table 43 — Purch. Comment Line | READ | 4 | 0 |
| Table 44 — Sales Comment Line | READ | 14 | 0 |
| Table 452 — Approval Setup | READ | 8 | 0 |
| Table 453 — Approval Code | READ | 3 | 0 |
| Table 454 — Approval Entry | READ | 48 | 0 |
| Table 455 — Approval Comment Line | READ | 15 | 0 |
| Table 456 — Posted Approval Entry | READ | 3 | 0 |
| Table 457 — Posted Approval Comment Line | READ | 3 | 0 |
| Table 464 — Approval Templates | READ | 29 | 0 |
| Table 465 — Additional Approvers | READ | 7 | 0 |
| Table 480 — Dimension Set Entry | READ | 9 | 1 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 5092 — Opportunity | READ | 5 | 0 |
| Table 5093 — Opportunity Entry | READ | 4 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5407 — Prod. Order Component | READ | 6 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 10 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 9 | 0 |
| Table 5600 — Fixed Asset | READ | 2 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5765 — Warehouse Request | READ | 39 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 12 | 0 |
| Table 5769 — Warehouse Setup | READ | 7 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 1 |
| Table 5790 — Shipping Agent Services | READ | 2 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 29 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 58 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 8 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5941 — Service Item Component | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 2 | 0 |
| Table 6507 — Item Entry Relation | READ | 2 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6661 — Return Receipt Line | READ | 14 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 1 | 0 |
| Table 7302 — Bin Content | READ | 1 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 17 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 14 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 18 | 1 |
| Table 7320 — Warehouse Shipment Header | READ | 15 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 14 | 0 |
| Table 7325 — Whse. Pick Request | READ | 9 | 0 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 90 — BOM Component | READ | 4 | 0 |
| Table 900 — Assembly Header | READ | 7 | 0 |
| Table 901 — Assembly Line | READ | 51 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 91 — User Setup | READ | 53 | 1 |
| Table 911 — Posted Assembly Line | READ | 4 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 2 | 0 |
| Table 92 — Customer Posting Group | READ | 9 | 1 |
| Table 98 — General Ledger Setup | READ | 5 | 1 |
| Table 99000754 — Work Center | READ | 9 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000764 — Routing Line | READ | 7 | 0 |
| Table 110 — Sales Shipment Header | REF | 2 | 0 |
| Table 111 — Sales Shipment Line | REF | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 2 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 2 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 1 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 1 | 0 |
| Table 14 — Location | REF | 7 | 0 |
| Table 167 — Job | REF | 4 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 36 — Sales Header | REF | 15 | 0 |
| Table 37 — Sales Line | REF | 28 | 0 |
| Table 38 — Purchase Header | REF | 8 | 0 |
| Table 39 — Purchase Line | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 4 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6660 — Return Receipt Header | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 900 — Assembly Header | REF | 1 | 0 |
| Table 901 — Assembly Line | REF | 4 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 18 | 0 |
| Table 15 — G/L Account | RELATION | 12 | 0 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 167 — Job | RELATION | 3 | 0 |
| Table 18 — Customer | RELATION | 3 | 0 |
| Table 200 — Work Type | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 4 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 20 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 321 — Tax Group | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 5 | 0 |
| Table 349 — Dimension Value | RELATION | 5 | 0 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 3 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 3 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 2 | 0 |
| Table 560 — VAT Clause | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 2 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 1 | 0 |
| Table 7 — Standard Text | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 12 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 2 | 0 |
| Table 900 — Assembly Header | SOURCE | 1 | 0 |
| Table 17 — G/L Entry | VALIDATE | 2 | 1 |
| Table 37 — Sales Line | VALIDATE | 16 | 0 |
| Table 81 — Gen. Journal Line | VALIDATE | 1 | 0 |
| Table 900 — Assembly Header | VALIDATE | 13 | 0 |
| Table 901 — Assembly Line | VALIDATE | 1 | 0 |
| Table 99000754 — Work Center | VALIDATE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 5 | 0 |
| Table 111 — Sales Shipment Line | VAR | 17 | 0 |
| Table 112 — Sales Invoice Header | VAR | 11 | 0 |
| Table 113 — Sales Invoice Line | VAR | 5 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 7 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 1 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 13 | 0 |
| Table 15 — G/L Account | VAR | 8 | 0 |
| Table 156 — Resource | VAR | 6 | 1 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 10 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 9 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 2 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 2 | 0 |
| Table 27 — Item | VAR | 13 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 3 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 308 — No. Series | VAR | 1 | 1 |
| Table 309 — No. Series Line | VAR | 2 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 8 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 2 | 0 |
| Table 313 — Inventory Setup | VAR | 5 | 0 |
| Table 318 — Tax Area | VAR | 1 | 0 |
| Table 319 — Tax Area Line | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 30 | 0 |
| Table 322 — Tax Detail | VAR | 2 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 3 | 0 |
| Table 336 — Tracking Specification | VAR | 13 | 0 |
| Table 337 — Reservation Entry | VAR | 9 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 82 | 0 |
| Table 37 — Sales Line | VAR | 181 | 0 |
| Table 38 — Purchase Header | VAR | 20 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 12 | 0 |
| Table 4 — Currency | VAR | 10 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 1 | 1 |
| Table 410 — IC G/L Account | VAR | 3 | 0 |
| Table 413 — IC Partner | VAR | 3 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 3 | 0 |
| Table 44 — Sales Comment Line | VAR | 5 | 0 |
| Table 452 — Approval Setup | VAR | 15 | 0 |
| Table 453 — Approval Code | VAR | 3 | 0 |
| Table 454 — Approval Entry | VAR | 16 | 0 |
| Table 455 — Approval Comment Line | VAR | 4 | 0 |
| Table 456 — Posted Approval Entry | VAR | 2 | 0 |
| Table 457 — Posted Approval Comment Line | VAR | 2 | 0 |
| Table 464 — Approval Templates | VAR | 15 | 0 |
| Table 465 — Additional Approvers | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 1 | 1 |
| Table 49 — Invoice Post. Buffer | VAR | 1 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 5092 — Opportunity | VAR | 1 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 9 | 0 |
| Table 5407 — Prod. Order Component | VAR | 2 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 5 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 2 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 5 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 9 | 0 |
| Table 5769 — Warehouse Setup | VAR | 3 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 15 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 9 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 5 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 7 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5995 — Service Cr.Memo Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 3 | 0 |
| Table 6507 — Item Entry Relation | VAR | 5 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 3 | 0 |
| Table 6661 — Return Receipt Line | VAR | 7 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 7312 — Warehouse Entry | VAR | 5 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 6 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 1 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 6 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 10 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 2 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 780 — Certificate of Supply | VAR | 1 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 6 | 0 |
| Table 83 — Item Journal Line | VAR | 7 | 0 |
| Table 90 — BOM Component | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 41 | 0 |
| Table 901 — Assembly Line | VAR | 24 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 7 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 8 | 1 |
| Table 910 — Posted Assembly Header | VAR | 2 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 4 | 0 |
| Table 92 — Customer Posting Group | VAR | 3 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 99000754 — Work Center | VAR | 7 | 0 |
| Table 99000758 — Machine Center | VAR | 2 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000772 — Production BOM Line | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 2 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 2 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 7 | 0 |
| Table 113 — Sales Invoice Line | WRITE | 7 | 0 |
| Table 114 — Sales Cr.Memo Header | WRITE | 7 | 0 |
| Table 115 — Sales Cr.Memo Line | WRITE | 7 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 1 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 290 — VAT Amount Line | WRITE | 6 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 5 | 0 |
| Table 36 — Sales Header | WRITE | 7 | 1 |
| Table 37 — Sales Line | WRITE | 25 | 1 |
| Table 38 — Purchase Header | WRITE | 3 | 0 |
| Table 39 — Purchase Line | WRITE | 4 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 1 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 1 | 0 |
| Table 44 — Sales Comment Line | WRITE | 4 | 0 |
| Table 453 — Approval Code | WRITE | 1 | 0 |
| Table 454 — Approval Entry | WRITE | 9 | 0 |
| Table 455 — Approval Comment Line | WRITE | 2 | 0 |
| Table 456 — Posted Approval Entry | WRITE | 2 | 0 |
| Table 457 — Posted Approval Comment Line | WRITE | 2 | 0 |
| Table 464 — Approval Templates | WRITE | 14 | 0 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 5092 — Opportunity | WRITE | 1 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 1 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5765 — Warehouse Request | WRITE | 10 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 7 | 0 |
| Table 5902 — Service Line | WRITE | 2 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 3 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6660 — Return Receipt Header | WRITE | 2 | 0 |
| Table 6661 — Return Receipt Line | WRITE | 3 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7325 — Whse. Pick Request | WRITE | 4 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 9 | 0 |
| Table 901 — Assembly Line | WRITE | 4 | 0 |
| Table 904 — Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 414.CheckSO | ADDED |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 414.TestApprovalLimit | MODIFIED_STANDARD |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 439.TestSalesPayment | MODIFIED_STANDARD |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 439.TestSalesPrepayment | MODIFIED_STANDARD |
| Codeunit 414.PerformManualReopen | MODIFIED_STANDARD | Codeunit 414.Reopen | CHANGED |
| Codeunit 414.PerformManualReopen | MODIFIED_STANDARD | Codeunit 439.CheckApprSalesDocument | CHANGED |
| Codeunit 414.Reopen | CHANGED | Codeunit 414.ReopenATOs | MODIFIED_STANDARD |
| Codeunit 414.Reopen | CHANGED | Codeunit 5771.Reopen | STANDARD_UNCHANGED |
| Codeunit 414.ReopenATOs | MODIFIED_STANDARD | Codeunit 903.Reopen | STANDARD_UNCHANGED |
| Codeunit 5771.CreateWhseRqst | STANDARD_UNCHANGED | Table 14.RequirePicking | MODIFIED_STANDARD |
| Codeunit 5771.CreateWhseRqst | STANDARD_UNCHANGED | Table 14.RequirePutaway | MODIFIED_STANDARD |
| Codeunit 5771.CreateWhseRqst | STANDARD_UNCHANGED | Table 14.RequireReceive | MODIFIED_STANDARD |
| Codeunit 5771.CreateWhseRqst | STANDARD_UNCHANGED | Table 14.RequireShipment | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 378.PrepmtGetAnyExtText | STANDARD_UNCHANGED |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.DividePrepmtAmountLCY | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.GetGLSetup | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.InsertedPrepmtVATBaseToDeduct | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.TestGetShipmentPPmtAmtToDeduct | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Table 37.SetHasBeenShown | MODIFIED_STANDARD |
| Codeunit 80.GetCurrency | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 80.GetSalesLines | MODIFIED_STANDARD | Codeunit 80.CreatePrepaymentLines | CHANGED |
| Codeunit 80.InvoiceRounding | MODIFIED_STANDARD | Table 4.InvoiceRoundingDirection | STANDARD_UNCHANGED |
| Codeunit 80.RoundAmount | CHANGED | Codeunit 80.IncrAmount | MODIFIED_STANDARD |
| Codeunit 80.RoundAmount | CHANGED | Codeunit 80.Increment | MODIFIED_STANDARD |
| Codeunit 80.RoundAmount | CHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Codeunit 80.RoundAmount | CHANGED | Table 330.VATExchangeAmtFCYToLCY | ADDED |
| Codeunit 80.SumSalesLines2 | MODIFIED_STANDARD | Codeunit 80.RoundAmount | CHANGED |
| Table 37.AsmToOrderExists | MODIFIED_STANDARD | Table 904.AsmExistsForSalesLine | STANDARD_UNCHANGED |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.ReverseCalculateTax | STANDARD_UNCHANGED |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.VATRoundingDirection | STANDARD_UNCHANGED |
| Table 37.GetSalesHeader | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 37.InitOutstandingAmount | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 37.SetSalesHeader | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 37.UpdateVATOnLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |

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

# NAV Business Process: Page 256

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 256`
- Maximum call depth: `2`
- Procedures discovered: `26`
- CALL edges: `28`
- Procedures with condition analysis: `26`
- Table metadata loaded: `94`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 26 |
| Call edges | 28 |
| Tables referenced | 127 |
| Unresolved call targets | 1 |
| Table usage READ | 804 |
| Table usage REF | 32 |
| Table usage RELATION | 145 |
| Table usage SOURCE | 3 |
| Table usage VAR | 333 |
| Table usage WRITE | 57 |
| Source effect commit | 3 |
| Source effect error | 2 |
| Source effect exit | 11 |
| Source effect object_run | 7 |
| Source effect record_calculation | 4 |
| Source effect record_filter | 36 |
| Source effect record_lookup | 12 |
| Source effect record_validation | 17 |
| Source effect record_write | 10 |

## 3. Procedure call paths

### Page 256.CheckForPmtJnlErrors

- Depth: 0
- Call path: Page 256.CheckForPmtJnlErrors
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1200 | READ | 1 |
| Table 270 | READ | 1 |

**Source-level effects by branch**

- **object_run** — IF (HasPmtFileErr) THEN → IF (("Bal. Account Type" = "Bal. Account Type"::"Bank Account") AND BankAccount.GET("Bal. Account No.")) THEN → IF (BankExportImportSetup.GET(BankAccount."Payment Export Format")) THEN → IF (BankExportImportSetup."Check Export Codeunit" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3104526` — `CODEUNIT.RUN(BankExportImportSetup."Check Export Codeunit",Rec);`

---

### Page 256.CurrentJnlBatchNameOnAfterVali

- Depth: 0
- Call path: Page 256.CurrentJnlBatchNameOnAfterVali
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 256.UpdateBalance

- Depth: 0
- Call path: Page 256.UpdateBalance
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 228.PrintGenJnlLine

- Depth: 1
- Call path: Page 256 → Codeunit 228.PrintGenJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 80 | READ | 1 |
| Table 81 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784227` — `GenJnlLine.SETRANGE("Journal Template Name",GenJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784228` — `GenJnlLine.SETRANGE("Journal Batch Name",GenJnlLine."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784229` — `GenJnlTemplate.GET(GenJnlLine."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784230` — `GenJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784231` — `REPORT.RUN(GenJnlTemplate."Test Report ID",TRUE,FALSE,GenJnlLine);`

---

### Codeunit 229.PrintCheck

- Depth: 1
- Call path: Page 256 → Codeunit 229.PrintCheck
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
  - Evidence: `AllObjects.txt:2784603` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"B.Check");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784604` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784605` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784606-2784607` — `REPEAT
        REPORT.RUNMODAL(ReportSelection."Report ID",TRUE,FALSE,GenJnlLine);`

---

### Codeunit 230.CalcBalance

- Depth: 1
- Call path: Page 256.UpdateBalance → Codeunit 230.CalcBalance
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | READ | 6 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785120` — `ShowTotalBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)");`
- **record_filter** — IF (GenJnlLine."Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785128` — `TempGenJnlLine.SETRANGE("Line No.",0,GenJnlLine."Line No.");`
- **record_calculation** — IF (GenJnlLine."Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785129` — `ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)");`
- **record_filter** — IF (GenJnlLine."Line No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785133` — `TempGenJnlLine.SETRANGE("Line No.",0,LastGenJnlLine."Line No.");`
- **record_calculation** — IF (GenJnlLine."Line No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785134` — `ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)");`

---

### Codeunit 230.CheckName

- Depth: 1
- Call path: Page 256 → Codeunit 230.CheckName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785022` — `GenJnlBatch.GET(GenJnlLine.GETRANGEMAX("Journal Template Name"),CurrentJnlBatchName);`

---

### Codeunit 230.GetAccounts

- Depth: 1
- Call path: Page 256 → Codeunit 230.GetAccounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 2 |
| Table 18 | READ | 2 |
| Table 23 | READ | 2 |
| Table 270 | READ | 2 |
| Table 413 | READ | 2 |
| Table 5600 | READ | 2 |

---

### Codeunit 230.LookupName

- Depth: 1
- Call path: Page 256 → Codeunit 230.LookupName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 1 |

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785037` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785041` — `GenJnlBatch.SETRANGE("Journal Template Name",GenJnlBatch."Journal Template Name");`

---

### Codeunit 230.OpenJnl

- Depth: 1
- Call path: Page 256 → Codeunit 230.OpenJnl
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784941` — `GenJnlLine.SETRANGE("Journal Batch Name",CurrentJnlBatchName);`

---

### Codeunit 230.SetName

- Depth: 1
- Call path: Page 256.CurrentJnlBatchNameOnAfterVali → Codeunit 230.SetName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785028` — `GenJnlLine.SETRANGE("Journal Batch Name",CurrentJnlBatchName);`

---

### Codeunit 230.TemplateSelection

- Depth: 1
- Call path: Page 256 → Codeunit 230.TemplateSelection
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 80 | READ | 5 |
| Table 81 | READ | 1 |
| Table 80 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784876` — `GenJnlTemplate.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784877` — `GenJnlTemplate.SETRANGE("Page ID",PageID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784878` — `GenJnlTemplate.SETRANGE(Recurring,RecurringJnl);`
- **record_filter** — IF (NOT RecurringJnl) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784880` — `GenJnlTemplate.SETRANGE(Type,PageTemplate);`
- **record_validation** — CASE (GenJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784898` — `GenJnlTemplate.VALIDATE(Type);`
- **record_write** — CASE (GenJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784899` — `GenJnlTemplate.INSERT;`
- **commit** — CASE (GenJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784900` — `COMMIT;`
- **record_lookup** — CASE (GenJnlTemplate.COUNT) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784903` — `GenJnlTemplate.FINDFIRST;`
- **object_run** — CASE (GenJnlTemplate.COUNT) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784905` — `JnlSelected := PAGE.RUNMODAL(0,GenJnlTemplate) = ACTION::LookupOK;`
- **record_filter** — IF (JnlSelected) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784909` — `GenJnlLine.SETRANGE("Journal Template Name",GenJnlTemplate.Name);`
- **object_run** — IF (JnlSelected) THEN → IF (OpenFromBatch) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784913` — `PAGE.RUN(GenJnlTemplate."Page ID",GenJnlLine);`

---

### Codeunit 367.VoidCheck

- Depth: 1
- Call path: Page 256 → Codeunit 367.VoidCheck
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 272 | READ | 6 |
| Table 4 | READ | 1 |
| Table 81 | READ | 7 |
| Table 272 | WRITE | 1 |
| Table 81 | WRITE | 3 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793240` — `GenJnlLine.TESTFIELD("Bank Payment Type",GenJnlLine2."Bank Payment Type"::"Computer Check");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793241` — `GenJnlLine.TESTFIELD("Check Printed",TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793242` — `GenJnlLine.TESTFIELD("Document No.");`
- **record_write** — IF (GenJnlLine."Bal. Account No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793246` — `GenJnlLine.DELETE(TRUE);`
- **record_lookup** — IF (GenJnlLine."Currency Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793251` — `Currency.GET(GenJnlLine."Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793253` — `GenJnlLine2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793254` — `GenJnlLine2.SETCURRENTKEY("Journal Template Name","Journal Batch Name","Posting Date","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793255` — `GenJnlLine2.SETRANGE("Journal Template Name",GenJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793256` — `GenJnlLine2.SETRANGE("Journal Batch Name",GenJnlLine."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793257` — `GenJnlLine2.SETRANGE("Posting Date",GenJnlLine."Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793258` — `GenJnlLine2.SETRANGE("Document No.",GenJnlLine."Document No.");`
- **record_write** — IF (GenJnlLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793260-2793269` — `REPEAT
          IF (GenJnlLine2."Line No." > GenJnlLine."Line No.") AND
             (CheckAmountLCY = -GenJnlLine2."Amount (LCY)") AND
             (GenJnlLine2."Currency Code" = '') AND (GenJnlLine."Currency Code" <> '') AND
             (GenJnlLine2."Account Type" = GenJnlLine2."Account Type"::"G/L Account") AND
             (GenJnlLine2."Account No." IN
              [Currency."Conv. LCY Rndg. Debit Acc.",Currency."Conv. LCY Rndg. Credit Acc."]) AND
             (GenJnlLine2."Bal. Account No." = '') AND NOT GenJnlLine2."Check Printed"
          THEN
            GenJnlLine2.DELETE`
- **record_validation** — IF (GenJnlLine2.FIND('-')) ELSE → IF (GenJnlLine."Bal. Account No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793279` — `GenJnlLine2.VALIDATE(Amount);`
- **record_write** — IF (GenJnlLine2.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793285` — `GenJnlLine2.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793289` — `CheckLedgEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793290` — `CheckLedgEntry2.SETCURRENTKEY("Bank Account No.","Entry Status","Check No.");`
- **record_filter** — IF (GenJnlLine.Amount <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793292` — `CheckLedgEntry2.SETRANGE("Bank Account No.",GenJnlLine."Account No.")`
- **record_filter** — IF (GenJnlLine.Amount <= 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793294` — `CheckLedgEntry2.SETRANGE("Bank Account No.",GenJnlLine."Bal. Account No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793295` — `CheckLedgEntry2.SETRANGE("Entry Status",CheckLedgEntry2."Entry Status"::Printed);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793296` — `CheckLedgEntry2.SETRANGE("Check No.",GenJnlLine."Document No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793297` — `CheckLedgEntry2.FINDFIRST;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793301` — `CheckLedgEntry2.MODIFY;`

---

### Codeunit 50085.CancelCheck

- Depth: 1
- Call path: Page 256 → Codeunit 50085.CancelCheck
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 3 |
| Table 25 | READ | 3 |
| Table 50008 | READ | 5 |
| Table 81 | READ | 1 |
| Table 21 | WRITE | 1 |
| Table 25 | WRITE | 1 |
| Table 50008 | WRITE | 1 |
| Table 81 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (NOT GenJnlLine."Post Dated Check") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983140` — `ERROR(Text1500001,GenJnlLine."Journal Template Name",GenJnlLine."Journal Batch Name",GenJnlLine."Line No.");`
- **exit** — IF (NOT CONFIRM(Text1500002,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983142` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983143` — `PostDatedCheck.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983144` — `PostDatedCheck.SETCURRENTKEY("Line Number");`
- **record_filter** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983151` — `PostDatedCheck.SETRANGE("Account Type",PostDatedCheck."Account Type"::"G/L Account");`
- **record_filter** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983153` — `PostDatedCheck.SETRANGE("Account Type",PostDatedCheck."Account Type"::Customer);`
- **record_filter** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983155` — `PostDatedCheck.SETRANGE("Account Type",PostDatedCheck."Account Type"::Vendor);`
- **record_validation** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983161` — `PostDatedCheck.VALIDATE("Account Type",PostDatedCheck."Account Type"::"G/L Account");`
- **record_validation** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983163` — `PostDatedCheck.VALIDATE("Account Type",PostDatedCheck."Account Type"::Customer);`
- **record_validation** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983165` — `PostDatedCheck.VALIDATE("Account Type",PostDatedCheck."Account Type"::Vendor);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983167` — `PostDatedCheck.VALIDATE("Batch Name",GenJnlLine."Journal Batch Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983168` — `PostDatedCheck.VALIDATE("Account No.",GenJnlLine."Account No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983171` — `PostDatedCheck.VALIDATE("Currency Code",GenJnlLine."Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983175` — `PostDatedCheck.VALIDATE(Amount,GenJnlLine.Amount);`
- **record_filter** — IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) THEN → IF (GenJnlLine."Applies-to ID" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983186` — `CustLedgEntry.SETRANGE("Applies-to ID",GenJnlLine."Applies-to ID");`
- **record_write** — IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) THEN → IF (GenJnlLine."Applies-to ID" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983190` — `CustLedgEntry.MODIFY;`
- **record_filter** — IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) ELSE → IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) THEN → IF (GenJnlLine."Applies-to ID" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983197` — `VendLedgEntry.SETRANGE("Applies-to ID",GenJnlLine."Applies-to ID");`
- **record_write** — IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) ELSE → IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) THEN → IF (GenJnlLine."Applies-to ID" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983201` — `VendLedgEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983217` — `PostDatedCheck.INSERT;`
- **record_write** — IF (GenJnlLine.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983219` — `GenJnlLine.DELETE;`

---

### Page 345.SetGenJnlLine

- Depth: 1
- Call path: Page 256 → Page 345.SetGenJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 4 |
| Table 81 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3115290` — `GLAcc.SETCURRENTKEY("Reconciliation Account");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3115291` — `GLAcc.SETRANGE("Reconciliation Account",TRUE);`

---

### Page 511.GetParameter

- Depth: 1
- Call path: Page 256 → Page 511.GetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (UseExchRate OR NOT FAUsed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3143754` — `EXIT(CurrencyFactor);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3143756` — `EXIT(0);`

---

### Page 511.SetParameter

- Depth: 1
- Call path: Page 256 → Page 511.SetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 393.SetGenJnlLine

- Depth: 1
- Call path: Page 256 → Report 393.SetGenJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 81.ExportPaymentFile

- Depth: 1
- Call path: Page 256 → Table 81.ExportPaymentFile
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 1 |
| Table 270 | READ | 1 |

**Source-level effects by branch**

- **error** — IF (NOT FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:34058` — `ERROR(NothingToExportErr);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:34062` — `GenJnlBatch.GET("Journal Template Name","Journal Batch Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:34063` — `GenJnlBatch.TESTFIELD("Bal. Account Type",GenJnlBatch."Bal. Account Type"::"Bank Account");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:34064` — `GenJnlBatch.TESTFIELD("Bal. Account No.");`
- **exit** — IF (IsExportedToPaymentFile) THEN → IF (NOT CONFIRM(ExportAgainQst)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:34069` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:34070` — `BankAcc.GET(GenJnlBatch."Bal. Account No.");`
- **object_run** — IF (BankAcc.GetPaymentExportCodeunitID > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:34072` — `CODEUNIT.RUN(BankAcc.GetPaymentExportCodeunitID,Rec)`
- **object_run** — IF (BankAcc.GetPaymentExportCodeunitID > 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:34074` — `CODEUNIT.RUN(CODEUNIT::"Exp. Launcher Gen. Jnl.",Rec);`

---

### Codeunit 230.CheckTemplateName

- Depth: 2
- Call path: Page 256 → Codeunit 230.OpenJnl → Codeunit 230.CheckTemplateName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 3 |
| Table 232 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785003` — `GenJnlBatch.SETRANGE("Journal Template Name",CurrentJnlTemplateName);`
- **record_write** — IF (NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) THEN → IF (NOT GenJnlBatch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785011` — `GenJnlBatch.INSERT(TRUE);`
- **commit** — IF (NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) THEN → IF (NOT GenJnlBatch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2785012` — `COMMIT;`

---

### Page 345.InsertGLAccNetChange

- Depth: 2
- Call path: Page 256 → Page 345.SetGenJnlLine → Page 345.InsertGLAccNetChange
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3115342` — `GLAcc.CALCFIELDS("Balance at Date");`

---

### Page 345.SaveNetChange

- Depth: 2
- Call path: Page 256 → Page 345.SetGenJnlLine → Page 345.SaveNetChange
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 270 | READ | 1 |
| Table 277 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (AccNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3115312` — `EXIT;`
- **exit** — CASE (AccType) = GenJnlLine."Account Type"::"G/L Account" → IF (NOT GET(AccNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3115316` — `EXIT;`
- **record_lookup** — CASE (AccType) = GenJnlLine."Account Type"::"Bank Account" → IF (AccNo <> BankAcc."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3115320` — `BankAcc.GET(AccNo);`
- **record_validation** — CASE (AccType) = GenJnlLine."Account Type"::"Bank Account" → IF (AccNo <> BankAcc."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3115321` — `BankAcc.TESTFIELD("Bank Acc. Posting Group");`
- **record_lookup** — CASE (AccType) = GenJnlLine."Account Type"::"Bank Account" → IF (AccNo <> BankAcc."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3115322` — `BankAccPostingGr.GET(BankAcc."Bank Acc. Posting Group");`
- **record_validation** — CASE (AccType) = GenJnlLine."Account Type"::"Bank Account" → IF (AccNo <> BankAcc."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3115323` — `BankAccPostingGr.TESTFIELD("G/L Bank Account No.");`
- **record_lookup** — CASE (AccType) = GenJnlLine."Account Type"::"Bank Account" → IF (NOT GET(AccNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3115327` — `GLAcc.GET(AccNo);`
- **exit** — CASE (AccType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3115332` — `EXIT;`

---

### Table 270.GetPaymentExportCodeunitID

- Depth: 2
- Call path: Page 256 → Table 81.ExportPaymentFile → Table 270.GetPaymentExportCodeunitID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:60498` — `EXIT(BankExportImportSetup."Processing Codeunit ID");`

---

### Table 81.CheckDocNoOnLines

- Depth: 2
- Call path: Page 256 → Table 81.ExportPaymentFile → Table 81.CheckDocNoOnLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 1 |
| Table 81 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT GenJnlLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:32538` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:32539` — `GenJnlBatch.GET(GenJnlLine."Journal Template Name",GenJnlLine."Journal Batch Name");`
- **exit** — IF (GenJnlBatch."No. Series" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:32541` — `EXIT;`

---

### Table 81.IsExportedToPaymentFile

- Depth: 2
- Call path: Page 256 → Table 81.ExportPaymentFile → Table 81.IsExportedToPaymentFile
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:33949` — `EXIT(IsPaymentJournallLineExported OR IsAppliedToVendorLedgerEntryExported);`

---

### Table 81.UpdateSource

- Depth: 2
- Call path: Page 256 → Codeunit 367.VoidCheck → Table 81.UpdateSource
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Page 256.CheckForPmtJnlErrors

IF condition: HasPmtFileErr
- Source: AllObjects.txt:3104522
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasPmtFileErr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Account Type" = "Bal. Account Type"::"Bank Account") AND BankAccount.GET("Bal. Account No.")
- Source: AllObjects.txt:3104523
- Table field references:
  - Rec -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
  - Rec -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Option member: Bal. Account Type::Bank Account - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (HasPmtFileErr) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankExportImportSetup.GET(BankAccount."Payment Export Format")
- Source: AllObjects.txt:3104524
- Table field references:
  - BankAccount -> Table 270 (Bank Account).Payment Export Format [Field 1210, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (HasPmtFileErr) = True -> IF (("Bal. Account Type" = "Bal. Account Type"::"Bank Account") AND BankAccount.GET("Bal. Account No.")) = True
    - Unresolved incoming values: BankAccount."Payment Export Format"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankExportImportSetup."Check Export Codeunit" > 0
- Source: AllObjects.txt:3104525
- Table field references:
  - BankExportImportSetup -> Table 1200 (Bank Export/Import Setup).Check Export Codeunit [Field 11, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (HasPmtFileErr) = True -> IF (("Bal. Account Type" = "Bal. Account Type"::"Bank Account") AND BankAccount.GET("Bal. Account No.")) = True -> IF (BankExportImportSetup.GET(BankAccount."Payment Export Format")) = True
    - Unresolved incoming values: BankExportImportSetup."Check Export Codeunit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.CalcBalance

IF condition: ShowTotalBalance
- Source: AllObjects.txt:2785121
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ShowTotalBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 2785120)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Line No." = 0
- Source: AllObjects.txt:2785123
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Line No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True
    - Unresolved incoming values: GenJnlLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Line No." <> 0
- Source: AllObjects.txt:2785127
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Line No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = True
    - Unresolved incoming values: GenJnlLine."Line No."
  - Incoming path 2: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = False
    - Unresolved incoming values: GenJnlLine."Line No."
  - Incoming path 3: IF (ShowTotalBalance) = False
    - Unresolved incoming values: GenJnlLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowBalance
- Source: AllObjects.txt:2785130
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = True -> IF (GenJnlLine."Line No." <> 0) = True
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 2785129)
  - Incoming path 2: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = False -> IF (GenJnlLine."Line No." <> 0) = True
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 2785129)
  - Incoming path 3: IF (ShowTotalBalance) = False -> IF (GenJnlLine."Line No." <> 0) = True
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 2785129)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowBalance
- Source: AllObjects.txt:2785135
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = True -> IF (GenJnlLine."Line No." <> 0) = False
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 2785134)
  - Incoming path 2: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = False -> IF (GenJnlLine."Line No." <> 0) = False
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 2785134)
  - Incoming path 3: IF (ShowTotalBalance) = False -> IF (GenJnlLine."Line No." <> 0) = False
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 2785134)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGenJnlLine.NEXT = 0
- Source: AllObjects.txt:2785139
- Table field references:
  - TempGenJnlLine.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = True -> IF (GenJnlLine."Line No." <> 0) = False -> IF (ShowBalance) = True
    - Unresolved incoming values: TempGenJnlLine.NEXT
  - Incoming path 2: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = False -> IF (GenJnlLine."Line No." <> 0) = False -> IF (ShowBalance) = True
    - Unresolved incoming values: TempGenJnlLine.NEXT
  - Incoming path 3: IF (ShowTotalBalance) = False -> IF (GenJnlLine."Line No." <> 0) = False -> IF (ShowBalance) = True
    - Unresolved incoming values: TempGenJnlLine.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.GetAccounts

IF condition: (GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." <> LastGenJnlLine."Account No.")
- Source: AllObjects.txt:2785058
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Account Type", LastGenJnlLine."Account Type", GenJnlLine."Account No.", LastGenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Account No." <> ''
- Source: AllObjects.txt:2785062
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlLine."Account Type"
- Source: AllObjects.txt:2785063
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(GenJnlLine."Account No.")
- Source: AllObjects.txt:2785065
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account")
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(GenJnlLine."Account No.")
- Source: AllObjects.txt:2785068
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer)
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(GenJnlLine."Account No.")
- Source: AllObjects.txt:2785071
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor)
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc.GET(GenJnlLine."Account No.")
- Source: AllObjects.txt:2785074
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"Bank Account")
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FA.GET(GenJnlLine."Account No.")
- Source: AllObjects.txt:2785077
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"Fixed Asset")
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IC.GET(GenJnlLine."Account No.")
- Source: AllObjects.txt:2785080
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"IC Partner")
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal. Account No." <> LastGenJnlLine."Bal. Account No.")
- Source: AllObjects.txt:2785085
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GLAcc.GET(GenJnlLine."Account No.")) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account Type", LastGenJnlLine."Bal. Account Type", GenJnlLine."Bal. Account No.", LastGenJnlLine."Bal. Account No."
  - Incoming path 2: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GLAcc.GET(GenJnlLine."Account No.")) = False
    - Unresolved incoming values: GenJnlLine."Bal. Account Type", LastGenJnlLine."Bal. Account Type", GenJnlLine."Bal. Account No.", LastGenJnlLine."Bal. Account No."
  - Incoming path 3: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (Cust.GET(GenJnlLine."Account No.")) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account Type", LastGenJnlLine."Bal. Account Type", GenJnlLine."Bal. Account No.", LastGenJnlLine."Bal. Account No."
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Bal. Account No." <> ''
- Source: AllObjects.txt:2785089
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GLAcc.GET(GenJnlLine."Account No.")) = True -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - Incoming path 2: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GLAcc.GET(GenJnlLine."Account No.")) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - Incoming path 3: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (Cust.GET(GenJnlLine."Account No.")) = True -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlLine."Bal. Account Type"
- Source: AllObjects.txt:2785090
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(GenJnlLine."Bal. Account No.")
- Source: AllObjects.txt:2785092
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::"G/L Account")
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(GenJnlLine."Bal. Account No.")
- Source: AllObjects.txt:2785095
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::Customer)
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(GenJnlLine."Bal. Account No.")
- Source: AllObjects.txt:2785098
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::Vendor)
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc.GET(GenJnlLine."Bal. Account No.")
- Source: AllObjects.txt:2785101
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::"Bank Account")
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FA.GET(GenJnlLine."Bal. Account No.")
- Source: AllObjects.txt:2785104
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::"Fixed Asset")
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IC.GET(GenJnlLine."Bal. Account No.")
- Source: AllObjects.txt:2785107
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::"IC Partner")
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.LookupName

IF condition: PAGE.RUNMODAL(0,GenJnlBatch) = ACTION::LookupOK
- Source: AllObjects.txt:2785043
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlBatch, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.SetName

IF condition: GenJnlLine.FIND('-')
- Source: AllObjects.txt:2785030
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.TemplateSelection

IF condition: NOT RecurringJnl
- Source: AllObjects.txt:2784879
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecurringJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlTemplate.COUNT
- Source: AllObjects.txt:2784882
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RecurringJnl
- Source: AllObjects.txt:2784888
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RecurringJnl) = False -> CASE GenJnlTemplate.COUNT IN (0)
    - Unresolved incoming values: RecurringJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PageTemplate = PageTemplate::Assets
- Source: AllObjects.txt:2784890
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RecurringJnl) = False -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True
    - Unresolved incoming values: PageTemplate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JnlSelected
- Source: AllObjects.txt:2784907
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RecurringJnl) = True -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True -> IF (PageTemplate = PageTemplate::Assets) = True
    - Unresolved incoming values: JnlSelected
  - Incoming path 2: IF (NOT RecurringJnl) = True -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True -> IF (PageTemplate = PageTemplate::Assets) = False
    - Unresolved incoming values: JnlSelected
  - Incoming path 3: IF (NOT RecurringJnl) = True -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = False
    - Unresolved incoming values: JnlSelected
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OpenFromBatch
- Source: AllObjects.txt:2784911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RecurringJnl) = True -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True -> IF (PageTemplate = PageTemplate::Assets) = True -> IF (JnlSelected) = True
    - Unresolved incoming values: OpenFromBatch
  - Incoming path 2: IF (NOT RecurringJnl) = True -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True -> IF (PageTemplate = PageTemplate::Assets) = False -> IF (JnlSelected) = True
    - Unresolved incoming values: OpenFromBatch
  - Incoming path 3: IF (NOT RecurringJnl) = True -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = False -> IF (JnlSelected) = True
    - Unresolved incoming values: OpenFromBatch
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 367.VoidCheck

IF condition: GenJnlLine."Bal. Account No." = ''
- Source: AllObjects.txt:2793244
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Currency Code" <> ''
- Source: AllObjects.txt:2793250
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Currency Code [Field 12, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Bal. Account No." = '') = True
    - Unresolved incoming values: GenJnlLine."Currency Code"
  - Incoming path 2: IF (GenJnlLine."Bal. Account No." = '') = False
    - Unresolved incoming values: GenJnlLine."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine2.FIND('-')
- Source: AllObjects.txt:2793259
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = True
  - Incoming path 2: IF (GenJnlLine."Bal. Account No." = '') = False -> IF (GenJnlLine."Currency Code" <> '') = True
  - Incoming path 3: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Bal. Account No." = ''
- Source: AllObjects.txt:2793271
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = True -> IF (GenJnlLine2.FIND('-')) = False
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - Incoming path 2: IF (GenJnlLine."Bal. Account No." = '') = False -> IF (GenJnlLine."Currency Code" <> '') = True -> IF (GenJnlLine2.FIND('-')) = False
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - Incoming path 3: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = False -> IF (GenJnlLine2.FIND('-')) = False
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine2."Account No." = ''
- Source: AllObjects.txt:2793272
- Table field references:
  - GenJnlLine2 -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = True -> IF (GenJnlLine2.FIND('-')) = False -> IF (GenJnlLine."Bal. Account No." = '') = True
    - Unresolved incoming values: GenJnlLine2."Account No."
  - Incoming path 2: IF (GenJnlLine."Bal. Account No." = '') = False -> IF (GenJnlLine."Currency Code" <> '') = True -> IF (GenJnlLine2.FIND('-')) = False -> IF (GenJnlLine."Bal. Account No." = '') = True
    - Unresolved incoming values: GenJnlLine2."Account No."
  - Incoming path 3: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = False -> IF (GenJnlLine2.FIND('-')) = False -> IF (GenJnlLine."Bal. Account No." = '') = True
    - Unresolved incoming values: GenJnlLine2."Account No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine.Amount <= 0
- Source: AllObjects.txt:2793291
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Amount [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = True -> IF (GenJnlLine2.FIND('-')) = True
    - Unresolved incoming values: GenJnlLine.Amount
  - Incoming path 2: IF (GenJnlLine."Bal. Account No." = '') = False -> IF (GenJnlLine."Currency Code" <> '') = True -> IF (GenJnlLine2.FIND('-')) = True
    - Unresolved incoming values: GenJnlLine.Amount
  - Incoming path 3: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = False -> IF (GenJnlLine2.FIND('-')) = True
    - Unresolved incoming values: GenJnlLine.Amount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50085.CancelCheck

IF condition: NOT GenJnlLine."Post Dated Check"
- Source: AllObjects.txt:2983139
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Post Dated Check [Field 50055, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Post Dated Check"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text1500002,FALSE)
- Source: AllObjects.txt:2983141
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True
    - Unresolved incoming values: Text1500002
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = False
    - Unresolved incoming values: Text1500002
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck.FINDLAST
- Source: AllObjects.txt:2983145
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True
    - Unresolved incoming values: PostDatedCheck.FINDLAST
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = False -> IF (NOT CONFIRM(Text1500002,FALSE)) = True
    - Unresolved incoming values: PostDatedCheck.FINDLAST
  - Incoming path 3: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = False
    - Unresolved incoming values: PostDatedCheck.FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlLine."Account Type"
- Source: AllObjects.txt:2983149
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlLine."Account Type"
- Source: AllObjects.txt:2983159
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer
- Source: AllObjects.txt:2983184
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::Customer - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account")
    - Unresolved incoming values: GenJnlLine."Account Type"
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer)
    - Unresolved incoming values: GenJnlLine."Account Type"
  - Incoming path 3: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor)
    - Unresolved incoming values: GenJnlLine."Account Type"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Applies-to ID" <> ''
- Source: AllObjects.txt:2983185
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to ID [Field 48, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True
    - Unresolved incoming values: GenJnlLine."Applies-to ID"
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True
    - Unresolved incoming values: GenJnlLine."Applies-to ID"
  - Incoming path 3: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True
    - Unresolved incoming values: GenJnlLine."Applies-to ID"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.FINDSET
- Source: AllObjects.txt:2983187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True -> IF (GenJnlLine."Applies-to ID" <> '') = True
    - Unresolved incoming values: CustLedgEntry.FINDSET
  - Incoming path 2: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True -> IF (GenJnlLine."Applies-to ID" <> '') = True
    - Unresolved incoming values: CustLedgEntry.FINDSET
  - Incoming path 3: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True -> IF (GenJnlLine."Applies-to ID" <> '') = True
    - Unresolved incoming values: CustLedgEntry.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor
- Source: AllObjects.txt:2983195
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::Vendor - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False
    - Unresolved incoming values: GenJnlLine."Account Type"
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False
    - Unresolved incoming values: GenJnlLine."Account Type"
  - Incoming path 3: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False
    - Unresolved incoming values: GenJnlLine."Account Type"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Applies-to ID" <> ''
- Source: AllObjects.txt:2983196
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to ID [Field 48, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) = True
    - Unresolved incoming values: GenJnlLine."Applies-to ID"
  - Incoming path 2: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) = True
    - Unresolved incoming values: GenJnlLine."Applies-to ID"
  - Incoming path 3: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) = True
    - Unresolved incoming values: GenJnlLine."Applies-to ID"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.FINDSET
- Source: AllObjects.txt:2983198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) = True -> IF (GenJnlLine."Applies-to ID" <> '') = True
    - Unresolved incoming values: VendLedgEntry.FINDSET
  - Incoming path 2: IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) = True -> IF (GenJnlLine."Applies-to ID" <> '') = True
    - Unresolved incoming values: VendLedgEntry.FINDSET
  - Incoming path 3: IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) = True -> IF (GenJnlLine."Applies-to ID" <> '') = True
    - Unresolved incoming values: VendLedgEntry.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Check Printed"
- Source: AllObjects.txt:2983206
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Check Printed [Field 75, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE 
    - Unresolved incoming values: GenJnlLine."Check Printed"
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE 
    - Unresolved incoming values: GenJnlLine."Check Printed"
  - Incoming path 3: IF (NOT GenJnlLine."Post Dated Check") = False -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE 
    - Unresolved incoming values: GenJnlLine."Check Printed"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer
- Source: AllObjects.txt:2983211
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Customer - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE  -> IF (GenJnlLine."Check Printed") = True -> CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = False -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE  -> IF (GenJnlLine."Check Printed") = True -> CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 3: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = False -> IF (PostDatedCheck.FINDLAST) = True -> CASE  -> IF (GenJnlLine."Check Printed") = True -> CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor
- Source: AllObjects.txt:2983214
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Vendor - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE  -> IF (GenJnlLine."Check Printed") = True -> CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 2: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE  -> IF (GenJnlLine."Check Printed") = True -> CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 3: IF (NOT CONFIRM(Text1500002,FALSE)) = False -> IF (PostDatedCheck.FINDLAST) = True -> CASE  -> IF (GenJnlLine."Check Printed") = True -> CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine.FIND
- Source: AllObjects.txt:2983218
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: GenJnlLine.FIND
  - Incoming path 2: CASE 
    - Unresolved incoming values: GenJnlLine.FIND
  - Incoming path 3: CASE 
    - Unresolved incoming values: GenJnlLine.FIND
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 345.SetGenJnlLine

IF condition: GLAcc.FIND('-')
- Source: AllObjects.txt:3115292
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine.FIND('-')
- Source: AllObjects.txt:3115297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLAcc.FIND('-')) = True
  - Incoming path 2: IF (GLAcc.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:3115306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLAcc.FIND('-')) = True -> IF (GenJnlLine.FIND('-')) = True
  - Incoming path 2: IF (GLAcc.FIND('-')) = False -> IF (GenJnlLine.FIND('-')) = True
  - Incoming path 3: IF (GLAcc.FIND('-')) = True -> IF (GenJnlLine.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 511.GetParameter

IF condition: UseExchRate OR NOT FAUsed
- Source: AllObjects.txt:3143753
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseExchRate, FAUsed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 81.ExportPaymentFile

IF condition: NOT FINDSET
- Source: AllObjects.txt:34057
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsExportedToPaymentFile
- Source: AllObjects.txt:34067
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDSET) = True
    - Unresolved incoming values: IsExportedToPaymentFile
  - Incoming path 2: IF (NOT FINDSET) = False
    - Unresolved incoming values: IsExportedToPaymentFile
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(ExportAgainQst)
- Source: AllObjects.txt:34068
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDSET) = True -> IF (IsExportedToPaymentFile) = True
    - Unresolved incoming values: ExportAgainQst
  - Incoming path 2: IF (NOT FINDSET) = False -> IF (IsExportedToPaymentFile) = True
    - Unresolved incoming values: ExportAgainQst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc.GetPaymentExportCodeunitID > 0
- Source: AllObjects.txt:34071
- Table field references:
  - BankAcc.GetPaymentExportCodeunitID: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDSET) = True -> IF (IsExportedToPaymentFile) = True -> IF (NOT CONFIRM(ExportAgainQst)) = True
    - Unresolved incoming values: BankAcc.GetPaymentExportCodeunitID
  - Incoming path 2: IF (NOT FINDSET) = False -> IF (IsExportedToPaymentFile) = True -> IF (NOT CONFIRM(ExportAgainQst)) = True
    - Unresolved incoming values: BankAcc.GetPaymentExportCodeunitID
  - Incoming path 3: IF (NOT FINDSET) = True -> IF (IsExportedToPaymentFile) = True -> IF (NOT CONFIRM(ExportAgainQst)) = False
    - Unresolved incoming values: BankAcc.GetPaymentExportCodeunitID
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.CheckTemplateName

IF condition: NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)
- Source: AllObjects.txt:2785004
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentJnlTemplateName, CurrentJnlBatchName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GenJnlBatch.FINDFIRST
- Source: AllObjects.txt:2785005
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) = True
    - Unresolved incoming values: GenJnlBatch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 345.SaveNetChange

IF condition: AccNo = ''
- Source: AllObjects.txt:3115311
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccType
- Source: AllObjects.txt:3115313
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GET(AccNo)
- Source: AllObjects.txt:3115315
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccNo = '') = False -> CASE AccType IN (GenJnlLine."Account Type"::"G/L Account")
    - Unresolved incoming values: AccNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccNo <> BankAcc."No."
- Source: AllObjects.txt:3115319
- Table field references:
  - BankAcc -> Table 270 (Bank Account).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccNo = '') = False -> CASE AccType IN (GenJnlLine."Account Type"::"Bank Account")
    - Unresolved incoming values: AccNo, BankAcc."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GET(AccNo)
- Source: AllObjects.txt:3115326
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccNo = '') = False -> CASE AccType IN (GenJnlLine."Account Type"::"Bank Account") -> IF (AccNo <> BankAcc."No.") = True
    - AccNo := BankAccPostingGr."G/L Bank Account No." (source line 3115325)
      - Upstream BankAccPostingGr."G/L Bank Account No." has no tracked assignment on this path
  - Incoming path 2: IF (AccNo = '') = False -> CASE AccType IN (GenJnlLine."Account Type"::"Bank Account") -> IF (AccNo <> BankAcc."No.") = False
    - AccNo := BankAccPostingGr."G/L Bank Account No." (source line 3115325)
      - Upstream BankAccPostingGr."G/L Bank Account No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 81.CheckDocNoOnLines

IF condition: NOT GenJnlLine.FINDSET
- Source: AllObjects.txt:32537
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlBatch."No. Series" = ''
- Source: AllObjects.txt:32540
- Table field references:
  - GenJnlBatch -> Table 232 (Gen. Journal Batch).No. Series [Field 7, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine.FINDSET) = True
    - Unresolved incoming values: GenJnlBatch."No. Series"
  - Incoming path 2: IF (NOT GenJnlLine.FINDSET) = False
    - Unresolved incoming values: GenJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 81.UpdateSource

CASE condition: TRUE
- Source: AllObjects.txt:32734
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 8 | 0 |
| Table 1200 — Bank Export/Import Setup | READ | 4 | 0 |
| Table 1206 — Credit Transfer Entry | READ | 9 | 0 |
| Table 1222 — Posting Exch. Def | READ | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | READ | 1 | 0 |
| Table 130 — Incoming Document | READ | 1 | 0 |
| Table 15 — G/L Account | READ | 16 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 8 | 0 |
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 83 | 1 |
| Table 210 — Job Journal Line | READ | 2 | 0 |
| Table 221 — Gen. Jnl. Allocation | READ | 8 | 0 |
| Table 23 — Vendor | READ | 10 | 0 |
| Table 232 — Gen. Journal Batch | READ | 27 | 1 |
| Table 233 — Item Journal Batch | READ | 1 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 117 | 1 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 270 — Bank Account | READ | 16 | 0 |
| Table 271 — Bank Account Ledger Entry | READ | 9 | 0 |
| Table 272 — Check Ledger Entry | READ | 12 | 0 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 275 — Bank Account Statement | READ | 1 | 0 |
| Table 277 — Bank Account Posting Group | READ | 1 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 7 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 3 | 1 |
| Table 317 — Payable Vendor Ledger Entry | READ | 23 | 0 |
| Table 325 — VAT Posting Setup | READ | 3 | 0 |
| Table 330 — Currency Exchange Rate | READ | 5 | 0 |
| Table 349 — Dimension Value | READ | 1 | 0 |
| Table 36 — Sales Header | READ | 9 | 1 |
| Table 360 — Dimension Buffer | READ | 4 | 0 |
| Table 369 — Selected Dimension | READ | 8 | 0 |
| Table 37 — Sales Line | READ | 12 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 6 | 0 |
| Table 38 — Purchase Header | READ | 5 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | READ | 6 | 0 |
| Table 39 — Purchase Line | READ | 6 | 0 |
| Table 4 — Currency | READ | 4 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 9 | 0 |
| Table 480 — Dimension Set Entry | READ | 1 | 0 |
| Table 50008 — Post Dated Check Line | READ | 20 | 1 |
| Table 50009 — Post Dated Check Line Archive | READ | 8 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | READ | 5 | 1 |
| Table 5050 — Contact | READ | 2 | 0 |
| Table 5054 — Contact Business Relation | READ | 5 | 0 |
| Table 5107 — Sales Header Archive | READ | 6 | 0 |
| Table 5109 — Purchase Header Archive | READ | 6 | 0 |
| Table 5600 — Fixed Asset | READ | 6 | 0 |
| Table 5603 — FA Setup | READ | 2 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 7 | 0 |
| Table 5619 — FA Journal Template | READ | 2 | 0 |
| Table 5620 — FA Journal Batch | READ | 1 | 0 |
| Table 5621 — FA Journal Line | READ | 2 | 0 |
| Table 5633 — Insurance Journal Template | READ | 2 | 0 |
| Table 5634 — Insurance Journal Batch | READ | 1 | 0 |
| Table 5635 — Insurance Journal Line | READ | 2 | 0 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5814 — Inventory Period | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 4 | 0 |
| Table 5902 — Service Line | READ | 6 | 0 |
| Table 5965 — Service Contract Header | READ | 1 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 2 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 2 | 0 |
| Table 77 — Report Selections | READ | 63 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 80 — Gen. Journal Template | READ | 28 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 81 — Gen. Journal Line | READ | 114 | 1 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 829 — DO Payment Trans. Log Entry | READ | 6 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 97 — Comment Line | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 16 | 1 |
| Table 13 — Salesperson/Purchaser | REF | 9 | 0 |
| Table 167 — Job | REF | 9 | 0 |
| Table 270 — Bank Account | REF | 4 | 0 |
| Table 360 — Dimension Buffer | REF | 1 | 0 |
| Table 5071 — Campaign | REF | 9 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 1200 — Bank Export/Import Setup | RELATION | 3 | 0 |
| Table 1220 — Posting Exch. | RELATION | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 1259 — Bank Data Conv. Bank | RELATION | 1 | 0 |
| Table 1280 — Bank Clearing Standard | RELATION | 1 | 0 |
| Table 130 — Incoming Document | RELATION | 1 | 0 |
| Table 15 — G/L Account | RELATION | 2 | 0 |
| Table 167 — Job | RELATION | 3 | 0 |
| Table 18 — Customer | RELATION | 29 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 220 — Business Unit | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 2 | 0 |
| Table 224 — Order Address | RELATION | 2 | 0 |
| Table 225 — Post Code | RELATION | 4 | 0 |
| Table 23 — Vendor | RELATION | 23 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 232 — Gen. Journal Batch | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 2 | 0 |
| Table 270 — Bank Account | RELATION | 3 | 0 |
| Table 277 — Bank Account Posting Group | RELATION | 1 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 3 | 0 |
| Table 288 — Vendor Bank Account | RELATION | 2 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 4 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 321 — Tax Group | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 7 | 0 |
| Table 349 — Dimension Value | RELATION | 7 | 0 |
| Table 4 — Currency | RELATION | 3 | 0 |
| Table 410 — IC G/L Account | RELATION | 1 | 0 |
| Table 413 — IC Partner | RELATION | 3 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5071 — Campaign | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 4 | 0 |
| Table 5601 — FA Ledger Entry | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5626 — Maintenance | RELATION | 1 | 0 |
| Table 5628 — Insurance | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 80 — Gen. Journal Template | RELATION | 1 | 0 |
| Table 827 — DO Payment Credit Card | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 23 — Vendor | SOURCE | 1 | 0 |
| Table 269 — G/L Account Net Change | SOURCE | 1 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 3 | 0 |
| Table 1200 — Bank Export/Import Setup | VAR | 8 | 0 |
| Table 1206 — Credit Transfer Entry | VAR | 3 | 0 |
| Table 1221 — Posting Exch. Field | VAR | 1 | 0 |
| Table 1222 — Posting Exch. Def | VAR | 1 | 0 |
| Table 1228 — Payment Jnl. Export Error Text | VAR | 6 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 130 — Incoming Document | VAR | 2 | 0 |
| Table 15 — G/L Account | VAR | 7 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 2 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 14 | 1 |
| Table 210 — Job Journal Line | VAR | 2 | 0 |
| Table 221 — Gen. Jnl. Allocation | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 5 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 11 | 1 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 18 | 1 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 269 — G/L Account Net Change | VAR | 2 | 0 |
| Table 270 — Bank Account | VAR | 13 | 0 |
| Table 271 — Bank Account Ledger Entry | VAR | 5 | 0 |
| Table 272 — Check Ledger Entry | VAR | 8 | 0 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 275 — Bank Account Statement | VAR | 1 | 0 |
| Table 277 — Bank Account Posting Group | VAR | 1 | 0 |
| Table 3 — Payment Terms | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 3 | 1 |
| Table 317 — Payable Vendor Ledger Entry | VAR | 3 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 5 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 10 | 0 |
| Table 360 — Dimension Buffer | VAR | 5 | 0 |
| Table 368 — Dimension Selection Buffer | VAR | 1 | 0 |
| Table 369 — Selected Dimension | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 2 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 4 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 1 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 4 | 0 |
| Table 410 — IC G/L Account | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 3 | 0 |
| Table 480 — Dimension Set Entry | VAR | 1 | 0 |
| Table 50008 — Post Dated Check Line | VAR | 9 | 1 |
| Table 50009 — Post Dated Check Line Archive | VAR | 2 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | VAR | 2 | 1 |
| Table 5050 — Contact | VAR | 1 | 0 |
| Table 5054 — Contact Business Relation | VAR | 1 | 0 |
| Table 5107 — Sales Header Archive | VAR | 1 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 3 | 0 |
| Table 5601 — FA Ledger Entry | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5619 — FA Journal Template | VAR | 1 | 0 |
| Table 5620 — FA Journal Batch | VAR | 1 | 0 |
| Table 5621 — FA Journal Line | VAR | 2 | 0 |
| Table 5633 — Insurance Journal Template | VAR | 1 | 0 |
| Table 5634 — Insurance Journal Batch | VAR | 1 | 0 |
| Table 5635 — Insurance Journal Line | VAR | 2 | 0 |
| Table 5740 — Transfer Header | VAR | 1 | 0 |
| Table 5814 — Inventory Period | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 3 | 0 |
| Table 5902 — Service Line | VAR | 2 | 0 |
| Table 5965 — Service Contract Header | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 77 — Report Selections | VAR | 13 | 0 |
| Table 79 — Company Information | VAR | 2 | 0 |
| Table 80 — Gen. Journal Template | VAR | 6 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 56 | 1 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | VAR | 2 | 0 |
| Table 83 — Item Journal Line | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 8 | 1 |
| Table 21 — Cust. Ledger Entry | WRITE | 3 | 1 |
| Table 221 — Gen. Jnl. Allocation | WRITE | 1 | 0 |
| Table 232 — Gen. Journal Batch | WRITE | 1 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 3 | 1 |
| Table 269 — G/L Account Net Change | WRITE | 1 | 0 |
| Table 271 — Bank Account Ledger Entry | WRITE | 2 | 0 |
| Table 272 — Check Ledger Entry | WRITE | 3 | 0 |
| Table 317 — Payable Vendor Ledger Entry | WRITE | 7 | 0 |
| Table 360 — Dimension Buffer | WRITE | 3 | 0 |
| Table 50008 — Post Dated Check Line | WRITE | 5 | 1 |
| Table 50009 — Post Dated Check Line Archive | WRITE | 1 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | WRITE | 1 | 1 |
| Table 80 — Gen. Journal Template | WRITE | 1 | 0 |
| Table 81 — Gen. Journal Line | WRITE | 24 | 1 |
| Table 97 — Comment Line | WRITE | 1 | 0 |

## 6. Unresolved call targets

- `Page 256` → `Page 345`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 367.VoidCheck | STANDARD_UNCHANGED | Table 81.UpdateSource | MODIFIED_STANDARD |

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

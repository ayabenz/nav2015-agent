# NAV Business Process: Page 255

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 255`
- Maximum call depth: `2`
- Procedures discovered: `19`
- CALL edges: `21`
- Procedures with condition analysis: `19`
- Table metadata loaded: `51`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 19 |
| Call edges | 21 |
| Tables referenced | 51 |
| Unresolved call targets | 3 |
| Table usage READ | 230 |
| Table usage SOURCE | 3 |
| Table usage VAR | 118 |
| Table usage WRITE | 27 |
| Source effect commit | 3 |
| Source effect error | 1 |
| Source effect exit | 6 |
| Source effect object_run | 3 |
| Source effect record_calculation | 4 |
| Source effect record_filter | 22 |
| Source effect record_lookup | 6 |
| Source effect record_validation | 11 |
| Source effect record_write | 6 |

## 3. Procedure call paths

### Page 255.CurrentJnlBatchNameOnAfterVali

- Depth: 0
- Call path: Page 255.CurrentJnlBatchNameOnAfterVali
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 255.UpdateBalance

- Depth: 0
- Call path: Page 255.UpdateBalance
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 228.PrintGenJnlLine

- Depth: 1
- Call path: Page 255 → Codeunit 228.PrintGenJnlLine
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

### Codeunit 230.CalcBalance

- Depth: 1
- Call path: Page 255.UpdateBalance → Codeunit 230.CalcBalance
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
- Call path: Page 255 → Codeunit 230.CheckName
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
- Call path: Page 255 → Codeunit 230.GetAccounts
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
- Call path: Page 255 → Codeunit 230.LookupName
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
- Call path: Page 255 → Codeunit 230.OpenJnl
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
- Call path: Page 255.CurrentJnlBatchNameOnAfterVali → Codeunit 230.SetName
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
- Call path: Page 255 → Codeunit 230.TemplateSelection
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

### Codeunit 50085.CancelCheck

- Depth: 1
- Call path: Page 255 → Codeunit 50085.CancelCheck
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
- Call path: Page 255 → Page 345.SetGenJnlLine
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
- Call path: Page 255 → Page 511.GetParameter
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
- Call path: Page 255 → Page 511.SetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50016.SetBatchname

- Depth: 1
- Call path: Page 255 → XMLport 50016.SetBatchname
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50016.SetDocumentNo

- Depth: 1
- Call path: Page 255 → XMLport 50016.SetDocumentNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 230.CheckTemplateName

- Depth: 2
- Call path: Page 255 → Codeunit 230.OpenJnl → Codeunit 230.CheckTemplateName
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
- Call path: Page 255 → Page 345.SetGenJnlLine → Page 345.InsertGLAccNetChange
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
- Call path: Page 255 → Page 345.SetGenJnlLine → Page 345.SaveNetChange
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

## 4. Condition-to-data lineage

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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 15 — G/L Account | READ | 8 | 0 |
| Table 18 — Customer | READ | 2 | 0 |
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 6 | 1 |
| Table 210 — Job Journal Line | READ | 2 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 232 — Gen. Journal Batch | READ | 14 | 1 |
| Table 233 — Item Journal Batch | READ | 1 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 6 | 1 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 270 — Bank Account | READ | 3 | 0 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 277 — Bank Account Posting Group | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 3 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 2 | 1 |
| Table 36 — Sales Header | READ | 3 | 0 |
| Table 37 — Sales Line | READ | 3 | 0 |
| Table 38 — Purchase Header | READ | 3 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 50008 — Post Dated Check Line | READ | 20 | 1 |
| Table 50009 — Post Dated Check Line Archive | READ | 8 | 1 |
| Table 5600 — Fixed Asset | READ | 2 | 0 |
| Table 5619 — FA Journal Template | READ | 2 | 0 |
| Table 5620 — FA Journal Batch | READ | 1 | 0 |
| Table 5621 — FA Journal Line | READ | 2 | 0 |
| Table 5633 — Insurance Journal Template | READ | 2 | 0 |
| Table 5634 — Insurance Journal Batch | READ | 1 | 0 |
| Table 5635 — Insurance Journal Line | READ | 2 | 0 |
| Table 5814 — Inventory Period | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 3 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 2 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 2 | 0 |
| Table 77 — Report Selections | READ | 3 | 0 |
| Table 80 — Gen. Journal Template | READ | 20 | 0 |
| Table 81 — Gen. Journal Line | READ | 62 | 1 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 8 | 1 |
| Table 269 — G/L Account Net Change | SOURCE | 1 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 2 | 1 |
| Table 15 — G/L Account | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 3 | 1 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 2 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 1 |
| Table 210 — Job Journal Line | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 8 | 1 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 1 | 1 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 269 — G/L Account Net Change | VAR | 2 | 0 |
| Table 270 — Bank Account | VAR | 2 | 0 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 277 — Bank Account Posting Group | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 2 | 1 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 1 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 37 — Sales Line | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 2 | 1 |
| Table 50008 — Post Dated Check Line | VAR | 9 | 1 |
| Table 50009 — Post Dated Check Line Archive | VAR | 2 | 1 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5619 — FA Journal Template | VAR | 1 | 0 |
| Table 5620 — FA Journal Batch | VAR | 1 | 0 |
| Table 5621 — FA Journal Line | VAR | 2 | 0 |
| Table 5633 — Insurance Journal Template | VAR | 1 | 0 |
| Table 5634 — Insurance Journal Batch | VAR | 1 | 0 |
| Table 5635 — Insurance Journal Line | VAR | 2 | 0 |
| Table 5814 — Inventory Period | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 5 | 1 |
| Table 81 — Gen. Journal Line | VAR | 22 | 1 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 1 |
| Table 21 — Cust. Ledger Entry | WRITE | 2 | 1 |
| Table 232 — Gen. Journal Batch | WRITE | 1 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 2 | 1 |
| Table 269 — G/L Account Net Change | WRITE | 1 | 0 |
| Table 50008 — Post Dated Check Line | WRITE | 5 | 1 |
| Table 50009 — Post Dated Check Line Archive | WRITE | 1 | 1 |
| Table 80 — Gen. Journal Template | WRITE | 1 | 0 |
| Table 81 — Gen. Journal Line | WRITE | 14 | 1 |

## 6. Unresolved call targets

- `Page 255` → `Page 345`: CALL edge targets an object/non-procedure graph node
- `Page 255` → `XMLport 50016`: CALL edge targets an object/non-procedure graph node
- `Page 255` → `XMLport 50056`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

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

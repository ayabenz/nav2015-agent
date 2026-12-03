# NAV Business Process: Page 39

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 39`
- Maximum call depth: `2`
- Procedures discovered: `30`
- CALL edges: `33`
- Procedures with condition analysis: `30`
- Table metadata loaded: `56`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 30 |
| Call edges | 33 |
| Tables referenced | 56 |
| Unresolved call targets | 1 |
| Table usage READ | 180 |
| Table usage RELATION | 7 |
| Table usage SOURCE | 2 |
| Table usage VAR | 147 |
| Table usage WRITE | 12 |
| Source effect commit | 3 |
| Source effect error | 2 |
| Source effect exit | 9 |
| Source effect object_run | 4 |
| Source effect record_calculation | 4 |
| Source effect record_filter | 25 |
| Source effect record_lookup | 7 |
| Source effect record_validation | 10 |
| Source effect record_write | 3 |

## 3. Procedure call paths

### Page 39.CurrentJnlBatchNameOnAfterVali

- Depth: 0
- Call path: Page 39.CurrentJnlBatchNameOnAfterVali
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 39.SetUserInteractions

- Depth: 0
- Call path: Page 39.SetUserInteractions
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 39.UpdateBalance

- Depth: 0
- Call path: Page 39.UpdateBalance
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 1202.SelectAndImportPayrollDataToGL

- Depth: 1
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1222 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FileName <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842984` — `PostingExchDef.GET(PostExchDefCode);`
- **record_validation** — IF (FileName <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842985` — `PostingExchDef.TESTFIELD("Reading/Writing XMLport");`

---

### Codeunit 228.PrintGenJnlLine

- Depth: 1
- Call path: Page 39 → Codeunit 228.PrintGenJnlLine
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
- Call path: Page 39.UpdateBalance → Codeunit 230.CalcBalance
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
- Call path: Page 39 → Codeunit 230.CheckName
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
- Call path: Page 39 → Codeunit 230.GetAccounts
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
- Call path: Page 39 → Codeunit 230.LookupName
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
- Call path: Page 39 → Codeunit 230.OpenJnl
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
- Call path: Page 39.CurrentJnlBatchNameOnAfterVali → Codeunit 230.SetName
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
- Call path: Page 39 → Codeunit 230.TemplateSelection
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

### Page 345.SetGenJnlLine

- Depth: 1
- Call path: Page 39 → Page 345.SetGenJnlLine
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
- Call path: Page 39 → Page 511.GetParameter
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
- Call path: Page 39 → Page 511.SetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 750.GetStdGeneralJournal

- Depth: 1
- Call path: Page 39 → Report 750.GetStdGeneralJournal
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1014402` — `EXIT(StdJournalCreated);`

---

### Report 750.Initialise

- Depth: 1
- Call path: Page 39 → Report 750.Initialise
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 1251.InsertRec

- Depth: 1
- Call path: Page 39 → Table 1251.InsertRec
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1251 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:109662` — `TextToAccMapping.SETFILTER("Mapping Text",'%1','@' + RecordMatchMgt.Trim(GenJnlLine.Description));`
- **record_filter** — IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') THEN → IF (TextToAccMapping.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:109666` — `TextToAccMapping.RESET;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:109688` — `PAGE.RUN(PAGE::"Text-to-Account Mapping",Rec);`

---

### Table 750.CreateGenJnlFromStdJnl

- Depth: 1
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 751 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88136` — `StdGenJnlLine.SETRANGE("Journal Template Name",StdGenJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88137` — `StdGenJnlLine.SETRANGE("Standard Journal Code",StdGenJnl.Code);`

---

### Codeunit 1202.ImportPayrollDataToGL

- Depth: 2
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL → Codeunit 1202.ImportPayrollDataToGL
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 1251.Trim

- Depth: 2
- Call path: Page 39 → Table 1251.InsertRec → Codeunit 1251.Trim
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2845827` — `EXIT(DELCHR(DELCHR(InputString,'<'),'>'));`

---

### Codeunit 230.CheckTemplateName

- Depth: 2
- Call path: Page 39 → Codeunit 230.OpenJnl → Codeunit 230.CheckTemplateName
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

### Codeunit 419.BLOBImportWithFilter

- Depth: 2
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL → Codeunit 419.BLOBImportWithFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **error** — IF ((FileFilter = '') XOR (ExtFilter = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2803518` — `ERROR(SingleFilterErr);`
- **exit** — IF (UploadResult) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2803528` — `EXIT(Name);`
- **error** — IF (ErrorMessage <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2803532` — `ERROR(ErrorMessage);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2803534` — `EXIT('');`

---

### Page 345.InsertGLAccNetChange

- Depth: 2
- Call path: Page 39 → Page 345.SetGenJnlLine → Page 345.InsertGLAccNetChange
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
- Call path: Page 39 → Page 345.SetGenJnlLine → Page 345.SaveNetChange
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

### Table 1251.SetBalSourceType

- Depth: 2
- Call path: Page 39 → Table 1251.InsertRec → Table 1251.SetBalSourceType
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 750.CopyGenJnlFromStdJnl

- Depth: 2
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.CopyGenJnlFromStdJnl
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88183` — `GenJnlLine.VALIDATE("Currency Code");`
- **record_validation** — IF (GenJnlLine."VAT Prod. Posting Group" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88186` — `GenJnlLine.VALIDATE("VAT Prod. Posting Group");`
- **record_validation** — IF ((GenJnlLine."VAT %" <> 0) AND GenJnlBatch."Allow VAT Difference") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88188` — `GenJnlLine.VALIDATE("VAT Amount",StdGenJnlLine."VAT Amount");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88189` — `GenJnlLine.VALIDATE("Bal. VAT Prod. Posting Group");`
- **record_validation** — IF (GenJnlBatch."Allow VAT Difference") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88192` — `GenJnlLine.VALIDATE("Bal. VAT Amount",StdGenJnlLine."Bal. VAT Amount");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88193` — `GenJnlLine.INSERT(TRUE);`

---

### Table 750.Initialize

- Depth: 2
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.Initialize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 3 |
| Table 81 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88150` — `GenJnlLine.SETRANGE("Journal Template Name",StdGenJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88151` — `GenJnlLine.SETRANGE("Journal Batch Name",JnlBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88153` — `LastGenJnlLine.SETRANGE("Journal Template Name",StdGenJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88154` — `LastGenJnlLine.SETRANGE("Journal Batch Name",JnlBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88158` — `GenJnlBatch.SETRANGE("Journal Template Name",StdGenJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88159` — `GenJnlBatch.SETRANGE(Name,JnlBatchName);`

---

### Table 750.OpenWindow

- Depth: 2
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.OpenWindow
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 750.UpdateWindow

- Depth: 2
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.UpdateWindow
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 1202.SelectAndImportPayrollDataToGL

IF condition: FileName <> ''
- Source: AllObjects.txt:2842983
- Assignment provenance: path_specific; symbolic only, not evaluated
    - FileName := FileMgt.BLOBImportWithFilter(TempBlob,ImportPayrollTransCap,'',FileFilterTxt,FileFilterExtensionTxt) (source line 2842982)
      - Upstream TempBlob has no tracked assignment on this path
      - Upstream ImportPayrollTransCap has no tracked assignment on this path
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

### Report 750.GetStdGeneralJournal

IF condition: StdJournalCreated
- Source: AllObjects.txt:1014399
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StdJournalCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1251.InsertRec

IF condition: RecordMatchMgt.Trim(GenJnlLine.Description) <> ''
- Source: AllObjects.txt:109661
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Description [Field 8, Text150]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.Description
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TextToAccMapping.FINDFIRST
- Source: AllObjects.txt:109663
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True
    - Unresolved incoming values: TextToAccMapping.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TextToAccMapping.FINDLAST
- Source: AllObjects.txt:109667
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True -> IF (TextToAccMapping.FINDFIRST) = False
    - Unresolved incoming values: TextToAccMapping.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Source Type" <> "Bal. Source Type"::"G/L Account"
- Source: AllObjects.txt:109674
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True -> IF (TextToAccMapping.FINDFIRST) = False -> IF (TextToAccMapping.FINDLAST) = True
  - Incoming path 2: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True -> IF (TextToAccMapping.FINDFIRST) = False -> IF (TextToAccMapping.FINDLAST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Mapping Text" <> ''
- Source: AllObjects.txt:109681
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True -> IF (TextToAccMapping.FINDFIRST) = False -> IF (TextToAccMapping.FINDLAST) = True -> IF ("Bal. Source Type" <> "Bal. Source Type"::"G/L Account") = True
  - Incoming path 2: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True -> IF (TextToAccMapping.FINDFIRST) = False -> IF (TextToAccMapping.FINDLAST) = False -> IF ("Bal. Source Type" <> "Bal. Source Type"::"G/L Account") = True
  - Incoming path 3: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True -> IF (TextToAccMapping.FINDFIRST) = False -> IF (TextToAccMapping.FINDLAST) = True -> IF ("Bal. Source Type" <> "Bal. Source Type"::"G/L Account") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 750.CreateGenJnlFromStdJnl

IF condition: StdGenJnlLine.FIND('-')
- Source: AllObjects.txt:88139
- Assignment provenance: path_specific; symbolic only, not evaluated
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

### Codeunit 419.BLOBImportWithFilter

IF condition: (FileFilter = '') XOR (ExtFilter = '')
- Source: AllObjects.txt:2803517
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FileFilter, ExtFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UploadResult
- Source: AllObjects.txt:2803523
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FileFilter = '') XOR (ExtFilter = '')) = True
    - UploadResult := UPLOADINTOSTREAM(DialogCaption,'',FileFilter,Name,NVInStream) (source line 2803522)
      - Upstream DialogCaption has no tracked assignment on this path
      - Upstream FileFilter has no tracked assignment on this path
  - Incoming path 2: IF ((FileFilter = '') XOR (ExtFilter = '')) = False
    - UploadResult := UPLOADINTOSTREAM(DialogCaption,'',FileFilter,Name,NVInStream) (source line 2803522)
      - Upstream DialogCaption has no tracked assignment on this path
      - Upstream FileFilter has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UploadResult
- Source: AllObjects.txt:2803525
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FileFilter = '') XOR (ExtFilter = '')) = True -> IF (UploadResult) = True
    - Unresolved incoming values: UploadResult
  - Incoming path 2: IF ((FileFilter = '') XOR (ExtFilter = '')) = False -> IF (UploadResult) = True
    - Unresolved incoming values: UploadResult
  - Incoming path 3: IF ((FileFilter = '') XOR (ExtFilter = '')) = True -> IF (UploadResult) = False
    - UploadResult := UPLOADINTOSTREAM(DialogCaption,'',FileFilter,Name,NVInStream) (source line 2803522)
      - Upstream DialogCaption has no tracked assignment on this path
      - Upstream FileFilter has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ErrorMessage <> ''
- Source: AllObjects.txt:2803531
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FileFilter = '') XOR (ExtFilter = '')) = True -> IF (UploadResult) = True -> IF (UploadResult) = True
    - ErrorMessage := GETLASTERRORTEXT (source line 2803530)
      - Upstream GETLASTERRORTEXT has no tracked assignment on this path
  - Incoming path 2: IF ((FileFilter = '') XOR (ExtFilter = '')) = False -> IF (UploadResult) = True -> IF (UploadResult) = True
    - ErrorMessage := GETLASTERRORTEXT (source line 2803530)
      - Upstream GETLASTERRORTEXT has no tracked assignment on this path
  - Incoming path 3: IF ((FileFilter = '') XOR (ExtFilter = '')) = True -> IF (UploadResult) = False -> IF (UploadResult) = True
    - ErrorMessage := GETLASTERRORTEXT (source line 2803530)
      - Upstream GETLASTERRORTEXT has no tracked assignment on this path
  - 5 additional incoming paths omitted.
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

### Table 1251.SetBalSourceType

CASE condition: GenJournalLine."Account Type"
- Source: AllObjects.txt:109767
- Table field references:
  - GenJournalLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 750.CopyGenJnlFromStdJnl

IF condition: LastGenJnlLine."Line No." <> 0
- Source: AllObjects.txt:88176
- Table field references:
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Line No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastGenJnlLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."VAT Prod. Posting Group" <> ''
- Source: AllObjects.txt:88185
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).VAT Prod. Posting Group [Field 91, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastGenJnlLine."Line No." <> 0) = True
    - Unresolved incoming values: GenJnlLine."VAT Prod. Posting Group"
  - Incoming path 2: IF (LastGenJnlLine."Line No." <> 0) = False
    - Unresolved incoming values: GenJnlLine."VAT Prod. Posting Group"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."VAT %" <> 0) AND GenJnlBatch."Allow VAT Difference"
- Source: AllObjects.txt:88187
- Table field references:
  - GenJnlLine.VAT % Allow VAT Difference: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastGenJnlLine."Line No." <> 0) = True -> IF (GenJnlLine."VAT Prod. Posting Group" <> '') = True
    - Unresolved incoming values: GenJnlLine."VAT %", GenJnlBatch."Allow VAT Difference"
  - Incoming path 2: IF (LastGenJnlLine."Line No." <> 0) = False -> IF (GenJnlLine."VAT Prod. Posting Group" <> '') = True
    - Unresolved incoming values: GenJnlLine."VAT %", GenJnlBatch."Allow VAT Difference"
  - Incoming path 3: IF (LastGenJnlLine."Line No." <> 0) = True -> IF (GenJnlLine."VAT Prod. Posting Group" <> '') = False
    - Unresolved incoming values: GenJnlLine."VAT %", GenJnlBatch."Allow VAT Difference"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlBatch."Allow VAT Difference"
- Source: AllObjects.txt:88191
- Table field references:
  - GenJnlBatch -> Table 232 (Gen. Journal Batch).Allow VAT Difference [Field 10, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastGenJnlLine."Line No." <> 0) = True -> IF (GenJnlLine."VAT Prod. Posting Group" <> '') = True -> IF ((GenJnlLine."VAT %" <> 0) AND GenJnlBatch."Allow VAT Difference") = True
    - Unresolved incoming values: GenJnlBatch."Allow VAT Difference"
  - Incoming path 2: IF (LastGenJnlLine."Line No." <> 0) = False -> IF (GenJnlLine."VAT Prod. Posting Group" <> '') = True -> IF ((GenJnlLine."VAT %" <> 0) AND GenJnlBatch."Allow VAT Difference") = True
    - Unresolved incoming values: GenJnlBatch."Allow VAT Difference"
  - Incoming path 3: IF (LastGenJnlLine."Line No." <> 0) = True -> IF (GenJnlLine."VAT Prod. Posting Group" <> '') = False -> IF ((GenJnlLine."VAT %" <> 0) AND GenJnlBatch."Allow VAT Difference") = True
    - Unresolved incoming values: GenJnlBatch."Allow VAT Difference"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 750.Initialize

IF condition: LastGenJnlLine.FINDLAST
- Source: AllObjects.txt:88156
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastGenJnlLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlBatch.FINDFIRST
- Source: AllObjects.txt:88161
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastGenJnlLine.FINDLAST) = True
    - Unresolved incoming values: GenJnlBatch.FINDFIRST
  - Incoming path 2: IF (LastGenJnlLine.FINDLAST) = False
    - Unresolved incoming values: GenJnlBatch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 750.UpdateWindow

IF condition: CURRENTDATETIME - WindowUpdateDateTime >= 300
- Source: AllObjects.txt:88209
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CURRENTDATETIME, WindowUpdateDateTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1220 — Posting Exch. | READ | 1 | 0 |
| Table 1222 — Posting Exch. Def | READ | 2 | 0 |
| Table 1251 — Text-to-Account Mapping | READ | 9 | 0 |
| Table 15 — G/L Account | READ | 8 | 0 |
| Table 18 — Customer | READ | 2 | 0 |
| Table 2000000110 — Active Session | READ | 3 | 0 |
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 210 — Job Journal Line | READ | 2 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 232 — Gen. Journal Batch | READ | 14 | 0 |
| Table 233 — Item Journal Batch | READ | 1 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 270 — Bank Account | READ | 3 | 0 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 277 — Bank Account Posting Group | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 36 — Sales Header | READ | 3 | 0 |
| Table 37 — Sales Line | READ | 3 | 0 |
| Table 38 — Purchase Header | READ | 3 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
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
| Table 750 — Standard General Journal | READ | 5 | 0 |
| Table 751 — Standard General Journal Line | READ | 9 | 0 |
| Table 77 — Report Selections | READ | 3 | 0 |
| Table 80 — Gen. Journal Template | READ | 20 | 0 |
| Table 81 — Gen. Journal Line | READ | 31 | 1 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 0 |
| Table 15 — G/L Account | RELATION | 2 | 0 |
| Table 18 — Customer | RELATION | 2 | 0 |
| Table 23 — Vendor | RELATION | 2 | 0 |
| Table 80 — Gen. Journal Template | RELATION | 1 | 0 |
| Table 269 — G/L Account Net Change | SOURCE | 1 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 1 | 0 |
| Table 1220 — Posting Exch. | VAR | 4 | 0 |
| Table 1222 — Posting Exch. Def | VAR | 2 | 0 |
| Table 1251 — Text-to-Account Mapping | VAR | 5 | 0 |
| Table 15 — G/L Account | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 2000000110 — Active Session | VAR | 3 | 0 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 2 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 210 — Job Journal Line | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 10 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 269 — G/L Account Net Change | VAR | 2 | 0 |
| Table 270 — Bank Account | VAR | 2 | 0 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 274 — Bank Acc. Reconciliation Line | VAR | 2 | 0 |
| Table 277 — Bank Account Posting Group | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 37 — Sales Line | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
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
| Table 750 — Standard General Journal | VAR | 8 | 0 |
| Table 751 — Standard General Journal Line | VAR | 5 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 4 | 0 |
| Table 81 — Gen. Journal Line | VAR | 34 | 0 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 2 | 0 |
| Table 99008535 — TempBlob | VAR | 6 | 0 |
| Table 232 — Gen. Journal Batch | WRITE | 1 | 0 |
| Table 269 — G/L Account Net Change | WRITE | 1 | 0 |
| Table 750 — Standard General Journal | WRITE | 2 | 0 |
| Table 751 — Standard General Journal Line | WRITE | 4 | 0 |
| Table 80 — Gen. Journal Template | WRITE | 1 | 0 |
| Table 81 — Gen. Journal Line | WRITE | 1 | 0 |
| Table 823 — Name/Value Buffer | WRITE | 2 | 0 |

## 6. Unresolved call targets

- `Page 39` → `Page 345`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Table 750.CopyGenJnlFromStdJnl | STANDARD_UNCHANGED | Codeunit 230.CalcBalance | MODIFIED_STANDARD |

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

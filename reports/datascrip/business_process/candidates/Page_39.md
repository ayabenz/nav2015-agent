# NAV Business Process: Page 39

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 39`
- Maximum call depth: `5`
- Procedures discovered: `52`
- CALL edges: `55`
- Procedures with condition analysis: `52`
- Table metadata loaded: `119`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 52 |
| Call edges | 55 |
| Tables referenced | 119 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 8 |
| Table usage INSERT | 7 |
| Table usage MODIFY | 12 |
| Table usage MODIFYALL | 6 |
| Table usage READ | 615 |
| Table usage REF | 27 |
| Table usage RELATION | 157 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 11 |
| Table usage VAR | 303 |
| Table usage WRITE | 33 |
| Source effect commit | 3 |
| Source effect error | 5 |
| Source effect exit | 16 |
| Source effect object_run | 4 |
| Source effect record_calculation | 5 |
| Source effect record_filter | 45 |
| Source effect record_lookup | 14 |
| Source effect record_validation | 11 |
| Source effect record_write | 6 |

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
  - Evidence: `Codeunit1202.txt:32` — `PostingExchDef.GET(PostExchDefCode);`
- **record_validation** — IF (FileName <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1202.txt:33` — `PostingExchDef.TESTFIELD("Reading/Writing XMLport");`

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
  - Evidence: `Codeunit228.txt:87` — `GenJnlLine.SETRANGE("Journal Template Name",GenJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:88` — `GenJnlLine.SETRANGE("Journal Batch Name",GenJnlLine."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:89` — `GenJnlTemplate.GET(GenJnlLine."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:90` — `GenJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:91` — `REPORT.RUN(GenJnlTemplate."Test Report ID",TRUE,FALSE,GenJnlLine);`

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
  - Evidence: `Codeunit230.txt:280` — `ShowTotalBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)");`
- **record_filter** — IF (GenJnlLine."Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:288` — `TempGenJnlLine.SETRANGE("Line No.",0,GenJnlLine."Line No.");`
- **record_calculation** — IF (GenJnlLine."Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:289` — `ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)");`
- **record_filter** — IF (GenJnlLine."Line No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:293` — `TempGenJnlLine.SETRANGE("Line No.",0,LastGenJnlLine."Line No.");`
- **record_calculation** — IF (GenJnlLine."Line No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:294` — `ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)");`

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
  - Evidence: `Codeunit230.txt:182` — `GenJnlBatch.GET(GenJnlLine.GETRANGEMAX("Journal Template Name"),CurrentJnlBatchName);`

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
  - Evidence: `Codeunit230.txt:197` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:201` — `GenJnlBatch.SETRANGE("Journal Template Name",GenJnlBatch."Journal Template Name");`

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
  - Evidence: `Codeunit230.txt:101` — `GenJnlLine.SETRANGE("Journal Batch Name",CurrentJnlBatchName);`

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
  - Evidence: `Codeunit230.txt:188` — `GenJnlLine.SETRANGE("Journal Batch Name",CurrentJnlBatchName);`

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
| Table 80 | INSERT | 1 |
| Table 80 | READ | 5 |
| Table 81 | READ | 1 |
| Table 80 | VALIDATE | 1 |
| Table 80 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:36` — `GenJnlTemplate.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:37` — `GenJnlTemplate.SETRANGE("Page ID",PageID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:38` — `GenJnlTemplate.SETRANGE(Recurring,RecurringJnl);`
- **record_filter** — IF (NOT RecurringJnl) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:40` — `GenJnlTemplate.SETRANGE(Type,PageTemplate);`
- **record_validation** — CASE (GenJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:58` — `GenJnlTemplate.VALIDATE(Type);`
- **record_write** — CASE (GenJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:59` — `GenJnlTemplate.INSERT;`
- **commit** — CASE (GenJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:60` — `COMMIT;`
- **record_lookup** — CASE (GenJnlTemplate.COUNT) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:63` — `GenJnlTemplate.FINDFIRST;`
- **object_run** — CASE (GenJnlTemplate.COUNT) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:65` — `JnlSelected := PAGE.RUNMODAL(0,GenJnlTemplate) = ACTION::LookupOK;`
- **record_filter** — IF (JnlSelected) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:69` — `GenJnlLine.SETRANGE("Journal Template Name",GenJnlTemplate.Name);`
- **object_run** — IF (JnlSelected) THEN → IF (OpenFromBatch) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:73` — `PAGE.RUN(GenJnlTemplate."Page ID",GenJnlLine);`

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
  - Evidence: `Page345.txt:55` — `GLAcc.SETCURRENTKEY("Reconciliation Account");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page345.txt:56` — `GLAcc.SETRANGE("Reconciliation Account",TRUE);`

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
  - Evidence: `Page511.txt:202` — `EXIT(CurrencyFactor);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page511.txt:204` — `EXIT(0);`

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
  - Evidence: `Report750.txt:182` — `EXIT(StdJournalCreated);`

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
  - Evidence: `Table1251.txt:71` — `TextToAccMapping.SETFILTER("Mapping Text",'%1','@' + RecordMatchMgt.Trim(GenJnlLine.Description));`
- **record_filter** — IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') THEN → IF (TextToAccMapping.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table1251.txt:75` — `TextToAccMapping.RESET;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table1251.txt:97` — `PAGE.RUN(PAGE::"Text-to-Account Mapping",Rec);`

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
  - Evidence: `Table750.txt:57` — `StdGenJnlLine.SETRANGE("Journal Template Name",StdGenJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table750.txt:58` — `StdGenJnlLine.SETRANGE("Standard Journal Code",StdGenJnl.Code);`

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
  - Evidence: `Codeunit1251.txt:74` — `EXIT(DELCHR(DELCHR(InputString,'<'),'>'));`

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
| Table 232 | INSERT | 1 |
| Table 232 | READ | 3 |
| Table 232 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:163` — `GenJnlBatch.SETRANGE("Journal Template Name",CurrentJnlTemplateName);`
- **record_write** — IF (NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) THEN → IF (NOT GenJnlBatch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:171` — `GenJnlBatch.INSERT(TRUE);`
- **commit** — IF (NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) THEN → IF (NOT GenJnlBatch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:172` — `COMMIT;`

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
  - Evidence: `Codeunit419.txt:69` — `ERROR(SingleFilterErr);`
- **exit** — IF (UploadResult) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:79` — `EXIT(Name);`
- **error** — IF (ErrorMessage <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:83` — `ERROR(ErrorMessage);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:85` — `EXIT('');`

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
  - Evidence: `Page345.txt:107` — `GLAcc.CALCFIELDS("Balance at Date");`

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
  - Evidence: `Page345.txt:77` — `EXIT;`
- **exit** — CASE (AccType) = GenJnlLine."Account Type"::"G/L Account" → IF (NOT GET(AccNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page345.txt:81` — `EXIT;`
- **record_lookup** — CASE (AccType) = GenJnlLine."Account Type"::"Bank Account" → IF (AccNo <> BankAcc."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page345.txt:85` — `BankAcc.GET(AccNo);`
- **record_validation** — CASE (AccType) = GenJnlLine."Account Type"::"Bank Account" → IF (AccNo <> BankAcc."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page345.txt:86` — `BankAcc.TESTFIELD("Bank Acc. Posting Group");`
- **record_lookup** — CASE (AccType) = GenJnlLine."Account Type"::"Bank Account" → IF (AccNo <> BankAcc."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page345.txt:87` — `BankAccPostingGr.GET(BankAcc."Bank Acc. Posting Group");`
- **record_validation** — CASE (AccType) = GenJnlLine."Account Type"::"Bank Account" → IF (AccNo <> BankAcc."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page345.txt:88` — `BankAccPostingGr.TESTFIELD("G/L Bank Account No.");`
- **record_lookup** — CASE (AccType) = GenJnlLine."Account Type"::"Bank Account" → IF (NOT GET(AccNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page345.txt:92` — `GLAcc.GET(AccNo);`
- **exit** — CASE (AccType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page345.txt:97` — `EXIT;`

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
| Table 81 | INSERT | 1 |
| Table 81 | VALIDATE | 5 |
| Table 81 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table750.txt:104` — `GenJnlLine.VALIDATE("Currency Code");`
- **record_validation** — IF (GenJnlLine."VAT Prod. Posting Group" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table750.txt:107` — `GenJnlLine.VALIDATE("VAT Prod. Posting Group");`
- **record_validation** — IF ((GenJnlLine."VAT %" <> 0) AND GenJnlBatch."Allow VAT Difference") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table750.txt:109` — `GenJnlLine.VALIDATE("VAT Amount",StdGenJnlLine."VAT Amount");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table750.txt:110` — `GenJnlLine.VALIDATE("Bal. VAT Prod. Posting Group");`
- **record_validation** — IF (GenJnlBatch."Allow VAT Difference") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table750.txt:113` — `GenJnlLine.VALIDATE("Bal. VAT Amount",StdGenJnlLine."Bal. VAT Amount");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table750.txt:114` — `GenJnlLine.INSERT(TRUE);`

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
  - Evidence: `Table750.txt:71` — `GenJnlLine.SETRANGE("Journal Template Name",StdGenJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table750.txt:72` — `GenJnlLine.SETRANGE("Journal Batch Name",JnlBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table750.txt:74` — `LastGenJnlLine.SETRANGE("Journal Template Name",StdGenJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table750.txt:75` — `LastGenJnlLine.SETRANGE("Journal Batch Name",JnlBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table750.txt:79` — `GenJnlBatch.SETRANGE("Journal Template Name",StdGenJnl."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table750.txt:80` — `GenJnlBatch.SETRANGE(Name,JnlBatchName);`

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

### Codeunit 1202.CreatePostExch

- Depth: 3
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL → Codeunit 1202.ImportPayrollDataToGL → Codeunit 1202.CreatePostExch
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 1202.ImportCSV

- Depth: 3
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL → Codeunit 1202.ImportPayrollDataToGL → Codeunit 1202.ImportCSV
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1220 | READ | 1 |
| Table 1222 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1202.txt:64` — `PostExch.SETRANGE("Entry No.",PostExch."Entry No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1202.txt:66` — `PostingExchDef.GET(PostExch."Posting Exch. Def Code");`

---

### Codeunit 1202.MapDataToGenJournalLine

- Depth: 3
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL → Codeunit 1202.ImportPayrollDataToGL → Codeunit 1202.MapDataToGenJournalLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 1202.PrepareGenJournalLine

- Depth: 3
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL → Codeunit 1202.ImportPayrollDataToGL → Codeunit 1202.PrepareGenJournalLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1202.txt:88` — `GenJournalLine.SETRANGE("Journal Template Name",GenJournalLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1202.txt:89` — `GenJournalLine.SETRANGE("Journal Batch Name",GenJournalLine."Journal Batch Name");`

---

### Codeunit 419.ValidateFileExtension

- Depth: 3
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL → Codeunit 419.BLOBImportWithFilter → Codeunit 419.ValidateFileExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (STRPOS(ValidExtensions,AllFilesFilterTxt) <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:665` — `EXIT;`
- **error** — IF (STRPOS(LowerValidExts,FileExt) = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:671` — `ERROR(STRSUBSTNO(UnsupportedFileExtErr,FileExt,LowerValidExts));`

---

### Table 232.SetupNewBatch

- Depth: 3
- Call path: Page 39 → Codeunit 230.OpenJnl → Codeunit 230.CheckTemplateName → Table 232.SetupNewBatch
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 80 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table232.txt:141` — `GenJnlTemplate.GET("Journal Template Name");`

---

### Table 81.SetUpNewLine

- Depth: 3
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.CopyGenJnlFromStdJnl → Table 81.SetUpNewLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 1 |
| Table 80 | READ | 1 |
| Table 81 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table81.txt:2385` — `GenJnlTemplate.GET("Journal Template Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table81.txt:2386` — `GenJnlBatch.GET("Journal Template Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table81.txt:2387` — `GenJnlLine.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table81.txt:2388` — `GenJnlLine.SETRANGE("Journal Batch Name","Journal Batch Name");`

---

### Table 81.UpdateLineBalance

- Depth: 3
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.CopyGenJnlFromStdJnl → Table 81.UpdateLineBalance
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 1201.ProcessAllLinesColumnMapping

- Depth: 4
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL → Codeunit 1202.ImportPayrollDataToGL → Codeunit 1202.MapDataToGenJournalLine → Codeunit 1201.ProcessAllLinesColumnMapping
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1227 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:85` — `PostExchLineDef.SETRANGE("Posting Exch. Def Code",PostingExch."Posting Exch. Def Code");`

---

### Codeunit 396.TryGetNextNo

- Depth: 4
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.CopyGenJnlFromStdJnl → Table 81.SetUpNewLine → Codeunit 396.TryGetNextNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NoSeriesMgt.RUN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:319` — `EXIT(NoSeriesMgt.GetNextNo2);`

---

### Codeunit 419.GetExtension

- Depth: 4
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL → Codeunit 419.BLOBImportWithFilter → Codeunit 419.ValidateFileExtension → Codeunit 419.GetExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:546` — `EXIT(FileExtension);`

---

### Codeunit 419.GetFileName

- Depth: 4
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL → Codeunit 419.BLOBImportWithFilter → Codeunit 419.ValidateFileExtension → Codeunit 419.GetFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:419` — `EXIT(PathHelper.GetFileName(FilePath));`

---

### Table 1220.InsertRec

- Depth: 4
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL → Codeunit 1202.ImportPayrollDataToGL → Codeunit 1202.CreatePostExch → Table 1220.InsertRec
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1227 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table1220.txt:54` — `PostingExchLineDef.SETRANGE("Posting Exch. Def Code",PostExchDefCode);`

---

### Table 221.UpdateAllocations

- Depth: 4
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.CopyGenJnlFromStdJnl → Table 81.UpdateLineBalance → Table 221.UpdateAllocations
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 221 | MODIFY | 1 |
| Table 221 | READ | 8 |
| Table 81 | READ | 1 |
| Table 221 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ("Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table221.txt:232` — `GenJnlLine.GET("Journal Template Name","Journal Batch Name","Journal Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table221.txt:236` — `GenJnlAlloc.SETRANGE("Journal Template Name",GenJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table221.txt:237` — `GenJnlAlloc.SETRANGE("Journal Batch Name",GenJnlLine."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table221.txt:238` — `GenJnlAlloc.SETRANGE("Journal Line No.",GenJnlLine."Line No.");`
- **record_filter** — IF (GenJnlAlloc."Allocation Quantity" = 0) ELSE → IF (TotalQty = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table221.txt:258` — `GenJnlAlloc2.SETFILTER("Allocation Quantity",'<>0');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table221.txt:273` — `GenJnlAlloc.MODIFY;`

---

### Table 81.EmptyLine

- Depth: 4
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.CopyGenJnlFromStdJnl → Table 81.SetUpNewLine → Table 81.EmptyLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table81.txt:2350-2352` — `EXIT(
        ("Account No." = '') AND (Amount = 0) AND
        (("Bal. Account No." = '') OR NOT "System-Created Entry"));`

---

### Table 81.UpdateSalesPurchLCY

- Depth: 4
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.CopyGenJnlFromStdJnl → Table 81.UpdateLineBalance → Table 81.UpdateSalesPurchLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 1201.ProcessColumnMapping

- Depth: 5
- Call path: Page 39 → Codeunit 1202.SelectAndImportPayrollDataToGL → Codeunit 1202.ImportPayrollDataToGL → Codeunit 1202.MapDataToGenJournalLine → Codeunit 1201.ProcessAllLinesColumnMapping → Codeunit 1201.ProcessColumnMapping
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1221 | READ | 10 |
| Table 1224 | READ | 1 |
| Table 1225 | READ | 5 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:36` — `PostExchMapping.GET(PostExch."Posting Exch. Def Code",PostExchLineDef.Code,RecRefTemplate.NUMBER);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:38` — `PostExchFieldMapping.SETRANGE("Posting Exch. Def Code",PostExch."Posting Exch. Def Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:39` — `PostExchFieldMapping.SETRANGE("Posting Exch. Line Def Code",PostExchLineDef.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:40` — `PostExchFieldMapping.SETRANGE("Table ID",RecRefTemplate.NUMBER);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:42` — `PostExchField.SETRANGE("Posting Exch. No.",PostExch."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:43` — `PostExchField.SETRANGE("Posting Exch. Line Def Code",PostExchLineDef.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:45` — `PostExchFieldGroupByLineNo.SETRANGE("Posting Exch. No.",PostExch."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:46` — `PostExchFieldGroupByLineNo.SETRANGE("Posting Exch. Line Def Code",PostExchLineDef.Code);`
- **exit** — IF (NOT PostExchFieldGroupByLineNo.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:49` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:61` — `PostExchFieldMapping.FINDSET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:62-63` — `REPEAT
            PostExchField.SETRANGE("Line No.",CurrLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:64` — `PostExchField.SETRANGE("Column No.",PostExchFieldMapping."Column No.");`
- **error** — IF (PostExchField.FINDSET) ELSE → IF (NOT PostExchFieldMapping.Optional) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:72-74` — `ERROR(
                  MissingValueErr,PostExch."File Name",GetType(PostExch."Posting Exch. Def Code"),
                  PostExch."Posting Exch. Def Code",CurrLineNo,PostExchFieldMapping."Column No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1201.txt:76` — `RecRef.INSERT;`

---

### Codeunit 396.GetNextNo1

- Depth: 5
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.CopyGenJnlFromStdJnl → Table 81.SetUpNewLine → Codeunit 396.TryGetNextNo → Codeunit 396.GetNextNo1
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo2

- Depth: 5
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.CopyGenJnlFromStdJnl → Table 81.SetUpNewLine → Codeunit 396.TryGetNextNo → Codeunit 396.GetNextNo2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:330` — `EXIT(TryNo);`

---

### Table 221.CheckVAT

- Depth: 5
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.CopyGenJnlFromStdJnl → Table 81.UpdateLineBalance → Table 221.UpdateAllocations → Table 221.CheckVAT
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (("Gen. Posting Type" <> 0) AND (GenJnlLine."Gen. Posting Type" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table221.txt:357-359` — `ERROR(
          Text000,
          GenJnlLine.FIELDCAPTION("Gen. Posting Type"));`

---

### Table 221.UpdateJnlBalance

- Depth: 5
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.CopyGenJnlFromStdJnl → Table 81.UpdateLineBalance → Table 221.UpdateAllocations → Table 221.UpdateJnlBalance
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | MODIFY | 1 |
| Table 81 | READ | 1 |
| Table 81 | WRITE | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table221.txt:346` — `GenJnlLine.CALCFIELDS("Allocated Amt. (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table221.txt:351` — `GenJnlLine.MODIFY;`

---

### Table 221.UpdateVAT

- Depth: 5
- Call path: Page 39 → Table 750.CreateGenJnlFromStdJnl → Table 750.CopyGenJnlFromStdJnl → Table 81.UpdateLineBalance → Table 221.UpdateAllocations → Table 221.UpdateVAT
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | VALIDATE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table221.txt:382` — `GenJnlLine2.VALIDATE("VAT Prod. Posting Group");`

---

## 4. Condition-to-data lineage

### Codeunit 1202.SelectAndImportPayrollDataToGL

IF condition: FileName <> ''
- Source: Codeunit1202.txt:31
- Assignment provenance: path_specific; symbolic only, not evaluated
    - FileName := FileMgt.BLOBImportWithFilter(TempBlob,ImportPayrollTransCap,'',FileFilterTxt,FileFilterExtensionTxt) (source line 30)
      - Upstream TempBlob has no tracked assignment on this path
      - Upstream ImportPayrollTransCap has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.CalcBalance

IF condition: ShowTotalBalance
- Source: Codeunit230.txt:281
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ShowTotalBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 280)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Line No." = 0
- Source: Codeunit230.txt:283
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Line No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True
    - Unresolved incoming values: GenJnlLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Line No." <> 0
- Source: Codeunit230.txt:287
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
- Source: Codeunit230.txt:290
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = True -> IF (GenJnlLine."Line No." <> 0) = True
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 289)
  - Incoming path 2: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = False -> IF (GenJnlLine."Line No." <> 0) = True
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 289)
  - Incoming path 3: IF (ShowTotalBalance) = False -> IF (GenJnlLine."Line No." <> 0) = True
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 289)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowBalance
- Source: Codeunit230.txt:295
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = True -> IF (GenJnlLine."Line No." <> 0) = False
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 294)
  - Incoming path 2: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = False -> IF (GenJnlLine."Line No." <> 0) = False
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 294)
  - Incoming path 3: IF (ShowTotalBalance) = False -> IF (GenJnlLine."Line No." <> 0) = False
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 294)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGenJnlLine.NEXT = 0
- Source: Codeunit230.txt:299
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
- Source: Codeunit230.txt:218
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Account Type", LastGenJnlLine."Account Type", GenJnlLine."Account No.", LastGenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Account No." <> ''
- Source: Codeunit230.txt:222
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlLine."Account Type"
- Source: Codeunit230.txt:223
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(GenJnlLine."Account No.")
- Source: Codeunit230.txt:225
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account")
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(GenJnlLine."Account No.")
- Source: Codeunit230.txt:228
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer)
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(GenJnlLine."Account No.")
- Source: Codeunit230.txt:231
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor)
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc.GET(GenJnlLine."Account No.")
- Source: Codeunit230.txt:234
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"Bank Account")
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FA.GET(GenJnlLine."Account No.")
- Source: Codeunit230.txt:237
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"Fixed Asset")
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IC.GET(GenJnlLine."Account No.")
- Source: Codeunit230.txt:240
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"IC Partner")
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal. Account No." <> LastGenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:245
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
- Source: Codeunit230.txt:249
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
- Source: Codeunit230.txt:250
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(GenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:252
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::"G/L Account")
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(GenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:255
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::Customer)
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(GenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:258
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::Vendor)
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc.GET(GenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:261
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::"Bank Account")
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FA.GET(GenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:264
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::"Fixed Asset")
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IC.GET(GenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:267
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::"IC Partner")
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.LookupName

IF condition: PAGE.RUNMODAL(0,GenJnlBatch) = ACTION::LookupOK
- Source: Codeunit230.txt:203
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlBatch, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.SetName

IF condition: GenJnlLine.FIND('-')
- Source: Codeunit230.txt:190
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.TemplateSelection

IF condition: NOT RecurringJnl
- Source: Codeunit230.txt:39
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecurringJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlTemplate.COUNT
- Source: Codeunit230.txt:42
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RecurringJnl
- Source: Codeunit230.txt:48
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RecurringJnl) = False -> CASE GenJnlTemplate.COUNT IN (0)
    - Unresolved incoming values: RecurringJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PageTemplate = PageTemplate::Assets
- Source: Codeunit230.txt:50
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RecurringJnl) = False -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True
    - Unresolved incoming values: PageTemplate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JnlSelected
- Source: Codeunit230.txt:67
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
- Source: Codeunit230.txt:71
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
- Source: Page345.txt:57
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine.FIND('-')
- Source: Page345.txt:62
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLAcc.FIND('-')) = True
  - Incoming path 2: IF (GLAcc.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Page345.txt:71
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLAcc.FIND('-')) = True -> IF (GenJnlLine.FIND('-')) = True
  - Incoming path 2: IF (GLAcc.FIND('-')) = False -> IF (GenJnlLine.FIND('-')) = True
  - Incoming path 3: IF (GLAcc.FIND('-')) = True -> IF (GenJnlLine.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 511.GetParameter

IF condition: UseExchRate OR NOT FAUsed
- Source: Page511.txt:201
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseExchRate, FAUsed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 750.GetStdGeneralJournal

IF condition: StdJournalCreated
- Source: Report750.txt:179
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StdJournalCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1251.InsertRec

IF condition: RecordMatchMgt.Trim(GenJnlLine.Description) <> ''
- Source: Table1251.txt:70
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Description [Field 8, Text150]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.Description
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TextToAccMapping.FINDFIRST
- Source: Table1251.txt:72
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True
    - Unresolved incoming values: TextToAccMapping.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TextToAccMapping.FINDLAST
- Source: Table1251.txt:76
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True -> IF (TextToAccMapping.FINDFIRST) = False
    - Unresolved incoming values: TextToAccMapping.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Source Type" <> "Bal. Source Type"::"G/L Account"
- Source: Table1251.txt:83
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True -> IF (TextToAccMapping.FINDFIRST) = False -> IF (TextToAccMapping.FINDLAST) = True
  - Incoming path 2: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True -> IF (TextToAccMapping.FINDFIRST) = False -> IF (TextToAccMapping.FINDLAST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Mapping Text" <> ''
- Source: Table1251.txt:90
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True -> IF (TextToAccMapping.FINDFIRST) = False -> IF (TextToAccMapping.FINDLAST) = True -> IF ("Bal. Source Type" <> "Bal. Source Type"::"G/L Account") = True
  - Incoming path 2: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True -> IF (TextToAccMapping.FINDFIRST) = False -> IF (TextToAccMapping.FINDLAST) = False -> IF ("Bal. Source Type" <> "Bal. Source Type"::"G/L Account") = True
  - Incoming path 3: IF (RecordMatchMgt.Trim(GenJnlLine.Description) <> '') = True -> IF (TextToAccMapping.FINDFIRST) = False -> IF (TextToAccMapping.FINDLAST) = True -> IF ("Bal. Source Type" <> "Bal. Source Type"::"G/L Account") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 750.CreateGenJnlFromStdJnl

IF condition: StdGenJnlLine.FIND('-')
- Source: Table750.txt:60
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.CheckTemplateName

IF condition: NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)
- Source: Codeunit230.txt:164
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentJnlTemplateName, CurrentJnlBatchName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GenJnlBatch.FINDFIRST
- Source: Codeunit230.txt:165
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) = True
    - Unresolved incoming values: GenJnlBatch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.BLOBImportWithFilter

IF condition: (FileFilter = '') XOR (ExtFilter = '')
- Source: Codeunit419.txt:68
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FileFilter, ExtFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UploadResult
- Source: Codeunit419.txt:74
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FileFilter = '') XOR (ExtFilter = '')) = True
    - UploadResult := UPLOADINTOSTREAM(DialogCaption,'',FileFilter,Name,NVInStream) (source line 73)
      - Upstream DialogCaption has no tracked assignment on this path
      - Upstream FileFilter has no tracked assignment on this path
  - Incoming path 2: IF ((FileFilter = '') XOR (ExtFilter = '')) = False
    - UploadResult := UPLOADINTOSTREAM(DialogCaption,'',FileFilter,Name,NVInStream) (source line 73)
      - Upstream DialogCaption has no tracked assignment on this path
      - Upstream FileFilter has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UploadResult
- Source: Codeunit419.txt:76
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FileFilter = '') XOR (ExtFilter = '')) = True -> IF (UploadResult) = True
    - Unresolved incoming values: UploadResult
  - Incoming path 2: IF ((FileFilter = '') XOR (ExtFilter = '')) = False -> IF (UploadResult) = True
    - Unresolved incoming values: UploadResult
  - Incoming path 3: IF ((FileFilter = '') XOR (ExtFilter = '')) = True -> IF (UploadResult) = False
    - UploadResult := UPLOADINTOSTREAM(DialogCaption,'',FileFilter,Name,NVInStream) (source line 73)
      - Upstream DialogCaption has no tracked assignment on this path
      - Upstream FileFilter has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ErrorMessage <> ''
- Source: Codeunit419.txt:82
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FileFilter = '') XOR (ExtFilter = '')) = True -> IF (UploadResult) = True -> IF (UploadResult) = True
    - ErrorMessage := GETLASTERRORTEXT (source line 81)
      - Upstream GETLASTERRORTEXT has no tracked assignment on this path
  - Incoming path 2: IF ((FileFilter = '') XOR (ExtFilter = '')) = False -> IF (UploadResult) = True -> IF (UploadResult) = True
    - ErrorMessage := GETLASTERRORTEXT (source line 81)
      - Upstream GETLASTERRORTEXT has no tracked assignment on this path
  - Incoming path 3: IF ((FileFilter = '') XOR (ExtFilter = '')) = True -> IF (UploadResult) = False -> IF (UploadResult) = True
    - ErrorMessage := GETLASTERRORTEXT (source line 81)
      - Upstream GETLASTERRORTEXT has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 345.SaveNetChange

IF condition: AccNo = ''
- Source: Page345.txt:76
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccType
- Source: Page345.txt:78
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GET(AccNo)
- Source: Page345.txt:80
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccNo = '') = False -> CASE AccType IN (GenJnlLine."Account Type"::"G/L Account")
    - Unresolved incoming values: AccNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccNo <> BankAcc."No."
- Source: Page345.txt:84
- Table field references:
  - BankAcc -> Table 270 (Bank Account).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccNo = '') = False -> CASE AccType IN (GenJnlLine."Account Type"::"Bank Account")
    - Unresolved incoming values: AccNo, BankAcc."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GET(AccNo)
- Source: Page345.txt:91
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AccNo = '') = False -> CASE AccType IN (GenJnlLine."Account Type"::"Bank Account") -> IF (AccNo <> BankAcc."No.") = True
    - AccNo := BankAccPostingGr."G/L Bank Account No." (source line 90)
      - Upstream BankAccPostingGr."G/L Bank Account No." has no tracked assignment on this path
  - Incoming path 2: IF (AccNo = '') = False -> CASE AccType IN (GenJnlLine."Account Type"::"Bank Account") -> IF (AccNo <> BankAcc."No.") = False
    - AccNo := BankAccPostingGr."G/L Bank Account No." (source line 90)
      - Upstream BankAccPostingGr."G/L Bank Account No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1251.SetBalSourceType

CASE condition: GenJournalLine."Account Type"
- Source: Table1251.txt:176
- Table field references:
  - GenJournalLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 750.CopyGenJnlFromStdJnl

IF condition: LastGenJnlLine."Line No." <> 0
- Source: Table750.txt:97
- Table field references:
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Line No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastGenJnlLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."VAT Prod. Posting Group" <> ''
- Source: Table750.txt:106
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).VAT Prod. Posting Group [Field 91, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastGenJnlLine."Line No." <> 0) = True
    - Unresolved incoming values: GenJnlLine."VAT Prod. Posting Group"
  - Incoming path 2: IF (LastGenJnlLine."Line No." <> 0) = False
    - Unresolved incoming values: GenJnlLine."VAT Prod. Posting Group"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."VAT %" <> 0) AND GenJnlBatch."Allow VAT Difference"
- Source: Table750.txt:108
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
- Source: Table750.txt:112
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
- Source: Table750.txt:77
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastGenJnlLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlBatch.FINDFIRST
- Source: Table750.txt:82
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastGenJnlLine.FINDLAST) = True
    - Unresolved incoming values: GenJnlBatch.FINDFIRST
  - Incoming path 2: IF (LastGenJnlLine.FINDLAST) = False
    - Unresolved incoming values: GenJnlBatch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 750.UpdateWindow

IF condition: CURRENTDATETIME - WindowUpdateDateTime >= 300
- Source: Table750.txt:130
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CURRENTDATETIME, WindowUpdateDateTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1202.PrepareGenJournalLine

IF condition: GenJournalLine.FINDLAST
- Source: Codeunit1202.txt:90
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJournalLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.ValidateFileExtension

IF condition: STRPOS(ValidExtensions,AllFilesFilterTxt) <> 0
- Source: Codeunit419.txt:664
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValidExtensions, AllFilesFilterTxt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(LowerValidExts,FileExt) = 0
- Source: Codeunit419.txt:670
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRPOS(ValidExtensions,AllFilesFilterTxt) <> 0) = True
    - LowerValidExts := LOWERCASE(ValidExtensions) (source line 668)
      - Upstream ValidExtensions has no tracked assignment on this path
    - Unresolved incoming values: FileExt
  - Incoming path 2: IF (STRPOS(ValidExtensions,AllFilesFilterTxt) <> 0) = False
    - LowerValidExts := LOWERCASE(ValidExtensions) (source line 668)
      - Upstream ValidExtensions has no tracked assignment on this path
    - Unresolved incoming values: FileExt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 81.SetUpNewLine

IF condition: GenJnlLine.FINDFIRST
- Source: Table81.txt:2389
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BottomLine AND            (Balance - LastGenJnlLine."Balance (LCY)" = 0) AND            NOT LastGenJnlLine.EmptyLine
- Source: Table81.txt:2393
- Table field references:
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Balance (LCY) [Field 17, Decimal]
  - LastGenJnlLine.EmptyLine: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDFIRST) = True
    - Unresolved incoming values: BottomLine, Balance, LastGenJnlLine."Balance (LCY)", LastGenJnlLine.EmptyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlBatch."No. Series" <> ''
- Source: Table81.txt:2401
- Table field references:
  - GenJnlBatch -> Table 232 (Gen. Journal Batch).No. Series [Field 7, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDFIRST) = False
    - Unresolved incoming values: GenJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate.Recurring
- Source: Table81.txt:2406
- Table field references:
  - GenJnlTemplate -> Table 80 (Gen. Journal Template).Recurring [Field 12, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDFIRST) = True -> IF (BottomLine AND            (Balance - LastGenJnlLine."Balance (LCY)" = 0) AND            NOT LastGen…) = True
    - Unresolved incoming values: GenJnlTemplate.Recurring
  - Incoming path 2: IF (GenJnlLine.FINDFIRST) = True -> IF (BottomLine AND            (Balance - LastGenJnlLine."Balance (LCY)" = 0) AND            NOT LastGen…) = False
    - Unresolved incoming values: GenJnlTemplate.Recurring
  - Incoming path 3: IF (GenJnlLine.FINDFIRST) = False -> IF (GenJnlBatch."No. Series" <> '') = True
    - Unresolved incoming values: GenJnlTemplate.Recurring
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor,"Account Type"::"Fixed Asset"]) AND          ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor,"Bal. Account Type"::"Fixed Asset"])
- Source: Table81.txt:2414
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDFIRST) = True -> IF (BottomLine AND            (Balance - LastGenJnlLine."Balance (LCY)" = 0) AND            NOT LastGen…) = True -> IF (GenJnlTemplate.Recurring) = True
  - Incoming path 2: IF (GenJnlLine.FINDFIRST) = True -> IF (BottomLine AND            (Balance - LastGenJnlLine."Balance (LCY)" = 0) AND            NOT LastGen…) = False -> IF (GenJnlTemplate.Recurring) = True
  - Incoming path 3: IF (GenJnlLine.FINDFIRST) = False -> IF (GenJnlBatch."No. Series" <> '') = True -> IF (GenJnlTemplate.Recurring) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 81.UpdateLineBalance

IF condition: ((Amount > 0) AND (NOT Correction)) OR          ((Amount < 0) AND Correction)
- Source: Table81.txt:2357
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amount, Correction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: Table81.txt:2366
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((Amount > 0) AND (NOT Correction)) OR          ((Amount < 0) AND Correction)) = True
  - Incoming path 2: IF (((Amount > 0) AND (NOT Correction)) OR          ((Amount < 0) AND Correction)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Table81.txt:2368
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1201.ProcessAllLinesColumnMapping

IF condition: PostExchLineDef.FINDSET
- Source: Codeunit1201.txt:86
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostExchLineDef.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.TryGetNextNo

IF condition: NoSeriesMgt.RUN
- Source: Codeunit396.txt:318
- Table field references:
  - NoSeriesMgt.RUN: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesMgt.RUN
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.GetExtension

IF condition: FileExtension <> ''
- Source: Codeunit419.txt:543
- Assignment provenance: path_specific; symbolic only, not evaluated
    - FileExtension := PathHelper.GetExtension(Name) (source line 541)
      - Upstream Name has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1220.InsertRec

IF condition: PostingExchLineDef.FINDFIRST
- Source: Table1220.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingExchLineDef.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 221.UpdateAllocations

IF condition: "Line No." <> 0
- Source: Table221.txt:228
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromAllocations
- Source: Table221.txt:239
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Line No." <> 0) = True
    - Unresolved incoming values: FromAllocations
  - Incoming path 2: IF ("Line No." <> 0) = False
    - Unresolved incoming values: FromAllocations
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GenJnlAlloc.ISEMPTY
- Source: Table221.txt:242
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Line No." <> 0) = True -> IF (FromAllocations) = False
    - Unresolved incoming values: GenJnlAlloc.ISEMPTY
  - Incoming path 2: IF ("Line No." <> 0) = False -> IF (FromAllocations) = False
    - Unresolved incoming values: GenJnlAlloc.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlAlloc.FINDSET
- Source: Table221.txt:246
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Line No." <> 0) = True -> IF (FromAllocations) = True
    - Unresolved incoming values: GenJnlAlloc.FINDSET
  - Incoming path 2: IF ("Line No." <> 0) = False -> IF (FromAllocations) = True
    - Unresolved incoming values: GenJnlAlloc.FINDSET
  - Incoming path 3: IF ("Line No." <> 0) = True -> IF (FromAllocations) = False -> IF (NOT GenJnlAlloc.ISEMPTY) = True
    - Unresolved incoming values: GenJnlAlloc.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlAlloc."Allocation Quantity" = 0
- Source: Table221.txt:251
- Table field references:
  - GenJnlAlloc -> Table 221 (Gen. Jnl. Allocation).Allocation Quantity [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Line No." <> 0) = True -> IF (FromAllocations) = True -> IF (GenJnlAlloc.FINDSET) = True
    - Unresolved incoming values: GenJnlAlloc."Allocation Quantity"
  - Incoming path 2: IF ("Line No." <> 0) = False -> IF (FromAllocations) = True -> IF (GenJnlAlloc.FINDSET) = True
    - Unresolved incoming values: GenJnlAlloc."Allocation Quantity"
  - Incoming path 3: IF ("Line No." <> 0) = True -> IF (FromAllocations) = False -> IF (NOT GenJnlAlloc.ISEMPTY) = True -> IF (GenJnlAlloc.FINDSET) = True
    - Unresolved incoming values: GenJnlAlloc."Allocation Quantity"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQty = 0
- Source: Table221.txt:256
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Line No." <> 0) = True -> IF (FromAllocations) = True -> IF (GenJnlAlloc.FINDSET) = True -> IF (GenJnlAlloc."Allocation Quantity" = 0) = False
    - Unresolved incoming values: TotalQty
  - Incoming path 2: IF ("Line No." <> 0) = False -> IF (FromAllocations) = True -> IF (GenJnlAlloc.FINDSET) = True -> IF (GenJnlAlloc."Allocation Quantity" = 0) = False
    - Unresolved incoming values: TotalQty
  - Incoming path 3: IF ("Line No." <> 0) = True -> IF (FromAllocations) = False -> IF (NOT GenJnlAlloc.ISEMPTY) = True -> IF (GenJnlAlloc.FINDSET) = True -> IF (GenJnlAlloc."Allocation Quantity" = 0) = False
    - Unresolved incoming values: TotalQty
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQty = 0
- Source: Table221.txt:262
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Line No." <> 0) = True -> IF (FromAllocations) = True -> IF (GenJnlAlloc.FINDSET) = True -> IF (GenJnlAlloc."Allocation Quantity" = 0) = False -> IF (TotalQty = 0) = True
    - Unresolved incoming values: TotalQty
  - Incoming path 2: IF ("Line No." <> 0) = False -> IF (FromAllocations) = True -> IF (GenJnlAlloc.FINDSET) = True -> IF (GenJnlAlloc."Allocation Quantity" = 0) = False -> IF (TotalQty = 0) = True
    - Unresolved incoming values: TotalQty
  - Incoming path 3: IF ("Line No." <> 0) = True -> IF (FromAllocations) = False -> IF (NOT GenJnlAlloc.ISEMPTY) = True -> IF (GenJnlAlloc.FINDSET) = True -> IF (GenJnlAlloc."Allocation Quantity" = 0) = False -> IF (TotalQty = 0) = True
    - Unresolved incoming values: TotalQty
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateGenJnlLine
- Source: Table221.txt:277
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Line No." <> 0) = True -> IF (FromAllocations) = True -> IF (GenJnlAlloc.FINDSET) = True -> IF (GenJnlAlloc."Allocation Quantity" = 0) = True
    - Unresolved incoming values: UpdateGenJnlLine
  - Incoming path 2: IF ("Line No." <> 0) = False -> IF (FromAllocations) = True -> IF (GenJnlAlloc.FINDSET) = True -> IF (GenJnlAlloc."Allocation Quantity" = 0) = True
    - Unresolved incoming values: UpdateGenJnlLine
  - Incoming path 3: IF ("Line No." <> 0) = True -> IF (FromAllocations) = False -> IF (NOT GenJnlAlloc.ISEMPTY) = True -> IF (GenJnlAlloc.FINDSET) = True -> IF (GenJnlAlloc."Allocation Quantity" = 0) = True
    - Unresolved incoming values: UpdateGenJnlLine
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromAllocations
- Source: Table221.txt:280
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Line No." <> 0) = True -> IF (FromAllocations) = True -> IF (GenJnlAlloc.FINDSET) = True -> IF (GenJnlAlloc."Allocation Quantity" = 0) = True -> IF (UpdateGenJnlLine) = True
    - Unresolved incoming values: FromAllocations
  - Incoming path 2: IF ("Line No." <> 0) = False -> IF (FromAllocations) = True -> IF (GenJnlAlloc.FINDSET) = True -> IF (GenJnlAlloc."Allocation Quantity" = 0) = True -> IF (UpdateGenJnlLine) = True
    - Unresolved incoming values: FromAllocations
  - Incoming path 3: IF ("Line No." <> 0) = True -> IF (FromAllocations) = False -> IF (NOT GenJnlAlloc.ISEMPTY) = True -> IF (GenJnlAlloc.FINDSET) = True -> IF (GenJnlAlloc."Allocation Quantity" = 0) = True -> IF (UpdateGenJnlLine) = True
    - Unresolved incoming values: FromAllocations
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 81.UpdateSalesPurchLCY

IF condition: (NOT "System-Created Entry") AND ("Document Type" IN ["Document Type"::Invoice,"Document Type"::"Credit Memo"])
- Source: Table81.txt:2911
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) AND ("Bal. Account No." <> '')
- Source: Table81.txt:2912
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((NOT "System-Created Entry") AND ("Document Type" IN ["Document Type"::Invoice,"Document Type"::"Cr…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) AND ("Account No." <> '')
- Source: Table81.txt:2914
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((NOT "System-Created Entry") AND ("Document Type" IN ["Document Type"::Invoice,"Document Type"::"Cr…) = True -> IF (("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) AND ("Bal. Account No." <> '')) = True
  - Incoming path 2: IF ((NOT "System-Created Entry") AND ("Document Type" IN ["Document Type"::Invoice,"Document Type"::"Cr…) = True -> IF (("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) AND ("Bal. Account No." <> '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1201.ProcessColumnMapping

IF condition: NOT PostExchFieldGroupByLineNo.FINDSET
- Source: Codeunit1201.txt:48
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostExchFieldGroupByLineNo.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PostExchMapping."Posting Exch. No. Field ID" <> 0) AND (PostExchMapping."Posting Exch. Line Field ID" <> 0)
- Source: Codeunit1201.txt:56
- Table field references:
  - PostExchMapping -> Table 1224 (Posting Exch. Mapping).Posting Exch. No. Field ID [Field 6, Integer]
  - PostExchMapping -> Table 1224 (Posting Exch. Mapping).Posting Exch. Line Field ID [Field 7, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PostExchFieldGroupByLineNo.FINDSET) = True
    - Unresolved incoming values: PostExchMapping."Posting Exch. No. Field ID", PostExchMapping."Posting Exch. Line Field ID"
  - Incoming path 2: IF (NOT PostExchFieldGroupByLineNo.FINDSET) = False
    - Unresolved incoming values: PostExchMapping."Posting Exch. No. Field ID", PostExchMapping."Posting Exch. Line Field ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostExchField.FINDSET
- Source: Codeunit1201.txt:65
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PostExchFieldGroupByLineNo.FINDSET) = True -> IF ((PostExchMapping."Posting Exch. No. Field ID" <> 0) AND (PostExchMapping."Posting Exch. Line Field …) = True
    - Unresolved incoming values: PostExchField.FINDSET
  - Incoming path 2: IF (NOT PostExchFieldGroupByLineNo.FINDSET) = False -> IF ((PostExchMapping."Posting Exch. No. Field ID" <> 0) AND (PostExchMapping."Posting Exch. Line Field …) = True
    - Unresolved incoming values: PostExchField.FINDSET
  - Incoming path 3: IF (NOT PostExchFieldGroupByLineNo.FINDSET) = True -> IF ((PostExchMapping."Posting Exch. No. Field ID" <> 0) AND (PostExchMapping."Posting Exch. Line Field …) = False
    - Unresolved incoming values: PostExchField.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PostExchFieldMapping.Optional
- Source: Codeunit1201.txt:71
- Table field references:
  - PostExchFieldMapping -> Table 1225 (Posting Exch. Field Mapping).Optional [Field 5, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PostExchFieldGroupByLineNo.FINDSET) = True -> IF ((PostExchMapping."Posting Exch. No. Field ID" <> 0) AND (PostExchMapping."Posting Exch. Line Field …) = True -> IF (PostExchField.FINDSET) = False
    - Unresolved incoming values: PostExchFieldMapping.Optional
  - Incoming path 2: IF (NOT PostExchFieldGroupByLineNo.FINDSET) = False -> IF ((PostExchMapping."Posting Exch. No. Field ID" <> 0) AND (PostExchMapping."Posting Exch. Line Field …) = True -> IF (PostExchField.FINDSET) = False
    - Unresolved incoming values: PostExchFieldMapping.Optional
  - Incoming path 3: IF (NOT PostExchFieldGroupByLineNo.FINDSET) = True -> IF ((PostExchMapping."Posting Exch. No. Field ID" <> 0) AND (PostExchMapping."Posting Exch. Line Field …) = False -> IF (PostExchField.FINDSET) = False
    - Unresolved incoming values: PostExchFieldMapping.Optional
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 221.CheckVAT

IF condition: ("Gen. Posting Type" <> 0) AND (GenJnlLine."Gen. Posting Type" <> 0)
- Source: Table221.txt:356
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Gen. Posting Type [Field 57, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Gen. Posting Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 221.UpdateJnlBalance

IF condition: GenJnlLine."Bal. Account No." = ''
- Source: Table221.txt:347
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1221 — Posting Exch. Field | DELETEALL | 1 | 0 |
| Table 221 — Gen. Jnl. Allocation | DELETEALL | 2 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | DELETEALL | 1 | 1 |
| Table 751 — Standard General Journal Line | DELETEALL | 2 | 0 |
| Table 81 — Gen. Journal Line | DELETEALL | 1 | 0 |
| Table 823 — Name/Value Buffer | DELETEALL | 1 | 0 |
| Table 232 — Gen. Journal Batch | INSERT | 1 | 0 |
| Table 269 — G/L Account Net Change | INSERT | 1 | 0 |
| Table 750 — Standard General Journal | INSERT | 1 | 0 |
| Table 751 — Standard General Journal Line | INSERT | 1 | 0 |
| Table 80 — Gen. Journal Template | INSERT | 1 | 0 |
| Table 81 — Gen. Journal Line | INSERT | 1 | 0 |
| Table 823 — Name/Value Buffer | INSERT | 1 | 0 |
| Table 221 — Gen. Jnl. Allocation | MODIFY | 2 | 0 |
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 750 — Standard General Journal | MODIFY | 1 | 0 |
| Table 751 — Standard General Journal Line | MODIFY | 1 | 0 |
| Table 81 — Gen. Journal Line | MODIFY | 5 | 0 |
| Table 21 — Cust. Ledger Entry | MODIFYALL | 1 | 1 |
| Table 25 — Vendor Ledger Entry | MODIFYALL | 1 | 1 |
| Table 81 — Gen. Journal Line | MODIFYALL | 4 | 0 |
| Table 1003 — Job Planning Line | READ | 8 | 0 |
| Table 1206 — Credit Transfer Entry | READ | 9 | 0 |
| Table 1220 — Posting Exch. | READ | 2 | 0 |
| Table 1221 — Posting Exch. Field | READ | 11 | 0 |
| Table 1222 — Posting Exch. Def | READ | 4 | 0 |
| Table 1223 — Posting Exch. Column Def | READ | 1 | 0 |
| Table 1224 — Posting Exch. Mapping | READ | 4 | 0 |
| Table 1225 — Posting Exch. Field Mapping | READ | 5 | 0 |
| Table 1227 — Posting Exch. Line Def | READ | 7 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | READ | 1 | 0 |
| Table 1251 — Text-to-Account Mapping | READ | 9 | 0 |
| Table 130 — Incoming Document | READ | 1 | 0 |
| Table 15 — G/L Account | READ | 17 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 8 | 0 |
| Table 2000000110 — Active Session | READ | 3 | 0 |
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 77 | 1 |
| Table 210 — Job Journal Line | READ | 2 | 0 |
| Table 221 — Gen. Jnl. Allocation | READ | 25 | 0 |
| Table 23 — Vendor | READ | 8 | 0 |
| Table 232 — Gen. Journal Batch | READ | 28 | 0 |
| Table 233 — Item Journal Batch | READ | 1 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 91 | 1 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 270 — Bank Account | READ | 10 | 0 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 277 — Bank Account Posting Group | READ | 1 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 3 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 2 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 1 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 330 — Currency Exchange Rate | READ | 5 | 0 |
| Table 36 — Sales Header | READ | 3 | 0 |
| Table 37 — Sales Line | READ | 3 | 0 |
| Table 38 — Purchase Header | READ | 3 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 4 — Currency | READ | 3 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 9 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | READ | 5 | 1 |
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
| Table 5769 — Warehouse Setup | READ | 1 | 1 |
| Table 5814 — Inventory Period | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 3 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 7309 — Warehouse Journal Template | READ | 2 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 2 | 0 |
| Table 750 — Standard General Journal | READ | 5 | 0 |
| Table 751 — Standard General Journal Line | READ | 9 | 0 |
| Table 77 — Report Selections | READ | 3 | 0 |
| Table 80 — Gen. Journal Template | READ | 31 | 0 |
| Table 81 — Gen. Journal Line | READ | 76 | 1 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 829 — DO Payment Trans. Log Entry | READ | 6 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 98 — General Ledger Setup | READ | 5 | 0 |
| Table 1226 — Payment Export Data | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 8 | 0 |
| Table 15 — G/L Account | REF | 2 | 0 |
| Table 167 — Job | REF | 8 | 0 |
| Table 5071 — Campaign | REF | 8 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 1200 — Bank Export/Import Setup | RELATION | 1 | 0 |
| Table 1220 — Posting Exch. | RELATION | 1 | 0 |
| Table 1222 — Posting Exch. Def | RELATION | 1 | 0 |
| Table 1227 — Posting Exch. Line Def | RELATION | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 130 — Incoming Document | RELATION | 1 | 0 |
| Table 15 — G/L Account | RELATION | 6 | 0 |
| Table 167 — Job | RELATION | 3 | 0 |
| Table 18 — Customer | RELATION | 33 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 220 — Business Unit | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 2 | 0 |
| Table 224 — Order Address | RELATION | 2 | 0 |
| Table 23 — Vendor | RELATION | 27 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 2 | 0 |
| Table 232 — Gen. Journal Batch | RELATION | 2 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 3 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 3 | 0 |
| Table 270 — Bank Account | RELATION | 4 | 0 |
| Table 287 — Customer Bank Account | RELATION | 3 | 0 |
| Table 288 — Vendor Bank Account | RELATION | 2 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 3 | 0 |
| Table 318 — Tax Area | RELATION | 3 | 0 |
| Table 321 — Tax Group | RELATION | 3 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 3 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 3 | 0 |
| Table 348 — Dimension | RELATION | 5 | 0 |
| Table 349 — Dimension Value | RELATION | 5 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 410 — IC G/L Account | RELATION | 1 | 0 |
| Table 413 — IC Partner | RELATION | 3 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 0 |
| Table 5071 — Campaign | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 5 | 0 |
| Table 5601 — FA Ledger Entry | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5626 — Maintenance | RELATION | 1 | 0 |
| Table 5628 — Insurance | RELATION | 1 | 0 |
| Table 80 — Gen. Journal Template | RELATION | 4 | 0 |
| Table 81 — Gen. Journal Line | RELATION | 1 | 0 |
| Table 827 — DO Payment Credit Card | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 269 — G/L Account Net Change | SOURCE | 1 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 1 | 0 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 80 — Gen. Journal Template | VALIDATE | 1 | 0 |
| Table 81 — Gen. Journal Line | VALIDATE | 8 | 0 |
| Table 1003 — Job Planning Line | VAR | 3 | 0 |
| Table 1206 — Credit Transfer Entry | VAR | 3 | 0 |
| Table 1220 — Posting Exch. | VAR | 7 | 0 |
| Table 1221 — Posting Exch. Field | VAR | 6 | 0 |
| Table 1222 — Posting Exch. Def | VAR | 6 | 0 |
| Table 1223 — Posting Exch. Column Def | VAR | 2 | 0 |
| Table 1224 — Posting Exch. Mapping | VAR | 2 | 0 |
| Table 1225 — Posting Exch. Field Mapping | VAR | 1 | 0 |
| Table 1227 — Posting Exch. Line Def | VAR | 4 | 0 |
| Table 1228 — Payment Jnl. Export Error Text | VAR | 6 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 1251 — Text-to-Account Mapping | VAR | 5 | 0 |
| Table 130 — Incoming Document | VAR | 2 | 0 |
| Table 15 — G/L Account | VAR | 8 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 2000000110 — Active Session | VAR | 3 | 0 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 2 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 11 | 0 |
| Table 210 — Job Journal Line | VAR | 2 | 0 |
| Table 221 — Gen. Jnl. Allocation | VAR | 6 | 0 |
| Table 23 — Vendor | VAR | 3 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 13 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 12 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 2 | 0 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 269 — G/L Account Net Change | VAR | 2 | 0 |
| Table 270 — Bank Account | VAR | 6 | 0 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 274 — Bank Acc. Reconciliation Line | VAR | 2 | 0 |
| Table 277 — Bank Account Posting Group | VAR | 1 | 0 |
| Table 3 — Payment Terms | VAR | 1 | 0 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 2 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 1 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 4 | 0 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 37 — Sales Line | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 3 | 0 |
| Table 410 — IC G/L Account | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 3 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | VAR | 1 | 1 |
| Table 5600 — Fixed Asset | VAR | 3 | 0 |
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
| Table 5769 — Warehouse Setup | VAR | 1 | 1 |
| Table 5814 — Inventory Period | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 750 — Standard General Journal | VAR | 8 | 0 |
| Table 751 — Standard General Journal Line | VAR | 5 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 6 | 0 |
| Table 81 — Gen. Journal Line | VAR | 60 | 0 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | VAR | 2 | 0 |
| Table 83 — Item Journal Line | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 98 — General Ledger Setup | VAR | 5 | 0 |
| Table 99008535 — TempBlob | VAR | 6 | 0 |
| Table 1221 — Posting Exch. Field | WRITE | 1 | 0 |
| Table 21 — Cust. Ledger Entry | WRITE | 1 | 1 |
| Table 221 — Gen. Jnl. Allocation | WRITE | 4 | 0 |
| Table 232 — Gen. Journal Batch | WRITE | 1 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 1 | 1 |
| Table 269 — G/L Account Net Change | WRITE | 1 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | WRITE | 1 | 1 |
| Table 750 — Standard General Journal | WRITE | 2 | 0 |
| Table 751 — Standard General Journal Line | WRITE | 4 | 0 |
| Table 80 — Gen. Journal Template | WRITE | 1 | 0 |
| Table 81 — Gen. Journal Line | WRITE | 11 | 0 |
| Table 823 — Name/Value Buffer | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 230.CheckTemplateName | MODIFIED_STANDARD | Table 232.SetupNewBatch | STANDARD_UNCHANGED |
| Table 750.CopyGenJnlFromStdJnl | STANDARD_UNCHANGED | Codeunit 230.CalcBalance | MODIFIED_STANDARD |
| Table 750.CopyGenJnlFromStdJnl | STANDARD_UNCHANGED | Table 81.SetUpNewLine | MODIFIED_STANDARD |
| Table 750.CopyGenJnlFromStdJnl | STANDARD_UNCHANGED | Table 81.UpdateLineBalance | MODIFIED_STANDARD |
| Table 81.UpdateLineBalance | MODIFIED_STANDARD | Table 221.UpdateAllocations | STANDARD_UNCHANGED |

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

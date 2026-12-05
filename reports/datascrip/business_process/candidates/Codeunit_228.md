# NAV Business Process: Codeunit 228

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 228`
- Maximum call depth: `2`
- Procedures discovered: `25`
- CALL edges: `7`
- Procedures with condition analysis: `25`
- Table metadata loaded: `37`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 25 |
| Call edges | 7 |
| Tables referenced | 37 |
| Unresolved call targets | 3 |
| Table usage READ | 69 |
| Table usage VAR | 53 |
| Source effect commit | 3 |
| Source effect object_run | 22 |
| Source effect record_filter | 30 |
| Source effect record_lookup | 27 |
| Source effect record_validation | 18 |

## 3. Procedure call paths

### Codeunit 228.PrintBankAccRecon

- Depth: 0
- Call path: Codeunit 228.PrintBankAccRecon
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 273 | READ | 1 |

---

### Codeunit 228.PrintFAJnlBatch

- Depth: 0
- Call path: Codeunit 228.PrintFAJnlBatch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5619 | READ | 1 |
| Table 5620 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217` — `FAJnlTemplate.GET(FAJnlBatch."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218` — `FAJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219` — `REPORT.RUN(FAJnlTemplate."Test Report ID",TRUE,FALSE,FAJnlBatch);`

---

### Codeunit 228.PrintFAJnlLine

- Depth: 0
- Call path: Codeunit 228.PrintFAJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5619 | READ | 1 |
| Table 5621 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:225` — `FAJnlLine.SETRANGE("Journal Template Name",FAJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:226` — `FAJnlLine.SETRANGE("Journal Batch Name",FAJnlLine."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:227` — `FAJnlTemplate.GET(FAJnlLine."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:228` — `FAJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:229` — `REPORT.RUN(FAJnlTemplate."Test Report ID",TRUE,FALSE,FAJnlLine);`

---

### Codeunit 228.PrintGenJnlBatch

- Depth: 0
- Call path: Codeunit 228.PrintGenJnlBatch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 1 |
| Table 80 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:79` — `GenJnlTemplate.GET(GenJnlBatch."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:80` — `GenJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:81` — `REPORT.RUN(GenJnlTemplate."Test Report ID",TRUE,FALSE,GenJnlBatch);`

---

### Codeunit 228.PrintGenJnlLine

- Depth: 0
- Call path: Codeunit 228.PrintGenJnlLine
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
  - Evidence: `AllObjects.txt:87` — `GenJnlLine.SETRANGE("Journal Template Name",GenJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:88` — `GenJnlLine.SETRANGE("Journal Batch Name",GenJnlLine."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:89` — `GenJnlTemplate.GET(GenJnlLine."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:90` — `GenJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:91` — `REPORT.RUN(GenJnlTemplate."Test Report ID",TRUE,FALSE,GenJnlLine);`

---

### Codeunit 228.PrintInsuranceJnlBatch

- Depth: 0
- Call path: Codeunit 228.PrintInsuranceJnlBatch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5633 | READ | 1 |
| Table 5634 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:235` — `InsuranceJnlTempl.GET(InsuranceJnlBatch."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:236` — `InsuranceJnlTempl.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:237` — `REPORT.RUN(InsuranceJnlTempl."Test Report ID",TRUE,FALSE,InsuranceJnlBatch);`

---

### Codeunit 228.PrintInsuranceJnlLine

- Depth: 0
- Call path: Codeunit 228.PrintInsuranceJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5633 | READ | 1 |
| Table 5635 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:243` — `InsuranceJnlLine.SETRANGE("Journal Template Name",InsuranceJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:244` — `InsuranceJnlLine.SETRANGE("Journal Batch Name",InsuranceJnlLine."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:245` — `InsuranceJnlTempl.GET(InsuranceJnlLine."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:246` — `InsuranceJnlTempl.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:247` — `REPORT.RUN(InsuranceJnlTempl."Test Report ID",TRUE,FALSE,InsuranceJnlLine);`

---

### Codeunit 228.PrintIntrastatJnlLine

- Depth: 0
- Call path: Codeunit 228.PrintIntrastatJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 261 | READ | 1 |
| Table 263 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:133` — `IntrastatJnlLine.SETCURRENTKEY(Type,"Country/Region Code","Tariff No.","Transaction Type","Transport Method");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:134` — `IntrastatJnlLine.SETRANGE("Journal Template Name",IntrastatJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:135` — `IntrastatJnlLine.SETRANGE("Journal Batch Name",IntrastatJnlLine."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:136` — `IntraJnlTemplate.GET(IntrastatJnlLine."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:137` — `IntraJnlTemplate.TESTFIELD("Checklist Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:138` — `REPORT.RUN(IntraJnlTemplate."Checklist Report ID",TRUE,FALSE,IntrastatJnlLine);`

---

### Codeunit 228.PrintInvtPeriod

- Depth: 0
- Call path: Codeunit 228.PrintInvtPeriod
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5814 | READ | 1 |

---

### Codeunit 228.PrintItemJnlBatch

- Depth: 0
- Call path: Codeunit 228.PrintItemJnlBatch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 233 | READ | 1 |
| Table 82 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:115` — `ItemJnlTemplate.GET(ItemJnlBatch."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:116` — `ItemJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:117` — `REPORT.RUN(ItemJnlTemplate."Test Report ID",TRUE,FALSE,ItemJnlBatch);`

---

### Codeunit 228.PrintItemJnlLine

- Depth: 0
- Call path: Codeunit 228.PrintItemJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 82 | READ | 1 |
| Table 83 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:123` — `ItemJnlLine.SETRANGE("Journal Template Name",ItemJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:124` — `ItemJnlLine.SETRANGE("Journal Batch Name",ItemJnlLine."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:125` — `ItemJnlTemplate.GET(ItemJnlLine."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:126` — `ItemJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:127` — `REPORT.RUN(ItemJnlTemplate."Test Report ID",TRUE,FALSE,ItemJnlLine);`

---

### Codeunit 228.PrintJobJnlBatch

- Depth: 0
- Call path: Codeunit 228.PrintJobJnlBatch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 209 | READ | 1 |
| Table 237 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:295` — `JobJnlTemplate.GET(JobJnlBatch."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:296` — `JobJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:297` — `REPORT.RUN(JobJnlTemplate."Test Report ID",TRUE,FALSE,JobJnlBatch);`

---

### Codeunit 228.PrintJobJnlLine

- Depth: 0
- Call path: Codeunit 228.PrintJobJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 209 | READ | 1 |
| Table 210 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:303` — `JobJnlLine.SETRANGE("Journal Template Name",JobJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:304` — `JobJnlLine.SETRANGE("Journal Batch Name",JobJnlLine."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:305` — `JobJnlTemplate.GET(JobJnlLine."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:306` — `JobJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:307` — `REPORT.RUN(JobJnlTemplate."Test Report ID",TRUE,FALSE,JobJnlLine);`

---

### Codeunit 228.PrintPurchHeader

- Depth: 0
- Call path: Codeunit 228.PrintPurchHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |
| Table 38 | READ | 2 |
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:187` — `PurchSetup.GET;`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:189` — `PurchLine.RESET;`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:190` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- **record_lookup** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:192` — `PurchLine.FINDFIRST;`
- **record_lookup** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:194` — `PurchHeader.GET(PurchHeader."Document Type",PurchHeader."No.");`
- **commit** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195` — `COMMIT;`

---

### Codeunit 228.PrintPurchHeaderPrepmt

- Depth: 0
- Call path: Codeunit 228.PrintPurchHeaderPrepmt
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |

---

### Codeunit 228.PrintReport

- Depth: 0
- Call path: Codeunit 228.PrintReport
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:54` — `ReportSelection.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:55` — `ReportSelection.SETRANGE(Usage,ReportUsage);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:56` — `ReportSelection.FIND('-');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:57-58` — `REPEAT
        ReportSelection.TESTFIELD("Report ID");`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Ret.Rcpt.",
          ReportSelection.Usage::"S.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:62` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,SalesHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Work Order",
          ReportSelection.Usage::"P.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:65` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,PurchHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"B.Recon.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:67` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,BankAccRecon);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"SM.Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,ServiceHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"P.Return" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:71` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,InvtPeriod);`

---

### Codeunit 228.PrintResJnlBatch

- Depth: 0
- Call path: Codeunit 228.PrintResJnlBatch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 206 | READ | 1 |
| Table 236 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:144` — `ResJnlTemplate.GET(ResJnlBatch."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:145` — `ResJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:146` — `REPORT.RUN(ResJnlTemplate."Test Report ID",TRUE,FALSE,ResJnlBatch);`

---

### Codeunit 228.PrintResJnlLine

- Depth: 0
- Call path: Codeunit 228.PrintResJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 206 | READ | 1 |
| Table 207 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:152` — `ResJnlLine.SETRANGE("Journal Template Name",ResJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153` — `ResJnlLine.SETRANGE("Journal Batch Name",ResJnlLine."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:154` — `ResJnlTemplate.GET(ResJnlLine."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:155` — `ResJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:156` — `REPORT.RUN(ResJnlTemplate."Test Report ID",TRUE,FALSE,ResJnlLine);`

---

### Codeunit 228.PrintSalesHeader

- Depth: 0
- Call path: Codeunit 228.PrintSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 36 | READ | 2 |
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:163` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:165` — `SalesLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:166` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:167` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:168` — `SalesLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:170` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:171` — `COMMIT;`

---

### Codeunit 228.PrintSalesHeaderPrepmt

- Depth: 0
- Call path: Codeunit 228.PrintSalesHeaderPrepmt
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |

---

### Codeunit 228.PrintServiceHeader

- Depth: 0
- Call path: Codeunit 228.PrintServiceHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 5900 | READ | 2 |
| Table 5902 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:254` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:256` — `ServLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:257` — `ServLine.SETRANGE("Document Type",ServiceHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:258` — `ServLine.SETRANGE("Document No.",ServiceHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:259` — `ServLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:261` — `ServiceHeader.GET(ServiceHeader."Document Type",ServiceHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:262` — `COMMIT;`

---

### Codeunit 228.PrintVATStmtLine

- Depth: 0
- Call path: Codeunit 228.PrintVATStmtLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 255 | READ | 1 |
| Table 256 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:105` — `VATStmtLine.SETRANGE("Statement Template Name",VATStmtLine."Statement Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:106` — `VATStmtLine.SETRANGE("Statement Name",VATStmtLine."Statement Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:107` — `VATStmtTmpl.GET(VATStmtLine."Statement Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:108` — `VATStmtTmpl.TESTFIELD("VAT Statement Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:109` — `REPORT.RUN(VATStmtTmpl."VAT Statement Report ID",TRUE,FALSE,VATStmtLine);`

---

### Codeunit 228.PrintVATStmtName

- Depth: 0
- Call path: Codeunit 228.PrintVATStmtName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 255 | READ | 1 |
| Table 257 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97` — `VATStmtTmpl.GET(VATStmtName."Statement Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:98` — `VATStmtTmpl.TESTFIELD("VAT Statement Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:99` — `REPORT.RUN(VATStmtTmpl."VAT Statement Report ID",TRUE,FALSE,VATStmtName);`

---

### Codeunit 228.PrintWhseJnlBatch

- Depth: 0
- Call path: Codeunit 228.PrintWhseJnlBatch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7309 | READ | 1 |
| Table 7310 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:270` — `WhseJnlTemplate.GET(WhseJnlBatch."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:271` — `WhseJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:272` — `REPORT.RUN(WhseJnlTemplate."Test Report ID",TRUE,FALSE,WhseJnlBatch);`

---

### Codeunit 228.PrintWhseJnlLine

- Depth: 0
- Call path: Codeunit 228.PrintWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7309 | READ | 1 |
| Table 7311 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:278` — `WhseJnlLine.SETRANGE("Journal Template Name",WhseJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:279` — `WhseJnlLine.SETRANGE("Journal Batch Name",WhseJnlLine."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:280` — `WhseJnlTemplate.GET(WhseJnlLine."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:281` — `WhseJnlTemplate.TESTFIELD("Test Report ID");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:282` — `REPORT.RUN(WhseJnlTemplate."Test Report ID",TRUE,FALSE,WhseJnlLine);`

---

## 4. Condition-to-data lineage

### Codeunit 228.PrintPurchHeader

IF condition: PurchSetup."Calc. Inv. Discount"
- Source: AllObjects.txt:188
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Calc. Inv. Discount [Field 20, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 228.PrintReport

CASE condition: ReportUsage
- Source: AllObjects.txt:59
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 228.PrintSalesHeader

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: AllObjects.txt:164
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 228.PrintServiceHeader

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: AllObjects.txt:255
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 210 — Job Journal Line | READ | 2 | 0 |
| Table 232 — Gen. Journal Batch | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 1 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 36 — Sales Header | READ | 3 | 0 |
| Table 37 — Sales Line | READ | 3 | 0 |
| Table 38 — Purchase Header | READ | 3 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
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
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 81 — Gen. Journal Line | READ | 2 | 0 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 2 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 210 — Job Journal Line | VAR | 2 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 37 — Sales Line | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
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
| Table 80 — Gen. Journal Template | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 2 | 0 |

## 6. Unresolved call targets

- `Codeunit 228.PrintPurchHeader` → `Codeunit 70`: CALL edge targets an object/non-procedure graph node
- `Codeunit 228.PrintSalesHeader` → `Codeunit 60`: CALL edge targets an object/non-procedure graph node
- `Codeunit 228.PrintServiceHeader` → `Codeunit 5950`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 228.PrintBankAccRecon | MODIFIED_STANDARD | Codeunit 228.PrintReport | CHANGED |
| Codeunit 228.PrintPurchHeader | MODIFIED_STANDARD | Codeunit 228.PrintReport | CHANGED |
| Codeunit 228.PrintSalesHeader | MODIFIED_STANDARD | Codeunit 228.PrintReport | CHANGED |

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

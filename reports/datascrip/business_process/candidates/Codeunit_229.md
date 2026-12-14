# NAV Business Process: Codeunit 229

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 229`
- Maximum call depth: `5`
- Procedures discovered: `21`
- CALL edges: `11`
- Procedures with condition analysis: `21`
- Table metadata loaded: `26`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 21 |
| Call edges | 11 |
| Tables referenced | 25 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 1 |
| Table usage INSERT | 1 |
| Table usage READ | 114 |
| Table usage VAR | 51 |
| Table usage WRITE | 2 |
| Source effect commit | 5 |
| Source effect error | 3 |
| Source effect exit | 11 |
| Source effect object_run | 12 |
| Source effect record_filter | 73 |
| Source effect record_lookup | 24 |

## 3. Procedure call paths

### Codeunit 229.DoPrintSalesHeader

- Depth: 0
- Call path: Codeunit 229.DoPrintSalesHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 36 | READ | 2 |
| Table 37 | READ | 3 |
| Table 77 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:47` — `SalesHeader.SETRANGE("No.",SalesHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:48` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:50` — `SalesLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:51` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:52` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:53` — `SalesLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:55` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:56` — `COMMIT;`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:60` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"S.Quote");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:62` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"S.Blanket");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:64` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"S.Order");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:66` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"SM.Credit Memo");`
- **exit** — CASE (SalesHeader."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:68` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:70` — `ReportSelections.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:71` — `ReportSelections.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:77-78` — `REPORT.RUNMODAL(ReportSelections."Report ID",TRUE,FALSE,SalesHeader)
      UNTIL ReportSelections.NEXT = 0;`

---

### Codeunit 229.DoPrintSalesHeaderWithSCIT

- Depth: 0
- Call path: Codeunit 229.DoPrintSalesHeaderWithSCIT
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 36 | READ | 2 |
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:364` — `SalesHeader.SETRANGE("No.",SalesHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:365` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:367` — `SalesLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:368` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:369` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:370` — `SalesLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:372` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:373` — `COMMIT;`
- **object_run** — IF (SendAsEmail) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:379` — `REPORT.RUNMODAL(REPORT::"Return Ord. Conf. IT SC",TRUE,FALSE,SalesHeader)`

---

### Codeunit 229.EmailSalesHeader

- Depth: 0
- Call path: Codeunit 229.EmailSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 229.PrintAsmHeader

- Depth: 0
- Call path: Codeunit 229.PrintAsmHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 4 |
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:233` — `AsmHeader.SETRANGE("No.",AsmHeader."No.");`
- **record_filter** — CASE (AsmHeader."Document Type") = AsmHeader."Document Type"::Quote,
        AsmHeader."Document Type"::"Blanket Order",
        AsmHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:238` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"P.Arch. Quote");`
- **exit** — CASE (AsmHeader."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:240` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:242` — `ReportSelections.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:243` — `ReportSelections.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:244-246` — `REPEAT
        REPORT.RUNMODAL(ReportSelections."Report ID",TRUE,FALSE,AsmHeader)
      UNTIL ReportSelections.NEXT = 0;`

---

### Codeunit 229.PrintBankAccStmt

- Depth: 0
- Call path: Codeunit 229.PrintBankAccStmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 275 | READ | 1 |
| Table 77 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:134` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"B.Stmt");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:135` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:137` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:138-139` — `REPEAT
        REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,BankAccStmt);`

---

### Codeunit 229.PrintCheck

- Depth: 0
- Call path: Codeunit 229.PrintCheck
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
  - Evidence: `Codeunit229.txt:149` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"B.Check");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:150` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:151` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:152-153` — `REPEAT
        REPORT.RUNMODAL(ReportSelection."Report ID",TRUE,FALSE,GenJnlLine);`

---

### Codeunit 229.PrintPurchHeader

- Depth: 0
- Call path: Codeunit 229.PrintPurchHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |
| Table 38 | READ | 2 |
| Table 39 | READ | 3 |
| Table 77 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:99` — `PurchHeader.SETRANGE("No.",PurchHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:100` — `PurchSetup.GET;`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:102` — `PurchLine.RESET;`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:103` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:104` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- **record_lookup** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:105` — `PurchLine.FINDFIRST;`
- **record_lookup** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:107` — `PurchHeader.GET(PurchHeader."Document Type",PurchHeader."No.");`
- **commit** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:108` — `COMMIT;`
- **record_filter** — CASE (PurchHeader."Document Type") = PurchHeader."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:112` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"P.Quote");`
- **record_filter** — CASE (PurchHeader."Document Type") = PurchHeader."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:114` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"P.Blanket");`
- **record_filter** — CASE (PurchHeader."Document Type") = PurchHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:116` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"P.Order");`
- **record_filter** — CASE (PurchHeader."Document Type") = PurchHeader."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:118` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"SM.Contract Quote");`
- **exit** — CASE (PurchHeader."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:120` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:122` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:123` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:124-126` — `REPEAT
        REPORT.RUNMODAL(ReportSelection."Report ID",TRUE,FALSE,PurchHeader)
      UNTIL ReportSelection.NEXT = 0;`

---

### Codeunit 229.PrintPurchHeaderArch

- Depth: 0
- Call path: Codeunit 229.PrintPurchHeaderArch
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5109 | READ | 6 |
| Table 77 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:323` — `PurchHeaderArch.SETRANGE("No.",PurchHeaderArch."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:324` — `PurchHeaderArch.SETRANGE("Doc. No. Occurrence",PurchHeaderArch."Doc. No. Occurrence");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:325` — `PurchHeaderArch.SETRANGE("Version No.",PurchHeaderArch."Version No.");`
- **record_filter** — CASE (PurchHeaderArch."Document Type") = PurchHeaderArch."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:330` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"S.Test Prepmt.");`
- **record_filter** — CASE (PurchHeaderArch."Document Type") = PurchHeaderArch."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:331` — `PurchHeaderArch.SETRANGE("Document Type",PurchHeaderArch."Document Type"::Quote);`
- **record_filter** — CASE (PurchHeaderArch."Document Type") = PurchHeaderArch."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:335` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"P.Test Prepmt.");`
- **record_filter** — CASE (PurchHeaderArch."Document Type") = PurchHeaderArch."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:336` — `PurchHeaderArch.SETRANGE("Document Type",PurchHeaderArch."Document Type"::Order);`
- **record_filter** — CASE (PurchHeaderArch."Document Type") = PurchHeaderArch."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:340` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"S.Arch. Order");`
- **record_filter** — CASE (PurchHeaderArch."Document Type") = PurchHeaderArch."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:341` — `PurchHeaderArch.SETRANGE("Document Type",PurchHeaderArch."Document Type"::"Return Order");`
- **exit** — CASE (PurchHeaderArch."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:344` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:346` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:347` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:348-350` — `REPEAT
        REPORT.RUNMODAL(ReportSelection."Report ID",TRUE,FALSE,PurchHeaderArch)
      UNTIL ReportSelection.NEXT = 0;`

---

### Codeunit 229.PrintSalesHeader

- Depth: 0
- Call path: Codeunit 229.PrintSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 229.PrintSalesHeaderArch

- Depth: 0
- Call path: Codeunit 229.PrintSalesHeaderArch
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5107 | READ | 6 |
| Table 77 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:290` — `SalesHeaderArch.SETRANGE("No.",SalesHeaderArch."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:291` — `SalesHeaderArch.SETRANGE("Doc. No. Occurrence",SalesHeaderArch."Doc. No. Occurrence");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:292` — `SalesHeaderArch.SETRANGE("Version No.",SalesHeaderArch."Version No.");`
- **record_filter** — CASE (SalesHeaderArch."Document Type") = SalesHeaderArch."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:296` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"Invt. Period Test");`
- **record_filter** — CASE (SalesHeaderArch."Document Type") = SalesHeaderArch."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:297` — `SalesHeaderArch.SETRANGE("Document Type",SalesHeaderArch."Document Type"::Quote);`
- **record_filter** — CASE (SalesHeaderArch."Document Type") = SalesHeaderArch."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:301` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"SM.Shipment");`
- **record_filter** — CASE (SalesHeaderArch."Document Type") = SalesHeaderArch."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:302` — `SalesHeaderArch.SETRANGE("Document Type",SalesHeaderArch."Document Type"::Order);`
- **record_filter** — CASE (SalesHeaderArch."Document Type") = SalesHeaderArch."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:306` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"S.Arch. Quote");`
- **record_filter** — CASE (SalesHeaderArch."Document Type") = SalesHeaderArch."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:307` — `SalesHeaderArch.SETRANGE("Document Type",SalesHeaderArch."Document Type"::"Return Order");`
- **exit** — CASE (SalesHeaderArch."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:310` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:312` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:313` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:314-316` — `REPEAT
        REPORT.RUNMODAL(ReportSelection."Report ID",TRUE,FALSE,SalesHeaderArch)
      UNTIL ReportSelection.NEXT = 0;`

---

### Codeunit 229.PrintSalesHeaderWithSCIT

- Depth: 0
- Call path: Codeunit 229.PrintSalesHeaderWithSCIT
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 229.PrintSalesOrder

- Depth: 0
- Call path: Codeunit 229.PrintSalesOrder
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 36 | READ | 2 |
| Table 37 | READ | 3 |
| Table 77 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (SalesHeader."Document Type" <> SalesHeader."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:254` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:256` — `SalesHeader.SETRANGE("No.",SalesHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:257` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:259` — `SalesLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:260` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:261` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:262` — `SalesLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:264` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:265` — `COMMIT;`
- **record_filter** — CASE (Usage) = Usage::"Order Confirmation" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:270` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"S.Order");`
- **record_filter** — CASE (Usage) = Usage::"Work Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:272` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"S.Return");`
- **record_filter** — CASE (Usage) = Usage::"Pick Instruction" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:274` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"S. Arch. Return Order");`
- **exit** — CASE (Usage) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:276` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:279` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:280` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:281-283` — `REPEAT
        REPORT.RUNMODAL(ReportSelection."Report ID",GUIALLOWED,FALSE,SalesHeader)
      UNTIL ReportSelection.NEXT = 0;`

---

### Codeunit 229.PrintServiceContract

- Depth: 0
- Call path: Codeunit 229.PrintServiceContract
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5965 | READ | 1 |
| Table 77 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:174` — `ServiceContract.SETRANGE("Contract No.",ServiceContract."Contract No.");`
- **record_filter** — CASE (ServiceContract."Contract Type") = ServiceContract."Contract Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:177` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"SM.Quote");`
- **record_filter** — CASE (ServiceContract."Contract Type") = ServiceContract."Contract Type"::Contract (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:179` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"SM.Order");`
- **exit** — CASE (ServiceContract."Contract Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:181` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:184` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **object_run** — IF (ReportSelection.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:186-188` — `REPEAT
          REPORT.RUNMODAL(ReportSelection."Report ID",TRUE,FALSE,ServiceContract)
        UNTIL ReportSelection.NEXT = 0;`
- **error** — IF (ReportSelection.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:190` — `ERROR(Text001,ReportSelection.TABLECAPTION,FORMAT(ServiceContract."Contract Type"),ServiceContract."Contract No.");`

---

### Codeunit 229.PrintServiceHeader

- Depth: 0
- Call path: Codeunit 229.PrintServiceHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 5900 | READ | 2 |
| Table 5902 | READ | 3 |
| Table 77 | READ | 7 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:197` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:198` — `ServiceHeader.SETRANGE("No.",ServiceHeader."No.");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:200` — `ServLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:201` — `ServLine.SETRANGE("Document Type",ServiceHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:202` — `ServLine.SETRANGE("Document No.",ServiceHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:203` — `ServLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:205` — `ServiceHeader.GET(ServiceHeader."Document Type",ServiceHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:206` — `COMMIT;`
- **record_filter** — CASE (ServiceHeader."Document Type") = ServiceHeader."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:210` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::Inv4);`
- **record_filter** — CASE (ServiceHeader."Document Type") = ServiceHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:212` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::Inv5);`
- **record_filter** — CASE (ServiceHeader."Document Type") = ServiceHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:214` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::Inv6);`
- **record_filter** — CASE (ServiceHeader."Document Type") = ServiceHeader."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:216` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::Inv7);`
- **exit** — CASE (ServiceHeader."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:218` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:220` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **object_run** — IF (ReportSelection.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:222-223` — `REPEAT
          REPORT.RUNMODAL(ReportSelection."Report ID",TRUE,FALSE,ServiceHeader);`
- **error** — IF (ReportSelection.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:226` — `ERROR(Text002,ReportSelection.FIELDCAPTION("Report ID"),ServiceHeader.TABLECAPTION,ReportSelection.TABLECAPTION);`

---

### Codeunit 229.PrintTransferHeader

- Depth: 0
- Call path: Codeunit 229.PrintTransferHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5740 | READ | 1 |
| Table 77 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:161` — `TransHeader.SETRANGE("No.",TransHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:162` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::Inv1);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:163` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:164` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:165-167` — `REPEAT
        REPORT.RUNMODAL(ReportSelection."Report ID",TRUE,FALSE,TransHeader)
      UNTIL ReportSelection.NEXT = 0;`

---

### Codeunit 229.SaveSalesHeaderReportAsPdf

- Depth: 0
- Call path: Codeunit 229.SaveSalesHeaderReportAsPdf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (NOT EXISTS(ServerAttachmentFilePath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:90` — `ERROR(ServerSaveAsPdfFailedErr);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:92` — `EXIT(ServerAttachmentFilePath);`

---

### Codeunit 260.EmailFileFromSalesHeader

- Depth: 1
- Call path: Codeunit 229.DoPrintSalesHeader → Codeunit 260.EmailFileFromSalesHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.ServerTempFileName

- Depth: 1
- Call path: Codeunit 229.SaveSalesHeaderReportAsPdf → Codeunit 419.ServerTempFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 260.EmailFile

- Depth: 2
- Call path: Codeunit 229.DoPrintSalesHeader → Codeunit 260.EmailFileFromSalesHeader → Codeunit 260.EmailFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.CreateFileNameWithExtension

- Depth: 2
- Call path: Codeunit 229.SaveSalesHeaderReportAsPdf → Codeunit 419.ServerTempFileName → Codeunit 419.CreateFileNameWithExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 260.GetToAddressFromCustomer

- Depth: 3
- Call path: Codeunit 229.DoPrintSalesHeader → Codeunit 260.EmailFileFromSalesHeader → Codeunit 260.EmailFile → Codeunit 260.GetToAddressFromCustomer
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

### Codeunit 229.DoPrintSalesHeader

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: Codeunit229.txt:49
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesHeader."Document Type"
- Source: Codeunit229.txt:58
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.DoPrintSalesHeaderWithSCIT

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: Codeunit229.txt:366
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SendAsEmail
- Source: Codeunit229.txt:375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Calc. Inv. Discount") = True
    - Unresolved incoming values: SendAsEmail
  - Incoming path 2: IF (SalesSetup."Calc. Inv. Discount") = False
    - Unresolved incoming values: SendAsEmail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.PrintAsmHeader

CASE condition: AsmHeader."Document Type"
- Source: Codeunit229.txt:234
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.PrintPurchHeader

IF condition: PurchSetup."Calc. Inv. Discount"
- Source: Codeunit229.txt:101
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Calc. Inv. Discount [Field 20, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchHeader."Document Type"
- Source: Codeunit229.txt:110
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.PrintPurchHeaderArch

CASE condition: PurchHeaderArch."Document Type"
- Source: Codeunit229.txt:327
- Table field references:
  - PurchHeaderArch -> Table 5109 (Purchase Header Archive).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.PrintSalesHeaderArch

CASE condition: SalesHeaderArch."Document Type"
- Source: Codeunit229.txt:293
- Table field references:
  - SalesHeaderArch -> Table 5107 (Sales Header Archive).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.PrintSalesOrder

IF condition: SalesHeader."Document Type" <> SalesHeader."Document Type"::Order
- Source: Codeunit229.txt:253
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: Codeunit229.txt:258
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Document Type" <> SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
  - Incoming path 2: IF (SalesHeader."Document Type" <> SalesHeader."Document Type"::Order) = False
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Usage
- Source: Codeunit229.txt:268
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.PrintServiceContract

CASE condition: ServiceContract."Contract Type"
- Source: Codeunit229.txt:175
- Table field references:
  - ServiceContract -> Table 5965 (Service Contract Header).Contract Type [Field 2, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReportSelection.FIND('-')
- Source: Codeunit229.txt:185
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ServiceContract."Contract Type" IN (ServiceContract."Contract Type"::Quote)
  - Incoming path 2: CASE ServiceContract."Contract Type" IN (ServiceContract."Contract Type"::Contract)
  - Incoming path 3: CASE ServiceContract."Contract Type" unmatched
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.PrintServiceHeader

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: Codeunit229.txt:199
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ServiceHeader."Document Type"
- Source: Codeunit229.txt:208
- Table field references:
  - ServiceHeader -> Table 5900 (Service Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReportSelection.FIND('-')
- Source: Codeunit229.txt:221
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Calc. Inv. Discount") = True -> CASE ServiceHeader."Document Type" IN (ServiceHeader."Document Type"::Quote)
  - Incoming path 2: IF (SalesSetup."Calc. Inv. Discount") = True -> CASE ServiceHeader."Document Type" IN (ServiceHeader."Document Type"::Order)
  - Incoming path 3: IF (SalesSetup."Calc. Inv. Discount") = True -> CASE ServiceHeader."Document Type" IN (ServiceHeader."Document Type"::Invoice)
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.SaveSalesHeaderReportAsPdf

IF condition: NOT EXISTS(ServerAttachmentFilePath)
- Source: Codeunit229.txt:89
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServerAttachmentFilePath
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
| Table 823 — Name/Value Buffer | DELETEALL | 1 | 0 |
| Table 823 — Name/Value Buffer | INSERT | 1 | 0 |
| Table 110 — Sales Shipment Header | READ | 2 | 0 |
| Table 112 — Sales Invoice Header | READ | 2 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 2000000110 — Active Session | READ | 3 | 0 |
| Table 275 — Bank Account Statement | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 4 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 36 — Sales Header | READ | 6 | 1 |
| Table 37 — Sales Line | READ | 9 | 1 |
| Table 38 — Purchase Header | READ | 2 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 5107 — Sales Header Archive | READ | 6 | 0 |
| Table 5109 — Purchase Header Archive | READ | 6 | 0 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 3 | 0 |
| Table 5965 — Service Contract Header | READ | 1 | 0 |
| Table 77 — Report Selections | READ | 60 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 2000000110 — Active Session | VAR | 3 | 0 |
| Table 275 — Bank Account Statement | VAR | 1 | 0 |
| Table 297 — Issued Reminder Header | VAR | 1 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 10 | 0 |
| Table 37 — Sales Line | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 5107 — Sales Header Archive | VAR | 1 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 12 | 0 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 99008535 — TempBlob | VAR | 3 | 0 |
| Table 823 — Name/Value Buffer | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 229.DoPrintSalesHeader | CHANGED | Codeunit 229.SaveSalesHeaderReportAsPdf | MODIFIED_STANDARD |
| Codeunit 229.DoPrintSalesHeader | CHANGED | Codeunit 260.EmailFileFromSalesHeader | STANDARD_UNCHANGED |
| Codeunit 229.DoPrintSalesHeaderWithSCIT | ADDED | Codeunit 229.SaveSalesHeaderReportAsPdf | MODIFIED_STANDARD |
| Codeunit 229.DoPrintSalesHeaderWithSCIT | ADDED | Codeunit 260.EmailFileFromSalesHeader | STANDARD_UNCHANGED |
| Codeunit 229.EmailSalesHeader | MODIFIED_STANDARD | Codeunit 229.DoPrintSalesHeader | CHANGED |
| Codeunit 229.PrintSalesHeader | MODIFIED_STANDARD | Codeunit 229.DoPrintSalesHeader | CHANGED |
| Codeunit 229.SaveSalesHeaderReportAsPdf | MODIFIED_STANDARD | Codeunit 419.ServerTempFileName | STANDARD_UNCHANGED |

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

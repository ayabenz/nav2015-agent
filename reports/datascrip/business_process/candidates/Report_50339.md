# NAV Business Process: Report 50339

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50339`
- Maximum call depth: `2`
- Procedures discovered: `16`
- CALL edges: `24`
- Procedures with condition analysis: `16`
- Table metadata loaded: `18`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 16 |
| Call edges | 24 |
| Tables referenced | 23 |
| Unresolved call targets | 0 |
| Table usage READ | 162 |
| Table usage REF | 13 |
| Table usage SOURCE | 1 |
| Table usage VAR | 115 |
| Table usage WRITE | 29 |
| Source effect error | 6 |
| Source effect exit | 10 |
| Source effect record_calculation | 1 |
| Source effect record_filter | 39 |
| Source effect record_lookup | 24 |
| Source effect record_validation | 19 |
| Source effect record_write | 14 |

## 3. Procedure call paths

### Codeunit 5940.CopyCheckSCDimToTempSCDim

- Depth: 1
- Call path: Report 50339 → Codeunit 5940.CopyCheckSCDimToTempSCDim
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5940.CreateInvoice

- Depth: 1
- Call path: Report 50339 → Codeunit 5940.CreateInvoice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913841` — `ServContractToInvoice.TESTFIELD("Change Status",ServContractToInvoice."Change Status"::Locked);`
- **error** — IF (InvoicedAmount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913850` — `ERROR(Text007);`
- **error** — IF (NOT CheckIfServiceExist(ServContractToInvoice)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913864-2913867` — `ERROR(
          Text010,
          ServContractToInvoice."Contract No.",
          ServContractToInvoice.FIELDCAPTION("Invoice after Service"));`

---

### Codeunit 5940.CreateRemainingPeriodInvoice

- Depth: 1
- Call path: Report 50339 → Codeunit 5940.CreateRemainingPeriodInvoice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5900 | READ | 1 |
| Table 5911 | READ | 1 |
| Table 5964 | READ | 11 |
| Table 5965 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914962` — `CurrServContract.TESTFIELD("Change Status",CurrServContract."Change Status"::Locked);`
- **exit** — IF ((CurrServContract."Last Invoice Date" = 0D) AND
         (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")) THEN → IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914972` — `EXIT;`
- **record_filter** — IF ((CurrServContract."Last Invoice Date" = 0D) AND
         (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")) ELSE → IF (CurrServContract."Last Invoice Period End" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914977` — `ServContractLine.RESET;`
- **record_filter** — IF ((CurrServContract."Last Invoice Date" = 0D) AND
         (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")) ELSE → IF (CurrServContract."Last Invoice Period End" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914978` — `ServContractLine.SETRANGE("Contract Type",CurrServContract."Contract Type");`
- **record_filter** — IF ((CurrServContract."Last Invoice Date" = 0D) AND
         (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")) ELSE → IF (CurrServContract."Last Invoice Period End" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914979` — `ServContractLine.SETRANGE("Contract No.",CurrServContract."Contract No.");`
- **record_filter** — IF ((CurrServContract."Last Invoice Date" = 0D) AND
         (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")) ELSE → IF (CurrServContract."Last Invoice Period End" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914980` — `ServContractLine.SETRANGE("Invoiced to Date",0D);`
- **record_filter** — IF ((CurrServContract."Last Invoice Date" = 0D) AND
         (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")) ELSE → IF (CurrServContract."Last Invoice Period End" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914981` — `ServContractLine.SETFILTER("Starting Date",'<=%1',InvTo);`
- **exit** — IF ((InvFrom = 0D) OR (InvFrom > InvTo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914993` — `EXIT;`
- **record_lookup** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914997` — `ServHeader.GET(ServHeader."Document Type"::Invoice,InvoiceNo);`
- **record_lookup** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914998` — `ServMgtSetup.GET;`
- **record_validation** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN → IF (NOT CurrServContract.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915000` — `CurrServContract.VALIDATE("Last Invoice Date",InvTo)`
- **record_validation** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN → IF (NOT CurrServContract.Prepaid) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915003` — `CurrServContract.VALIDATE("Last Invoice Period End",InvTo);`
- **record_filter** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN → IF (CurrServContract."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915006` — `ServContractLine.RESET;`
- **record_filter** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN → IF (CurrServContract."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915007` — `ServContractLine.SETRANGE("Contract Type",CurrServContract."Contract Type");`
- **record_filter** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN → IF (CurrServContract."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915008` — `ServContractLine.SETRANGE("Contract No.",CurrServContract."Contract No.");`
- **record_filter** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN → IF (CurrServContract."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915009` — `ServContractLine.SETFILTER("Starting Date",'<=%1',InvTo);`
- **record_write** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915052` — `CurrServContract.MODIFY;`

---

### Codeunit 5940.FinishCodeunit

- Depth: 1
- Call path: Report 50339 → Codeunit 5940.FinishCodeunit
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5934 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915095` — `ServiceRegister.INSERT;`

---

### Codeunit 5940.InitCodeUnit

- Depth: 1
- Call path: Report 50339 → Codeunit 5940.InitCodeUnit
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |
| Table 5934 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915072` — `ServiceRegister.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915086` — `SourceCodeSetup.GET;`

---

### Codeunit 5940.CalcContractAmount

- Depth: 2
- Call path: Report 50339 → Codeunit 5940.CreateInvoice → Codeunit 5940.CalcContractAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5964 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (ServContractHeader."Expiration Date" <> 0D) THEN → IF (ServContractHeader."Expiration Date" < PeriodStarts) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914903` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914910` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914911` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914912` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_filter** — IF (ServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914914` — `ServContractLine.SETFILTER("Starting Date",'<=%1',ServContractHeader."Next Invoice Date")`
- **record_filter** — IF (ServContractHeader.Prepaid) ELSE → IF (ServContractHeader."Last Invoice Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914918` — `ServContractLine.SETFILTER("Invoiced to Date",'%1|%2',ServContractHeader."Last Invoice Date",0D);`

---

### Codeunit 5940.CheckDimComb

- Depth: 2
- Call path: Report 50339 → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimComb
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT DimMgt.CheckDimIDComb(ServContract."Dimension Set ID")) THEN → IF (LineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915108-2915110` — `ERROR(
            Text008,
            ServContract."Contract Type",ServContract."Contract No.",DimMgt.GetDimCombErr);`

---

### Codeunit 5940.CheckDimValuePosting

- Depth: 2
- Call path: Report 50339 → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimValuePosting
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | REF | 1 |
| Table 18 | REF | 1 |
| Table 5714 | REF | 1 |
| Table 5968 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (LineNo = 0) THEN → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,ServContract."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915128-2915130` — `ERROR(
            Text009,
            ServContract."Contract Type",ServContract."Contract No.",DimMgt.GetDimValuePostingErr);`

---

### Codeunit 5940.CheckIfServiceExist

- Depth: 2
- Call path: Report 50339 → Codeunit 5940.CreateInvoice → Codeunit 5940.CheckIfServiceExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5964 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915187-2915189` — `WITH ServContractHeader DO BEGIN
        IF "Invoice after Service" THEN BEGIN
          ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915190` — `ServContractLine.SETRANGE("Contract Type","Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915191` — `ServContractLine.SETRANGE("Contract No.","Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915192` — `ServContractLine.SETFILTER("Last Service Date",'<%1 | >%2',"Next Invoice Period Start","Next Invoice Period End");`
- **exit** — IF (ServContractLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915194` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915197` — `EXIT(TRUE);`

---

### Codeunit 5940.CreateAllServLines

- Depth: 2
- Call path: Report 50339 → Codeunit 5940.CreateInvoice → Codeunit 5940.CreateAllServLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5900 | READ | 1 |
| Table 5964 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915144-2915146` — `WITH ServContractToInvoice DO BEGIN
        IF ServHeader.GET(ServHeader."Document Type"::Invoice,InvNo) THEN BEGIN
          ServContractLine.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915144-2915146` — `WITH ServContractToInvoice DO BEGIN
        IF ServHeader.GET(ServHeader."Document Type"::Invoice,InvNo) THEN BEGIN
          ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915147` — `ServContractLine.SETRANGE("Contract Type","Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915148` — `ServContractLine.SETRANGE("Contract No.","Contract No.");`

---

### Codeunit 5940.CreateDetailedServLine

- Depth: 2
- Call path: Report 50339 → Codeunit 5940.CreateRemainingPeriodInvoice → Codeunit 5940.CreateDetailedServLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 5902 | READ | 3 |
| Table 5911 | READ | 1 |
| Table 5965 | READ | 1 |
| Table 7 | READ | 2 |
| Table 5902 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914329` — `ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914331` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914334` — `ServLine.SETRANGE("Document Type",ServLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914335` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914344` — `Cust.GET(ServContractHeader."Bill-to Customer No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914345` — `ServLine.RESET;`
- **record_lookup** — IF (FirstLine OR NewContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914348` — `ServMgtSetup.GET;`
- **record_lookup** — IF (FirstLine) THEN → IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914358` — `StdText.GET(ServMgtSetup."Contract Line Inv. Text Code");`
- **record_write** — IF (FirstLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914362` — `ServLine.INSERT;`
- **record_lookup** — IF (NewContract) THEN → IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914373` — `StdText.GET(ServMgtSetup."Contract Inv. Line Text Code");`
- **error** — IF (NewContract) THEN → IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN → IF (STRLEN(TempServLineDescription) > MAXSTRLEN(ServLine.Description)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914376-2914380` — `ERROR(
              Text013,
              ServLine.TABLECAPTION,ServLine.FIELDCAPTION(Description),
              StdText.TABLECAPTION,StdText.Code,StdText.FIELDCAPTION(Description),
              FORMAT(STRLEN(TempServLineDescription) - MAXSTRLEN(ServLine.Description)));`
- **record_write** — IF (NewContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914384` — `ServLine.INSERT;`

---

### Codeunit 5940.CreateHeadingServLine

- Depth: 2
- Call path: Report 50339 → Codeunit 5940.CreateRemainingPeriodInvoice → Codeunit 5940.CreateHeadingServLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 5902 | READ | 3 |
| Table 5911 | READ | 1 |
| Table 5965 | READ | 1 |
| Table 7 | READ | 1 |
| Table 5902 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915364` — `ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915366` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915369` — `ServLine.SETRANGE("Document Type",ServLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915370` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915373` — `Cust.GET(ServContractHeader."Bill-to Customer No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915374` — `ServMgtSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915375` — `ServLine.RESET;`
- **record_lookup** — IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915383` — `StdText.GET(ServMgtSetup."Contract Inv. Line Text Code");`
- **error** — IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN → IF (STRLEN(TempServLineDescription) > MAXSTRLEN(ServLine.Description)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915386-2915388` — `ERROR(Text013,ServLine.TABLECAPTION,ServLine.FIELDCAPTION(Description),
            StdText.TABLECAPTION,StdText.Code,StdText.FIELDCAPTION(Description),
            FORMAT(STRLEN(TempServLineDescription) - MAXSTRLEN(ServLine.Description)));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915392` — `ServLine.INSERT;`

---

### Codeunit 5940.CreateServHeader

- Depth: 2
- Call path: Report 50339 → Codeunit 5940.CreateInvoice → Codeunit 5940.CreateServHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 2 |
| Table 5911 | READ | 1 |
| Table 98 | READ | 1 |
| Table 5900 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914185` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914194` — `ServMgtSetup.GET ;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914195` — `ServMgtSetup.TESTFIELD("Contract Invoice Nos.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914199` — `ServHeader2.INSERT(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914205` — `ServHeader2.VALIDATE("Bill-to Customer No.",ServContract2."Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914207` — `ServHeader2.VALIDATE("Ship-to Code",ServContract2."Ship-to Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914208` — `Cust.GET(ServHeader2."Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914213` — `Cust.TESTFIELD("Gen. Bus. Posting Group");`
- **record_validation** — IF (NOT ContractExists) THEN → IF (ServHeader2."Customer No." = ServContract2."Customer No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914227` — `ServHeader2.VALIDATE("Ship-to Code",ServContract2."Ship-to Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914228` — `ServHeader2.VALIDATE("Posting Date",PostDate);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914229` — `ServHeader2.VALIDATE("Document Date",PostDate);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914232` — `GLSetup.GET;`
- **record_lookup** — IF (GLSetup."Bill-to/Sell-to VAT Calc." = GLSetup."Bill-to/Sell-to VAT Calc."::"Bill-to/Pay-to No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914234` — `Cust2.GET(ServContract2."Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914242` — `ServHeader2.VALIDATE("Payment Terms Code",ServContract2."Payment Terms Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914248-2914249` — `ServHeader2.VALIDATE("Location Code",
        UserMgt.GetLocation(2,Cust."Location Code",ServContract2."Responsibility Center"));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914250` — `ServHeader2.MODIFY;`

---

### Codeunit 5940.CreateServiceLedgerEntry

- Depth: 2
- Call path: Report 50339 → Codeunit 5940.CreateRemainingPeriodInvoice → Codeunit 5940.CreateServiceLedgerEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5907 | READ | 2 |
| Table 5964 | READ | 11 |
| Table 5965 | READ | 2 |
| Table 5907 | WRITE | 5 |
| Table 5964 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913901` — `ServiceContractHeaderFound := ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913903` — `EXIT;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913905` — `ServContractHeader.CALCFIELDS("Calcd. Annual Amount");`
- **record_filter** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (AddingNewLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913919` — `ServContractLine.SETRANGE("New Line",TRUE)`
- **record_filter** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (AddingNewLines) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913921` — `ServContractLine.SETFILTER("Starting Date",'<=%1',ServContractHeader."Next Invoice Date");`
- **record_write** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (ServContractLine.FIND('-')) THEN → IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR
               (ServContractLine."Contract Expiration Date" = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913993` — `ServLedgEntry.INSERT;`
- **record_write** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (ServContractLine.FIND('-')) THEN → IF (Days <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914041` — `ServLedgEntry.INSERT;`
- **record_write** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (ServContractLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914048` — `ServContractLine.MODIFY;`
- **record_filter** — IF (AddingNewLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914063` — `ServContractLine.SETRANGE("New Line",TRUE)`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) THEN → IF (ServContractHeader."Last Invoice Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914067` — `ServContractLine.SETFILTER("Invoiced to Date",'%1|%2',ServContractHeader."Last Invoice Date",0D)`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) THEN → IF (ServContractHeader."Last Invoice Date" <> 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914069` — `ServContractLine.SETRANGE("Invoiced to Date",0D);`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914070` — `ServContractLine.SETFILTER("Starting Date",'<=%1',InvFrom);`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914072` — `ServContractLine.SETFILTER("Starting Date",'<=%1',InvTo);`
- **record_write** — IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR
                (ServContractLine."Contract Expiration Date" = 0D)) AND ProcessSigningSLECreation) THEN → IF ((LineInvFrom <> 0D) AND (LineInvFrom <= InvTo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914130` — `ServLedgEntry.INSERT;`
- **record_write** — IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR
                (ServContractLine."Contract Expiration Date" = 0D)) AND ProcessSigningSLECreation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914137` — `ServContractLine.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914141` — `ServLedgEntry.GET(FirstLineEntry);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914143` — `ServLedgEntry.MODIFY;`
- **record_write** — IF (ServLedgEntry.GET(LastEntry) AND (NOT YearContractCorrection)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914161` — `ServLedgEntry.MODIFY;`

---

### Codeunit 5940.CreateServLine

- Depth: 2
- Call path: Report 50339 → Codeunit 5940.CreateRemainingPeriodInvoice → Codeunit 5940.CreateServLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 2 |
| Table 5902 | READ | 3 |
| Table 5907 | READ | 4 |
| Table 5965 | READ | 1 |
| Table 5973 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914267` — `ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914269` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914271` — `ServLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914272` — `ServLine.SETRANGE("Document Type",ServLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914273` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914278` — `ServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914279` — `ServContractAccGr.GET(ServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914280` — `ServContractAccGr.TESTFIELD("Prepaid Contract Acc.");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914281` — `GlAcc.GET(ServContractAccGr."Prepaid Contract Acc.");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914282` — `GlAcc.TESTFIELD("Direct Posting");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914284` — `ServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914285` — `ServContractAccGr.GET(ServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914286` — `ServContractAccGr.TESTFIELD("Non-Prepaid Contract Acc.");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914287` — `GlAcc.GET(ServContractAccGr."Non-Prepaid Contract Acc.");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914288` — `GlAcc.TESTFIELD("Direct Posting");`
- **record_filter** — IF (ServiceLedgerEntry.GET(ServiceApplyEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914293` — `ServiceLedgerEntry.SETRANGE("Entry No.",ServiceApplyEntry,ServiceLedgerEntry."Apply Until Entry No.");`

---

### Codeunit 5940.GetNextInvoicePeriod

- Depth: 2
- Call path: Report 50339 → Codeunit 5940.CreateInvoice → Codeunit 5940.GetNextInvoicePeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 5940.CreateInvoice

IF condition: ServContractToInvoice.Prepaid
- Source: AllObjects.txt:2913843
- Table field references:
  - ServContractToInvoice -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractToInvoice.Prepaid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoicedAmount = 0
- Source: AllObjects.txt:2913849
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractToInvoice.Prepaid) = True
    - InvoicedAmount := CalcContractAmount(ServContractToInvoice,InvoiceFrom,InvoiceTo) (source line 2913847)
      - Upstream ServContractToInvoice has no tracked assignment on this path
      - Upstream InvoiceFrom has no tracked assignment on this path
  - Incoming path 2: IF (ServContractToInvoice.Prepaid) = False
    - InvoicedAmount := CalcContractAmount(ServContractToInvoice,InvoiceFrom,InvoiceTo) (source line 2913847)
      - Upstream ServContractToInvoice has no tracked assignment on this path
      - Upstream InvoiceFrom has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvNo = ''
- Source: AllObjects.txt:2913854
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractToInvoice.Prepaid) = True -> IF (InvoicedAmount = 0) = True
    - InvNo := CreateRemainingPeriodInvoice(ServContractToInvoice) (source line 2913852)
      - Upstream ServContractToInvoice has no tracked assignment on this path
  - Incoming path 2: IF (ServContractToInvoice.Prepaid) = False -> IF (InvoicedAmount = 0) = True
    - InvNo := CreateRemainingPeriodInvoice(ServContractToInvoice) (source line 2913852)
      - Upstream ServContractToInvoice has no tracked assignment on this path
  - Incoming path 3: IF (ServContractToInvoice.Prepaid) = True -> IF (InvoicedAmount = 0) = False
    - InvNo := CreateRemainingPeriodInvoice(ServContractToInvoice) (source line 2913852)
      - Upstream ServContractToInvoice has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoicingStartingPeriod
- Source: AllObjects.txt:2913857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractToInvoice.Prepaid) = True -> IF (InvoicedAmount = 0) = True -> IF (InvNo = '') = True
    - Unresolved incoming values: InvoicingStartingPeriod
  - Incoming path 2: IF (ServContractToInvoice.Prepaid) = False -> IF (InvoicedAmount = 0) = True -> IF (InvNo = '') = True
    - Unresolved incoming values: InvoicingStartingPeriod
  - Incoming path 3: IF (ServContractToInvoice.Prepaid) = True -> IF (InvoicedAmount = 0) = False -> IF (InvNo = '') = True
    - Unresolved incoming values: InvoicingStartingPeriod
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckIfServiceExist(ServContractToInvoice)
- Source: AllObjects.txt:2913863
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractToInvoice.Prepaid) = True -> IF (InvoicedAmount = 0) = True -> IF (InvNo = '') = True -> IF (InvoicingStartingPeriod) = True
    - Unresolved incoming values: ServContractToInvoice
  - Incoming path 2: IF (ServContractToInvoice.Prepaid) = False -> IF (InvoicedAmount = 0) = True -> IF (InvNo = '') = True -> IF (InvoicingStartingPeriod) = True
    - Unresolved incoming values: ServContractToInvoice
  - Incoming path 3: IF (ServContractToInvoice.Prepaid) = True -> IF (InvoicedAmount = 0) = False -> IF (InvNo = '') = True -> IF (InvoicingStartingPeriod) = True
    - Unresolved incoming values: ServContractToInvoice
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateRemainingPeriodInvoice

IF condition: CurrServContract.Prepaid
- Source: AllObjects.txt:2914963
- Table field references:
  - CurrServContract -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrServContract.Prepaid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")
- Source: AllObjects.txt:2914967
- Table field references:
  - CurrServContract -> Table 5965 (Service Contract Header).Last Invoice Date [Field 33, Date]
  - CurrServContract -> Table 5965 (Service Contract Header).Starting Date [Field 35, Date]
  - CurrServContract -> Table 5965 (Service Contract Header).Next Invoice Period Start [Field 98, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True
    - Unresolved incoming values: CurrServContract."Last Invoice Date", CurrServContract."Starting Date", CurrServContract."Next Invoice Period Start"
  - Incoming path 2: IF (CurrServContract.Prepaid) = False
    - Unresolved incoming values: CurrServContract."Last Invoice Date", CurrServContract."Starting Date", CurrServContract."Next Invoice Period Start"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid
- Source: AllObjects.txt:2914971
- Table field references:
  - CurrServContract -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True
    - InvFrom := CurrServContract."Starting Date" (source line 2914970)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - Unresolved incoming values: CurrServContract.Prepaid
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True
    - InvFrom := CurrServContract."Starting Date" (source line 2914970)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - Unresolved incoming values: CurrServContract.Prepaid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrServContract."Last Invoice Period End" <> 0D
- Source: AllObjects.txt:2914974
- Table field references:
  - CurrServContract -> Table 5965 (Service Contract Header).Last Invoice Period End [Field 5053, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False
    - Unresolved incoming values: CurrServContract."Last Invoice Period End"
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False
    - Unresolved incoming values: CurrServContract."Last Invoice Period End"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrServContract."Last Invoice Period End" <> CALCDATE('<CM>',CurrServContract."Last Invoice Period End")
- Source: AllObjects.txt:2914975
- Table field references:
  - CurrServContract -> Table 5965 (Service Contract Header).Last Invoice Period End [Field 5053, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False -> IF (CurrServContract."Last Invoice Period End" <> 0D) = True
    - Unresolved incoming values: CurrServContract."Last Invoice Period End"
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False -> IF (CurrServContract."Last Invoice Period End" <> 0D) = True
    - Unresolved incoming values: CurrServContract."Last Invoice Period End"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: AllObjects.txt:2914982
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False -> IF (CurrServContract."Last Invoice Period End" <> 0D) = True -> IF (CurrServContract."Last Invoice Period End" <> CALCDATE('<CM>',CurrServContract."Last Invoice Period…) = True
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False -> IF (CurrServContract."Last Invoice Period End" <> 0D) = True -> IF (CurrServContract."Last Invoice Period End" <> CALCDATE('<CM>',CurrServContract."Last Invoice Period…) = True
  - Incoming path 3: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False -> IF (CurrServContract."Last Invoice Period End" <> 0D) = True -> IF (CurrServContract."Last Invoice Period End" <> CALCDATE('<CM>',CurrServContract."Last Invoice Period…) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InvFrom = 0D) OR (InvFrom > InvTo)
- Source: AllObjects.txt:2914992
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True
    - InvFrom := CurrServContract."Starting Date" (source line 2914970)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - InvTo := CurrServContract."Next Invoice Date" - 1 (source line 2914964)
      - Upstream CurrServContract."Next Invoice Date" has no tracked assignment on this path
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True
    - InvFrom := CurrServContract."Starting Date" (source line 2914970)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - InvTo := CurrServContract."Next Invoice Period Start" - 1 (source line 2914966)
      - Upstream CurrServContract."Next Invoice Period Start" has no tracked assignment on this path
  - Incoming path 3: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = False
    - InvFrom := CurrServContract."Starting Date" (source line 2914970)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - InvTo := CurrServContract."Next Invoice Date" - 1 (source line 2914964)
      - Upstream CurrServContract."Next Invoice Date" has no tracked assignment on this path
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text006,TRUE,InvFrom,InvTo)
- Source: AllObjects.txt:2914994
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True
    - InvFrom := CurrServContract."Starting Date" (source line 2914970)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - InvTo := CurrServContract."Next Invoice Date" - 1 (source line 2914964)
      - Upstream CurrServContract."Next Invoice Date" has no tracked assignment on this path
    - Unresolved incoming values: Text006
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True
    - InvFrom := CurrServContract."Starting Date" (source line 2914970)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - InvTo := CurrServContract."Next Invoice Period Start" - 1 (source line 2914966)
      - Upstream CurrServContract."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: Text006
  - Incoming path 3: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = False -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True
    - InvFrom := CurrServContract."Starting Date" (source line 2914970)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - InvTo := CurrServContract."Next Invoice Date" - 1 (source line 2914964)
      - Upstream CurrServContract."Next Invoice Date" has no tracked assignment on this path
    - Unresolved incoming values: Text006
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CurrServContract.Prepaid
- Source: AllObjects.txt:2914999
- Table field references:
  - CurrServContract -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True
    - Unresolved incoming values: CurrServContract.Prepaid
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True
    - Unresolved incoming values: CurrServContract.Prepaid
  - Incoming path 3: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = False -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True
    - Unresolved incoming values: CurrServContract.Prepaid
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrServContract."Contract Lines on Invoice"
- Source: AllObjects.txt:2915005
- Table field references:
  - CurrServContract -> Table 5965 (Service Contract Header).Contract Lines on Invoice [Field 56, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True
    - Unresolved incoming values: CurrServContract."Contract Lines on Invoice"
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True
    - Unresolved incoming values: CurrServContract."Contract Lines on Invoice"
  - Incoming path 3: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = False -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True
    - Unresolved incoming values: CurrServContract."Contract Lines on Invoice"
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: AllObjects.txt:2915010
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True -> IF (CurrServContract."Contract Lines on Invoice") = True
  - Incoming path 2: IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True -> IF (CurrServContract."Contract Lines on Invoice") = True
  - Incoming path 3: IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = False -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True -> IF (CurrServContract."Contract Lines on Invoice") = True
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" <> 0D
- Source: AllObjects.txt:2915018
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Invoiced to Date [Field 18, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True -> IF (CurrServContract."Contract Lines on Invoice") = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - Incoming path 2: IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True -> IF (CurrServContract."Contract Lines on Invoice") = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - Incoming path 3: IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = False -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True -> IF (CurrServContract."Contract Lines on Invoice") = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" <> CALCDATE('<CM>',ServContractLine."Invoiced to Date")
- Source: AllObjects.txt:2915019
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Invoiced to Date [Field 18, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True -> IF (CurrServContract."Contract Lines on Invoice") = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - Incoming path 2: IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True -> IF (CurrServContract."Contract Lines on Invoice") = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - Incoming path 3: IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True -> IF (CurrServContract."Contract Lines on Invoice") = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.InitCodeUnit

IF condition: FINDLAST
- Source: AllObjects.txt:2915067
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceRegister.FINDLAST
- Source: AllObjects.txt:2915074
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: ServiceRegister.FINDLAST
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: ServiceRegister.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CalcContractAmount

IF condition: ServContractHeader."Expiration Date" <> 0D
- Source: AllObjects.txt:2914901
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Expiration Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Expiration Date" < PeriodStarts
- Source: AllObjects.txt:2914902
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractHeader."Expiration Date", PeriodStarts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expiration Date" <= PeriodEnds)
- Source: AllObjects.txt:2914904
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True
    - Unresolved incoming values: ServContractHeader."Expiration Date", PeriodStarts, PeriodEnds
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False
    - Unresolved incoming values: ServContractHeader."Expiration Date", PeriodStarts, PeriodEnds
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid
- Source: AllObjects.txt:2914913
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True
    - Unresolved incoming values: ServContractHeader.Prepaid
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True
    - Unresolved incoming values: ServContractHeader.Prepaid
  - Incoming path 3: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False
    - Unresolved incoming values: ServContractHeader.Prepaid
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Last Invoice Date" <> 0D
- Source: AllObjects.txt:2914916
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Last Invoice Date [Field 33, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = False
    - Unresolved incoming values: ServContractHeader."Last Invoice Date"
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = False
    - Unresolved incoming values: ServContractHeader."Last Invoice Date"
  - Incoming path 3: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = False
    - Unresolved incoming values: ServContractHeader."Last Invoice Date"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: AllObjects.txt:2914919
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True
  - Incoming path 3: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" = 0D
- Source: AllObjects.txt:2914922
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Invoiced to Date [Field 18, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - Incoming path 3: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Contract Expiration Date" <> 0D
- Source: AllObjects.txt:2914927
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Contract Expiration Date" < PeriodStarts
- Source: AllObjects.txt:2914928
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - Incoming path 2: IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - Incoming path 3: IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Contract Expiration Date" >= PeriodStarts) AND                  (ServContractLine."Contract Expiration Date" <= PeriodEnds)
- Source: AllObjects.txt:2914931
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = False
    - PeriodEnds := ServContractHeader."Expiration Date" (source line 2914907)
      - Upstream ServContractHeader."Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - Incoming path 2: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = False
    - PeriodEnds := ServContractHeader."Expiration Date" (source line 2914907)
      - Upstream ServContractHeader."Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - Incoming path 3: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = False
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts, PeriodEnds
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContractLineIncluded
- Source: AllObjects.txt:2914938
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = True
    - ContractLineIncluded := FALSE (source line 2914929)
  - Incoming path 2: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = True
    - ContractLineIncluded := FALSE (source line 2914929)
  - Incoming path 3: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = True
    - ContractLineIncluded := FALSE (source line 2914929)
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CheckDimComb

IF condition: NOT DimMgt.CheckDimIDComb(ServContract."Dimension Set ID")
- Source: AllObjects.txt:2915106
- Table field references:
  - ServContract -> Table 5965 (Service Contract Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContract."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineNo = 0
- Source: AllObjects.txt:2915107
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimMgt.CheckDimIDComb(ServContract."Dimension Set ID")) = True
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CheckDimValuePosting

IF condition: LineNo = 0
- Source: AllObjects.txt:2915118
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,ServContract."Dimension Set ID")
- Source: AllObjects.txt:2915127
- Table field references:
  - ServContract -> Table 5965 (Service Contract Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo = 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, ServContract."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CheckIfServiceExist

IF condition: ServContractLine.FINDFIRST
- Source: AllObjects.txt:2915193
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateAllServLines

IF condition: NOT "Contract Lines on Invoice"
- Source: AllObjects.txt:2915149
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: AllObjects.txt:2915151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "Contract Lines on Invoice") = True
  - Incoming path 2: IF (NOT "Contract Lines on Invoice") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceApplyEntry <> 0
- Source: AllObjects.txt:2915169
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "Contract Lines on Invoice") = True -> IF (ServContractLine.FIND('-')) = True
    - ServiceApplyEntry := CreateServiceLedgerEntry(                   ServHeader,"Contract Type","Contract No.",InvoiceFrom,InvoiceTo,InvoicedAmount,FALSE,FALSE,                   InvAmountRounded,ServContractLine."Line No.") (source line 2915164)
      - Upstream ServHeader has no tracked assignment on this path
  - Incoming path 2: IF (NOT "Contract Lines on Invoice") = False -> IF (ServContractLine.FIND('-')) = True
    - ServiceApplyEntry := CreateServiceLedgerEntry(                   ServHeader,"Contract Type","Contract No.",InvoiceFrom,InvoiceTo,InvoicedAmount,FALSE,FALSE,                   InvAmountRounded,ServContractLine."Line No.") (source line 2915164)
      - Upstream ServHeader has no tracked assignment on this path
  - Incoming path 3: IF (NOT "Contract Lines on Invoice") = True -> IF (ServContractLine.FIND('-')) = False
    - ServiceApplyEntry := CreateServiceLedgerEntry(                   ServHeader,"Contract Type","Contract No.",InvoiceFrom,InvoiceTo,InvoicedAmount,FALSE,FALSE,                   InvAmountRounded,ServContractLine."Line No.") (source line 2915164)
      - Upstream ServHeader has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateDetailedServLine

IF condition: ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None
- Source: AllObjects.txt:2914330
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDLAST
- Source: AllObjects.txt:2914336
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServLine.FINDLAST
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstLine OR NewContract
- Source: AllObjects.txt:2914347
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: FirstLine, NewContract
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: FirstLine, NewContract
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False
    - FirstLine := TRUE (source line 2914340)
    - NewContract := TRUE (source line 2914341)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstLine
- Source: AllObjects.txt:2914350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True
    - Unresolved incoming values: FirstLine
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True
    - Unresolved incoming values: FirstLine
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True
    - FirstLine := TRUE (source line 2914340)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Line Inv. Text Code" <> ''
- Source: AllObjects.txt:2914357
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Contract Line Inv. Text Code [Field 16, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True
    - Unresolved incoming values: ServMgtSetup."Contract Line Inv. Text Code"
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True
    - Unresolved incoming values: ServMgtSetup."Contract Line Inv. Text Code"
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True
    - Unresolved incoming values: ServMgtSetup."Contract Line Inv. Text Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewContract
- Source: AllObjects.txt:2914365
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True
    - Unresolved incoming values: NewContract
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True
    - Unresolved incoming values: NewContract
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True
    - NewContract := TRUE (source line 2914341)
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Inv. Line Text Code" <> ''
- Source: AllObjects.txt:2914372
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Contract Inv. Line Text Code [Field 15, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Line Text Code"
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Line Text Code"
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Line Text Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(TempServLineDescription) > MAXSTRLEN(ServLine.Description)
- Source: AllObjects.txt:2914375
- Table field references:
  - ServLine -> Table 5902 (Service Line).Description [Field 11, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 2914374)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 2: IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 2914374)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 3: IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 2914374)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateHeadingServLine

IF condition: ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None
- Source: AllObjects.txt:2915365
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDLAST
- Source: AllObjects.txt:2915371
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServLine.FINDLAST
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Inv. Line Text Code" <> ''
- Source: AllObjects.txt:2915382
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Contract Inv. Line Text Code [Field 15, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Line Text Code"
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Line Text Code"
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Line Text Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(TempServLineDescription) > MAXSTRLEN(ServLine.Description)
- Source: AllObjects.txt:2915385
- Table field references:
  - ServLine -> Table 5902 (Service Line).Description [Field 11, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 2915384)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 2915384)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 2915384)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateServHeader

IF condition: ServContract2."Invoice Period" = ServContract2."Invoice Period"::None
- Source: AllObjects.txt:2914184
- Table field references:
  - ServContract2 -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContract2."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDate = 0D
- Source: AllObjects.txt:2914187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True
    - Unresolved incoming values: PostDate
  - Incoming path 2: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = False
    - Unresolved incoming values: PostDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ContractExists
- Source: AllObjects.txt:2914225
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True -> IF (PostDate = 0D) = True
    - Unresolved incoming values: ContractExists
  - Incoming path 2: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = False -> IF (PostDate = 0D) = True
    - Unresolved incoming values: ContractExists
  - Incoming path 3: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True -> IF (PostDate = 0D) = False
    - Unresolved incoming values: ContractExists
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServHeader2."Customer No." = ServContract2."Customer No."
- Source: AllObjects.txt:2914226
- Table field references:
  - ServHeader2 -> Table 5900 (Service Header).Customer No. [Field 2, Code20]
  - ServContract2 -> Table 5965 (Service Contract Header).Customer No. [Field 7, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True -> IF (PostDate = 0D) = True -> IF (NOT ContractExists) = True
    - Unresolved incoming values: ServHeader2."Customer No.", ServContract2."Customer No."
  - Incoming path 2: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = False -> IF (PostDate = 0D) = True -> IF (NOT ContractExists) = True
    - Unresolved incoming values: ServHeader2."Customer No.", ServContract2."Customer No."
  - Incoming path 3: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True -> IF (PostDate = 0D) = False -> IF (NOT ContractExists) = True
    - Unresolved incoming values: ServHeader2."Customer No.", ServContract2."Customer No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Bill-to/Sell-to VAT Calc." = GLSetup."Bill-to/Sell-to VAT Calc."::"Bill-to/Pay-to No."
- Source: AllObjects.txt:2914233
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Bill-to/Sell-to VAT Calc. [Field 103, Option]
- Option member: Bill-to/Sell-to VAT Calc.::Bill-to/Pay-to No. - resolved; allowed values: Bill-to/Pay-to No., Sell-to/Buy-from No.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True -> IF (PostDate = 0D) = True -> IF (NOT ContractExists) = True -> IF (ServHeader2."Customer No." = ServContract2."Customer No.") = True
    - Unresolved incoming values: GLSetup."Bill-to/Sell-to VAT Calc."
  - Incoming path 2: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = False -> IF (PostDate = 0D) = True -> IF (NOT ContractExists) = True -> IF (ServHeader2."Customer No." = ServContract2."Customer No.") = True
    - Unresolved incoming values: GLSetup."Bill-to/Sell-to VAT Calc."
  - Incoming path 3: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True -> IF (PostDate = 0D) = False -> IF (NOT ContractExists) = True -> IF (ServHeader2."Customer No." = ServContract2."Customer No.") = True
    - Unresolved incoming values: GLSetup."Bill-to/Sell-to VAT Calc."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateServiceLedgerEntry

IF condition: NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None)
- Source: AllObjects.txt:2913902
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ServiceContractHeaderFound := ServContractHeader.GET(ContractType,ContractNo) (source line 2913901)
      - Upstream ContractType has no tracked assignment on this path
      - Upstream ContractNo has no tracked assignment on this path
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid AND NOT SigningContract
- Source: AllObjects.txt:2913912
- Table field references:
  - ServContractHeader.Prepaid AND NOT SigningContract: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SigningContract
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SigningContract
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddingNewLines
- Source: AllObjects.txt:2913918
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True
    - Unresolved incoming values: AddingNewLines
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True
    - Unresolved incoming values: AddingNewLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: AllObjects.txt:2913922
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True
  - Incoming path 3: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contract Expiration Date" = 0D)
- Source: AllObjects.txt:2913927
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Contract Expiration Date" <> 0D
- Source: AllObjects.txt:2913938
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate
- Source: AllObjects.txt:2913939
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", WDate
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", WDate
  - Incoming path 3: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", WDate
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contract Expiration Date" <> 0D)
- Source: AllObjects.txt:2913944
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True
    - WDate := InvTo (source line 2913943)
      - Upstream InvTo has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True
    - WDate := InvTo (source line 2913943)
      - Upstream InvTo has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True
    - WDate := InvTo (source line 2913943)
      - Upstream InvTo has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DueDate <> CALCDATE('<CM>',DueDate)
- Source: AllObjects.txt:2913954
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True
    - Unresolved incoming values: DueDate
  - Incoming path 2: IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True
    - Unresolved incoming values: DueDate
  - Incoming path 3: IF (AddingNewLines) = False -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True
    - Unresolved incoming values: DueDate
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckMParts AND (NoOfPayments > 1)
- Source: AllObjects.txt:2913964
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True -> IF (DueDate <> CALCDATE('<CM>',DueDate)) = True
    - Unresolved incoming values: CheckMParts, NoOfPayments
  - Incoming path 2: IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True -> IF (DueDate <> CALCDATE('<CM>',DueDate)) = True
    - Unresolved incoming values: CheckMParts, NoOfPayments
  - Incoming path 3: IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True -> IF (DueDate <> CALCDATE('<CM>',DueDate)) = True
    - Unresolved incoming values: CheckMParts, NoOfPayments
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddingNewLines
- Source: AllObjects.txt:2913967
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True -> IF (DueDate <> CALCDATE('<CM>',DueDate)) = True -> IF (CheckMParts AND (NoOfPayments > 1)) = True
    - Unresolved incoming values: AddingNewLines
  - Incoming path 2: IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True -> IF (DueDate <> CALCDATE('<CM>',DueDate)) = True -> IF (CheckMParts AND (NoOfPayments > 1)) = True
    - Unresolved incoming values: AddingNewLines
  - Incoming path 3: IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True -> IF (DueDate <> CALCDATE('<CM>',DueDate)) = True -> IF (CheckMParts AND (NoOfPayments > 1)) = True
    - Unresolved incoming values: AddingNewLines
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Days <> 0
- Source: AllObjects.txt:2913997
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Days
  - Incoming path 2: CASE 
    - Unresolved incoming values: Days
  - Incoming path 3: CASE 
    - Unresolved incoming values: Days
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")
- Source: AllObjects.txt:2913998
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Type [Field 1, Option]
  - ServContractLine -> Table 5964 (Service Contract Line).Contract No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Days <> 0) = True
    - Unresolved incoming values: ServContractLine."Contract Type", ServContractLine."Contract No."
  - Incoming path 2: CASE  -> IF (Days <> 0) = True
    - Unresolved incoming values: ServContractLine."Contract Type", ServContractLine."Contract No."
  - Incoming path 3: CASE  -> IF (Days <> 0) = True
    - Unresolved incoming values: ServContractLine."Contract Type", ServContractLine."Contract No."
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddingNewLines
- Source: AllObjects.txt:2914062
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: AddingNewLines
  - Incoming path 2: CASE  -> IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: AddingNewLines
  - Incoming path 3: CASE  -> IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: AddingNewLines
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SigningContract
- Source: AllObjects.txt:2914065
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = False
    - Unresolved incoming values: SigningContract
  - Incoming path 2: CASE  -> IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = False
    - Unresolved incoming values: SigningContract
  - Incoming path 3: CASE  -> IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = False
    - Unresolved incoming values: SigningContract
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Last Invoice Date" <> 0D
- Source: AllObjects.txt:2914066
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Last Invoice Date [Field 33, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = False -> IF (NOT SigningContract) = True
    - Unresolved incoming values: ServContractHeader."Last Invoice Date"
  - Incoming path 2: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = False -> IF (NOT SigningContract) = True
    - Unresolved incoming values: ServContractHeader."Last Invoice Date"
  - Incoming path 3: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = False -> IF (NOT SigningContract) = True
    - Unresolved incoming values: ServContractHeader."Last Invoice Date"
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: AllObjects.txt:2914076
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE 
  - Incoming path 2: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE 
  - Incoming path 3: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE 
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to Date" <> CALCDATE('<CM>',ServContractLine."Invoiced to Date"))
- Source: AllObjects.txt:2914082
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Invoiced to Date [Field 18, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - Incoming path 2: IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - Incoming path 3: IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Contract Expiration Date" = 0D)) AND ProcessSigningSLECreation
- Source: AllObjects.txt:2914088
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE 
    - ProcessSigningSLECreation := TRUE (source line 2914085)
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE 
    - ProcessSigningSLECreation := TRUE (source line 2914085)
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE 
    - ProcessSigningSLECreation := TRUE (source line 2914085)
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Contract Expiration Date" >= InvFrom) AND                  (ServContractLine."Contract Expiration Date" < InvTo)
- Source: AllObjects.txt:2914091
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", InvFrom, InvTo
  - Incoming path 2: CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", InvFrom, InvTo
  - Incoming path 3: CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", InvFrom, InvTo
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LineInvFrom <> 0D) AND (LineInvFrom <= InvTo)
- Source: AllObjects.txt:2914099
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True -> IF ((ServContractLine."Contract Expiration Date" >= InvFrom) AND                  (ServContractLine."Co…) = True -> CASE 
    - LineInvFrom := CountLineInvFrom(SigningContract,ServContractLine,InvFrom) (source line 2914098)
      - Upstream SigningContract has no tracked assignment on this path
      - Upstream ServContractLine has no tracked assignment on this path
    - Unresolved incoming values: InvTo
  - Incoming path 2: CASE  -> CASE 
    - LineInvFrom := CountLineInvFrom(SigningContract,ServContractLine,InvFrom) (source line 2914098)
      - Upstream SigningContract has no tracked assignment on this path
      - Upstream ServContractLine has no tracked assignment on this path
    - Unresolved incoming values: InvTo
  - Incoming path 3: IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True -> IF ((ServContractLine."Contract Expiration Date" >= InvFrom) AND                  (ServContractLine."Co…) = True -> CASE 
    - LineInvFrom := CountLineInvFrom(SigningContract,ServContractLine,InvFrom) (source line 2914098)
      - Upstream SigningContract has no tracked assignment on this path
      - Upstream ServContractLine has no tracked assignment on this path
    - Unresolved incoming values: InvTo
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLedgEntry.GET(LastEntry) AND (NOT YearContractCorrection)
- Source: AllObjects.txt:2914146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: LastEntry, YearContractCorrection
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: LastEntry, YearContractCorrection
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: LastEntry, YearContractCorrection
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateServLine

IF condition: ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None
- Source: AllObjects.txt:2914268
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDLAST
- Source: AllObjects.txt:2914274
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServLine.FINDLAST
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid AND NOT SignningContract
- Source: AllObjects.txt:2914277
- Table field references:
  - ServContractHeader.Prepaid AND NOT SignningContract: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SignningContract
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SignningContract
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SignningContract
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceLedgerEntry.GET(ServiceApplyEntry)
- Source: AllObjects.txt:2914292
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (ServContractHeader.Prepaid AND NOT SignningContract) = True
    - Unresolved incoming values: ServiceApplyEntry
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (ServContractHeader.Prepaid AND NOT SignningContract) = True
    - Unresolved incoming values: ServiceApplyEntry
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (ServContractHeader.Prepaid AND NOT SignningContract) = True
    - Unresolved incoming values: ServiceApplyEntry
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceLedgerEntry.FINDSET
- Source: AllObjects.txt:2914294
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (ServContractHeader.Prepaid AND NOT SignningContract) = True -> IF (ServiceLedgerEntry.GET(ServiceApplyEntry)) = True
    - Unresolved incoming values: ServiceLedgerEntry.FINDSET
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (ServContractHeader.Prepaid AND NOT SignningContract) = True -> IF (ServiceLedgerEntry.GET(ServiceApplyEntry)) = True
    - Unresolved incoming values: ServiceLedgerEntry.FINDSET
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (ServContractHeader.Prepaid AND NOT SignningContract) = True -> IF (ServiceLedgerEntry.GET(ServiceApplyEntry)) = True
    - Unresolved incoming values: ServiceLedgerEntry.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 15 — G/L Account | READ | 4 | 0 |
| Table 18 — Customer | READ | 9 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 4 | 0 |
| Table 5902 — Service Line | READ | 12 | 0 |
| Table 5907 — Service Ledger Entry | READ | 24 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 7 | 0 |
| Table 5934 — Service Register | READ | 1 | 0 |
| Table 5936 — Service Document Register | READ | 5 | 0 |
| Table 5940 — Service Item | READ | 6 | 0 |
| Table 5964 — Service Contract Line | READ | 61 | 0 |
| Table 5965 — Service Contract Header | READ | 15 | 0 |
| Table 5973 — Service Contract Account Group | READ | 4 | 0 |
| Table 7 — Standard Text | READ | 6 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 2 | 0 |
| Table 167 — Job | REF | 2 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 5714 — Responsibility Center | REF | 4 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 2 | 0 |
| Table 5965 — Service Contract Header | SOURCE | 1 | 0 |
| Table 15 — G/L Account | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 8 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 3 | 0 |
| Table 4 — Currency | VAR | 5 | 0 |
| Table 5900 — Service Header | VAR | 13 | 0 |
| Table 5902 — Service Line | VAR | 2 | 0 |
| Table 5907 — Service Ledger Entry | VAR | 13 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 5934 — Service Register | VAR | 1 | 0 |
| Table 5936 — Service Document Register | VAR | 3 | 0 |
| Table 5940 — Service Item | VAR | 6 | 0 |
| Table 5964 — Service Contract Line | VAR | 15 | 0 |
| Table 5965 — Service Contract Header | VAR | 33 | 0 |
| Table 5967 — Contract Change Log | VAR | 1 | 0 |
| Table 5973 — Service Contract Account Group | VAR | 2 | 0 |
| Table 7 — Standard Text | VAR | 5 | 0 |
| Table 98 — General Ledger Setup | VAR | 2 | 0 |
| Table 5900 — Service Header | WRITE | 4 | 0 |
| Table 5902 — Service Line | WRITE | 8 | 0 |
| Table 5907 — Service Ledger Entry | WRITE | 6 | 0 |
| Table 5934 — Service Register | WRITE | 1 | 0 |
| Table 5940 — Service Item | WRITE | 3 | 0 |
| Table 5964 — Service Contract Line | WRITE | 3 | 0 |
| Table 5965 — Service Contract Header | WRITE | 4 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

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

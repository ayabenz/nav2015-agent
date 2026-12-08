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
  - Evidence: `Codeunit5940.txt:69` — `ServContractToInvoice.TESTFIELD("Change Status",ServContractToInvoice."Change Status"::Locked);`
- **error** — IF (InvoicedAmount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:78` — `ERROR(Text007);`
- **error** — IF (NOT CheckIfServiceExist(ServContractToInvoice)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:92-95` — `ERROR(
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
  - Evidence: `Codeunit5940.txt:1190` — `CurrServContract.TESTFIELD("Change Status",CurrServContract."Change Status"::Locked);`
- **exit** — IF ((CurrServContract."Last Invoice Date" = 0D) AND
         (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")) THEN → IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1200` — `EXIT;`
- **record_filter** — IF ((CurrServContract."Last Invoice Date" = 0D) AND
         (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")) ELSE → IF (CurrServContract."Last Invoice Period End" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1205` — `ServContractLine.RESET;`
- **record_filter** — IF ((CurrServContract."Last Invoice Date" = 0D) AND
         (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")) ELSE → IF (CurrServContract."Last Invoice Period End" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1206` — `ServContractLine.SETRANGE("Contract Type",CurrServContract."Contract Type");`
- **record_filter** — IF ((CurrServContract."Last Invoice Date" = 0D) AND
         (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")) ELSE → IF (CurrServContract."Last Invoice Period End" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1207` — `ServContractLine.SETRANGE("Contract No.",CurrServContract."Contract No.");`
- **record_filter** — IF ((CurrServContract."Last Invoice Date" = 0D) AND
         (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")) ELSE → IF (CurrServContract."Last Invoice Period End" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1208` — `ServContractLine.SETRANGE("Invoiced to Date",0D);`
- **record_filter** — IF ((CurrServContract."Last Invoice Date" = 0D) AND
         (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")) ELSE → IF (CurrServContract."Last Invoice Period End" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1209` — `ServContractLine.SETFILTER("Starting Date",'<=%1',InvTo);`
- **exit** — IF ((InvFrom = 0D) OR (InvFrom > InvTo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1221` — `EXIT;`
- **record_lookup** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1225` — `ServHeader.GET(ServHeader."Document Type"::Invoice,InvoiceNo);`
- **record_lookup** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1226` — `ServMgtSetup.GET;`
- **record_validation** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN → IF (NOT CurrServContract.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1228` — `CurrServContract.VALIDATE("Last Invoice Date",InvTo)`
- **record_validation** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN → IF (NOT CurrServContract.Prepaid) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1231` — `CurrServContract.VALIDATE("Last Invoice Period End",InvTo);`
- **record_filter** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN → IF (CurrServContract."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1234` — `ServContractLine.RESET;`
- **record_filter** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN → IF (CurrServContract."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1235` — `ServContractLine.SETRANGE("Contract Type",CurrServContract."Contract Type");`
- **record_filter** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN → IF (CurrServContract."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1236` — `ServContractLine.SETRANGE("Contract No.",CurrServContract."Contract No.");`
- **record_filter** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN → IF (CurrServContract."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1237` — `ServContractLine.SETFILTER("Starting Date",'<=%1',InvTo);`
- **record_write** — IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1280` — `CurrServContract.MODIFY;`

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
  - Evidence: `Codeunit5940.txt:1323` — `ServiceRegister.INSERT;`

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
  - Evidence: `Codeunit5940.txt:1300` — `ServiceRegister.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1314` — `SourceCodeSetup.GET;`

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
  - Evidence: `Codeunit5940.txt:1131` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1138` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1139` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1140` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_filter** — IF (ServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1142` — `ServContractLine.SETFILTER("Starting Date",'<=%1',ServContractHeader."Next Invoice Date")`
- **record_filter** — IF (ServContractHeader.Prepaid) ELSE → IF (ServContractHeader."Last Invoice Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1146` — `ServContractLine.SETFILTER("Invoiced to Date",'%1|%2',ServContractHeader."Last Invoice Date",0D);`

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
  - Evidence: `Codeunit5940.txt:1336-1338` — `ERROR(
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
  - Evidence: `Codeunit5940.txt:1356-1358` — `ERROR(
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
  - Evidence: `Codeunit5940.txt:1415-1417` — `WITH ServContractHeader DO BEGIN
        IF "Invoice after Service" THEN BEGIN
          ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1418` — `ServContractLine.SETRANGE("Contract Type","Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1419` — `ServContractLine.SETRANGE("Contract No.","Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1420` — `ServContractLine.SETFILTER("Last Service Date",'<%1 | >%2',"Next Invoice Period Start","Next Invoice Period End");`
- **exit** — IF (ServContractLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1422` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1425` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit5940.txt:1372-1374` — `WITH ServContractToInvoice DO BEGIN
        IF ServHeader.GET(ServHeader."Document Type"::Invoice,InvNo) THEN BEGIN
          ServContractLine.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1372-1374` — `WITH ServContractToInvoice DO BEGIN
        IF ServHeader.GET(ServHeader."Document Type"::Invoice,InvNo) THEN BEGIN
          ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1375` — `ServContractLine.SETRANGE("Contract Type","Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1376` — `ServContractLine.SETRANGE("Contract No.","Contract No.");`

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
  - Evidence: `Codeunit5940.txt:557` — `ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:559` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:562` — `ServLine.SETRANGE("Document Type",ServLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:563` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:572` — `Cust.GET(ServContractHeader."Bill-to Customer No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:573` — `ServLine.RESET;`
- **record_lookup** — IF (FirstLine OR NewContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:576` — `ServMgtSetup.GET;`
- **record_lookup** — IF (FirstLine) THEN → IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:586` — `StdText.GET(ServMgtSetup."Contract Line Inv. Text Code");`
- **record_write** — IF (FirstLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:590` — `ServLine.INSERT;`
- **record_lookup** — IF (NewContract) THEN → IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:601` — `StdText.GET(ServMgtSetup."Contract Inv. Line Text Code");`
- **error** — IF (NewContract) THEN → IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN → IF (STRLEN(TempServLineDescription) > MAXSTRLEN(ServLine.Description)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:604-608` — `ERROR(
              Text013,
              ServLine.TABLECAPTION,ServLine.FIELDCAPTION(Description),
              StdText.TABLECAPTION,StdText.Code,StdText.FIELDCAPTION(Description),
              FORMAT(STRLEN(TempServLineDescription) - MAXSTRLEN(ServLine.Description)));`
- **record_write** — IF (NewContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:612` — `ServLine.INSERT;`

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
  - Evidence: `Codeunit5940.txt:1592` — `ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1594` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1597` — `ServLine.SETRANGE("Document Type",ServLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1598` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1601` — `Cust.GET(ServContractHeader."Bill-to Customer No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1602` — `ServMgtSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1603` — `ServLine.RESET;`
- **record_lookup** — IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1611` — `StdText.GET(ServMgtSetup."Contract Inv. Line Text Code");`
- **error** — IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN → IF (STRLEN(TempServLineDescription) > MAXSTRLEN(ServLine.Description)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1614-1616` — `ERROR(Text013,ServLine.TABLECAPTION,ServLine.FIELDCAPTION(Description),
            StdText.TABLECAPTION,StdText.Code,StdText.FIELDCAPTION(Description),
            FORMAT(STRLEN(TempServLineDescription) - MAXSTRLEN(ServLine.Description)));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1620` — `ServLine.INSERT;`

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
  - Evidence: `Codeunit5940.txt:413` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:422` — `ServMgtSetup.GET ;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:423` — `ServMgtSetup.TESTFIELD("Contract Invoice Nos.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:427` — `ServHeader2.INSERT(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:433` — `ServHeader2.VALIDATE("Bill-to Customer No.",ServContract2."Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:435` — `ServHeader2.VALIDATE("Ship-to Code",ServContract2."Ship-to Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:436` — `Cust.GET(ServHeader2."Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:441` — `Cust.TESTFIELD("Gen. Bus. Posting Group");`
- **record_validation** — IF (NOT ContractExists) THEN → IF (ServHeader2."Customer No." = ServContract2."Customer No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:455` — `ServHeader2.VALIDATE("Ship-to Code",ServContract2."Ship-to Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:456` — `ServHeader2.VALIDATE("Posting Date",PostDate);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:457` — `ServHeader2.VALIDATE("Document Date",PostDate);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:460` — `GLSetup.GET;`
- **record_lookup** — IF (GLSetup."Bill-to/Sell-to VAT Calc." = GLSetup."Bill-to/Sell-to VAT Calc."::"Bill-to/Pay-to No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:462` — `Cust2.GET(ServContract2."Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:470` — `ServHeader2.VALIDATE("Payment Terms Code",ServContract2."Payment Terms Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:476-477` — `ServHeader2.VALIDATE("Location Code",
        UserMgt.GetLocation(2,Cust."Location Code",ServContract2."Responsibility Center"));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:478` — `ServHeader2.MODIFY;`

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
  - Evidence: `Codeunit5940.txt:129` — `ServiceContractHeaderFound := ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:131` — `EXIT;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:133` — `ServContractHeader.CALCFIELDS("Calcd. Annual Amount");`
- **record_filter** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (AddingNewLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:147` — `ServContractLine.SETRANGE("New Line",TRUE)`
- **record_filter** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (AddingNewLines) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:149` — `ServContractLine.SETFILTER("Starting Date",'<=%1',ServContractHeader."Next Invoice Date");`
- **record_write** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (ServContractLine.FIND('-')) THEN → IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR
               (ServContractLine."Contract Expiration Date" = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:221` — `ServLedgEntry.INSERT;`
- **record_write** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (ServContractLine.FIND('-')) THEN → IF (Days <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:269` — `ServLedgEntry.INSERT;`
- **record_write** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (ServContractLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:276` — `ServContractLine.MODIFY;`
- **record_filter** — IF (AddingNewLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:291` — `ServContractLine.SETRANGE("New Line",TRUE)`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) THEN → IF (ServContractHeader."Last Invoice Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:295` — `ServContractLine.SETFILTER("Invoiced to Date",'%1|%2',ServContractHeader."Last Invoice Date",0D)`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) THEN → IF (ServContractHeader."Last Invoice Date" <> 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:297` — `ServContractLine.SETRANGE("Invoiced to Date",0D);`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:298` — `ServContractLine.SETFILTER("Starting Date",'<=%1',InvFrom);`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:300` — `ServContractLine.SETFILTER("Starting Date",'<=%1',InvTo);`
- **record_write** — IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR
                (ServContractLine."Contract Expiration Date" = 0D)) AND ProcessSigningSLECreation) THEN → IF ((LineInvFrom <> 0D) AND (LineInvFrom <= InvTo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:358` — `ServLedgEntry.INSERT;`
- **record_write** — IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR
                (ServContractLine."Contract Expiration Date" = 0D)) AND ProcessSigningSLECreation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:365` — `ServContractLine.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:369` — `ServLedgEntry.GET(FirstLineEntry);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:371` — `ServLedgEntry.MODIFY;`
- **record_write** — IF (ServLedgEntry.GET(LastEntry) AND (NOT YearContractCorrection)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:389` — `ServLedgEntry.MODIFY;`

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
  - Evidence: `Codeunit5940.txt:495` — `ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:497` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:499` — `ServLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:500` — `ServLine.SETRANGE("Document Type",ServLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:501` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:506` — `ServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:507` — `ServContractAccGr.GET(ServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:508` — `ServContractAccGr.TESTFIELD("Prepaid Contract Acc.");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:509` — `GlAcc.GET(ServContractAccGr."Prepaid Contract Acc.");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:510` — `GlAcc.TESTFIELD("Direct Posting");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:512` — `ServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:513` — `ServContractAccGr.GET(ServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:514` — `ServContractAccGr.TESTFIELD("Non-Prepaid Contract Acc.");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:515` — `GlAcc.GET(ServContractAccGr."Non-Prepaid Contract Acc.");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:516` — `GlAcc.TESTFIELD("Direct Posting");`
- **record_filter** — IF (ServiceLedgerEntry.GET(ServiceApplyEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:521` — `ServiceLedgerEntry.SETRANGE("Entry No.",ServiceApplyEntry,ServiceLedgerEntry."Apply Until Entry No.");`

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
- Source: Codeunit5940.txt:71
- Table field references:
  - ServContractToInvoice -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractToInvoice.Prepaid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoicedAmount = 0
- Source: Codeunit5940.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractToInvoice.Prepaid) = True
    - InvoicedAmount := CalcContractAmount(ServContractToInvoice,InvoiceFrom,InvoiceTo) (source line 75)
      - Upstream ServContractToInvoice has no tracked assignment on this path
      - Upstream InvoiceFrom has no tracked assignment on this path
  - Incoming path 2: IF (ServContractToInvoice.Prepaid) = False
    - InvoicedAmount := CalcContractAmount(ServContractToInvoice,InvoiceFrom,InvoiceTo) (source line 75)
      - Upstream ServContractToInvoice has no tracked assignment on this path
      - Upstream InvoiceFrom has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvNo = ''
- Source: Codeunit5940.txt:82
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractToInvoice.Prepaid) = True -> IF (InvoicedAmount = 0) = True
    - InvNo := CreateRemainingPeriodInvoice(ServContractToInvoice) (source line 80)
      - Upstream ServContractToInvoice has no tracked assignment on this path
  - Incoming path 2: IF (ServContractToInvoice.Prepaid) = False -> IF (InvoicedAmount = 0) = True
    - InvNo := CreateRemainingPeriodInvoice(ServContractToInvoice) (source line 80)
      - Upstream ServContractToInvoice has no tracked assignment on this path
  - Incoming path 3: IF (ServContractToInvoice.Prepaid) = True -> IF (InvoicedAmount = 0) = False
    - InvNo := CreateRemainingPeriodInvoice(ServContractToInvoice) (source line 80)
      - Upstream ServContractToInvoice has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoicingStartingPeriod
- Source: Codeunit5940.txt:85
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
- Source: Codeunit5940.txt:91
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
- Source: Codeunit5940.txt:1191
- Table field references:
  - CurrServContract -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrServContract.Prepaid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrServContract."Next Invoice Period Start")
- Source: Codeunit5940.txt:1195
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
- Source: Codeunit5940.txt:1199
- Table field references:
  - CurrServContract -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True
    - InvFrom := CurrServContract."Starting Date" (source line 1198)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - Unresolved incoming values: CurrServContract.Prepaid
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True
    - InvFrom := CurrServContract."Starting Date" (source line 1198)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - Unresolved incoming values: CurrServContract.Prepaid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrServContract."Last Invoice Period End" <> 0D
- Source: Codeunit5940.txt:1202
- Table field references:
  - CurrServContract -> Table 5965 (Service Contract Header).Last Invoice Period End [Field 5053, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False
    - Unresolved incoming values: CurrServContract."Last Invoice Period End"
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False
    - Unresolved incoming values: CurrServContract."Last Invoice Period End"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrServContract."Last Invoice Period End" <> CALCDATE('<CM>',CurrServContract."Last Invoice Period End")
- Source: Codeunit5940.txt:1203
- Table field references:
  - CurrServContract -> Table 5965 (Service Contract Header).Last Invoice Period End [Field 5053, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False -> IF (CurrServContract."Last Invoice Period End" <> 0D) = True
    - Unresolved incoming values: CurrServContract."Last Invoice Period End"
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False -> IF (CurrServContract."Last Invoice Period End" <> 0D) = True
    - Unresolved incoming values: CurrServContract."Last Invoice Period End"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: Codeunit5940.txt:1210
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False -> IF (CurrServContract."Last Invoice Period End" <> 0D) = True -> IF (CurrServContract."Last Invoice Period End" <> CALCDATE('<CM>',CurrServContract."Last Invoice Period…) = True
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False -> IF (CurrServContract."Last Invoice Period End" <> 0D) = True -> IF (CurrServContract."Last Invoice Period End" <> CALCDATE('<CM>',CurrServContract."Last Invoice Period…) = True
  - Incoming path 3: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = False -> IF (CurrServContract."Last Invoice Period End" <> 0D) = True -> IF (CurrServContract."Last Invoice Period End" <> CALCDATE('<CM>',CurrServContract."Last Invoice Period…) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InvFrom = 0D) OR (InvFrom > InvTo)
- Source: Codeunit5940.txt:1220
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True
    - InvFrom := CurrServContract."Starting Date" (source line 1198)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - InvTo := CurrServContract."Next Invoice Date" - 1 (source line 1192)
      - Upstream CurrServContract."Next Invoice Date" has no tracked assignment on this path
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True
    - InvFrom := CurrServContract."Starting Date" (source line 1198)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - InvTo := CurrServContract."Next Invoice Period Start" - 1 (source line 1194)
      - Upstream CurrServContract."Next Invoice Period Start" has no tracked assignment on this path
  - Incoming path 3: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = False
    - InvFrom := CurrServContract."Starting Date" (source line 1198)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - InvTo := CurrServContract."Next Invoice Date" - 1 (source line 1192)
      - Upstream CurrServContract."Next Invoice Date" has no tracked assignment on this path
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text006,TRUE,InvFrom,InvTo)
- Source: Codeunit5940.txt:1222
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True
    - InvFrom := CurrServContract."Starting Date" (source line 1198)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - InvTo := CurrServContract."Next Invoice Date" - 1 (source line 1192)
      - Upstream CurrServContract."Next Invoice Date" has no tracked assignment on this path
    - Unresolved incoming values: Text006
  - Incoming path 2: IF (CurrServContract.Prepaid) = False -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True
    - InvFrom := CurrServContract."Starting Date" (source line 1198)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - InvTo := CurrServContract."Next Invoice Period Start" - 1 (source line 1194)
      - Upstream CurrServContract."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: Text006
  - Incoming path 3: IF (CurrServContract.Prepaid) = True -> IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = False -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True
    - InvFrom := CurrServContract."Starting Date" (source line 1198)
      - Upstream CurrServContract."Starting Date" has no tracked assignment on this path
    - InvTo := CurrServContract."Next Invoice Date" - 1 (source line 1192)
      - Upstream CurrServContract."Next Invoice Date" has no tracked assignment on this path
    - Unresolved incoming values: Text006
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CurrServContract.Prepaid
- Source: Codeunit5940.txt:1227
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
- Source: Codeunit5940.txt:1233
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
- Source: Codeunit5940.txt:1238
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True -> IF (CurrServContract."Contract Lines on Invoice") = True
  - Incoming path 2: IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = True -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True -> IF (CurrServContract."Contract Lines on Invoice") = True
  - Incoming path 3: IF ((CurrServContract."Last Invoice Date" = 0D) AND          (CurrServContract."Starting Date" < CurrSe…) = True -> IF ((InvFrom = CALCDATE('<-CM>',InvFrom)) AND CurrServContract.Prepaid) = False -> IF ((InvFrom = 0D) OR (InvFrom > InvTo)) = True -> IF (CONFIRM(Text006,TRUE,InvFrom,InvTo)) = True -> IF (NOT CurrServContract.Prepaid) = True -> IF (CurrServContract."Contract Lines on Invoice") = True
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" <> 0D
- Source: Codeunit5940.txt:1246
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
- Source: Codeunit5940.txt:1247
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
- Source: Codeunit5940.txt:1295
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceRegister.FINDLAST
- Source: Codeunit5940.txt:1302
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: ServiceRegister.FINDLAST
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: ServiceRegister.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CalcContractAmount

IF condition: ServContractHeader."Expiration Date" <> 0D
- Source: Codeunit5940.txt:1129
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Expiration Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Expiration Date" < PeriodStarts
- Source: Codeunit5940.txt:1130
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractHeader."Expiration Date", PeriodStarts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expiration Date" <= PeriodEnds)
- Source: Codeunit5940.txt:1132
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True
    - Unresolved incoming values: ServContractHeader."Expiration Date", PeriodStarts, PeriodEnds
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False
    - Unresolved incoming values: ServContractHeader."Expiration Date", PeriodStarts, PeriodEnds
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid
- Source: Codeunit5940.txt:1141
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
- Source: Codeunit5940.txt:1144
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
- Source: Codeunit5940.txt:1147
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True
  - Incoming path 3: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" = 0D
- Source: Codeunit5940.txt:1150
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
- Source: Codeunit5940.txt:1155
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
- Source: Codeunit5940.txt:1156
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
- Source: Codeunit5940.txt:1159
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = False
    - PeriodEnds := ServContractHeader."Expiration Date" (source line 1135)
      - Upstream ServContractHeader."Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - Incoming path 2: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = False
    - PeriodEnds := ServContractHeader."Expiration Date" (source line 1135)
      - Upstream ServContractHeader."Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - Incoming path 3: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = False
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts, PeriodEnds
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContractLineIncluded
- Source: Codeunit5940.txt:1166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = True
    - ContractLineIncluded := FALSE (source line 1157)
  - Incoming path 2: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = True
    - ContractLineIncluded := FALSE (source line 1157)
  - Incoming path 3: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = True
    - ContractLineIncluded := FALSE (source line 1157)
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CheckDimComb

IF condition: NOT DimMgt.CheckDimIDComb(ServContract."Dimension Set ID")
- Source: Codeunit5940.txt:1334
- Table field references:
  - ServContract -> Table 5965 (Service Contract Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContract."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineNo = 0
- Source: Codeunit5940.txt:1335
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimMgt.CheckDimIDComb(ServContract."Dimension Set ID")) = True
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CheckDimValuePosting

IF condition: LineNo = 0
- Source: Codeunit5940.txt:1346
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,ServContract."Dimension Set ID")
- Source: Codeunit5940.txt:1355
- Table field references:
  - ServContract -> Table 5965 (Service Contract Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo = 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, ServContract."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CheckIfServiceExist

IF condition: ServContractLine.FINDFIRST
- Source: Codeunit5940.txt:1421
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateAllServLines

IF condition: NOT "Contract Lines on Invoice"
- Source: Codeunit5940.txt:1377
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: Codeunit5940.txt:1379
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "Contract Lines on Invoice") = True
  - Incoming path 2: IF (NOT "Contract Lines on Invoice") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceApplyEntry <> 0
- Source: Codeunit5940.txt:1397
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "Contract Lines on Invoice") = True -> IF (ServContractLine.FIND('-')) = True
    - ServiceApplyEntry := CreateServiceLedgerEntry(                   ServHeader,"Contract Type","Contract No.",InvoiceFrom,InvoiceTo,InvoicedAmount,FALSE,FALSE,                   InvAmountRounded,ServContractLine."Line No.") (source line 1392)
      - Upstream ServHeader has no tracked assignment on this path
  - Incoming path 2: IF (NOT "Contract Lines on Invoice") = False -> IF (ServContractLine.FIND('-')) = True
    - ServiceApplyEntry := CreateServiceLedgerEntry(                   ServHeader,"Contract Type","Contract No.",InvoiceFrom,InvoiceTo,InvoicedAmount,FALSE,FALSE,                   InvAmountRounded,ServContractLine."Line No.") (source line 1392)
      - Upstream ServHeader has no tracked assignment on this path
  - Incoming path 3: IF (NOT "Contract Lines on Invoice") = True -> IF (ServContractLine.FIND('-')) = False
    - ServiceApplyEntry := CreateServiceLedgerEntry(                   ServHeader,"Contract Type","Contract No.",InvoiceFrom,InvoiceTo,InvoicedAmount,FALSE,FALSE,                   InvAmountRounded,ServContractLine."Line No.") (source line 1392)
      - Upstream ServHeader has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateDetailedServLine

IF condition: ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None
- Source: Codeunit5940.txt:558
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDLAST
- Source: Codeunit5940.txt:564
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServLine.FINDLAST
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstLine OR NewContract
- Source: Codeunit5940.txt:575
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: FirstLine, NewContract
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: FirstLine, NewContract
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False
    - FirstLine := TRUE (source line 568)
    - NewContract := TRUE (source line 569)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstLine
- Source: Codeunit5940.txt:578
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True
    - Unresolved incoming values: FirstLine
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True
    - Unresolved incoming values: FirstLine
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True
    - FirstLine := TRUE (source line 568)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Line Inv. Text Code" <> ''
- Source: Codeunit5940.txt:585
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
- Source: Codeunit5940.txt:593
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True
    - Unresolved incoming values: NewContract
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True
    - Unresolved incoming values: NewContract
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True
    - NewContract := TRUE (source line 569)
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Inv. Line Text Code" <> ''
- Source: Codeunit5940.txt:600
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
- Source: Codeunit5940.txt:603
- Table field references:
  - ServLine -> Table 5902 (Service Line).Description [Field 11, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 602)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 2: IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 602)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 3: IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 602)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateHeadingServLine

IF condition: ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None
- Source: Codeunit5940.txt:1593
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDLAST
- Source: Codeunit5940.txt:1599
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServLine.FINDLAST
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Inv. Line Text Code" <> ''
- Source: Codeunit5940.txt:1610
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
- Source: Codeunit5940.txt:1613
- Table field references:
  - ServLine -> Table 5902 (Service Line).Description [Field 11, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 1612)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 1612)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 1612)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateServHeader

IF condition: ServContract2."Invoice Period" = ServContract2."Invoice Period"::None
- Source: Codeunit5940.txt:412
- Table field references:
  - ServContract2 -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContract2."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDate = 0D
- Source: Codeunit5940.txt:415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True
    - Unresolved incoming values: PostDate
  - Incoming path 2: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = False
    - Unresolved incoming values: PostDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ContractExists
- Source: Codeunit5940.txt:453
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
- Source: Codeunit5940.txt:454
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
- Source: Codeunit5940.txt:461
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
- Source: Codeunit5940.txt:130
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ServiceContractHeaderFound := ServContractHeader.GET(ContractType,ContractNo) (source line 129)
      - Upstream ContractType has no tracked assignment on this path
      - Upstream ContractNo has no tracked assignment on this path
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid AND NOT SigningContract
- Source: Codeunit5940.txt:140
- Table field references:
  - ServContractHeader.Prepaid AND NOT SigningContract: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SigningContract
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SigningContract
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddingNewLines
- Source: Codeunit5940.txt:146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True
    - Unresolved incoming values: AddingNewLines
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True
    - Unresolved incoming values: AddingNewLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: Codeunit5940.txt:150
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True
  - Incoming path 3: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contract Expiration Date" = 0D)
- Source: Codeunit5940.txt:155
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
- Source: Codeunit5940.txt:166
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
- Source: Codeunit5940.txt:167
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
- Source: Codeunit5940.txt:172
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True
    - WDate := InvTo (source line 171)
      - Upstream InvTo has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True
    - WDate := InvTo (source line 171)
      - Upstream InvTo has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True
    - WDate := InvTo (source line 171)
      - Upstream InvTo has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DueDate <> CALCDATE('<CM>',DueDate)
- Source: Codeunit5940.txt:182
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
- Source: Codeunit5940.txt:192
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
- Source: Codeunit5940.txt:195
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
- Source: Codeunit5940.txt:225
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
- Source: Codeunit5940.txt:226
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
- Source: Codeunit5940.txt:290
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
- Source: Codeunit5940.txt:293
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
- Source: Codeunit5940.txt:294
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
- Source: Codeunit5940.txt:304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE 
  - Incoming path 2: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE 
  - Incoming path 3: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE 
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to Date" <> CALCDATE('<CM>',ServContractLine."Invoiced to Date"))
- Source: Codeunit5940.txt:310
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
- Source: Codeunit5940.txt:316
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE 
    - ProcessSigningSLECreation := TRUE (source line 313)
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE 
    - ProcessSigningSLECreation := TRUE (source line 313)
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE 
    - ProcessSigningSLECreation := TRUE (source line 313)
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Contract Expiration Date" >= InvFrom) AND                  (ServContractLine."Contract Expiration Date" < InvTo)
- Source: Codeunit5940.txt:319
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
- Source: Codeunit5940.txt:327
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True -> IF ((ServContractLine."Contract Expiration Date" >= InvFrom) AND                  (ServContractLine."Co…) = True -> CASE 
    - LineInvFrom := CountLineInvFrom(SigningContract,ServContractLine,InvFrom) (source line 326)
      - Upstream SigningContract has no tracked assignment on this path
      - Upstream ServContractLine has no tracked assignment on this path
    - Unresolved incoming values: InvTo
  - Incoming path 2: CASE  -> CASE 
    - LineInvFrom := CountLineInvFrom(SigningContract,ServContractLine,InvFrom) (source line 326)
      - Upstream SigningContract has no tracked assignment on this path
      - Upstream ServContractLine has no tracked assignment on this path
    - Unresolved incoming values: InvTo
  - Incoming path 3: IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True -> IF ((ServContractLine."Contract Expiration Date" >= InvFrom) AND                  (ServContractLine."Co…) = True -> CASE 
    - LineInvFrom := CountLineInvFrom(SigningContract,ServContractLine,InvFrom) (source line 326)
      - Upstream SigningContract has no tracked assignment on this path
      - Upstream ServContractLine has no tracked assignment on this path
    - Unresolved incoming values: InvTo
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLedgEntry.GET(LastEntry) AND (NOT YearContractCorrection)
- Source: Codeunit5940.txt:374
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
- Source: Codeunit5940.txt:496
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDLAST
- Source: Codeunit5940.txt:502
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServLine.FINDLAST
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid AND NOT SignningContract
- Source: Codeunit5940.txt:505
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
- Source: Codeunit5940.txt:520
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
- Source: Codeunit5940.txt:522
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

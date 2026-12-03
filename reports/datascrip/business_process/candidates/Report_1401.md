# NAV Business Process: Report 1401

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 1401`
- Maximum call depth: `2`
- Procedures discovered: `30`
- CALL edges: `37`
- Procedures with condition analysis: `30`
- Table metadata loaded: `70`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 30 |
| Call edges | 37 |
| Tables referenced | 97 |
| Unresolved call targets | 0 |
| Table usage READ | 476 |
| Table usage REF | 24 |
| Table usage RELATION | 140 |
| Table usage SOURCE | 2 |
| Table usage VAR | 229 |
| Table usage WRITE | 24 |
| Source effect error | 2 |
| Source effect exit | 22 |
| Source effect record_calculation | 2 |
| Source effect record_filter | 34 |
| Source effect record_lookup | 8 |
| Source effect record_validation | 8 |
| Source effect record_write | 5 |

## 3. Procedure call paths

### Report 1401.ABSMin

- Depth: 0
- Call path: Report 1401.ABSMin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ABS(Decimal1) < ABS(Decimal2)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195631` — `EXIT(Decimal1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195632` — `EXIT(Decimal2);`

---

### Report 1401.AddToNoText

- Depth: 0
- Call path: Report 1401.AddToNoText
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NoTextIndex > ARRAYLEN(NoText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195388` — `ERROR(Text029,AddText);`

---

### Report 1401.CheckNoTextInd

- Depth: 0
- Call path: Report 1401.CheckNoTextInd
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.CustUpdateAmounts

- Depth: 0
- Call path: Report 1401.CustUpdateAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 1 |
| Table 81 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195411` — `GenJnlLine3.RESET;`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195412-1195413` — `GenJnlLine3.SETCURRENTKEY(
          "Account Type","Account No.","Applies-to Doc. Type","Applies-to Doc. No.");`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195414` — `GenJnlLine3.SETRANGE("Account Type",GenJnlLine3."Account Type"::Customer);`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195415` — `GenJnlLine3.SETRANGE("Account No.",CustLedgEntry2."Customer No.");`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195416` — `GenJnlLine3.SETRANGE("Applies-to Doc. Type",CustLedgEntry2."Document Type");`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195417` — `GenJnlLine3.SETRANGE("Applies-to Doc. No.",CustLedgEntry2."Document No.");`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN → IF (ApplyMethod = ApplyMethod::OneLineOneEntry) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195419` — `GenJnlLine3.SETFILTER("Line No.",'<>%1',GenJnlLine."Line No.")`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN → IF (ApplyMethod = ApplyMethod::OneLineOneEntry) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195421` — `GenJnlLine3.SETFILTER("Line No.",'<>%1',GenJnlLine2."Line No.");`
- **record_validation** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN → IF (CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" ") THEN → IF (GenJnlLine3.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195424-1195429` — `GenJnlLine3.FIELDERROR(
              "Applies-to Doc. No.",
              STRSUBSTNO(
                Text030,
                CustLedgEntry2."Document Type",CustLedgEntry2."Document No.",
                CustLedgEntry2."Customer No."));`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195438` — `CustLedgEntry2.CALCFIELDS("Remaining Amount");`

---

### Report 1401.ExchangeAmt

- Depth: 0
- Call path: Report 1401.ExchangeAmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.FormatDateInd

- Depth: 0
- Call path: Report 1401.FormatDateInd
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195830` — `EXIT(strTgl);`

---

### Report 1401.FormatNoText

- Depth: 0
- Call path: Report 1401.FormatNoText
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195327` — `GLSetup.GET;`

---

### Report 1401.FormatNoTextCent

- Depth: 0
- Call path: Report 1401.FormatNoTextCent
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.GetAmtDecimalPosition

- Depth: 0
- Call path: Report 1401.GetAmtDecimalPosition
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (GenJnlLine."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195651` — `Currency.GET(GenJnlLine."Currency Code");`
- **record_validation** — IF (GenJnlLine."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195652` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195654` — `EXIT(1 / Currency."Amount Rounding Precision");`

---

### Report 1401.InitializeRequest

- Depth: 0
- Call path: Report 1401.InitializeRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 270 | READ | 1 |

---

### Report 1401.InitTextVariable

- Depth: 0
- Call path: Report 1401.InitTextVariable
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.InitTextVariable2

- Depth: 0
- Call path: Report 1401.InitTextVariable2
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.InputBankAccount

- Depth: 0
- Call path: Report 1401.InputBankAccount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 270 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (BankAcc2."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195638` — `BankAcc2.GET(BankAcc2."No.");`
- **record_validation** — IF (BankAcc2."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195639` — `BankAcc2.TESTFIELD("Last Check No.");`

---

### Report 1401.strReplace

- Depth: 0
- Call path: Report 1401.strReplace
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195849` — `EXIT (st)`

---

### Report 1401.VendUpdateAmounts

- Depth: 0
- Call path: Report 1401.VendUpdateAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 25 | READ | 1 |
| Table 81 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195486` — `GenJnlLine3.RESET;`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195487-1195488` — `GenJnlLine3.SETCURRENTKEY(
          "Account Type","Account No.","Applies-to Doc. Type","Applies-to Doc. No.");`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195489` — `GenJnlLine3.SETRANGE("Account Type",GenJnlLine3."Account Type"::Vendor);`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195490` — `GenJnlLine3.SETRANGE("Account No.",VendLedgEntry2."Vendor No.");`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195491` — `GenJnlLine3.SETRANGE("Applies-to Doc. Type",VendLedgEntry2."Document Type");`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195492` — `GenJnlLine3.SETRANGE("Applies-to Doc. No.",VendLedgEntry2."Document No.");`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN → IF (ApplyMethod = ApplyMethod::OneLineOneEntry) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195494` — `GenJnlLine3.SETFILTER("Line No.",'<>%1',GenJnlLine."Line No.")`
- **record_filter** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN → IF (ApplyMethod = ApplyMethod::OneLineOneEntry) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195496` — `GenJnlLine3.SETFILTER("Line No.",'<>%1',GenJnlLine2."Line No.");`
- **record_validation** — IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR
         (ApplyMethod = ApplyMethod::MoreLinesOneEntry)) THEN → IF (VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" ") THEN → IF (GenJnlLine3.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195499-1195504` — `GenJnlLine3.FIELDERROR(
              "Applies-to Doc. No.",
              STRSUBSTNO(
                Text031,
                VendLedgEntry2."Document Type",VendLedgEntry2."Document No.",
                VendLedgEntry2."Vendor No."));`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195512` — `VendLedgEntry2.CALCFIELDS("Remaining Amount");`

---

### Codeunit 365.BankAcc

- Depth: 1
- Call path: Report 1401 → Codeunit 365.BankAcc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.Company

- Depth: 1
- Call path: Report 1401 → Codeunit 365.Company
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.Customer

- Depth: 1
- Call path: Report 1401 → Codeunit 365.Customer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.Vendor

- Depth: 1
- Call path: Report 1401 → Codeunit 365.Vendor
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 367.InsertCheck

- Depth: 1
- Call path: Report 1401 → Codeunit 367.InsertCheck
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 272 | READ | 6 |
| Table 272 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF (NextCheckEntryNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793209` — `CheckLedgEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793216` — `CheckLedgEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793217` — `CheckLedgEntry2.SETCURRENTKEY("Bank Account No.","Entry Status","Check No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793218` — `CheckLedgEntry2.SETRANGE("Bank Account No.",CheckLedgEntry."Bank Account No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793219-2793223` — `CheckLedgEntry2.SETFILTER(
        "Entry Status",'%1|%2|%3',
        CheckLedgEntry2."Entry Status"::Printed,
        CheckLedgEntry2."Entry Status"::Posted,
        CheckLedgEntry2."Entry Status"::"Financially Voided");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793224` — `CheckLedgEntry2.SETRANGE("Check No.",CheckLedgEntry."Document No.");`
- **error** — IF (CheckLedgEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793226` — `ERROR(Text000,CheckLedgEntry."Document No.",BankAcc.TABLECAPTION);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2793231` — `CheckLedgEntry.INSERT;`

---

### Codeunit 367.VoidCheck

- Depth: 1
- Call path: Report 1401 → Codeunit 367.VoidCheck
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

### Table 330.ExchangeAmtFCYToFCY

- Depth: 1
- Call path: Report 1401.ExchangeAmt → Table 330.ExchangeAmtFCYToFCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Source-level effects by branch**

- **exit** — IF (FromCurrencyCode = ToCurrencyCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69986` — `EXIT(Amount);`
- **exit** — IF (ToCurrencyCode = '') THEN → IF (CurrencyExchRate3[1]."Relational Currency Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69990-69992` — `EXIT(
            (Amount / CurrencyExchRate3[1]."Exchange Rate Amount") *
            CurrencyExchRate3[1]."Relational Exch. Rate Amount");`
- **exit** — IF (ToCurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69998-70000` — `EXIT(
          (Amount / CurrencyExchRate3[3]."Exchange Rate Amount") *
          CurrencyExchRate3[3]."Relational Exch. Rate Amount");`
- **exit** — IF (FromCurrencyCode = '') THEN → IF (CurrencyExchRate3[2]."Relational Currency Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70005-70007` — `EXIT(
            (Amount / CurrencyExchRate3[2]."Relational Exch. Rate Amount") *
            CurrencyExchRate3[2]."Exchange Rate Amount");`
- **exit** — IF (FromCurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70013-70015` — `EXIT(
          (Amount / CurrencyExchRate3[3]."Relational Exch. Rate Amount") *
          CurrencyExchRate3[3]."Exchange Rate Amount");`
- **exit** — IF (CurrencyExchRate3[1]."Currency Code" = CurrencyExchRate3[2]."Relational Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70020-70022` — `EXIT(
          (Amount / CurrencyExchRate3[2]."Relational Exch. Rate Amount") *
          CurrencyExchRate3[2]."Exchange Rate Amount");`
- **exit** — IF (CurrencyExchRate3[1]."Relational Currency Code" = CurrencyExchRate3[2]."Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70024-70026` — `EXIT(
          (Amount / CurrencyExchRate3[1]."Exchange Rate Amount") *
          CurrencyExchRate3[1]."Relational Exch. Rate Amount");`
- **exit** — IF (CurrencyExchRate3[1]."Relational Currency Code" = CurrencyExchRate3[2]."Relational Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70032-70034` — `EXIT(
          (Amount / CurrencyExchRate3[2]."Relational Exch. Rate Amount") *
          CurrencyExchRate3[2]."Exchange Rate Amount");`
- **exit** — IF ((CurrencyExchRate3[1]."Relational Currency Code" = '') AND
         (CurrencyExchRate3[2]."Relational Currency Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70046-70048` — `EXIT(
          (Amount / CurrencyExchRate3[2]."Relational Exch. Rate Amount") *
          CurrencyExchRate3[2]."Exchange Rate Amount");`
- **exit** — IF ((CurrencyExchRate3[1]."Relational Currency Code" <> '') AND
         (CurrencyExchRate3[2]."Relational Currency Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:70060-70062` — `EXIT(
          (Amount / CurrencyExchRate3[2]."Relational Exch. Rate Amount") *
          CurrencyExchRate3[2]."Exchange Rate Amount");`

---

### Table 330.ExchangeAmtFCYToLCY

- Depth: 1
- Call path: Report 1401.ExchangeAmt → Table 330.ExchangeAmtFCYToLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69830` — `EXIT(Amount);`
- **exit** — IF ("Relational Currency Code" = '') ELSE → CASE (FixExchangeRateAmt) = "Fix Exchange Rate Amount"::Both → CASE ("Fix Exchange Rate Amount") = "Fix Exchange Rate Amount"::Both (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69884` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69891` — `EXIT(Amount);`

---

### Table 330.ExchangeAmtLCYToFCY

- Depth: 1
- Call path: Report 1401.ExchangeAmt → Table 330.ExchangeAmtLCYToFCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69783` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69824` — `EXIT(Amount);`

---

### Table 330.ExchangeRate

- Depth: 1
- Call path: Report 1401.ExchangeAmt → Table 330.ExchangeRate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69897` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69926` — `EXIT(CurrencyFactor);`

---

### Table 4.InitRoundingPrecision

- Depth: 1
- Call path: Report 1401.GetAmtDecimalPosition → Table 4.InitRoundingPrecision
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
  - Evidence: `AllObjects.txt:386` — `GLSetup.GET;`

---

### Codeunit 365.FormatAddr

- Depth: 2
- Call path: Report 1401 → Codeunit 365.BankAcc → Codeunit 365.FormatAddr
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 9 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CountryCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2792330` — `GLSetup.GET;`
- **record_lookup** — IF (CountryCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2792335` — `Country.GET(CountryCode);`

---

### Table 330.FindCurrency

- Depth: 2
- Call path: Report 1401.ExchangeAmt → Table 330.ExchangeAmtFCYToLCY → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.FindCurrency2

- Depth: 2
- Call path: Report 1401.ExchangeAmt → Table 330.ExchangeAmtFCYToFCY → Table 330.FindCurrency2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 81.UpdateSource

- Depth: 2
- Call path: Report 1401 → Codeunit 367.VoidCheck → Table 81.UpdateSource
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Report 1401.ABSMin

IF condition: ABS(Decimal1) < ABS(Decimal2)
- Source: AllObjects.txt:1195630
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Decimal1, Decimal2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.AddToNoText

IF condition: NoTextIndex > ARRAYLEN(NoText)
- Source: AllObjects.txt:1195387
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoTextIndex, NoText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SE = ' SE'
- Source: AllObjects.txt:1195395
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoTextIndex > ARRAYLEN(NoText)) = True
    - SE := COPYSTR(NoText[NoTextIndex],(STRLEN(NoText[NoTextIndex])) - 2,3) (source line 1195394)
      - Upstream NoText has no tracked assignment on this path
      - Upstream NoTextIndex has no tracked assignment on this path
  - Incoming path 2: IF (NoTextIndex > ARRAYLEN(NoText)) = False
    - SE := COPYSTR(NoText[NoTextIndex],(STRLEN(NoText[NoTextIndex])) - 2,3) (source line 1195394)
      - Upstream NoText has no tracked assignment on this path
      - Upstream NoTextIndex has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.CheckNoTextInd

IF condition: xTerbilang = 'SE JUTA'
- Source: AllObjects.txt:1195771
- Assignment provenance: path_specific; symbolic only, not evaluated
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1195770)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SE RIBU'
- Source: AllObjects.txt:1195772
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1195770)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SE RATU'
- Source: AllObjects.txt:1195773
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1195770)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SE MILI'
- Source: AllObjects.txt:1195774
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1195770)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SE PULU'
- Source: AllObjects.txt:1195775
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = False -> IF (xTerbilang = 'SE MILI') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1195770)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SATU RA'
- Source: AllObjects.txt:1195776
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = False -> IF (xTerbilang = 'SE MILI') = False -> IF (xTerbilang = 'SE PULU') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1195770)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SATU RI'
- Source: AllObjects.txt:1195777
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = False -> IF (xTerbilang = 'SE MILI') = False -> IF (xTerbilang = 'SE PULU') = False -> IF (xTerbilang = 'SATU RA') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1195770)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SATU PU'
- Source: AllObjects.txt:1195778
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = False -> IF (xTerbilang = 'SE MILI') = False -> IF (xTerbilang = 'SE PULU') = False -> IF (xTerbilang = 'SATU RA') = False -> IF (xTerbilang = 'SATU RI') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1195770)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sen <> 0
- Source: AllObjects.txt:1195782
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = True
    - Unresolved incoming values: Sen
  - Incoming path 2: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = True
    - Unresolved incoming values: Sen
  - Incoming path 3: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = True
    - Unresolved incoming values: Sen
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(y) >= 10
- Source: AllObjects.txt:1195793
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = True -> IF (Sen <> 0) = True
    - y := y + z (source line 1195792)
      - Depends on y assigned y + z at line 1195792
      - Upstream z has no tracked assignment on this path
  - Incoming path 2: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = True -> IF (Sen <> 0) = True
    - y := y + z (source line 1195792)
      - Depends on y assigned y + z at line 1195792
      - Upstream z has no tracked assignment on this path
  - Incoming path 3: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = True -> IF (Sen <> 0) = True
    - y := y + z (source line 1195792)
      - Depends on y assigned y + z at line 1195792
      - Upstream z has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: x = 'SATU RATUS'
- Source: AllObjects.txt:1195795
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = True -> IF (Sen <> 0) = True -> IF (STRLEN(y) >= 10) = True
    - x := COPYSTR(y, STRLEN(y) - 9, 10) (source line 1195794)
      - Upstream y has no tracked assignment on this path
  - Incoming path 2: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = True -> IF (Sen <> 0) = True -> IF (STRLEN(y) >= 10) = True
    - x := COPYSTR(y, STRLEN(y) - 9, 10) (source line 1195794)
      - Upstream y has no tracked assignment on this path
  - Incoming path 3: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = True -> IF (Sen <> 0) = True -> IF (STRLEN(y) >= 10) = True
    - x := COPYSTR(y, STRLEN(y) - 9, 10) (source line 1195794)
      - Upstream y has no tracked assignment on this path
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.CustUpdateAmounts

IF condition: (ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEntry)
- Source: AllObjects.txt:1195408
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApplyMethod
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyMethod = ApplyMethod::OneLineOneEntry
- Source: AllObjects.txt:1195418
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True
    - Unresolved incoming values: ApplyMethod
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" "
- Source: AllObjects.txt:1195422
- Table field references:
  - CustLedgEntry2 -> Table 21 (Cust. Ledger Entry).Document Type [Field 5, Option]
- Option member: Document Type:: - unverified; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True
    - Unresolved incoming values: CustLedgEntry2."Document Type"
  - Incoming path 2: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = False
    - Unresolved incoming values: CustLedgEntry2."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine3.FIND('-')
- Source: AllObjects.txt:1195423
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" ") = True
  - Incoming path 2: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = False -> IF (CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" ") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((CustLedgEntry2."Document Type" IN [CustLedgEntry2."Document Type"::Invoice,                                               CustLedgEntry2."Document Type"::"Credit Memo"]) AND           (CustLedgEntry2."Remaining Pmt. Disc. Possible" <> 0)…
- Source: AllObjects.txt:1195451
- Table field references:
  - CustLedgEntry2 -> Table 21 (Cust. Ledger Entry).Document Type [Field 5, Option]
  - CustLedgEntry2 -> Table 21 (Cust. Ledger Entry).Remaining Pmt. Disc. Possible [Field 77, Decimal]
  - CustLedgEntry2 -> Table 21 (Cust. Ledger Entry).Posting Date [Field 4, Date]
  - CustLedgEntry2 -> Table 21 (Cust. Ledger Entry).Pmt. Discount Date [Field 38, Date]
  - CustLedgEntry2 -> Table 21 (Cust. Ledger Entry).Accepted Pmt. Disc. Tolerance [Field 82, Boolean]
- Option member: Document Type::Invoice - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = True
    - Unresolved incoming values: CustLedgEntry2."Document Type", CustLedgEntry2."Remaining Pmt. Disc. Possible", CustLedgEntry2."Posting Date", CustLedgEntry2."Pmt. Discount Date", CustLedgEntry2."Accepted Pmt. Disc. Tolerance"
  - Incoming path 2: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = False -> IF (CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = True
    - Unresolved incoming values: CustLedgEntry2."Document Type", CustLedgEntry2."Remaining Pmt. Disc. Possible", CustLedgEntry2."Posting Date", CustLedgEntry2."Pmt. Discount Date", CustLedgEntry2."Accepted Pmt. Disc. Tolerance"
  - Incoming path 3: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = False
    - Unresolved incoming values: CustLedgEntry2."Document Type", CustLedgEntry2."Remaining Pmt. Disc. Possible", CustLedgEntry2."Posting Date", CustLedgEntry2."Pmt. Discount Date", CustLedgEntry2."Accepted Pmt. Disc. Tolerance"
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry2."Accepted Payment Tolerance" <> 0
- Source: AllObjects.txt:1195458
- Table field references:
  - CustLedgEntry2 -> Table 21 (Cust. Ledger Entry).Accepted Payment Tolerance [Field 81, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = True -> IF (((CustLedgEntry2."Document Type" IN [CustLedgEntry2."Document Type"::Invoice,                      …) = True
    - Unresolved incoming values: CustLedgEntry2."Accepted Payment Tolerance"
  - Incoming path 2: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = False -> IF (CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = True -> IF (((CustLedgEntry2."Document Type" IN [CustLedgEntry2."Document Type"::Invoice,                      …) = True
    - Unresolved incoming values: CustLedgEntry2."Accepted Payment Tolerance"
  - Incoming path 3: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = False -> IF (((CustLedgEntry2."Document Type" IN [CustLedgEntry2."Document Type"::Invoice,                      …) = True
    - Unresolved incoming values: CustLedgEntry2."Accepted Payment Tolerance"
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainingAmount2 >=            ROUND(              -ExchangeAmt(CustLedgEntry2."Posting Date",GenJnlLine."Currency Code",CurrencyCode2,                CustLedgEntry2."Amount to Apply"),Currency."Amount Rounding Precision")
- Source: AllObjects.txt:1195461
- Table field references:
  - CustLedgEntry2 -> Table 21 (Cust. Ledger Entry).Posting Date [Field 4, Date]
  - GenJnlLine.Currency Code: unresolved (record_variable_not_found)
  - CustLedgEntry2 -> Table 21 (Cust. Ledger Entry).Amount to Apply [Field 84, Decimal]
  - Currency -> Table 4 (Currency).Amount Rounding Precision [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = True -> IF (((CustLedgEntry2."Document Type" IN [CustLedgEntry2."Document Type"::Invoice,                      …) = False
    - Unresolved incoming values: RemainingAmount2, CustLedgEntry2."Posting Date", GenJnlLine."Currency Code", CurrencyCode2, CustLedgEntry2."Amount to Apply", Currency."Amount Rounding Precision"
  - Incoming path 2: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = False -> IF (CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = True -> IF (((CustLedgEntry2."Document Type" IN [CustLedgEntry2."Document Type"::Invoice,                      …) = False
    - Unresolved incoming values: RemainingAmount2, CustLedgEntry2."Posting Date", GenJnlLine."Currency Code", CurrencyCode2, CustLedgEntry2."Amount to Apply", Currency."Amount Rounding Precision"
  - Incoming path 3: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (CustLedgEntry2."Document Type" <> CustLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = False -> IF (((CustLedgEntry2."Document Type" IN [CustLedgEntry2."Document Type"::Invoice,                      …) = False
    - Unresolved incoming values: RemainingAmount2, CustLedgEntry2."Posting Date", GenJnlLine."Currency Code", CurrencyCode2, CustLedgEntry2."Amount to Apply", Currency."Amount Rounding Precision"
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.ExchangeAmt

IF condition: (CurrencyCode <> '') AND (CurrencyCode2 = '')
- Source: AllObjects.txt:1195612
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode, CurrencyCode2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrencyCode = '') AND (CurrencyCode2 <> '')
- Source: AllObjects.txt:1195617
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrencyCode <> '') AND (CurrencyCode2 = '')) = False
    - Unresolved incoming values: CurrencyCode, CurrencyCode2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrencyCode <> '') AND (CurrencyCode2 <> '') AND (CurrencyCode <> CurrencyCode2)
- Source: AllObjects.txt:1195622
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrencyCode <> '') AND (CurrencyCode2 = '')) = False -> IF ((CurrencyCode = '') AND (CurrencyCode2 <> '')) = False
    - Unresolved incoming values: CurrencyCode, CurrencyCode2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.FormatNoText

IF condition: No < 1
- Source: AllObjects.txt:1195329
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Hundreds > 0
- Source: AllObjects.txt:1195338
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = True
    - Hundreds := Ones DIV 100 (source line 1195335)
      - Depends on Ones assigned Ones MOD 10 at line 1195337
  - Incoming path 2: IF (No < 1) = False
    - Hundreds := Ones DIV 100 (source line 1195335)
      - Depends on Ones assigned Ones MOD 10 at line 1195337
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode =''
- Source: AllObjects.txt:1195343
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = True -> IF (Hundreds > 0) = True
    - Unresolved incoming values: CurrencyCode
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Tens >= 2
- Source: AllObjects.txt:1195349
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = True -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True
    - Unresolved incoming values: Tens
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True
    - Unresolved incoming values: Tens
  - Incoming path 3: IF (No < 1) = True -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False
    - Unresolved incoming values: Tens
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ones > 0
- Source: AllObjects.txt:1195351
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = True -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True
    - Unresolved incoming values: Ones
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True
    - Unresolved incoming values: Ones
  - Incoming path 3: IF (No < 1) = True -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = True
    - Unresolved incoming values: Ones
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Tens * 10 + Ones) > 0
- Source: AllObjects.txt:1195354
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = True -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = False
    - Unresolved incoming values: Tens, Ones
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = False
    - Unresolved incoming values: Tens, Ones
  - Incoming path 3: IF (No < 1) = True -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = False
    - Unresolved incoming values: Tens, Ones
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrintExponent AND (Exponent > 1)
- Source: AllObjects.txt:1195356
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = True -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True -> IF (Ones > 0) = True
    - PrintExponent := TRUE (source line 1195352)
    - Unresolved incoming values: Exponent
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True -> IF (Ones > 0) = True
    - PrintExponent := TRUE (source line 1195352)
    - Unresolved incoming values: Exponent
  - Incoming path 3: IF (No < 1) = True -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = True -> IF (Ones > 0) = True
    - PrintExponent := TRUE (source line 1195352)
    - Unresolved incoming values: Exponent
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: No <> 0
- Source: AllObjects.txt:1195366
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = True -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True -> IF (Ones > 0) = True -> IF (PrintExponent AND (Exponent > 1)) = True
    - No := No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) (source line 1195358)
      - Depends on No assigned No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) at line 1195358
      - Upstream Hundreds has no tracked assignment on this path
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True -> IF (Ones > 0) = True -> IF (PrintExponent AND (Exponent > 1)) = True
    - No := No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) (source line 1195358)
      - Depends on No assigned No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) at line 1195358
      - Upstream Hundreds has no tracked assignment on this path
  - Incoming path 3: IF (No < 1) = True -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = True -> IF (Ones > 0) = True -> IF (PrintExponent AND (Exponent > 1)) = True
    - No := No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) (source line 1195358)
      - Depends on No assigned No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) at line 1195358
      - Upstream Hundreds has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode =''
- Source: AllObjects.txt:1195368
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True -> IF (Ones > 0) = True -> IF (PrintExponent AND (Exponent > 1)) = True -> IF (No <> 0) = True
    - Unresolved incoming values: CurrencyCode
  - Incoming path 2: IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True -> IF (Ones > 0) = True -> IF (PrintExponent AND (Exponent > 1)) = True -> IF (No <> 0) = True
    - Unresolved incoming values: CurrencyCode
  - Incoming path 3: IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = True -> IF (Ones > 0) = True -> IF (PrintExponent AND (Exponent > 1)) = True -> IF (No <> 0) = True
    - Unresolved incoming values: CurrencyCode
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode <> ''
- Source: AllObjects.txt:1195377
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CurrencyCode
  - Incoming path 2: CASE 
    - Unresolved incoming values: CurrencyCode
  - Incoming path 3: CASE 
    - Unresolved incoming values: CurrencyCode
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.FormatNoTextCent

IF condition: No < 1
- Source: AllObjects.txt:1195709
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Hundreds > 0
- Source: AllObjects.txt:1195718
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = False
    - Hundreds := Ones DIV 100 (source line 1195715)
      - Depends on Ones assigned Ones MOD 10 at line 1195717
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode =''
- Source: AllObjects.txt:1195720
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = False -> IF (Hundreds > 0) = True
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Tens >= 2
- Source: AllObjects.txt:1195725
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True
    - Unresolved incoming values: Tens
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False
    - Unresolved incoming values: Tens
  - Incoming path 3: IF (No < 1) = False -> IF (Hundreds > 0) = False
    - Tens := (Ones MOD 100) DIV 10 (source line 1195716)
      - Depends on Ones assigned Ones MOD 10 at line 1195717
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ones > 0
- Source: AllObjects.txt:1195727
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True
    - Unresolved incoming values: Ones
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = True
    - Unresolved incoming values: Ones
  - Incoming path 3: IF (No < 1) = False -> IF (Hundreds > 0) = False -> IF (Tens >= 2) = True
    - Unresolved incoming values: Ones
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Tens * 10 + Ones) > 0
- Source: AllObjects.txt:1195730
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = False
    - Unresolved incoming values: Tens, Ones
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = False
    - Unresolved incoming values: Tens, Ones
  - Incoming path 3: IF (No < 1) = False -> IF (Hundreds > 0) = False -> IF (Tens >= 2) = False
    - Tens := (Ones MOD 100) DIV 10 (source line 1195716)
      - Depends on Ones assigned Ones MOD 10 at line 1195717
    - Ones := Ones MOD 10 (source line 1195717)
      - Depends on Ones assigned Ones MOD 10 at line 1195717
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrintExponent AND (Exponent > 1)
- Source: AllObjects.txt:1195732
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True -> IF (Ones > 0) = True
    - PrintExponent := TRUE (source line 1195728)
    - Unresolved incoming values: Exponent
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = True -> IF (Ones > 0) = True
    - PrintExponent := TRUE (source line 1195728)
    - Unresolved incoming values: Exponent
  - Incoming path 3: IF (No < 1) = False -> IF (Hundreds > 0) = False -> IF (Tens >= 2) = True -> IF (Ones > 0) = True
    - PrintExponent := TRUE (source line 1195728)
    - Unresolved incoming values: Exponent
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: No <> 0
- Source: AllObjects.txt:1195738
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = True
    - Unresolved incoming values: No
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True -> IF (Ones > 0) = True -> IF (PrintExponent AND (Exponent > 1)) = True
    - No := No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) (source line 1195734)
      - Depends on No assigned No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) at line 1195734
      - Upstream Hundreds has no tracked assignment on this path
  - Incoming path 3: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = True -> IF (Ones > 0) = True -> IF (PrintExponent AND (Exponent > 1)) = True
    - No := No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) (source line 1195734)
      - Depends on No assigned No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) at line 1195734
      - Upstream Hundreds has no tracked assignment on this path
  - 22 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.GetAmtDecimalPosition

IF condition: GenJnlLine."Currency Code" = ''
- Source: AllObjects.txt:1195648
- Table field references:
  - GenJnlLine.Currency Code: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.InitializeRequest

IF condition: BankAcc <> ''
- Source: AllObjects.txt:1195600
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BankAcc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc2.GET(BankAcc)
- Source: AllObjects.txt:1195601
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (BankAcc <> '') = True
    - Unresolved incoming values: BankAcc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.InputBankAccount

IF condition: BankAcc2."No." <> ''
- Source: AllObjects.txt:1195637
- Table field references:
  - BankAcc2 -> Table 270 (Bank Account).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BankAcc2."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.VendUpdateAmounts

IF condition: (ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEntry)
- Source: AllObjects.txt:1195483
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApplyMethod
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyMethod = ApplyMethod::OneLineOneEntry
- Source: AllObjects.txt:1195493
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True
    - Unresolved incoming values: ApplyMethod
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" "
- Source: AllObjects.txt:1195497
- Table field references:
  - VendLedgEntry2 -> Table 25 (Vendor Ledger Entry).Document Type [Field 5, Option]
- Option member: Document Type:: - unverified; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True
    - Unresolved incoming values: VendLedgEntry2."Document Type"
  - Incoming path 2: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = False
    - Unresolved incoming values: VendLedgEntry2."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine3.FIND('-')
- Source: AllObjects.txt:1195498
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" ") = True
  - Incoming path 2: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = False -> IF (VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" ") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((VendLedgEntry2."Document Type" IN [VendLedgEntry2."Document Type"::Invoice,                                               VendLedgEntry2."Document Type"::"Credit Memo"]) AND           (VendLedgEntry2."Remaining Pmt. Disc. Possible" <> 0)…
- Source: AllObjects.txt:1195526
- Table field references:
  - VendLedgEntry2 -> Table 25 (Vendor Ledger Entry).Document Type [Field 5, Option]
  - VendLedgEntry2 -> Table 25 (Vendor Ledger Entry).Remaining Pmt. Disc. Possible [Field 77, Decimal]
  - GenJnlLine.Posting Date: unresolved (record_variable_not_found)
  - VendLedgEntry2 -> Table 25 (Vendor Ledger Entry).Pmt. Discount Date [Field 38, Date]
  - VendLedgEntry2 -> Table 25 (Vendor Ledger Entry).Accepted Pmt. Disc. Tolerance [Field 82, Boolean]
- Option member: Document Type::Invoice - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = True
    - Unresolved incoming values: VendLedgEntry2."Document Type", VendLedgEntry2."Remaining Pmt. Disc. Possible", GenJnlLine."Posting Date", VendLedgEntry2."Pmt. Discount Date", VendLedgEntry2."Accepted Pmt. Disc. Tolerance"
  - Incoming path 2: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = False -> IF (VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = True
    - Unresolved incoming values: VendLedgEntry2."Document Type", VendLedgEntry2."Remaining Pmt. Disc. Possible", GenJnlLine."Posting Date", VendLedgEntry2."Pmt. Discount Date", VendLedgEntry2."Accepted Pmt. Disc. Tolerance"
  - Incoming path 3: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = False
    - Unresolved incoming values: VendLedgEntry2."Document Type", VendLedgEntry2."Remaining Pmt. Disc. Possible", GenJnlLine."Posting Date", VendLedgEntry2."Pmt. Discount Date", VendLedgEntry2."Accepted Pmt. Disc. Tolerance"
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry2."Accepted Payment Tolerance" <> 0
- Source: AllObjects.txt:1195533
- Table field references:
  - VendLedgEntry2 -> Table 25 (Vendor Ledger Entry).Accepted Payment Tolerance [Field 81, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = True -> IF (((VendLedgEntry2."Document Type" IN [VendLedgEntry2."Document Type"::Invoice,                      …) = True
    - Unresolved incoming values: VendLedgEntry2."Accepted Payment Tolerance"
  - Incoming path 2: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = False -> IF (VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = True -> IF (((VendLedgEntry2."Document Type" IN [VendLedgEntry2."Document Type"::Invoice,                      …) = True
    - Unresolved incoming values: VendLedgEntry2."Accepted Payment Tolerance"
  - Incoming path 3: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = False -> IF (((VendLedgEntry2."Document Type" IN [VendLedgEntry2."Document Type"::Invoice,                      …) = True
    - Unresolved incoming values: VendLedgEntry2."Accepted Payment Tolerance"
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(RemainingAmount2) >=            ABS(ROUND(                ExchangeAmt(VendLedgEntry2."Posting Date",GenJnlLine."Currency Code",CurrencyCode2,                  VendLedgEntry2."Amount to Apply"),Currency."Amount Rounding Precision"))
- Source: AllObjects.txt:1195536
- Table field references:
  - VendLedgEntry2 -> Table 25 (Vendor Ledger Entry).Posting Date [Field 4, Date]
  - GenJnlLine.Currency Code: unresolved (record_variable_not_found)
  - VendLedgEntry2 -> Table 25 (Vendor Ledger Entry).Amount to Apply [Field 84, Decimal]
  - Currency -> Table 4 (Currency).Amount Rounding Precision [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = True -> IF (((VendLedgEntry2."Document Type" IN [VendLedgEntry2."Document Type"::Invoice,                      …) = False
    - Unresolved incoming values: RemainingAmount2, VendLedgEntry2."Posting Date", GenJnlLine."Currency Code", CurrencyCode2, VendLedgEntry2."Amount to Apply", Currency."Amount Rounding Precision"
  - Incoming path 2: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = False -> IF (VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = True -> IF (((VendLedgEntry2."Document Type" IN [VendLedgEntry2."Document Type"::Invoice,                      …) = False
    - Unresolved incoming values: RemainingAmount2, VendLedgEntry2."Posting Date", GenJnlLine."Currency Code", CurrencyCode2, VendLedgEntry2."Amount to Apply", Currency."Amount Rounding Precision"
  - Incoming path 3: IF ((ApplyMethod = ApplyMethod::OneLineOneEntry) OR          (ApplyMethod = ApplyMethod::MoreLinesOneEn…) = True -> IF (ApplyMethod = ApplyMethod::OneLineOneEntry) = True -> IF (VendLedgEntry2."Document Type" <> VendLedgEntry2."Document Type"::" ") = True -> IF (GenJnlLine3.FIND('-')) = False -> IF (((VendLedgEntry2."Document Type" IN [VendLedgEntry2."Document Type"::Invoice,                      …) = False
    - Unresolved incoming values: RemainingAmount2, VendLedgEntry2."Posting Date", GenJnlLine."Currency Code", CurrencyCode2, VendLedgEntry2."Amount to Apply", Currency."Amount Rounding Precision"
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 367.InsertCheck

IF condition: NextCheckEntryNo = 0
- Source: AllObjects.txt:2793207
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NextCheckEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckLedgEntry2.FINDLAST
- Source: AllObjects.txt:2793210
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NextCheckEntryNo = 0) = True
    - Unresolved incoming values: CheckLedgEntry2.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckLedgEntry2.FINDFIRST
- Source: AllObjects.txt:2793225
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextCheckEntryNo = 0) = True -> IF (CheckLedgEntry2.FINDLAST) = True
    - Unresolved incoming values: CheckLedgEntry2.FINDFIRST
  - Incoming path 2: IF (NextCheckEntryNo = 0) = True -> IF (CheckLedgEntry2.FINDLAST) = False
    - Unresolved incoming values: CheckLedgEntry2.FINDFIRST
  - Incoming path 3: IF (NextCheckEntryNo = 0) = False
    - Unresolved incoming values: CheckLedgEntry2.FINDFIRST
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

### Table 330.ExchangeAmtFCYToFCY

IF condition: FromCurrencyCode = ToCurrencyCode
- Source: AllObjects.txt:69985
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromCurrencyCode, ToCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToCurrencyCode = ''
- Source: AllObjects.txt:69987
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromCurrencyCode = ToCurrencyCode) = True
    - Unresolved incoming values: ToCurrencyCode
  - Incoming path 2: IF (FromCurrencyCode = ToCurrencyCode) = False
    - Unresolved incoming values: ToCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyExchRate3[1]."Relational Currency Code" = ''
- Source: AllObjects.txt:69989
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromCurrencyCode = ToCurrencyCode) = True -> IF (ToCurrencyCode = '') = True
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 2: IF (FromCurrencyCode = ToCurrencyCode) = False -> IF (ToCurrencyCode = '') = True
    - Unresolved incoming values: CurrencyExchRate3
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromCurrencyCode = ''
- Source: AllObjects.txt:70002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromCurrencyCode = ToCurrencyCode) = True -> IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = True
    - Unresolved incoming values: FromCurrencyCode
  - Incoming path 2: IF (FromCurrencyCode = ToCurrencyCode) = False -> IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = True
    - Unresolved incoming values: FromCurrencyCode
  - Incoming path 3: IF (FromCurrencyCode = ToCurrencyCode) = True -> IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = False
    - Unresolved incoming values: FromCurrencyCode
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyExchRate3[2]."Relational Currency Code" = ''
- Source: AllObjects.txt:70004
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromCurrencyCode = ToCurrencyCode) = True -> IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = True -> IF (FromCurrencyCode = '') = True
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 2: IF (FromCurrencyCode = ToCurrencyCode) = False -> IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = True -> IF (FromCurrencyCode = '') = True
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 3: IF (FromCurrencyCode = ToCurrencyCode) = True -> IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = False -> IF (FromCurrencyCode = '') = True
    - Unresolved incoming values: CurrencyExchRate3
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyExchRate3[1]."Currency Code" = CurrencyExchRate3[2]."Relational Currency Code"
- Source: AllObjects.txt:70019
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromCurrencyCode = ToCurrencyCode) = True -> IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = True -> IF (FromCurrencyCode = '') = True -> IF (CurrencyExchRate3[2]."Relational Currency Code" = '') = True
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 2: IF (FromCurrencyCode = ToCurrencyCode) = False -> IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = True -> IF (FromCurrencyCode = '') = True -> IF (CurrencyExchRate3[2]."Relational Currency Code" = '') = True
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 3: IF (FromCurrencyCode = ToCurrencyCode) = True -> IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = False -> IF (FromCurrencyCode = '') = True -> IF (CurrencyExchRate3[2]."Relational Currency Code" = '') = True
    - Unresolved incoming values: CurrencyExchRate3
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyExchRate3[1]."Relational Currency Code" = CurrencyExchRate3[2]."Currency Code"
- Source: AllObjects.txt:70023
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromCurrencyCode = ToCurrencyCode) = True -> IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = True -> IF (FromCurrencyCode = '') = True -> IF (CurrencyExchRate3[2]."Relational Currency Code" = '') = True -> IF (CurrencyExchRate3[1]."Currency Code" = CurrencyExchRate3[2]."Relational Currency Code") = True
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 2: IF (FromCurrencyCode = ToCurrencyCode) = False -> IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = True -> IF (FromCurrencyCode = '') = True -> IF (CurrencyExchRate3[2]."Relational Currency Code" = '') = True -> IF (CurrencyExchRate3[1]."Currency Code" = CurrencyExchRate3[2]."Relational Currency Code") = True
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 3: IF (FromCurrencyCode = ToCurrencyCode) = True -> IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = False -> IF (FromCurrencyCode = '') = True -> IF (CurrencyExchRate3[2]."Relational Currency Code" = '') = True -> IF (CurrencyExchRate3[1]."Currency Code" = CurrencyExchRate3[2]."Relational Currency Code") = True
    - Unresolved incoming values: CurrencyExchRate3
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyExchRate3[1]."Relational Currency Code" = CurrencyExchRate3[2]."Relational Currency Code"
- Source: AllObjects.txt:70028
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = True -> IF (FromCurrencyCode = '') = True -> IF (CurrencyExchRate3[2]."Relational Currency Code" = '') = True -> IF (CurrencyExchRate3[1]."Currency Code" = CurrencyExchRate3[2]."Relational Currency Code") = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = CurrencyExchRate3[2]."Currency Code") = True
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 2: IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = True -> IF (FromCurrencyCode = '') = True -> IF (CurrencyExchRate3[2]."Relational Currency Code" = '') = True -> IF (CurrencyExchRate3[1]."Currency Code" = CurrencyExchRate3[2]."Relational Currency Code") = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = CurrencyExchRate3[2]."Currency Code") = True
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 3: IF (ToCurrencyCode = '') = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = '') = False -> IF (FromCurrencyCode = '') = True -> IF (CurrencyExchRate3[2]."Relational Currency Code" = '') = True -> IF (CurrencyExchRate3[1]."Currency Code" = CurrencyExchRate3[2]."Relational Currency Code") = True -> IF (CurrencyExchRate3[1]."Relational Currency Code" = CurrencyExchRate3[2]."Currency Code") = True
    - Unresolved incoming values: CurrencyExchRate3
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrencyExchRate3[1]."Relational Currency Code" = '') AND          (CurrencyExchRate3[2]."Relational Currency Code" <> '')
- Source: AllObjects.txt:70036
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 2: CASE 
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 3: CASE 
    - Unresolved incoming values: CurrencyExchRate3
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrencyExchRate3[1]."Relational Currency Code" <> '') AND          (CurrencyExchRate3[2]."Relational Currency Code" = '')
- Source: AllObjects.txt:70050
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((CurrencyExchRate3[1]."Relational Currency Code" = '') AND          (CurrencyExchRate3[2]."Relation…) = True -> CASE 
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 2: CASE  -> IF ((CurrencyExchRate3[1]."Relational Currency Code" = '') AND          (CurrencyExchRate3[2]."Relation…) = True -> CASE 
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 3: CASE  -> IF ((CurrencyExchRate3[1]."Relational Currency Code" = '') AND          (CurrencyExchRate3[2]."Relation…) = True -> CASE 
    - Unresolved incoming values: CurrencyExchRate3
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtFCYToLCY

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:69829
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69832
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: AllObjects.txt:69841
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: AllObjects.txt:69842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69852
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
- Source: AllObjects.txt:69861
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: AllObjects.txt:69871
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtLCYToFCY

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:69782
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: AllObjects.txt:69787
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: AllObjects.txt:69788
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ("Relational Currency Code" = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: AllObjects.txt:69800
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: AllObjects.txt:69810
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeRate

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:69896
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69899
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: AllObjects.txt:69911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69915
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.InitRoundingPrecision

IF condition: GLSetup."Amount Rounding Precision" <> 0
- Source: AllObjects.txt:387
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unit-Amount Rounding Precision" <> 0
- Source: AllObjects.txt:391
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unit-Amount Rounding Precision [Field 74, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Amount Rounding Precision" <> 0) = True
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
  - Incoming path 2: IF (GLSetup."Amount Rounding Precision" <> 0) = False
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 365.FormatAddr

IF condition: CountryCode = ''
- Source: AllObjects.txt:2792329
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CountryCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Country."Contact Address Format"
- Source: AllObjects.txt:2792337
- Table field references:
  - Country -> Table 9 (Country/Region).Contact Address Format [Field 9, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Country."Address Format"
- Source: AllObjects.txt:2792378
- Table field references:
  - Country -> Table 9 (Country/Region).Address Format [Field 8, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContLineNo < PostCodeCityLineNo
- Source: AllObjects.txt:2792390
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CountryCode = '') = False -> CASE Country."Contact Address Format" unmatched -> CASE Country."Address Format" IN (Country."Address Format"::"Blank Line+Post Code+City")
    - Unresolved incoming values: ContLineNo, PostCodeCityLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.FindCurrency

IF condition: (CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)
- Source: AllObjects.txt:69969
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode2, CacheNo, CurrencyCode, Date2, Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: AllObjects.txt:69972
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)) = False
    - Unresolved incoming values: Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.FindCurrency2

IF condition: Date = 0D
- Source: AllObjects.txt:70068
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Date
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
| Table 1206 — Credit Transfer Entry | READ | 9 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | READ | 1 | 0 |
| Table 13 — Salesperson/Purchaser | READ | 3 | 0 |
| Table 130 — Incoming Document | READ | 1 | 0 |
| Table 15 — G/L Account | READ | 8 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 7 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 102 | 1 |
| Table 221 — Gen. Jnl. Allocation | READ | 8 | 0 |
| Table 23 — Vendor | READ | 7 | 0 |
| Table 232 — Gen. Journal Batch | READ | 14 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 117 | 1 |
| Table 270 — Bank Account | READ | 13 | 0 |
| Table 271 — Bank Account Ledger Entry | READ | 4 | 0 |
| Table 272 — Check Ledger Entry | READ | 12 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 325 — VAT Posting Setup | READ | 3 | 0 |
| Table 330 — Currency Exchange Rate | READ | 6 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 6 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | READ | 6 | 0 |
| Table 4 — Currency | READ | 8 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 7 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | READ | 5 | 1 |
| Table 5050 — Contact | READ | 1 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5201 — Alternative Address | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 4 | 0 |
| Table 5603 — FA Setup | READ | 2 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 7 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 80 — Gen. Journal Template | READ | 7 | 0 |
| Table 81 — Gen. Journal Line | READ | 74 | 0 |
| Table 829 — DO Payment Trans. Log Entry | READ | 6 | 0 |
| Table 9 — Country/Region | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 7 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 8 | 0 |
| Table 167 — Job | REF | 8 | 0 |
| Table 5071 — Campaign | REF | 8 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 1220 — Posting Exch. | RELATION | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 130 — Incoming Document | RELATION | 1 | 0 |
| Table 15 — G/L Account | RELATION | 12 | 0 |
| Table 167 — Job | RELATION | 3 | 0 |
| Table 18 — Customer | RELATION | 30 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 220 — Business Unit | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 2 | 0 |
| Table 224 — Order Address | RELATION | 2 | 0 |
| Table 23 — Vendor | RELATION | 24 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 232 — Gen. Journal Batch | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 2 | 0 |
| Table 270 — Bank Account | RELATION | 4 | 0 |
| Table 287 — Customer Bank Account | RELATION | 3 | 0 |
| Table 288 — Vendor Bank Account | RELATION | 2 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 321 — Tax Group | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 5 | 0 |
| Table 349 — Dimension Value | RELATION | 5 | 0 |
| Table 4 — Currency | RELATION | 4 | 0 |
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
| Table 80 — Gen. Journal Template | RELATION | 1 | 0 |
| Table 827 — DO Payment Credit Card | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 2 | 0 |
| Table 1003 — Job Planning Line | VAR | 3 | 0 |
| Table 110 — Sales Shipment Header | VAR | 3 | 0 |
| Table 112 — Sales Invoice Header | VAR | 3 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 3 | 0 |
| Table 1206 — Credit Transfer Entry | VAR | 3 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 3 | 0 |
| Table 1221 — Posting Exch. Field | VAR | 1 | 0 |
| Table 1228 — Payment Jnl. Export Error Text | VAR | 6 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 1 | 0 |
| Table 130 — Incoming Document | VAR | 2 | 0 |
| Table 15 — G/L Account | VAR | 5 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 4 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 16 | 0 |
| Table 221 — Gen. Jnl. Allocation | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 4 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 3 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 17 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 270 — Bank Account | VAR | 8 | 0 |
| Table 271 — Bank Account Ledger Entry | VAR | 4 | 0 |
| Table 272 — Check Ledger Entry | VAR | 9 | 0 |
| Table 287 — Customer Bank Account | VAR | 1 | 0 |
| Table 288 — Vendor Bank Account | VAR | 1 | 0 |
| Table 3 — Payment Terms | VAR | 1 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 5 | 0 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 1 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 7 | 0 |
| Table 410 — IC G/L Account | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 2 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | VAR | 1 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 2 | 1 |
| Table 5050 — Contact | VAR | 3 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 1 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5107 — Sales Header Archive | VAR | 2 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 3 | 0 |
| Table 5200 — Employee | VAR | 3 | 0 |
| Table 5201 — Alternative Address | VAR | 2 | 0 |
| Table 5600 — Fixed Asset | VAR | 2 | 0 |
| Table 5601 — FA Ledger Entry | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 2 | 0 |
| Table 5990 — Service Shipment Header | VAR | 3 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 3 | 0 |
| Table 79 — Company Information | VAR | 2 | 0 |
| Table 80 — Gen. Journal Template | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 22 | 0 |
| Table 829 — DO Payment Trans. Log Entry | VAR | 2 | 0 |
| Table 9 — Country/Region | VAR | 3 | 0 |
| Table 98 — General Ledger Setup | VAR | 5 | 0 |
| Table 21 — Cust. Ledger Entry | WRITE | 1 | 1 |
| Table 221 — Gen. Jnl. Allocation | WRITE | 1 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 1 | 1 |
| Table 270 — Bank Account | WRITE | 1 | 0 |
| Table 271 — Bank Account Ledger Entry | WRITE | 2 | 0 |
| Table 272 — Check Ledger Entry | WRITE | 3 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | WRITE | 1 | 1 |
| Table 81 — Gen. Journal Line | WRITE | 13 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 365.BankAcc | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.Company | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.Customer | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.FormatAddr | CHANGED | Codeunit 365.Company | MODIFIED_STANDARD |
| Codeunit 365.Vendor | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 367.VoidCheck | STANDARD_UNCHANGED | Table 81.UpdateSource | MODIFIED_STANDARD |
| Report 1401.FormatNoText | CHANGED | Report 1401.GetAmtDecimalPosition | MODIFIED_STANDARD |
| Report 1401.FormatNoTextCent | ADDED | Report 1401.AddToNoText | CHANGED |
| Report 1401.GetAmtDecimalPosition | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |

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

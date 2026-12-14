# NAV Business Process: Codeunit 312

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 312`
- Maximum call depth: `5`
- Procedures discovered: `27`
- CALL edges: `31`
- Procedures with condition analysis: `27`
- Table metadata loaded: `113`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 27 |
| Call edges | 31 |
| Tables referenced | 112 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 9 |
| Table usage INSERT | 3 |
| Table usage MODIFY | 13 |
| Table usage READ | 451 |
| Table usage REF | 24 |
| Table usage RELATION | 193 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 14 |
| Table usage VAR | 245 |
| Table usage WRITE | 25 |
| Source effect error | 5 |
| Source effect exit | 32 |
| Source effect record_calculation | 10 |
| Source effect record_filter | 37 |
| Source effect record_lookup | 8 |

## 3. Procedure call paths

### Codeunit 312.CalcReturnAmounts

- Depth: 0
- Call path: Codeunit 312.CalcReturnAmounts
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:129` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:130` — `SalesLine.SETCURRENTKEY("Document Type","Bill-to Customer No.","Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:131` — `SalesLine.SETRANGE("Document Type",SalesLine."Document Type"::"Return Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:132` — `SalesLine.SETRANGE("Bill-to Customer No.",NoCust);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:133` — `SalesLine.CALCSUMS("Outstanding Amount (LCY)","Return Rcd. Not Invd. (LCY)");`

---

### Codeunit 312.GenJnlLineCheck

- Depth: 0
- Call path: Codeunit 312.GenJnlLineCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT GUIALLOWED) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:26` — `EXIT;`
- **error** — IF (CustCheckCreditLimit.GenJnlLineShowWarning(GenJnlLine)) THEN → IF (NOT OK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:32` — `ERROR(Text000);`

---

### Codeunit 312.SalesHeaderCheck

- Depth: 0
- Call path: Codeunit 312.SalesHeaderCheck
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT GUIALLOWED) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:39` — `EXIT;`
- **error** — IF (CustCheckCreditLimit.SalesHeaderShowWarning(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:45` — `ERROR(Text000);`

---

### Codeunit 312.SalesLineCheck

- Depth: 0
- Call path: Codeunit 312.SalesLineCheck
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT GUIALLOWED) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:52` — `EXIT;`
- **error** — IF (CustCheckCreditLimit.SalesLineShowWarning(SalesLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:58` — `ERROR(Text000);`

---

### Codeunit 312.SalesLineManualCheck

- Depth: 0
- Call path: Codeunit 312.SalesLineManualCheck
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 312.ServiceHeaderCheck

- Depth: 0
- Call path: Codeunit 312.ServiceHeaderCheck
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT GUIALLOWED) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:65` — `EXIT;`
- **error** — IF (CustCheckCreditLimit.ServiceHeaderShowWarning(ServiceHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:71` — `ERROR(Text000);`

---

### Page 343.GenJnlLineShowWarning

- Depth: 1
- Call path: Codeunit 312.GenJnlLineCheck → Page 343.GenJnlLineShowWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:190` — `SalesSetup.GET;`
- **exit** — IF (SalesSetup."Credit Warnings" =
         SalesSetup."Credit Warnings"::"No Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:194` — `EXIT(FALSE);`
- **exit** — IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:196` — `EXIT(ShowWarning(GenJnlLine."Account No.",GenJnlLine."Amount (LCY)",0,TRUE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:197` — `EXIT(ShowWarning(GenJnlLine."Bal. Account No.",-GenJnlLine.Amount,0,TRUE));`

---

### Page 343.SalesHeaderShowWarning

- Depth: 1
- Call path: Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:205` — `SalesSetup.GET;`
- **exit** — IF (SalesSetup."Credit Warnings" =
         SalesSetup."Credit Warnings"::"No Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:209` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:229` — `CustRec.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:230` — `CustRec.GET(SalesHeader."Bill-to Customer No.");`
- **exit** — IF (CustRec."Cr. Limit Parent Customer No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:232` — `EXIT(ShowWarningCrLimitGroup(SalesHeader."Bill-to Customer No.",CustRec."Cr. Limit Parent Customer No.",NewOrderAmountLCY,0,TRUE))`
- **exit** — IF (CustRec."Cr. Limit Parent Customer No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:234` — `EXIT(ShowWarning(SalesHeader."Bill-to Customer No.",NewOrderAmountLCY,0,TRUE));`

---

### Page 343.SalesLineShowError

- Depth: 1
- Call path: Codeunit 312.SalesLineManualCheck → Page 343.SalesLineShowError
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (SalesLineShowWarning(SalesLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:588-595` — `ERROR('COS Melebihi Kredit Limit...'
             + '\\Balance (LCY) : '+ FORMAT("Balance (LCY)")
             + '\Outstanding Amt. LCY : '+ FORMAT(OrderAmountTotalLCY)
             + '\Shipped/Ret.Rcd. Not : '+ FORMAT(ShippedRetRcdNotIndLCY)
             + '\Current Amount (LCY) : '+ FORMAT(OrderAmountThisOrderLCY)
             + '\Total Amount (LCY)   : '+ FORMAT(CustCreditAmountLCY)
             + '\Credit Limit (LCY)   : '+ FORMAT("Credit Limit (LCY)")
             );`

---

### Page 343.SalesLineShowWarning

- Depth: 1
- Call path: Codeunit 312.SalesLineCheck → Page 343.SalesLineShowWarning
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 311 | READ | 1 |
| Table 36 | READ | 1 |
| Table 37 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:242` — `SalesSetup.GET;`
- **exit** — IF (SalesSetup."Credit Warnings" =
         SalesSetup."Credit Warnings"::"No Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:246` — `EXIT(FALSE);`
- **record_lookup** — IF ((SalesHeader."Document Type" <> SalesLine."Document Type") OR
         (SalesHeader."No." <> SalesLine."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:250` — `SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:265` — `CustRec.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:266` — `CustRec.GET(SalesHeader."Bill-to Customer No.");`
- **exit** — IF (CustRec."Cr. Limit Parent Customer No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:268` — `EXIT(ShowWarningCrLimitGroup(SalesHeader."Bill-to Customer No.",CustRec."Cr. Limit Parent Customer No.",NewOrderAmountLCY,OldOrderAmountLCY,FALSE))`
- **exit** — IF (CustRec."Cr. Limit Parent Customer No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:270` — `EXIT(ShowWarning(SalesHeader."Bill-to Customer No.",NewOrderAmountLCY,OldOrderAmountLCY,FALSE));`

---

### Page 343.ServiceHeaderShowWarning

- Depth: 1
- Call path: Codeunit 312.ServiceHeaderCheck → Page 343.ServiceHeaderShowWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 5902 | READ | 4 |
| Table 5911 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:278` — `ServSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:279` — `SalesSetup.GET;`
- **exit** — IF (SalesSetup."Credit Warnings" =
         SalesSetup."Credit Warnings"::"No Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:283` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:286` — `ServLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:287` — `ServLine.SETRANGE("Document Type",ServHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:288` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:304` — `EXIT(ShowWarning(ServHeader."Bill-to Customer No.",NewOrderAmountLCY,0,TRUE));`

---

### Page 343.SalesLineAmount

- Depth: 2
- Call path: Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning → Page 343.SalesLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:334` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:335` — `SalesLine.SETRANGE("Document Type",DocType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:336` — `SalesLine.SETRANGE("Document No.",DocNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:337` — `SalesLine.CALCSUMS("Outstanding Amount (LCY)","Shipped Not Invoiced (LCY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:338` — `EXIT(SalesLine."Outstanding Amount (LCY)" + SalesLine."Shipped Not Invoiced (LCY)");`

---

### Page 343.ServLineAmount

- Depth: 2
- Call path: Codeunit 312.ServiceHeaderCheck → Page 343.ServiceHeaderShowWarning → Page 343.ServLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:343` — `ServLine2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:344` — `ServLine2.SETRANGE("Document Type",DocType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:345` — `ServLine2.SETRANGE("Document No.",DocNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:346` — `ServLine2.CALCSUMS("Outstanding Amount (LCY)","Shipped Not Invoiced (LCY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:347` — `EXIT(ServLine2."Outstanding Amount (LCY)" + ServLine2."Shipped Not Invoiced (LCY)");`

---

### Page 343.ShowWarning

- Depth: 2
- Call path: Codeunit 312.GenJnlLineCheck → Page 343.GenJnlLineShowWarning → Page 343.ShowWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (NewCustNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:355` — `EXIT;`
- **exit** — IF (SalesSetup."Credit Warnings" IN
         [SalesSetup."Credit Warnings"::"Both Warnings",
          SalesSetup."Credit Warnings"::"Credit Limit"]) THEN → IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:369` — `ExitValue := 1;`
- **exit** — IF (CheckOverDueBalance AND
         (SalesSetup."Credit Warnings" IN
          [SalesSetup."Credit Warnings"::"Both Warnings",
           SalesSetup."Credit Warnings"::"Overdue Balance"])) THEN → IF ("Balance Due (LCY)" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:378` — `ExitValue := ExitValue + 2;`
- **exit** — IF (ExitValue > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:390` — `EXIT(TRUE);`

---

### Page 343.ShowWarningCrLimitGroup

- Depth: 2
- Call path: Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning → Page 343.ShowWarningCrLimitGroup
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (NewCustNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:454` — `EXIT;`
- **record_filter** — IF (SalesSetup."Credit Warnings" IN
         [SalesSetup."Credit Warnings"::"Both Warnings",
          SalesSetup."Credit Warnings"::"Credit Limit"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:467` — `CustRec.RESET;`
- **record_filter** — IF (SalesSetup."Credit Warnings" IN
         [SalesSetup."Credit Warnings"::"Both Warnings",
          SalesSetup."Credit Warnings"::"Credit Limit"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:468` — `CustRec.SETFILTER(CustRec."Cr. Limit Parent Customer No.", CustNo);`
- **exit** — IF (SalesSetup."Credit Warnings" IN
         [SalesSetup."Credit Warnings"::"Both Warnings",
          SalesSetup."Credit Warnings"::"Credit Limit"]) THEN → IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:476` — `ExitValue := 1;`
- **record_filter** — IF (CheckOverDueBalance AND
         (SalesSetup."Credit Warnings" IN
          [SalesSetup."Credit Warnings"::"Both Warnings",
           SalesSetup."Credit Warnings"::"Overdue Balance"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:483` — `CustRec.RESET;`
- **record_filter** — IF (CheckOverDueBalance AND
         (SalesSetup."Credit Warnings" IN
          [SalesSetup."Credit Warnings"::"Both Warnings",
           SalesSetup."Credit Warnings"::"Overdue Balance"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:484` — `CustRec.SETFILTER(CustRec."Cr. Limit Parent Customer No.", CustNo);`
- **exit** — IF (CheckOverDueBalance AND
         (SalesSetup."Credit Warnings" IN
          [SalesSetup."Credit Warnings"::"Both Warnings",
           SalesSetup."Credit Warnings"::"Overdue Balance"])) THEN → IF (CustRec."Balance Due (LCY)" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:490` — `ExitValue := ExitValue + 2;`
- **exit** — IF (ExitValue > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:502` — `EXIT(TRUE);`

---

### Table 330.ExchangeAmtFCYToLCY

- Depth: 2
- Call path: Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning → Table 330.ExchangeAmtFCYToLCY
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

### Page 343.CalcCreditLimitLCY

- Depth: 3
- Call path: Codeunit 312.GenJnlLineCheck → Page 343.GenJnlLineShowWarning → Page 343.ShowWarning → Page 343.CalcCreditLimitLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 343.CalcCreditLimitLCYCrLimitGroup

- Depth: 3
- Call path: Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning → Page 343.ShowWarningCrLimitGroup → Page 343.CalcCreditLimitLCYCrLimitGroup
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — IF (CustomerRec.GETFILTER(CustomerRec."Date Filter") = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:515` — `CustomerRec.SETFILTER(CustomerRec."Date Filter",'..%1',WORKDATE);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:516` — `CustomerRec.CALCFIELDS(CustomerRec."Balance (LCY)",CustomerRec."Shipped Not Invoiced (LCY)",CustomerRec."Serv Shipped Not Invoiced(LCY)");`

---

### Page 343.CalcOverdueBalanceLCY

- Depth: 3
- Call path: Codeunit 312.GenJnlLineCheck → Page 343.GenJnlLineShowWarning → Page 343.ShowWarning → Page 343.CalcOverdueBalanceLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 343.CalcOverdueBalanceLCYCrLimitGroup

- Depth: 3
- Call path: Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning → Page 343.ShowWarningCrLimitGroup → Page 343.CalcOverdueBalanceLCYCrLimitGroup
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — IF (CustomerRec.GETFILTER(CustomerRec."Date Filter") = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:549` — `CustomerRec.SETFILTER(CustomerRec."Date Filter",'..%1',WORKDATE);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:550` — `CustomerRec.CALCFIELDS(CustomerRec."Balance Due (LCY)");`

---

### Table 330.FindCurrency

- Depth: 3
- Call path: Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning → Table 330.ExchangeAmtFCYToLCY → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 343.CalcReturnAmounts

- Depth: 4
- Call path: Codeunit 312.GenJnlLineCheck → Page 343.GenJnlLineShowWarning → Page 343.ShowWarning → Page 343.CalcCreditLimitLCY → Page 343.CalcReturnAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:422` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:423` — `SalesLine.SETCURRENTKEY("Document Type","Bill-to Customer No.","Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:424` — `SalesLine.SETRANGE("Document Type",SalesLine."Document Type"::"Return Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:425` — `SalesLine.SETRANGE("Bill-to Customer No.","No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:426` — `SalesLine.CALCSUMS("Outstanding Amount (LCY)","Return Rcd. Not Invd. (LCY)");`

---

### Page 343.CalcReturnAmountsCrLimitGroup

- Depth: 4
- Call path: Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning → Page 343.ShowWarningCrLimitGroup → Page 343.CalcCreditLimitLCYCrLimitGroup → Page 343.CalcReturnAmountsCrLimitGroup
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:557` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:558` — `SalesLine.SETCURRENTKEY("Document Type","Bill-to Customer No.","Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:559` — `SalesLine.SETRANGE("Document Type",SalesLine."Document Type"::"Return Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:560` — `SalesLine.SETRANGE("Bill-to Customer No.",CustomerRec."No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:561` — `SalesLine.CALCSUMS("Outstanding Amount (LCY)","Return Rcd. Not Invd. (LCY)");`

---

### Page 343.CalcTotalOutstandingAmt

- Depth: 4
- Call path: Codeunit 312.GenJnlLineCheck → Page 343.GenJnlLineShowWarning → Page 343.ShowWarning → Page 343.CalcCreditLimitLCY → Page 343.CalcTotalOutstandingAmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:442-444` — `EXIT(
        "Outstanding Orders (LCY)" + "Outstanding Invoices (LCY)" + "Outstanding Serv. Orders (LCY)" +
        "Outstanding Serv.Invoices(LCY)" - SalesOutstandingAmountFromShipment - ServOutstandingAmountFromShipment);`

---

### Page 343.CalcTotalOutstandingAmtCrLimitGroup

- Depth: 4
- Call path: Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning → Page 343.ShowWarningCrLimitGroup → Page 343.CalcCreditLimitLCYCrLimitGroup → Page 343.CalcTotalOutstandingAmtCrLimitGroup
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:574-575` — `CustomerRec.CALCFIELDS(CustomerRec."Outstanding Invoices (LCY)",CustomerRec."Outstanding Orders (LCY)"
        ,CustomerRec."Outstanding Serv.Invoices(LCY)",CustomerRec."Outstanding Serv. Orders (LCY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:579-580` — `EXIT(CustomerRec."Outstanding Orders (LCY)" + CustomerRec."Outstanding Invoices (LCY)" + CustomerRec."Outstanding Serv. Orders (LCY)" +
        CustomerRec."Outstanding Serv.Invoices(LCY)" - SalesOutstandingAmountFromShipment - ServOutstandingAmountFromShipment);`

---

### Table 37.OutstandingInvoiceAmountFromShipment

- Depth: 5
- Call path: Codeunit 312.GenJnlLineCheck → Page 343.GenJnlLineShowWarning → Page 343.ShowWarning → Page 343.CalcCreditLimitLCY → Page 343.CalcTotalOutstandingAmt → Table 37.OutstandingInvoiceAmountFromShipment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:5101` — `SalesLine.SETCURRENTKEY("Document Type","Sell-to Customer No.","Shipment No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:5102` — `SalesLine.SETRANGE("Document Type",SalesLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:5103` — `SalesLine.SETRANGE("Sell-to Customer No.",SellToCustomerNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:5104` — `SalesLine.SETFILTER("Shipment No.",'<>%1','');`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:5105` — `SalesLine.CALCSUMS("Outstanding Amount (LCY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:5106` — `EXIT(SalesLine."Outstanding Amount (LCY)");`

---

### Table 5902.OutstandingInvoiceAmountFromShipment

- Depth: 5
- Call path: Codeunit 312.GenJnlLineCheck → Page 343.GenJnlLineShowWarning → Page 343.ShowWarning → Page 343.CalcCreditLimitLCY → Page 343.CalcTotalOutstandingAmt → Table 5902.OutstandingInvoiceAmountFromShipment
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4182` — `ServiceLine.SETCURRENTKEY("Document Type","Customer No.","Shipment No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4183` — `ServiceLine.SETRANGE("Document Type",ServiceLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4184` — `ServiceLine.SETRANGE("Customer No.",CustomerNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4185` — `ServiceLine.SETFILTER("Shipment No.",'<>%1','');`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4186` — `ServiceLine.CALCSUMS("Outstanding Amount (LCY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4187` — `EXIT(ServiceLine."Outstanding Amount (LCY)");`

---

## 4. Condition-to-data lineage

### Codeunit 312.GenJnlLineCheck

IF condition: NOT GUIALLOWED
- Source: Codeunit312.txt:25
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustCheckCreditLimit.GenJnlLineShowWarning(GenJnlLine)
- Source: Codeunit312.txt:28
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED) = True
    - Unresolved incoming values: GenJnlLine
  - Incoming path 2: IF (NOT GUIALLOWED) = False
    - Unresolved incoming values: GenJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OK
- Source: Codeunit312.txt:31
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED) = True -> IF (CustCheckCreditLimit.GenJnlLineShowWarning(GenJnlLine)) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (NOT GUIALLOWED) = False -> IF (CustCheckCreditLimit.GenJnlLineShowWarning(GenJnlLine)) = True
    - Unresolved incoming values: OK
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 312.SalesHeaderCheck

IF condition: NOT GUIALLOWED
- Source: Codeunit312.txt:38
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustCheckCreditLimit.SalesHeaderShowWarning(SalesHeader)
- Source: Codeunit312.txt:41
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (NOT GUIALLOWED) = False
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 312.SalesLineCheck

IF condition: NOT GUIALLOWED
- Source: Codeunit312.txt:51
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustCheckCreditLimit.SalesLineShowWarning(SalesLine)
- Source: Codeunit312.txt:54
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED) = True
    - Unresolved incoming values: SalesLine
  - Incoming path 2: IF (NOT GUIALLOWED) = False
    - Unresolved incoming values: SalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 312.ServiceHeaderCheck

IF condition: NOT GUIALLOWED
- Source: Codeunit312.txt:64
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustCheckCreditLimit.ServiceHeaderShowWarning(ServiceHeader)
- Source: Codeunit312.txt:67
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED) = True
    - Unresolved incoming values: ServiceHeader
  - Incoming path 2: IF (NOT GUIALLOWED) = False
    - Unresolved incoming values: ServiceHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.GenJnlLineShowWarning

IF condition: SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning"
- Source: Page343.txt:191
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::No Warning - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Credit Warnings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer
- Source: Page343.txt:195
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::Customer - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True
    - Unresolved incoming values: GenJnlLine."Account Type"
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False
    - Unresolved incoming values: GenJnlLine."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.SalesHeaderShowWarning

IF condition: SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning"
- Source: Page343.txt:206
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::No Warning - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Credit Warnings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" = ''
- Source: Page343.txt:210
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SalesHeader."Document Type" IN               [SalesHeader."Document Type"::Quote,                SalesHeader."Document Type"::Order,                SalesHeader."Document Type"::"Return Order"])
- Source: Page343.txt:219
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Quote - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False -> IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustRec."Cr. Limit Parent Customer No." <> ''
- Source: Page343.txt:231
- Table field references:
  - CustRec -> Table 18 (Customer).Cr. Limit Parent Customer No. [Field 50022, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF (SalesHeader."Currency Code" = '') = True -> IF (NOT (SalesHeader."Document Type" IN               [SalesHeader."Document Type"::Quote,             …) = True
    - Unresolved incoming values: CustRec."Cr. Limit Parent Customer No."
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False -> IF (SalesHeader."Currency Code" = '') = True -> IF (NOT (SalesHeader."Document Type" IN               [SalesHeader."Document Type"::Quote,             …) = True
    - Unresolved incoming values: CustRec."Cr. Limit Parent Customer No."
  - Incoming path 3: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF (SalesHeader."Currency Code" = '') = False -> IF (NOT (SalesHeader."Document Type" IN               [SalesHeader."Document Type"::Quote,             …) = True
    - Unresolved incoming values: CustRec."Cr. Limit Parent Customer No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.SalesLineShowError

IF condition: SalesLineShowWarning(SalesLine)
- Source: Page343.txt:586
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.SalesLineShowWarning

IF condition: SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning"
- Source: Page343.txt:243
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::No Warning - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Credit Warnings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesHeader."Document Type" <> SalesLine."Document Type") OR          (SalesHeader."No." <> SalesLine."Document No.")
- Source: Page343.txt:247
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
  - SalesLine -> Table 37 (Sales Line).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesLine."Document Type", SalesHeader."No.", SalesLine."Document No."
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False
    - Unresolved incoming values: SalesHeader."Document Type", SalesLine."Document Type", SalesHeader."No.", SalesLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FIND
- Source: Page343.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF ((SalesHeader."Document Type" <> SalesLine."Document Type") OR          (SalesHeader."No." <> SalesL…) = True
    - Unresolved incoming values: SalesLine.FIND
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False -> IF ((SalesHeader."Document Type" <> SalesLine."Document Type") OR          (SalesHeader."No." <> SalesL…) = True
    - Unresolved incoming values: SalesLine.FIND
  - Incoming path 3: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF ((SalesHeader."Document Type" <> SalesLine."Document Type") OR          (SalesHeader."No." <> SalesL…) = False
    - Unresolved incoming values: SalesLine.FIND
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustRec."Cr. Limit Parent Customer No." <> ''
- Source: Page343.txt:267
- Table field references:
  - CustRec -> Table 18 (Customer).Cr. Limit Parent Customer No. [Field 50022, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF ((SalesHeader."Document Type" <> SalesLine."Document Type") OR          (SalesHeader."No." <> SalesL…) = True -> IF (SalesLine.FIND) = True
    - Unresolved incoming values: CustRec."Cr. Limit Parent Customer No."
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False -> IF ((SalesHeader."Document Type" <> SalesLine."Document Type") OR          (SalesHeader."No." <> SalesL…) = True -> IF (SalesLine.FIND) = True
    - Unresolved incoming values: CustRec."Cr. Limit Parent Customer No."
  - Incoming path 3: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF ((SalesHeader."Document Type" <> SalesLine."Document Type") OR          (SalesHeader."No." <> SalesL…) = False -> IF (SalesLine.FIND) = True
    - Unresolved incoming values: CustRec."Cr. Limit Parent Customer No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.ServiceHeaderShowWarning

IF condition: SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning"
- Source: Page343.txt:280
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::No Warning - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Credit Warnings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDSET
- Source: Page343.txt:289
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True
    - Unresolved incoming values: ServLine.FINDSET
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False
    - Unresolved incoming values: ServLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServHeader."Document Type" <> ServHeader."Document Type"::Order
- Source: Page343.txt:301
- Table field references:
  - ServHeader -> Table 5900 (Service Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF (ServLine.FINDSET) = True
    - Unresolved incoming values: ServHeader."Document Type"
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False -> IF (ServLine.FINDSET) = True
    - Unresolved incoming values: ServHeader."Document Type"
  - Incoming path 3: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF (ServLine.FINDSET) = False
    - Unresolved incoming values: ServHeader."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.ShowWarning

IF condition: NewCustNo = ''
- Source: Page343.txt:354
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCustNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           SalesSetup."Credit Warnings"::"Credit Limit"]
- Source: Page343.txt:363
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::Both Warnings - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Option member: Credit Warnings::Credit Limit - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True
    - Unresolved incoming values: SalesSetup."Credit Warnings"
  - Incoming path 2: IF (NewCustNo = '') = False
    - Unresolved incoming values: SalesSetup."Credit Warnings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)
- Source: Page343.txt:368
- Table field references:
  - Rec -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
    - Unresolved incoming values: CustCreditAmountLCY
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
    - Unresolved incoming values: CustCreditAmountLCY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit Warnings"::"Both Warnings",            SalesSetup."Credit Warnings"::"Overdue Balance"])
- Source: Page343.txt:371
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::Both Warnings - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Option member: Credit Warnings::Overdue Balance - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True
    - Unresolved incoming values: CheckOverDueBalance, SalesSetup."Credit Warnings"
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True
    - Unresolved incoming values: CheckOverDueBalance, SalesSetup."Credit Warnings"
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = False
    - Unresolved incoming values: CheckOverDueBalance, SalesSetup."Credit Warnings"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Balance Due (LCY)" > 0
- Source: Page343.txt:377
- Table field references:
  - Rec -> Table 18 (Customer).Balance Due (LCY) [Field 67, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = False -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExitValue > 0
- Source: Page343.txt:381
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF ("Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 378)
      - Depends on ExitValue assigned ExitValue + 2 at line 378
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF ("Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 378)
      - Depends on ExitValue assigned ExitValue + 2 at line 378
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = False -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF ("Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 378)
      - Depends on ExitValue assigned ExitValue + 2 at line 378
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ExitValue
- Source: Page343.txt:382
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.ShowWarningCrLimitGroup

IF condition: NewCustNo = ''
- Source: Page343.txt:453
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCustNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Page343.txt:460
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NewCustNo = '') = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           SalesSetup."Credit Warnings"::"Credit Limit"]
- Source: Page343.txt:463
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::Both Warnings - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Option member: Credit Warnings::Credit Limit - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: SalesSetup."Credit Warnings"
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (FINDFIRST) = True
    - Unresolved incoming values: SalesSetup."Credit Warnings"
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (FINDFIRST) = False
    - Unresolved incoming values: SalesSetup."Credit Warnings"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustRec.FIND('-')
- Source: Page343.txt:469
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (FINDFIRST) = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> 0)
- Source: Page343.txt:475
- Table field references:
  - CustRec -> Table 18 (Customer).Credit Limit Group (LCY) [Field 50023, Decimal]
  - Rec -> Table 18 (Customer).Credit Limit Group (LCY) [Field 50023, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True
    - Unresolved incoming values: CustCreditAmountLCYGroup, CustRec."Credit Limit Group (LCY)"
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True
    - Unresolved incoming values: CustCreditAmountLCYGroup, CustRec."Credit Limit Group (LCY)"
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (FINDFIRST) = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True
    - Unresolved incoming values: CustCreditAmountLCYGroup, CustRec."Credit Limit Group (LCY)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit Warnings"::"Both Warnings",            SalesSetup."Credit Warnings"::"Overdue Balance"])
- Source: Page343.txt:478
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::Both Warnings - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Option member: Credit Warnings::Overdue Balance - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True
    - Unresolved incoming values: CheckOverDueBalance, SalesSetup."Credit Warnings"
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True
    - Unresolved incoming values: CheckOverDueBalance, SalesSetup."Credit Warnings"
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (FINDFIRST) = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True
    - Unresolved incoming values: CheckOverDueBalance, SalesSetup."Credit Warnings"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustRec.FIND('-')
- Source: Page343.txt:485
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (FINDFIRST) = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustRec."Balance Due (LCY)" > 0
- Source: Page343.txt:489
- Table field references:
  - CustRec -> Table 18 (Customer).Balance Due (LCY) [Field 67, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True
    - Unresolved incoming values: CustRec."Balance Due (LCY)"
  - Incoming path 2: IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True
    - Unresolved incoming values: CustRec."Balance Due (LCY)"
  - Incoming path 3: IF (FINDFIRST) = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True
    - Unresolved incoming values: CustRec."Balance Due (LCY)"
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExitValue > 0
- Source: Page343.txt:493
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True -> IF (CustRec."Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 490)
      - Depends on ExitValue assigned ExitValue + 2 at line 490
  - Incoming path 2: IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True -> IF (CustRec."Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 490)
      - Depends on ExitValue assigned ExitValue + 2 at line 490
  - Incoming path 3: IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True -> IF (CustRec."Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 490)
      - Depends on ExitValue assigned ExitValue + 2 at line 490
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ExitValue
- Source: Page343.txt:494
- Assignment provenance: no tracked prior explicit assignment found.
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

### Page 343.CalcCreditLimitLCY

IF condition: GETFILTER("Date Filter") = ''
- Source: Page343.txt:396
- Table field references:
  - Rec -> Table 18 (Customer).Date Filter [Field 55, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "No." = CustNo
- Source: Page343.txt:403
- Table field references:
  - Rec -> Table 18 (Customer).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("Date Filter") = '') = True
    - Unresolved incoming values: CustNo
  - Incoming path 2: IF (GETFILTER("Date Filter") = '') = False
    - Unresolved incoming values: CustNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.CalcCreditLimitLCYCrLimitGroup

IF condition: GETFILTER("Date Filter") = ''
- Source: Page343.txt:512
- Table field references:
  - Rec -> Table 18 (Customer).Date Filter [Field 55, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustomerRec.GETFILTER(CustomerRec."Date Filter") = ''
- Source: Page343.txt:514
- Table field references:
  - CustomerRec -> Table 18 (Customer).Date Filter [Field 55, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("Date Filter") = '') = True
    - Unresolved incoming values: CustomerRec."Date Filter"
  - Incoming path 2: IF (GETFILTER("Date Filter") = '') = False
    - Unresolved incoming values: CustomerRec."Date Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustomerRec."No." = "No."
- Source: Page343.txt:520
- Table field references:
  - CustomerRec -> Table 18 (Customer).No. [Field 1, Code20]
  - Rec -> Table 18 (Customer).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("Date Filter") = '') = True -> IF (CustomerRec.GETFILTER(CustomerRec."Date Filter") = '') = True
    - Unresolved incoming values: CustomerRec."No."
  - Incoming path 2: IF (GETFILTER("Date Filter") = '') = False -> IF (CustomerRec.GETFILTER(CustomerRec."Date Filter") = '') = True
    - Unresolved incoming values: CustomerRec."No."
  - Incoming path 3: IF (GETFILTER("Date Filter") = '') = True -> IF (CustomerRec.GETFILTER(CustomerRec."Date Filter") = '') = False
    - Unresolved incoming values: CustomerRec."No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustomerRec."No." = CustNoCrLimitGroup
- Source: Page343.txt:528
- Table field references:
  - CustomerRec -> Table 18 (Customer).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("Date Filter") = '') = True -> IF (CustomerRec.GETFILTER(CustomerRec."Date Filter") = '') = True -> IF (CustomerRec."No." = "No.") = True
    - Unresolved incoming values: CustomerRec."No.", CustNoCrLimitGroup
  - Incoming path 2: IF (GETFILTER("Date Filter") = '') = False -> IF (CustomerRec.GETFILTER(CustomerRec."Date Filter") = '') = True -> IF (CustomerRec."No." = "No.") = True
    - Unresolved incoming values: CustomerRec."No.", CustNoCrLimitGroup
  - Incoming path 3: IF (GETFILTER("Date Filter") = '') = True -> IF (CustomerRec.GETFILTER(CustomerRec."Date Filter") = '') = False -> IF (CustomerRec."No." = "No.") = True
    - Unresolved incoming values: CustomerRec."No.", CustNoCrLimitGroup
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.CalcOverdueBalanceLCY

IF condition: GETFILTER("Date Filter") = ''
- Source: Page343.txt:415
- Table field references:
  - Rec -> Table 18 (Customer).Date Filter [Field 55, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.CalcOverdueBalanceLCYCrLimitGroup

IF condition: GETFILTER("Date Filter") = ''
- Source: Page343.txt:546
- Table field references:
  - Rec -> Table 18 (Customer).Date Filter [Field 55, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustomerRec.GETFILTER(CustomerRec."Date Filter") = ''
- Source: Page343.txt:548
- Table field references:
  - CustomerRec -> Table 18 (Customer).Date Filter [Field 55, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("Date Filter") = '') = True
    - Unresolved incoming values: CustomerRec."Date Filter"
  - Incoming path 2: IF (GETFILTER("Date Filter") = '') = False
    - Unresolved incoming values: CustomerRec."Date Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.FindCurrency

IF condition: (CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)
- Source: Table330.txt:323
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode2, CacheNo, CurrencyCode, Date2, Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Table330.txt:326
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)) = False
    - Unresolved incoming values: Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 290 — VAT Amount Line | DELETEALL | 2 | 0 |
| Table 37 — Sales Line | DELETEALL | 1 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 2 | 0 |
| Table 5902 — Service Line | DELETEALL | 1 | 0 |
| Table 5936 — Service Document Register | DELETEALL | 2 | 0 |
| Table 290 — VAT Amount Line | INSERT | 2 | 0 |
| Table 5902 — Service Line | INSERT | 1 | 0 |
| Table 290 — VAT Amount Line | MODIFY | 8 | 0 |
| Table 37 — Sales Line | MODIFY | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 1 | 0 |
| Table 5902 — Service Line | MODIFY | 2 | 0 |
| Table 5907 — Service Ledger Entry | MODIFY | 1 | 0 |
| Table 1003 — Job Planning Line | READ | 12 | 0 |
| Table 111 — Sales Shipment Line | READ | 2 | 0 |
| Table 14 — Location | READ | 10 | 0 |
| Table 15 — G/L Account | READ | 5 | 0 |
| Table 156 — Resource | READ | 7 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 21 | 1 |
| Table 200 — Work Type | READ | 2 | 0 |
| Table 204 — Unit of Measure | READ | 3 | 0 |
| Table 205 — Resource Unit of Measure | READ | 2 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 9 | 0 |
| Table 290 — VAT Amount Line | READ | 6 | 0 |
| Table 30 — Item Translation | READ | 2 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 7 | 0 |
| Table 313 — Inventory Setup | READ | 3 | 0 |
| Table 32 — Item Ledger Entry | READ | 28 | 0 |
| Table 325 — VAT Posting Setup | READ | 3 | 0 |
| Table 330 — Currency Exchange Rate | READ | 3 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 15 | 1 |
| Table 37 — Sales Line | READ | 58 | 1 |
| Table 4 — Currency | READ | 12 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 44 — Sales Comment Line | READ | 7 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 6 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 2 | 0 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 2 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5769 — Warehouse Setup | READ | 2 | 0 |
| Table 5790 — Shipping Agent Services | READ | 3 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 31 | 0 |
| Table 5900 — Service Header | READ | 6 | 0 |
| Table 5901 — Service Item Line | READ | 24 | 0 |
| Table 5902 — Service Line | READ | 63 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5907 — Service Ledger Entry | READ | 1 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 2 | 0 |
| Table 5917 — Fault Reason Code | READ | 4 | 0 |
| Table 5936 — Service Document Register | READ | 9 | 0 |
| Table 5940 — Service Item | READ | 6 | 0 |
| Table 5941 — Service Item Component | READ | 2 | 0 |
| Table 5965 — Service Contract Header | READ | 3 | 0 |
| Table 5966 — Contract Group | READ | 1 | 0 |
| Table 5990 — Service Shipment Header | READ | 10 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 6635 — Return Reason | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 2 | 0 |
| Table 7303 — Bin Type | READ | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 4 | 1 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 900 — Assembly Header | READ | 2 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 3 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 99000880 — Order Promising Line | READ | 4 | 0 |
| Table 167 — Job | REF | 6 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 4 | 0 |
| Table 5714 — Responsibility Center | REF | 6 | 0 |
| Table 5902 — Service Line | REF | 6 | 0 |
| Table 1001 — Job Task | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 14 | 0 |
| Table 15 — G/L Account | RELATION | 3 | 0 |
| Table 156 — Resource | RELATION | 8 | 0 |
| Table 167 — Job | RELATION | 6 | 0 |
| Table 18 — Customer | RELATION | 8 | 0 |
| Table 200 — Work Type | RELATION | 2 | 0 |
| Table 204 — Unit of Measure | RELATION | 2 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 2 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 2 | 0 |
| Table 258 — Transaction Type | RELATION | 2 | 0 |
| Table 259 — Transport Method | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 37 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 2 | 0 |
| Table 284 — Area | RELATION | 4 | 0 |
| Table 285 — Transaction Specification | RELATION | 2 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 318 — Tax Area | RELATION | 3 | 0 |
| Table 321 — Tax Group | RELATION | 3 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 340 — Customer Discount Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 5 | 0 |
| Table 349 — Dimension Value | RELATION | 5 | 0 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 2 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 4 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 0 |
| Table 5401 — Item Variant | RELATION | 3 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 3 | 0 |
| Table 560 — VAT Clause | RELATION | 2 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 2 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 2 | 0 |
| Table 5723 — Product Group | RELATION | 3 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 5900 — Service Header | RELATION | 1 | 0 |
| Table 5901 — Service Item Line | RELATION | 1 | 0 |
| Table 5902 — Service Line | RELATION | 1 | 0 |
| Table 5905 — Service Cost | RELATION | 1 | 0 |
| Table 5915 — Fault Area | RELATION | 1 | 0 |
| Table 5916 — Symptom Code | RELATION | 1 | 0 |
| Table 5917 — Fault Reason Code | RELATION | 1 | 0 |
| Table 5918 — Fault Code | RELATION | 1 | 0 |
| Table 5919 — Resolution Code | RELATION | 1 | 0 |
| Table 5940 — Service Item | RELATION | 2 | 0 |
| Table 5965 — Service Contract Header | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 2 | 0 |
| Table 6080 — Service Price Group | RELATION | 1 | 0 |
| Table 6082 — Service Price Adjustment Group | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 2 | 0 |
| Table 7 — Standard Text | RELATION | 2 | 0 |
| Table 7302 — Bin Content | RELATION | 3 | 0 |
| Table 7354 — Bin | RELATION | 2 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 2 | 0 |
| Table 950 — Time Sheet Header | RELATION | 1 | 0 |
| Table 951 — Time Sheet Line | RELATION | 1 | 0 |
| Table 952 — Time Sheet Detail | RELATION | 1 | 0 |
| Table 18 — Customer | SOURCE | 1 | 0 |
| Table 37 — Sales Line | VALIDATE | 3 | 0 |
| Table 5902 — Service Line | VALIDATE | 11 | 0 |
| Table 1003 — Job Planning Line | VAR | 4 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 10 | 0 |
| Table 15 — G/L Account | VAR | 4 | 0 |
| Table 156 — Resource | VAR | 5 | 0 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 13 | 0 |
| Table 200 — Work Type | VAR | 2 | 0 |
| Table 202 — Resource Cost | VAR | 2 | 0 |
| Table 204 — Unit of Measure | VAR | 2 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 2 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 10 | 0 |
| Table 290 — VAT Amount Line | VAR | 6 | 0 |
| Table 30 — Item Translation | VAR | 2 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 0 |
| Table 313 — Inventory Setup | VAR | 2 | 0 |
| Table 32 — Item Ledger Entry | VAR | 15 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 4 | 0 |
| Table 337 — Reservation Entry | VAR | 2 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 14 | 0 |
| Table 37 — Sales Line | VAR | 17 | 0 |
| Table 4 — Currency | VAR | 13 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 2 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 2 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5718 — Nonstock Item | VAR | 2 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 2 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5769 — Warehouse Setup | VAR | 2 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 2 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 8 | 0 |
| Table 5901 — Service Item Line | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 14 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5907 — Service Ledger Entry | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 2 | 0 |
| Table 5917 — Fault Reason Code | VAR | 1 | 0 |
| Table 5936 — Service Document Register | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 2 | 0 |
| Table 5966 — Contract Group | VAR | 1 | 0 |
| Table 5972 — Contract/Service Discount | VAR | 1 | 0 |
| Table 5990 — Service Shipment Header | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 2 | 0 |
| Table 6661 — Return Receipt Line | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 2 | 0 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 1 |
| Table 7354 — Bin | VAR | 1 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 6 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 4 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 99000880 — Order Promising Line | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 12 | 0 |
| Table 37 — Sales Line | WRITE | 2 | 0 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 3 | 0 |
| Table 5902 — Service Line | WRITE | 4 | 0 |
| Table 5907 — Service Ledger Entry | WRITE | 1 | 0 |
| Table 5936 — Service Document Register | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 312.ServiceHeaderCheck | CHANGED | Page 343.ServiceHeaderShowWarning | MODIFIED_STANDARD |
| Page 343.CalcTotalOutstandingAmt | MODIFIED_STANDARD | Table 5902.OutstandingInvoiceAmountFromShipment | STANDARD_UNCHANGED |
| Page 343.CalcTotalOutstandingAmtCrLimitGroup | ADDED | Table 37.OutstandingInvoiceAmountFromShipment | MODIFIED_STANDARD |
| Page 343.CalcTotalOutstandingAmtCrLimitGroup | ADDED | Table 5902.OutstandingInvoiceAmountFromShipment | STANDARD_UNCHANGED |
| Page 343.SalesHeaderShowWarning | CHANGED | Page 343.SalesLineAmount | MODIFIED_STANDARD |
| Page 343.SalesHeaderShowWarning | CHANGED | Page 343.ShowWarning | MODIFIED_STANDARD |
| Page 343.SalesHeaderShowWarning | CHANGED | Page 343.ShowWarningCrLimitGroup | ADDED |
| Page 343.SalesHeaderShowWarning | CHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Page 343.SalesLineShowError | ADDED | Page 343.SalesLineShowWarning | CHANGED |
| Page 343.SalesLineShowWarning | CHANGED | Page 343.SalesLineAmount | MODIFIED_STANDARD |
| Page 343.SalesLineShowWarning | CHANGED | Page 343.ShowWarning | MODIFIED_STANDARD |
| Page 343.SalesLineShowWarning | CHANGED | Page 343.ShowWarningCrLimitGroup | ADDED |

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

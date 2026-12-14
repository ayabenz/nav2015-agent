# NAV Business Process: XMLport 50057

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `XMLport 50057`
- Maximum call depth: `5`
- Procedures discovered: `20`
- CALL edges: `15`
- Procedures with condition analysis: `20`
- Table metadata loaded: `101`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 20 |
| Call edges | 15 |
| Tables referenced | 94 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 7 |
| Table usage INSERT | 45 |
| Table usage MODIFY | 52 |
| Table usage READ | 663 |
| Table usage REF | 35 |
| Table usage SOURCE | 3 |
| Table usage VALIDATE | 24 |
| Table usage VAR | 399 |
| Table usage WRITE | 105 |
| Source effect error | 2 |
| Source effect exit | 17 |
| Source effect record_calculation | 6 |
| Source effect record_filter | 26 |
| Source effect record_lookup | 4 |
| Source effect record_write | 2 |

## 3. Procedure call paths

### XMLport 50057.CalcCreditLimitLCY

- Depth: 0
- Call path: XMLport 50057.CalcCreditLimitLCY
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — IF ((NoCust <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50057.txt:215` — `recCust.SETRANGE("No.",NoCust);`
- **record_filter** — IF ((NoCust <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50057.txt:216` — `recCust.SETFILTER("Date Filter",'..%1',WORKDATE);`
- **record_calculation** — IF ((NoCust <> '')) THEN → IF (recCust.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50057.txt:219` — `recCust.CALCFIELDS("Balance (LCY)","Outstanding Orders (LCY)","Shipped Not Invoiced (LCY)");`
- **error** — IF ((NoCust <> '')) THEN → IF (recCust.FINDFIRST) THEN → IF (recCust."Credit Limit (LCY)" > 0) THEN → IF (CustCreditAmountLCY > recCust."Credit Limit (LCY)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50057.txt:248-255` — `ERROR('COS Melebihi Kredit Limit...'
                     + '\Balance (LCY) : '+ FORMAT(recCust."Balance (LCY)")
                     + '\Outstanding Amt. LCY : '+ FORMAT(OrderAmountTotalLCY)
                     + '\Shipped/Ret.Rcd. Not : '+ FORMAT((recCust."Shipped Not Invoiced (LCY)" - RcdNotInvdRetOrdersLCY))
                     + '\Current Amount (LCY) : '+ FORMAT(OrderAmountThisOrderLCY)
                     + '\Total Amount (LCY)   : '+ FORMAT(CustCreditAmountLCY)
                     + '\Credit Limit (LCY)   : '+ FORMAT(recCust."Credit Limit (LCY)")
                     );`

---

### XMLport 50057.CalcOverdueBalanceLCY

- Depth: 0
- Call path: XMLport 50057.CalcOverdueBalanceLCY
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50057.CalcReturnAmounts

- Depth: 0
- Call path: XMLport 50057.CalcReturnAmounts
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50057.txt:272` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50057.txt:273` — `SalesLine.SETCURRENTKEY("Document Type","Bill-to Customer No.","Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50057.txt:274` — `SalesLine.SETRANGE("Document Type",SalesLine."Document Type"::"Return Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50057.txt:275` — `SalesLine.SETRANGE("Bill-to Customer No.",NoCust);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50057.txt:276` — `SalesLine.CALCSUMS("Outstanding Amount (LCY)","Return Rcd. Not Invd. (LCY)");`

---

### XMLport 50057.SalesLineShowWarning

- Depth: 0
- Call path: XMLport 50057.SalesLineShowWarning
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50057.SelectStr2

- Depth: 0
- Call path: XMLport 50057.SelectStr2
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (SplitCounter = number) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50057.txt:314` — `ExitValue += FORMAT(options[i]);`

---

### XMLport 50057.SetNomorSO

- Depth: 0
- Call path: XMLport 50057.SetNomorSO
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50057.strReplace

- Depth: 0
- Call path: XMLport 50057.strReplace
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50057.txt:207` — `EXIT (st)`

---

### Codeunit 312.SalesLineManualCheck

- Depth: 1
- Call path: XMLport 50057 → Codeunit 312.SalesLineManualCheck
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7600.CheckDateStatus

- Depth: 1
- Call path: XMLport 50057 → Codeunit 7600.CheckDateStatus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7601 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:86` — `BaseCalChange.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:87` — `BaseCalChange.SETRANGE("Base Calendar Code",CalendarCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:94` — `EXIT(BaseCalChange.Nonworking);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:99` — `EXIT(BaseCalChange.Nonworking);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:106` — `EXIT(BaseCalChange.Nonworking);`

---

### Codeunit 80.CalcInsentifTambahanLineAmt2

- Depth: 1
- Call path: XMLport 50057 → Codeunit 80.CalcInsentifTambahanLineAmt2
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | MODIFY | 1 |
| Table 37 | MODIFY | 1 |
| Table 36 | READ | 1 |
| Table 37 | READ | 5 |
| Table 36 | WRITE | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7359` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7360` — `SalesLine.SETRANGE(SalesLine."Document Type", RecSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7361` — `SalesLine.SETFILTER(SalesLine."Document No.", RecSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7363` — `SalesLine.SETFILTER(SalesLine.Type, '<>%1', SalesLine.Type::" ");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7375` — `SalesLine.MODIFY;`
- **record_lookup** — IF (tipe = 2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7383` — `SalesHeader.GET(RecSlsHeader."Document Type", RecSlsHeader."No.");`
- **record_write** — IF (tipe = 2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7385` — `SalesHeader.MODIFY;`

---

### Codeunit 312.CalcReturnAmounts

- Depth: 2
- Call path: XMLport 50057 → Codeunit 312.SalesLineManualCheck → Codeunit 312.CalcReturnAmounts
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

### Page 343.SalesLineShowError

- Depth: 2
- Call path: XMLport 50057 → Codeunit 312.SalesLineManualCheck → Page 343.SalesLineShowError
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

- Depth: 3
- Call path: XMLport 50057 → Codeunit 312.SalesLineManualCheck → Page 343.SalesLineShowError → Page 343.SalesLineShowWarning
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

### Page 343.SalesLineAmount

- Depth: 4
- Call path: XMLport 50057 → Codeunit 312.SalesLineManualCheck → Page 343.SalesLineShowError → Page 343.SalesLineShowWarning → Page 343.SalesLineAmount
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

### Page 343.ShowWarning

- Depth: 4
- Call path: XMLport 50057 → Codeunit 312.SalesLineManualCheck → Page 343.SalesLineShowError → Page 343.SalesLineShowWarning → Page 343.ShowWarning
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

- Depth: 4
- Call path: XMLport 50057 → Codeunit 312.SalesLineManualCheck → Page 343.SalesLineShowError → Page 343.SalesLineShowWarning → Page 343.ShowWarningCrLimitGroup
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

### Page 343.CalcCreditLimitLCY

- Depth: 5
- Call path: XMLport 50057 → Codeunit 312.SalesLineManualCheck → Page 343.SalesLineShowError → Page 343.SalesLineShowWarning → Page 343.ShowWarning → Page 343.CalcCreditLimitLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 343.CalcCreditLimitLCYCrLimitGroup

- Depth: 5
- Call path: XMLport 50057 → Codeunit 312.SalesLineManualCheck → Page 343.SalesLineShowError → Page 343.SalesLineShowWarning → Page 343.ShowWarningCrLimitGroup → Page 343.CalcCreditLimitLCYCrLimitGroup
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

- Depth: 5
- Call path: XMLport 50057 → Codeunit 312.SalesLineManualCheck → Page 343.SalesLineShowError → Page 343.SalesLineShowWarning → Page 343.ShowWarning → Page 343.CalcOverdueBalanceLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 343.CalcOverdueBalanceLCYCrLimitGroup

- Depth: 5
- Call path: XMLport 50057 → Codeunit 312.SalesLineManualCheck → Page 343.SalesLineShowError → Page 343.SalesLineShowWarning → Page 343.ShowWarningCrLimitGroup → Page 343.CalcOverdueBalanceLCYCrLimitGroup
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

## 4. Condition-to-data lineage

### XMLport 50057.CalcCreditLimitLCY

IF condition: (NoCust <> '')
- Source: XMLPort50057.txt:214
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoCust
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: recCust.FINDFIRST
- Source: XMLPort50057.txt:217
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((NoCust <> '')) = True
    - Unresolved incoming values: recCust.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OrderAmountTotalLCY > 0)
- Source: XMLPort50057.txt:228
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((NoCust <> '')) = True -> IF (recCust.FINDFIRST) = True
    - Unresolved incoming values: OrderAmountTotalLCY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: recCust."Credit Limit (LCY)" > 0
- Source: XMLPort50057.txt:246
- Table field references:
  - recCust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((NoCust <> '')) = True -> IF (recCust.FINDFIRST) = True -> IF ((OrderAmountTotalLCY > 0)) = True
    - Unresolved incoming values: recCust."Credit Limit (LCY)"
  - Incoming path 2: IF ((NoCust <> '')) = True -> IF (recCust.FINDFIRST) = True -> IF ((OrderAmountTotalLCY > 0)) = False
    - Unresolved incoming values: recCust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustCreditAmountLCY > recCust."Credit Limit (LCY)"
- Source: XMLPort50057.txt:247
- Table field references:
  - recCust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((NoCust <> '')) = True -> IF (recCust.FINDFIRST) = True -> IF ((OrderAmountTotalLCY > 0)) = True -> IF (recCust."Credit Limit (LCY)" > 0) = True
    - CustCreditAmountLCY := recCust."Balance (LCY)" +               (recCust."Shipped Not Invoiced (LCY)" - RcdNotInvdRetOrdersLCY) +               OrderAmountTotalLCY + OrderAmountThisOrderLCY (source line 233)
      - Upstream recCust."Balance (LCY)" has no tracked assignment on this path
      - Upstream recCust."Shipped Not Invoiced (LCY)" has no tracked assignment on this path
    - Unresolved incoming values: recCust."Credit Limit (LCY)"
  - Incoming path 2: IF ((NoCust <> '')) = True -> IF (recCust.FINDFIRST) = True -> IF ((OrderAmountTotalLCY > 0)) = False -> IF (recCust."Credit Limit (LCY)" > 0) = True
    - CustCreditAmountLCY := recCust."Balance (LCY)" +               (recCust."Shipped Not Invoiced (LCY)" - RcdNotInvdRetOrdersLCY) +               OrderAmountTotalLCY + OrderAmountThisOrderLCY (source line 233)
      - Upstream recCust."Balance (LCY)" has no tracked assignment on this path
      - Upstream recCust."Shipped Not Invoiced (LCY)" has no tracked assignment on this path
    - Unresolved incoming values: recCust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50057.SelectStr2

IF condition: SplitCounter = number
- Source: XMLPort50057.txt:313
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SplitCounter, number
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7600.CheckDateStatus

IF condition: BaseCalChange.FINDSET
- Source: Codeunit7600.txt:88
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BaseCalChange.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CalcInsentifTambahanLineAmt2

IF condition: SalesLine.FIND('-')
- Source: Codeunit80.txt:7365
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tipe = 2
- Source: Codeunit80.txt:7382
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: tipe
  - Incoming path 2: IF (SalesLine.FIND('-')) = False
    - Unresolved incoming values: tipe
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 904 — Assemble-to-Order Link | DELETE | 1 | 0 |
| Table 32 — Item Ledger Entry | DELETEALL | 1 | 0 |
| Table 37 — Sales Line | DELETEALL | 1 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 1 | 0 |
| Table 50010 — External Document Line | DELETEALL | 1 | 1 |
| Table 5765 — Warehouse Request | DELETEALL | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 1 | 0 |
| Table 7604 — Where Used Base Calendar | DELETEALL | 1 | 0 |
| Table 110 — Sales Shipment Header | INSERT | 2 | 0 |
| Table 111 — Sales Shipment Line | INSERT | 2 | 0 |
| Table 112 — Sales Invoice Header | INSERT | 3 | 0 |
| Table 113 — Sales Invoice Line | INSERT | 3 | 0 |
| Table 114 — Sales Cr.Memo Header | INSERT | 3 | 0 |
| Table 115 — Sales Cr.Memo Line | INSERT | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | INSERT | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | INSERT | 1 | 0 |
| Table 32 — Item Ledger Entry | INSERT | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 37 — Sales Line | INSERT | 5 | 0 |
| Table 43 — Purch. Comment Line | INSERT | 1 | 0 |
| Table 44 — Sales Comment Line | INSERT | 2 | 1 |
| Table 50010 — External Document Line | INSERT | 1 | 1 |
| Table 50016 — Sales Item Customer Register | INSERT | 1 | 1 |
| Table 6507 — Item Entry Relation | INSERT | 3 | 0 |
| Table 6508 — Value Entry Relation | INSERT | 1 | 0 |
| Table 6660 — Return Receipt Header | INSERT | 2 | 0 |
| Table 6661 — Return Receipt Line | INSERT | 2 | 0 |
| Table 7604 — Where Used Base Calendar | INSERT | 6 | 0 |
| Table 914 — Posted Assemble-to-Order Link | INSERT | 1 | 0 |
| Table 112 — Sales Invoice Header | MODIFY | 4 | 1 |
| Table 113 — Sales Invoice Line | MODIFY | 4 | 1 |
| Table 114 — Sales Cr.Memo Header | MODIFY | 4 | 1 |
| Table 115 — Sales Cr.Memo Line | MODIFY | 4 | 1 |
| Table 336 — Tracking Specification | MODIFY | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 8 | 1 |
| Table 37 — Sales Line | MODIFY | 13 | 1 |
| Table 38 — Purchase Header | MODIFY | 2 | 0 |
| Table 39 — Purchase Line | MODIFY | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | MODIFY | 1 | 0 |
| Table 50016 — Sales Item Customer Register | MODIFY | 1 | 1 |
| Table 5092 — Opportunity | MODIFY | 1 | 0 |
| Table 5093 — Opportunity Entry | MODIFY | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 3 | 0 |
| Table 5941 — Service Item Component | MODIFY | 1 | 0 |
| Table 6661 — Return Receipt Line | MODIFY | 1 | 0 |
| Table 900 — Assembly Header | MODIFY | 1 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 18 | 0 |
| Table 112 — Sales Invoice Header | READ | 5 | 1 |
| Table 113 — Sales Invoice Line | READ | 10 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 3 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 10 | 1 |
| Table 14 — Location | READ | 5 | 0 |
| Table 15 — G/L Account | READ | 2 | 0 |
| Table 156 — Resource | READ | 1 | 1 |
| Table 17 — G/L Entry | READ | 13 | 1 |
| Table 18 — Customer | READ | 33 | 1 |
| Table 21 — Cust. Ledger Entry | READ | 4 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 23 — Vendor | READ | 6 | 0 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 252 — General Posting Setup | READ | 2 | 0 |
| Table 27 — Item | READ | 6 | 1 |
| Table 308 — No. Series | READ | 2 | 1 |
| Table 309 — No. Series Line | READ | 8 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 10 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 26 | 1 |
| Table 325 — VAT Posting Setup | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 3 | 0 |
| Table 337 — Reservation Entry | READ | 16 | 0 |
| Table 36 — Sales Header | READ | 29 | 1 |
| Table 37 — Sales Line | READ | 232 | 1 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 4 | 0 |
| Table 4 — Currency | READ | 2 | 0 |
| Table 409 — SMTP Mail Setup | READ | 1 | 1 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 3 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 3 | 0 |
| Table 43 — Purch. Comment Line | READ | 4 | 0 |
| Table 44 — Sales Comment Line | READ | 7 | 0 |
| Table 454 — Approval Entry | READ | 5 | 0 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 5092 — Opportunity | READ | 5 | 0 |
| Table 5093 — Opportunity Entry | READ | 4 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 5 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 1 |
| Table 5790 — Shipping Agent Services | READ | 4 | 0 |
| Table 5802 — Value Entry | READ | 10 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 27 | 0 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 8 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 3 | 0 |
| Table 5941 — Service Item Component | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 6507 — Item Entry Relation | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 13 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 14 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 14 | 0 |
| Table 7601 — Base Calendar Change | READ | 10 | 1 |
| Table 7602 — Customized Calendar Change | READ | 11 | 0 |
| Table 79 — Company Information | READ | 5 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 7 | 1 |
| Table 98 — General Ledger Setup | READ | 3 | 1 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 1 | 0 |
| Table 167 — Job | REF | 1 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 17 | 0 |
| Table 39 — Purchase Line | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 1 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 18 — Customer | SOURCE | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 1 |
| Table 17 — G/L Entry | VALIDATE | 2 | 1 |
| Table 36 — Sales Header | VALIDATE | 12 | 1 |
| Table 37 — Sales Line | VALIDATE | 9 | 0 |
| Table 81 — Gen. Journal Line | VALIDATE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 5 | 0 |
| Table 111 — Sales Shipment Line | VAR | 13 | 0 |
| Table 112 — Sales Invoice Header | VAR | 10 | 0 |
| Table 113 — Sales Invoice Line | VAR | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 7 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 1 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 2 | 0 |
| Table 15 — G/L Account | VAR | 2 | 0 |
| Table 156 — Resource | VAR | 1 | 1 |
| Table 17 — G/L Entry | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 17 | 1 |
| Table 207 — Res. Journal Line | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 5 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 3 | 0 |
| Table 308 — No. Series | VAR | 1 | 1 |
| Table 309 — No. Series Line | VAR | 2 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 4 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 8 | 0 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 9 | 0 |
| Table 337 — Reservation Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 40 | 1 |
| Table 37 — Sales Line | VAR | 130 | 1 |
| Table 38 — Purchase Header | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 1 | 1 |
| Table 410 — IC G/L Account | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 3 | 0 |
| Table 44 — Sales Comment Line | VAR | 3 | 0 |
| Table 454 — Approval Entry | VAR | 1 | 0 |
| Table 49 — Invoice Post. Buffer | VAR | 1 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 5092 — Opportunity | VAR | 1 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 7 | 0 |
| Table 5900 — Service Header | VAR | 3 | 0 |
| Table 5902 — Service Line | VAR | 3 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 2 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 5 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 3 | 0 |
| Table 6661 — Return Receipt Line | VAR | 4 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 4 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7601 — Base Calendar Change | VAR | 2 | 1 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 7604 — Where Used Base Calendar | VAR | 1 | 0 |
| Table 780 — Certificate of Supply | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 7 | 0 |
| Table 83 — Item Journal Line | VAR | 7 | 0 |
| Table 900 — Assembly Header | VAR | 7 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 3 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 2 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 2 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 7 | 0 |
| Table 113 — Sales Invoice Line | WRITE | 7 | 0 |
| Table 114 — Sales Cr.Memo Header | WRITE | 7 | 0 |
| Table 115 — Sales Cr.Memo Line | WRITE | 7 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 1 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 36 — Sales Header | WRITE | 8 | 1 |
| Table 37 — Sales Line | WRITE | 19 | 1 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 1 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 1 | 0 |
| Table 44 — Sales Comment Line | WRITE | 3 | 0 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 5092 — Opportunity | WRITE | 1 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 1 | 0 |
| Table 5765 — Warehouse Request | WRITE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 4 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 3 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6660 — Return Receipt Header | WRITE | 2 | 0 |
| Table 6661 — Return Receipt Line | WRITE | 3 | 0 |
| Table 7604 — Where Used Base Calendar | WRITE | 7 | 0 |
| Table 900 — Assembly Header | WRITE | 1 | 0 |
| Table 904 — Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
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

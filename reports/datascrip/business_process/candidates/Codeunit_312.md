# NAV Business Process: Codeunit 312

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 312`
- Maximum call depth: `2`
- Procedures discovered: `16`
- CALL edges: `18`
- Procedures with condition analysis: `16`
- Table metadata loaded: `10`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 16 |
| Call edges | 18 |
| Tables referenced | 10 |
| Unresolved call targets | 0 |
| Table usage READ | 52 |
| Table usage RELATION | 2 |
| Table usage SOURCE | 1 |
| Table usage VAR | 34 |
| Source effect error | 5 |
| Source effect exit | 28 |
| Source effect record_calculation | 3 |
| Source effect record_filter | 19 |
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
  - Evidence: `AllObjects.txt:2788214` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788215` — `SalesLine.SETCURRENTKEY("Document Type","Bill-to Customer No.","Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788216` — `SalesLine.SETRANGE("Document Type",SalesLine."Document Type"::"Return Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788217` — `SalesLine.SETRANGE("Bill-to Customer No.",NoCust);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788218` — `SalesLine.CALCSUMS("Outstanding Amount (LCY)","Return Rcd. Not Invd. (LCY)");`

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
  - Evidence: `AllObjects.txt:2788111` — `EXIT;`
- **error** — IF (CustCheckCreditLimit.GenJnlLineShowWarning(GenJnlLine)) THEN → IF (NOT OK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788117` — `ERROR(Text000);`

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
  - Evidence: `AllObjects.txt:2788124` — `EXIT;`
- **error** — IF (CustCheckCreditLimit.SalesHeaderShowWarning(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788130` — `ERROR(Text000);`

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
  - Evidence: `AllObjects.txt:2788137` — `EXIT;`
- **error** — IF (CustCheckCreditLimit.SalesLineShowWarning(SalesLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788143` — `ERROR(Text000);`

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
  - Evidence: `AllObjects.txt:2788150` — `EXIT;`
- **error** — IF (CustCheckCreditLimit.ServiceHeaderShowWarning(ServiceHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788156` — `ERROR(Text000);`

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
  - Evidence: `AllObjects.txt:3113143` — `SalesSetup.GET;`
- **exit** — IF (SalesSetup."Credit Warnings" =
         SalesSetup."Credit Warnings"::"No Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113147` — `EXIT(FALSE);`
- **exit** — IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113149` — `EXIT(ShowWarning(GenJnlLine."Account No.",GenJnlLine."Amount (LCY)",0,TRUE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113150` — `EXIT(ShowWarning(GenJnlLine."Bal. Account No.",-GenJnlLine.Amount,0,TRUE));`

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
  - Evidence: `AllObjects.txt:3113158` — `SalesSetup.GET;`
- **exit** — IF (SalesSetup."Credit Warnings" =
         SalesSetup."Credit Warnings"::"No Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113162` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113182` — `CustRec.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113183` — `CustRec.GET(SalesHeader."Bill-to Customer No.");`
- **exit** — IF (CustRec."Cr. Limit Parent Customer No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113185` — `EXIT(ShowWarningCrLimitGroup(SalesHeader."Bill-to Customer No.",CustRec."Cr. Limit Parent Customer No.",NewOrderAmountLCY,0,TRUE))`
- **exit** — IF (CustRec."Cr. Limit Parent Customer No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113187` — `EXIT(ShowWarning(SalesHeader."Bill-to Customer No.",NewOrderAmountLCY,0,TRUE));`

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
  - Evidence: `AllObjects.txt:3113541-3113548` — `ERROR('COS Melebihi Kredit Limit...'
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
  - Evidence: `AllObjects.txt:3113195` — `SalesSetup.GET;`
- **exit** — IF (SalesSetup."Credit Warnings" =
         SalesSetup."Credit Warnings"::"No Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113199` — `EXIT(FALSE);`
- **record_lookup** — IF ((SalesHeader."Document Type" <> SalesLine."Document Type") OR
         (SalesHeader."No." <> SalesLine."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113203` — `SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113218` — `CustRec.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113219` — `CustRec.GET(SalesHeader."Bill-to Customer No.");`
- **exit** — IF (CustRec."Cr. Limit Parent Customer No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113221` — `EXIT(ShowWarningCrLimitGroup(SalesHeader."Bill-to Customer No.",CustRec."Cr. Limit Parent Customer No.",NewOrderAmountLCY,OldOrderAmountLCY,FALSE))`
- **exit** — IF (CustRec."Cr. Limit Parent Customer No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113223` — `EXIT(ShowWarning(SalesHeader."Bill-to Customer No.",NewOrderAmountLCY,OldOrderAmountLCY,FALSE));`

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
  - Evidence: `AllObjects.txt:3113231` — `ServSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113232` — `SalesSetup.GET;`
- **exit** — IF (SalesSetup."Credit Warnings" =
         SalesSetup."Credit Warnings"::"No Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113236` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113239` — `ServLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113240` — `ServLine.SETRANGE("Document Type",ServHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113241` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113257` — `EXIT(ShowWarning(ServHeader."Bill-to Customer No.",NewOrderAmountLCY,0,TRUE));`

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
  - Evidence: `AllObjects.txt:3113287` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113288` — `SalesLine.SETRANGE("Document Type",DocType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113289` — `SalesLine.SETRANGE("Document No.",DocNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113290` — `SalesLine.CALCSUMS("Outstanding Amount (LCY)","Shipped Not Invoiced (LCY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113291` — `EXIT(SalesLine."Outstanding Amount (LCY)" + SalesLine."Shipped Not Invoiced (LCY)");`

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
  - Evidence: `AllObjects.txt:3113296` — `ServLine2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113297` — `ServLine2.SETRANGE("Document Type",DocType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113298` — `ServLine2.SETRANGE("Document No.",DocNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113299` — `ServLine2.CALCSUMS("Outstanding Amount (LCY)","Shipped Not Invoiced (LCY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113300` — `EXIT(ServLine2."Outstanding Amount (LCY)" + ServLine2."Shipped Not Invoiced (LCY)");`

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
  - Evidence: `AllObjects.txt:3113308` — `EXIT;`
- **exit** — IF (SalesSetup."Credit Warnings" IN
         [SalesSetup."Credit Warnings"::"Both Warnings",
          SalesSetup."Credit Warnings"::"Credit Limit"]) THEN → IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113322` — `ExitValue := 1;`
- **exit** — IF (CheckOverDueBalance AND
         (SalesSetup."Credit Warnings" IN
          [SalesSetup."Credit Warnings"::"Both Warnings",
           SalesSetup."Credit Warnings"::"Overdue Balance"])) THEN → IF ("Balance Due (LCY)" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113331` — `ExitValue := ExitValue + 2;`
- **exit** — IF (ExitValue > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113343` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:3113407` — `EXIT;`
- **record_filter** — IF (SalesSetup."Credit Warnings" IN
         [SalesSetup."Credit Warnings"::"Both Warnings",
          SalesSetup."Credit Warnings"::"Credit Limit"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113420` — `CustRec.RESET;`
- **record_filter** — IF (SalesSetup."Credit Warnings" IN
         [SalesSetup."Credit Warnings"::"Both Warnings",
          SalesSetup."Credit Warnings"::"Credit Limit"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113421` — `CustRec.SETFILTER(CustRec."Cr. Limit Parent Customer No.", CustNo);`
- **exit** — IF (SalesSetup."Credit Warnings" IN
         [SalesSetup."Credit Warnings"::"Both Warnings",
          SalesSetup."Credit Warnings"::"Credit Limit"]) THEN → IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113429` — `ExitValue := 1;`
- **record_filter** — IF (CheckOverDueBalance AND
         (SalesSetup."Credit Warnings" IN
          [SalesSetup."Credit Warnings"::"Both Warnings",
           SalesSetup."Credit Warnings"::"Overdue Balance"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113436` — `CustRec.RESET;`
- **record_filter** — IF (CheckOverDueBalance AND
         (SalesSetup."Credit Warnings" IN
          [SalesSetup."Credit Warnings"::"Both Warnings",
           SalesSetup."Credit Warnings"::"Overdue Balance"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113437` — `CustRec.SETFILTER(CustRec."Cr. Limit Parent Customer No.", CustNo);`
- **exit** — IF (CheckOverDueBalance AND
         (SalesSetup."Credit Warnings" IN
          [SalesSetup."Credit Warnings"::"Both Warnings",
           SalesSetup."Credit Warnings"::"Overdue Balance"])) THEN → IF (CustRec."Balance Due (LCY)" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113443` — `ExitValue := ExitValue + 2;`
- **exit** — IF (ExitValue > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3113455` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:69830` — `EXIT(Amount);`
- **exit** — IF ("Relational Currency Code" = '') ELSE → CASE (FixExchangeRateAmt) = "Fix Exchange Rate Amount"::Both → CASE ("Fix Exchange Rate Amount") = "Fix Exchange Rate Amount"::Both (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69884` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69891` — `EXIT(Amount);`

---

## 4. Condition-to-data lineage

### Codeunit 312.GenJnlLineCheck

IF condition: NOT GUIALLOWED
- Source: AllObjects.txt:2788110
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustCheckCreditLimit.GenJnlLineShowWarning(GenJnlLine)
- Source: AllObjects.txt:2788113
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED) = True
    - Unresolved incoming values: GenJnlLine
  - Incoming path 2: IF (NOT GUIALLOWED) = False
    - Unresolved incoming values: GenJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OK
- Source: AllObjects.txt:2788116
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED) = True -> IF (CustCheckCreditLimit.GenJnlLineShowWarning(GenJnlLine)) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (NOT GUIALLOWED) = False -> IF (CustCheckCreditLimit.GenJnlLineShowWarning(GenJnlLine)) = True
    - Unresolved incoming values: OK
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 312.SalesHeaderCheck

IF condition: NOT GUIALLOWED
- Source: AllObjects.txt:2788123
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustCheckCreditLimit.SalesHeaderShowWarning(SalesHeader)
- Source: AllObjects.txt:2788126
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (NOT GUIALLOWED) = False
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 312.SalesLineCheck

IF condition: NOT GUIALLOWED
- Source: AllObjects.txt:2788136
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustCheckCreditLimit.SalesLineShowWarning(SalesLine)
- Source: AllObjects.txt:2788139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED) = True
    - Unresolved incoming values: SalesLine
  - Incoming path 2: IF (NOT GUIALLOWED) = False
    - Unresolved incoming values: SalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 312.ServiceHeaderCheck

IF condition: NOT GUIALLOWED
- Source: AllObjects.txt:2788149
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustCheckCreditLimit.ServiceHeaderShowWarning(ServiceHeader)
- Source: AllObjects.txt:2788152
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED) = True
    - Unresolved incoming values: ServiceHeader
  - Incoming path 2: IF (NOT GUIALLOWED) = False
    - Unresolved incoming values: ServiceHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.GenJnlLineShowWarning

IF condition: SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning"
- Source: AllObjects.txt:3113144
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::No Warning - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Credit Warnings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer
- Source: AllObjects.txt:3113148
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
- Source: AllObjects.txt:3113159
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::No Warning - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Credit Warnings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" = ''
- Source: AllObjects.txt:3113163
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SalesHeader."Document Type" IN               [SalesHeader."Document Type"::Quote,                SalesHeader."Document Type"::Order,                SalesHeader."Document Type"::"Return Order"])
- Source: AllObjects.txt:3113172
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
- Source: AllObjects.txt:3113184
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
- Source: AllObjects.txt:3113539
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.SalesLineShowWarning

IF condition: SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning"
- Source: AllObjects.txt:3113196
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::No Warning - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Credit Warnings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesHeader."Document Type" <> SalesLine."Document Type") OR          (SalesHeader."No." <> SalesLine."Document No.")
- Source: AllObjects.txt:3113200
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
- Source: AllObjects.txt:3113206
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
- Source: AllObjects.txt:3113220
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
- Source: AllObjects.txt:3113233
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::No Warning - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Credit Warnings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDSET
- Source: AllObjects.txt:3113242
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True
    - Unresolved incoming values: ServLine.FINDSET
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False
    - Unresolved incoming values: ServLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServHeader."Document Type" <> ServHeader."Document Type"::Order
- Source: AllObjects.txt:3113254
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
- Source: AllObjects.txt:3113307
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCustNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           SalesSetup."Credit Warnings"::"Credit Limit"]
- Source: AllObjects.txt:3113316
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
- Source: AllObjects.txt:3113321
- Table field references:
  - Rec -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
    - Unresolved incoming values: CustCreditAmountLCY
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
    - Unresolved incoming values: CustCreditAmountLCY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit Warnings"::"Both Warnings",            SalesSetup."Credit Warnings"::"Overdue Balance"])
- Source: AllObjects.txt:3113324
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
- Source: AllObjects.txt:3113330
- Table field references:
  - Rec -> Table 18 (Customer).Balance Due (LCY) [Field 67, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = False -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExitValue > 0
- Source: AllObjects.txt:3113334
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF ("Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 3113331)
      - Depends on ExitValue assigned ExitValue + 2 at line 3113331
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF ("Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 3113331)
      - Depends on ExitValue assigned ExitValue + 2 at line 3113331
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = False -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF ("Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 3113331)
      - Depends on ExitValue assigned ExitValue + 2 at line 3113331
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ExitValue
- Source: AllObjects.txt:3113335
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.ShowWarningCrLimitGroup

IF condition: NewCustNo = ''
- Source: AllObjects.txt:3113406
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCustNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:3113413
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NewCustNo = '') = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           SalesSetup."Credit Warnings"::"Credit Limit"]
- Source: AllObjects.txt:3113416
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
- Source: AllObjects.txt:3113422
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (FINDFIRST) = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> 0)
- Source: AllObjects.txt:3113428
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
- Source: AllObjects.txt:3113431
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
- Source: AllObjects.txt:3113438
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (FINDFIRST) = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustRec."Balance Due (LCY)" > 0
- Source: AllObjects.txt:3113442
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
- Source: AllObjects.txt:3113446
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True -> IF (CustRec."Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 3113443)
      - Depends on ExitValue assigned ExitValue + 2 at line 3113443
  - Incoming path 2: IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True -> IF (CustRec."Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 3113443)
      - Depends on ExitValue assigned ExitValue + 2 at line 3113443
  - Incoming path 3: IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True -> IF (CustRec."Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 3113443)
      - Depends on ExitValue assigned ExitValue + 2 at line 3113443
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ExitValue
- Source: AllObjects.txt:3113447
- Assignment provenance: no tracked prior explicit assignment found.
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 18 — Customer | READ | 19 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 5 | 0 |
| Table 36 — Sales Header | READ | 1 | 0 |
| Table 37 — Sales Line | READ | 16 | 1 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 8 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 18 — Customer | SOURCE | 1 | 0 |
| Table 18 — Customer | VAR | 11 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 37 — Sales Line | VAR | 8 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 3 | 0 |
| Table 5902 — Service Line | VAR | 3 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 312.ServiceHeaderCheck | CHANGED | Page 343.ServiceHeaderShowWarning | MODIFIED_STANDARD |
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

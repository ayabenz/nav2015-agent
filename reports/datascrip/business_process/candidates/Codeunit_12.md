# NAV Business Process: Codeunit 12

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 12`
- Maximum call depth: `2`
- Procedures discovered: `148`
- CALL edges: `322`
- Procedures with condition analysis: `148`
- Table metadata loaded: `40`
- Traversal truncated: `True`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 148 |
| Call edges | 322 |
| Tables referenced | 54 |
| Unresolved call targets | 0 |
| Table usage READ | 248 |
| Table usage REF | 1 |
| Table usage RELATION | 35 |
| Table usage SOURCE | 1 |
| Table usage VAR | 392 |
| Table usage WRITE | 28 |
| Source effect error | 10 |
| Source effect exit | 108 |
| Source effect record_calculation | 12 |
| Source effect record_filter | 184 |
| Source effect record_lookup | 79 |
| Source effect record_validation | 37 |
| Source effect record_write | 51 |

## 3. Procedure call paths

### Codeunit 12.ABSMax

- Depth: 0
- Call path: Codeunit 12.ABSMax
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ABS(Decimal1) > ABS(Decimal2)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752360` — `EXIT(Decimal1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752361` — `EXIT(Decimal2);`

---

### Codeunit 12.ABSMin

- Depth: 0
- Call path: Codeunit 12.ABSMin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ABS(Decimal1) < ABS(Decimal2)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752353` — `EXIT(Decimal1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752354` — `EXIT(Decimal2);`

---

### Codeunit 12.ApplyCustLedgEntry

- Depth: 0
- Call path: Codeunit 12.ApplyCustLedgEntry
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 1 |
| Table 383 | READ | 4 |
| Table 21 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NewCVLedgEntryBuf."Amount to Apply" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750177` — `EXIT;`
- **exit** — IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND
         NOT
         ((Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") AND
          GenJnlLine."Allow Application")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750185` — `EXIT;`
- **exit** — IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750194` — `EXIT;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750198-2750201` — `REPEAT
        TempOldCustLedgEntry.CALCFIELDS(
          Amount,"Amount (LCY)","Remaining Amount","Remaining Amt. (LCY)",
          "Original Amount","Original Amt. (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750219` — `OldCustLedgEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750235` — `TempOldCustLedgEntry.DELETE;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (TempOldCustLedgEntry.GETFILTER(Positive) <> '') THEN → IF (TempOldCustLedgEntry.NEXT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750245` — `TempOldCustLedgEntry.SETRANGE(Positive);`
- **record_lookup** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (TempOldCustLedgEntry.GETFILTER(Positive) <> '') THEN → IF (TempOldCustLedgEntry.NEXT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750246` — `TempOldCustLedgEntry.FIND('-');`
- **record_calculation** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (TempOldCustLedgEntry.GETFILTER(Positive) <> '') THEN → IF (TempOldCustLedgEntry.NEXT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750247` — `TempOldCustLedgEntry.CALCFIELDS("Remaining Amount");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750257` — `DtldCVLedgEntryBuf.SETCURRENTKEY("CV Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750258` — `DtldCVLedgEntryBuf.SETRANGE("CV Ledger Entry No.",NewCVLedgEntryBuf."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750259-2750261` — `DtldCVLedgEntryBuf.SETRANGE(
        "Entry Type",
        DtldCVLedgEntryBuf."Entry Type"::Application);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750262` — `DtldCVLedgEntryBuf.CALCSUMS("Amount (LCY)",Amount);`
- **record_calculation** — IF (GLSetup."Unrealized VAT" OR
         (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Prepayment)) THEN → IF (IsNotPayment(NewCVLedgEntryBuf."Document Type") AND
           (NewRemainingAmtBeforeAppln - NewCVLedgEntryBuf."Remaining Amount" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750284` — `UnrealizedCustLedgEntry.CALCFIELDS("Amount (LCY)","Original Amt. (LCY)");`

---

### Codeunit 12.ApplyVendLedgEntry

- Depth: 0
- Call path: Codeunit 12.ApplyVendLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 25 | READ | 1 |
| Table 383 | READ | 4 |
| Table 25 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NewCVLedgEntryBuf."Amount to Apply" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750695` — `EXIT;`
- **exit** — IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND
         NOT
         ((Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") AND
          GenJnlLine."Allow Application")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750703` — `EXIT;`
- **exit** — IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750712` — `EXIT;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750716-2750719` — `REPEAT
        TempOldVendLedgEntry.CALCFIELDS(
          Amount,"Amount (LCY)","Remaining Amount","Remaining Amt. (LCY)",
          "Original Amount","Original Amt. (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750733` — `OldVendLedgEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750749` — `TempOldVendLedgEntry.DELETE;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (TempOldVendLedgEntry.GETFILTER(Positive) <> '') THEN → IF (TempOldVendLedgEntry.NEXT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750759` — `TempOldVendLedgEntry.SETRANGE(Positive);`
- **record_lookup** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (TempOldVendLedgEntry.GETFILTER(Positive) <> '') THEN → IF (TempOldVendLedgEntry.NEXT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750760` — `TempOldVendLedgEntry.FIND('-');`
- **record_calculation** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (TempOldVendLedgEntry.GETFILTER(Positive) <> '') THEN → IF (TempOldVendLedgEntry.NEXT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750761` — `TempOldVendLedgEntry.CALCFIELDS("Remaining Amount");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750771` — `DtldCVLedgEntryBuf.SETCURRENTKEY("CV Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750772` — `DtldCVLedgEntryBuf.SETRANGE("CV Ledger Entry No.",NewCVLedgEntryBuf."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750773-2750775` — `DtldCVLedgEntryBuf.SETRANGE(
        "Entry Type",
        DtldCVLedgEntryBuf."Entry Type"::Application);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750776` — `DtldCVLedgEntryBuf.CALCSUMS("Amount (LCY)",Amount);`
- **record_calculation** — IF (GLSetup."Unrealized VAT" OR
         (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Prepayment)) THEN → IF (IsNotPayment(NewCVLedgEntryBuf."Document Type") AND
           (NewRemainingAmtBeforeAppln - NewCVLedgEntryBuf."Remaining Amount" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750795` — `UnrealizedVendLedgEntry.CALCFIELDS("Amount (LCY)","Original Amt. (LCY)");`

---

### Codeunit 12.CalcAddCurrForUnapplication

- Depth: 0
- Call path: Codeunit 12.CalcAddCurrForUnapplication
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (AddCurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751875` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751877` — `AddCurrency.GET(AddCurrencyCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751878` — `AddCurrency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751880-2751884` — `EXIT(
        ROUND(
          CurrExchRate.ExchangeAmtLCYToFCY(
            Date,AddCurrencyCode,Amt,CurrExchRate.ExchangeRate(Date,AddCurrencyCode)),
          AddCurrency."Amount Rounding Precision"));`

---

### Codeunit 12.CalcAmtLCYAdjustment

- Depth: 0
- Call path: Codeunit 12.CalcAmtLCYAdjustment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (CVLedgEntryBuf."Currency Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750077` — `EXIT;`

---

### Codeunit 12.CalcApplication

- Depth: 0
- Call path: Codeunit 12.CalcApplication
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (AppliedAmount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750036` — `EXIT;`

---

### Codeunit 12.CalcCurrencyApplnRounding

- Depth: 0
- Call path: Codeunit 12.CalcCurrencyApplnRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (((NewCVLedgEntryBuf."Document Type" <> NewCVLedgEntryBuf."Document Type"::Payment) AND
          (NewCVLedgEntryBuf."Document Type" <> NewCVLedgEntryBuf."Document Type"::Refund)) OR
         (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf."Currency Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749906` — `EXIT;`
- **exit** — IF ((ApplnRounding = 0) OR (ABS(ApplnRounding) > ApplnRoundingPrecision)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749912` — `EXIT;`

---

### Codeunit 12.CalcCurrencyRealizedGainLoss

- Depth: 0
- Call path: Codeunit 12.CalcCurrencyRealizedGainLoss
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (CVLedgEntryBuf."Currency Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750017` — `EXIT;`

---

### Codeunit 12.CalcCurrencyUnrealizedGainLoss

- Depth: 0
- Call path: Codeunit 12.CalcCurrencyUnrealizedGainLoss
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749987` — `EXIT;`

---

### Codeunit 12.CalcLCYToAddCurr

- Depth: 0
- Call path: Codeunit 12.CalcLCYToAddCurr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (AddCurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752196` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752198` — `EXIT(ExchangeAmtLCYToFCY2(AmountLCY));`

---

### Codeunit 12.CalcPmtDisc

- Depth: 0
- Call path: Codeunit 12.CalcPmtDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CalcPmtDiscIfAdjVAT

- Depth: 0
- Call path: Codeunit 12.CalcPmtDiscIfAdjVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 254 | READ | 5 |
| Table 320 | READ | 1 |
| Table 325 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749506` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749519` — `VATEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749520` — `VATEntry2.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749521` — `VATEntry2.SETRANGE("Transaction No.",OldCVLedgEntryBuf."Transaction No.");`
- **record_filter** — IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749523` — `VATEntry2.SETRANGE("Entry No.",0,FirstNewVATEntryNo - 1);`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749527-2749528` — `REPEAT
          VATPostingSetup.GET(VATEntry2."VAT Bus. Posting Group",VATEntry2."VAT Prod. Posting Group");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN → IF (VATEntry2."VAT Calculation Type" =
             VATEntry2."VAT Calculation Type"::"Sales Tax") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749532` — `TaxJurisdiction.GET(VATEntry2."Tax Jurisdiction Code");`

---

### Codeunit 12.CalcPmtDiscPossible

- Depth: 0
- Call path: Codeunit 12.CalcPmtDiscPossible
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CalcPmtDiscTolerance

- Depth: 0
- Call path: Codeunit 12.CalcPmtDiscTolerance
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749622` — `EXIT;`

---

### Codeunit 12.CalcPmtDiscVATAmounts

- Depth: 0
- Call path: Codeunit 12.CalcPmtDiscVATAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CalcPmtDiscVATBases

- Depth: 0
- Call path: Codeunit 12.CalcPmtDiscVATBases
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 254 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749664` — `VATEntry.RESET;`
- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749665` — `VATEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749666` — `VATEntry.SETRANGE("Transaction No.",VATEntry2."Transaction No.");`
- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749667` — `VATEntry.SETRANGE("Sales Tax Connection No.",VATEntry2."Sales Tax Connection No.");`
- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749669-2749671` — `REPEAT
              IF VATEntry.Base < 0 THEN
                VATEntry.SETFILTER(Base,'>%1',VATEntry.Base)`
- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749673` — `VATEntry.SETFILTER(Base,'<%1',VATEntry.Base);`
- **record_lookup** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749674` — `UNTIL NOT VATEntry.FINDLAST;`
- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749675` — `VATEntry.RESET;`

---

### Codeunit 12.CalcPmtTolerance

- Depth: 0
- Call path: Codeunit 12.CalcPmtTolerance
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749415` — `EXIT;`

---

### Codeunit 12.CalcPmtTolerancePossible

- Depth: 0
- Call path: Codeunit 12.CalcPmtTolerancePossible
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CalculateCurrentBalance

- Depth: 0
- Call path: Codeunit 12.CalculateCurrentBalance
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((AccountNo <> '') AND (BalAccountNo <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752485` — `EXIT;`
- **exit** — IF (AccountNo = BalAccountNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752488` — `EXIT;`

---

### Codeunit 12.CalcVATAmountFromVATEntry

- Depth: 0
- Call path: Codeunit 12.CalcVATAmountFromVATEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CaptureOrRefundCreditCardPmnt

- Depth: 0
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE ("Document Type") = "Document Type"::Payment (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752318` — `EXIT(DOPaymentMgt.CaptureGenJnlLine(GenJnlLine));`
- **exit** — CASE ("Document Type") = "Document Type"::Refund (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752320` — `EXIT(DOPaymentMgt.RefundGenJnlLine(GenJnlLine));`
- **error** — CASE ("Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752322` — `ERROR(IncorrectDocTypeErr,"Document Type");`

---

### Codeunit 12.CheckDimValueForDisposal

- Depth: 0
- Call path: Codeunit 12.CheckDimValueForDisposal
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (((GenJnlLine.Amount = 0) OR (GenJnlLine."Amount (LCY)" = 0)) AND
         (GenJnlLine."FA Posting Type" = GenJnlLine."FA Posting Type"::Disposal)) THEN → IF (NOT DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752452` — `ERROR(DimMgt.GetDimValuePostingErr);`

---

### Codeunit 12.CheckGLAccDimError

- Depth: 0
- Call path: Codeunit 12.CheckGLAccDimError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752470` — `EXIT;`
- **error** — IF (GenJnlLine."Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752473-2752477` — `ERROR(
          DimensionUsedErr,
          GenJnlLine.TABLECAPTION,GenJnlLine."Journal Template Name",
          GenJnlLine."Journal Batch Name",GenJnlLine."Line No.",
          DimMgt.GetDimValuePostingErr);`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752479` — `ERROR(DimMgt.GetDimValuePostingErr);`

---

### Codeunit 12.CheckNonAddCurrCodeOccurred

- Depth: 0
- Call path: Codeunit 12.CheckNonAddCurrCodeOccurred
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752251` — `EXIT(NonAddCurrCodeOccured);`

---

### Codeunit 12.CheckPostUnrealizedVAT

- Depth: 0
- Call path: Codeunit 12.CheckPostUnrealizedVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CheckPurchExtDocNo

- Depth: 0
- Call path: Codeunit 12.CheckPurchExtDocNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 25 | READ | 5 |
| Table 312 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752424` — `PurchSetup.GET;`
- **exit** — IF (NOT (PurchSetup."Ext. Doc. No. Mandatory" OR (GenJnlLine."External Document No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752426` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752428` — `GenJnlLine.TESTFIELD("External Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752429` — `OldVendLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752430` — `OldVendLedgEntry.SETRANGE("External Document No.",GenJnlLine."External Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752431` — `OldVendLedgEntry.SETRANGE("Document Type",GenJnlLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752432` — `OldVendLedgEntry.SETRANGE("Vendor No.",GenJnlLine."Account No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752433` — `OldVendLedgEntry.SETRANGE(Reversed,FALSE);`
- **error** — IF (NOT OldVendLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752435-2752437` — `ERROR(
          PurchaseAlreadyExistsErr,
          GenJnlLine."Document Type",GenJnlLine."External Document No.");`

---

### Codeunit 12.CheckSalesExtDocNo

- Depth: 0
- Call path: Codeunit 12.CheckSalesExtDocNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752405` — `SalesSetup.GET;`
- **exit** — IF (NOT SalesSetup."Ext. Doc. No. Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752407` — `EXIT;`
- **record_validation** — IF (GenJnlLine."Document Type" IN
         [GenJnlLine."Document Type"::Invoice,
          GenJnlLine."Document Type"::"Credit Memo",
          GenJnlLine."Document Type"::Payment,
          GenJnlLine."Document Type"::Refund,
          GenJnlLine."Document Type"::" "]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752416` — `GenJnlLine.TESTFIELD("External Document No.");`

---

### Codeunit 12.Code

- Depth: 0
- Call path: Codeunit 12.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747963` — `EXIT;`

---

### Codeunit 12.CollectAdjustment

- Depth: 0
- Call path: Codeunit 12.CollectAdjustment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.ContinuePosting

- Depth: 0
- Call path: Codeunit 12.ContinuePosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749065` — `TempGLEntryBuf.DELETEALL;`

---

### Codeunit 12.CreateGLEntriesForTotalAmounts

- Depth: 0
- Call path: Codeunit 12.CreateGLEntriesForTotalAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CreateGLEntriesForTotalAmountsUnapply

- Depth: 0
- Call path: Codeunit 12.CreateGLEntriesForTotalAmountsUnapply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CreateGLEntry

- Depth: 0
- Call path: Codeunit 12.CreateGLEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CreateGLEntryBalAcc

- Depth: 0
- Call path: Codeunit 12.CreateGLEntryBalAcc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CreateGLEntryForTotalAmounts

- Depth: 0
- Call path: Codeunit 12.CreateGLEntryForTotalAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CreateGLEntryFromVATEntry

- Depth: 0
- Call path: Codeunit 12.CreateGLEntryFromVATEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CreateGLEntryGainLoss

- Depth: 0
- Call path: Codeunit 12.CreateGLEntryGainLoss
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CreateGLEntryVAT

- Depth: 0
- Call path: Codeunit 12.CreateGLEntryVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CreateGLEntryVATCollectAdj

- Depth: 0
- Call path: Codeunit 12.CreateGLEntryVATCollectAdj
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CustPostApplyCustLedgEntry

- Depth: 0
- Call path: Codeunit 12.CustPostApplyCustLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 21 | READ | 1 |
| Table 92 | READ | 1 |
| Table 21 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750313` — `Cust.GET(CustLedgEntry."Customer No.");`
- **record_validation** — IF ("Posting Group" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750317` — `Cust.TESTFIELD("Customer Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750320` — `CustPostingGr.GET("Posting Group");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750327-2750329` — `CustLedgEntry.CALCFIELDS(
          Amount,"Amount (LCY)","Remaining Amount","Remaining Amt. (LCY)",
          "Original Amount","Original Amt. (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750333` — `CustLedgEntry.MODIFY;`

---

### Codeunit 12.CustUnrealizedVAT

- Depth: 0
- Call path: Codeunit 12.CustUnrealizedVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 254 | READ | 6 |
| Table 320 | READ | 1 |
| Table 325 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750600` — `VATEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750601` — `VATEntry2.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750602` — `VATEntry2.SETRANGE("Transaction No.",CustLedgEntry2."Transaction No.");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750604-2750605` — `REPEAT
          VATPostingSetup.GET(VATEntry2."VAT Bus. Posting Group",VATEntry2."VAT Prod. Posting Group");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750617-2750618` — `REPEAT
          VATPostingSetup.GET(VATEntry2."VAT Bus. Posting Group",VATEntry2."VAT Prod. Posting Group");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN → IF (VATPart > 0) THEN → CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750643` — `TaxJurisdiction.GET(VATEntry2."Tax Jurisdiction Code");`

---

### Codeunit 12.ExchangeAccounts

- Depth: 0
- Call path: Codeunit 12.ExchangeAccounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.ExchangeAmtLCYToFCY2

- Depth: 0
- Call path: Codeunit 12.ExchangeAmtLCYToFCY2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (UseCurrFactorOnly) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752236-2752239` — `EXIT(
          ROUND(
            CurrExchRate.ExchangeAmtLCYToFCYOnlyFactor(Amount,CurrencyFactor),
            AddCurrency."Amount Rounding Precision"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752240-2752244` — `EXIT(
        ROUND(
          CurrExchRate.ExchangeAmtLCYToFCY(
            CurrencyDate,AddCurrencyCode,Amount,CurrencyFactor),
          AddCurrency."Amount Rounding Precision"));`

---

### Codeunit 12.FindAmtForAppln

- Depth: 0
- Call path: Codeunit 12.FindAmtForAppln
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.FinishPosting

- Depth: 0
- Call path: Codeunit 12.FinishPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1108 | READ | 1 |
| Table 17 | WRITE | 1 |
| Table 45 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (TempGLEntryBuf.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749085` — `GlobalGLEntry.INSERT;`
- **record_write** — IF (TempGLEntryBuf.FINDSET) THEN → IF (GLReg."To Entry No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749091` — `GLReg.INSERT;`
- **record_write** — IF (TempGLEntryBuf.FINDSET) THEN → IF (GLReg."To Entry No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749094` — `GLReg.MODIFY;`

---

### Codeunit 12.Fn_CalcAddCurrFactor

- Depth: 0
- Call path: Codeunit 12.Fn_CalcAddCurrFactor
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Denominator = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752716` — `EXIT(0);`
- **exit** — IF (Numerator <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752719` — `EXIT(Numerator / Denominator)`
- **exit** — IF (Numerator <> 0) ELSE → IF (GLSetup."Additional Reporting Currency" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752724` — `EXIT(0);`

---

### Codeunit 12.GetAdjAmountOffset

- Depth: 0
- Call path: Codeunit 12.GetAdjAmountOffset
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((Amount > 0) OR (Amount = 0) AND (AmountACY > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752551` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752552` — `EXIT(3);`

---

### Codeunit 12.GetAppliedAmountFromBuffers

- Depth: 0
- Call path: Codeunit 12.GetAppliedAmountFromBuffers
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (((NewCVLedgEntryBuf."Document Type" = NewCVLedgEntryBuf."Document Type"::Payment) AND
          (OldCVLedgEntryBuf."Document Type" = OldCVLedgEntryBuf."Document Type"::"Credit Memo")) OR
         ((NewCVLedgEntryBuf."Document Type" = NewCVLedgEntryBuf."Document Type"::Refund) AND
          (OldCVLedgEntryBuf."Document Type" = OldCVLedgEntryBuf."Document Type"::Invoice)) AND
         (ABS(NewCVLedgEntryBuf."Remaining Amount") < ABS(OldCVLedgEntryBuf."Amount to Apply"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752708` — `EXIT(ABSMax(NewCVLedgEntryBuf."Remaining Amount",-OldCVLedgEntryBuf."Amount to Apply"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752709` — `EXIT(ABSMin(NewCVLedgEntryBuf."Remaining Amount",-OldCVLedgEntryBuf."Amount to Apply"));`

---

### Codeunit 12.GetApplnRoundPrecision

- Depth: 0
- Call path: Codeunit 12.GetApplnRoundPrecision
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752376` — `EXIT(0);`
- **exit** — IF (ApplnCurrency.GET(CurrencyCode) AND (ApplnCurrency."Appln. Rounding Precision" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752380` — `EXIT(ApplnCurrency."Appln. Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752382` — `EXIT(GLSetup."Appln. Rounding Precision");`

---

### Codeunit 12.GetCurrency

- Depth: 0
- Call path: Codeunit 12.GetCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Currency.Code <> CurrencyCode) THEN → IF (CurrencyCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752505` — `Currency.GET(CurrencyCode);`

---

### Codeunit 12.GetCurrencyExchRate

- Depth: 0
- Call path: Codeunit 12.GetCurrencyExchRate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (AddCurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752206` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752208` — `AddCurrency.GET(AddCurrencyCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752209` — `AddCurrency.TESTFIELD("Amount Rounding Precision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752210` — `AddCurrency.TESTFIELD("Residual Gains Account");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752211` — `AddCurrency.TESTFIELD("Residual Losses Account");`

---

### Codeunit 12.GetDtldCustLedgEntryAccNo

- Depth: 0
- Call path: Codeunit 12.GetDtldCustLedgEntryAccNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 252 | READ | 3 |

**Source-level effects by branch**

- **exit** — CASE ("Entry Type") = "Entry Type"::"Unrealized Loss",
          "Entry Type"::"Unrealized Gain",
          "Entry Type"::"Realized Loss",
          "Entry Type"::"Realized Gain" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750522` — `EXIT(Currency.GetGainLossAccount(DtldCVLedgEntryBuf));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750525` — `EXIT(CustPostingGr.GetPmtDiscountAccount(AmountCondition));`
- **record_lookup** — CASE ("Entry Type") = "Entry Type"::"Payment Discount (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750529` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750530` — `EXIT(GenPostingSetup.GetSalesPmtDiscountAccount(AmountCondition AND VATAmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Appln. Rounding" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750533` — `EXIT(CustPostingGr.GetApplRoundingAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Correction of Remaining Amount" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750535` — `EXIT(CustPostingGr.GetRoundingAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750539` — `EXIT(CustPostingGr.GetPmtToleranceAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750541` — `EXIT(CustPostingGr.GetPmtDiscountAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750546` — `EXIT(CustPostingGr.GetPmtToleranceAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750548` — `EXIT(CustPostingGr.GetPmtDiscountAccount(AmountCondition));`
- **record_lookup** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750553` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance (VAT Excl.)" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750556` — `EXIT(GenPostingSetup.GetSalesPmtToleranceAccount(AmountCondition AND VATAmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance (VAT Excl.)" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750558` — `EXIT(GenPostingSetup.GetSalesPmtDiscountAccount(AmountCondition AND VATAmountCondition));`
- **record_lookup** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750563` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance (VAT Excl.)" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750566` — `EXIT(GenPostingSetup.GetSalesPmtToleranceAccount(AmountCondition AND VATAmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance (VAT Excl.)" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750568` — `EXIT(GenPostingSetup.GetSalesPmtDiscountAccount(AmountCondition AND VATAmountCondition));`

---

### Codeunit 12.GetDtldVendLedgEntryAccNo

- Depth: 0
- Call path: Codeunit 12.GetDtldVendLedgEntryAccNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 252 | READ | 3 |

**Source-level effects by branch**

- **exit** — CASE ("Entry Type") = "Entry Type"::"Unrealized Loss",
          "Entry Type"::"Unrealized Gain",
          "Entry Type"::"Realized Loss",
          "Entry Type"::"Realized Gain" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751032` — `EXIT(Currency.GetGainLossAccount(DtldCVLedgEntryBuf));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751035` — `EXIT(VendPostingGr.GetPmtDiscountAccount(AmountCondition));`
- **record_lookup** — CASE ("Entry Type") = "Entry Type"::"Payment Discount (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751038` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751039` — `EXIT(GenPostingSetup.GetPurchPmtDiscountAccount(AmountCondition AND VATAmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Appln. Rounding" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751042` — `EXIT(VendPostingGr.GetApplRoundingAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Correction of Remaining Amount" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751044` — `EXIT(VendPostingGr.GetRoundingAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751048` — `EXIT(VendPostingGr.GetPmtToleranceAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751050` — `EXIT(VendPostingGr.GetPmtDiscountAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751055` — `EXIT(VendPostingGr.GetPmtToleranceAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751057` — `EXIT(VendPostingGr.GetPmtDiscountAccount(AmountCondition));`
- **record_lookup** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751061` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance (VAT Excl.)" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751064` — `EXIT(GenPostingSetup.GetPurchPmtToleranceAccount(AmountCondition AND VATAmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance (VAT Excl.)" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751066` — `EXIT(GenPostingSetup.GetPurchPmtDiscountAccount(AmountCondition AND VATAmountCondition));`
- **record_lookup** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751071` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance (VAT Excl.)" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751074` — `EXIT(GenPostingSetup.GetPurchPmtToleranceAccount(AmountCondition AND VATAmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance (VAT Excl.)" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751076` — `EXIT(GenPostingSetup.GetPurchPmtDiscountAccount(AmountCondition AND VATAmountCondition));`

---

### Codeunit 12.GetGLReg

- Depth: 0
- Call path: Codeunit 12.GetGLReg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.GetGLSetup

- Depth: 0
- Call path: Codeunit 12.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752388` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752390` — `GLSetup.GET;`

---

### Codeunit 12.GetNextEntryNo

- Depth: 0
- Call path: Codeunit 12.GetNextEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752557` — `EXIT(NextEntryNo);`

---

### Codeunit 12.GetNextTransactionNo

- Depth: 0
- Call path: Codeunit 12.GetNextTransactionNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752562` — `EXIT(NextTransactionNo);`

---

### Codeunit 12.GetNextVATEntryNo

- Depth: 0
- Call path: Codeunit 12.GetNextVATEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752567` — `EXIT(NextVATEntryNo);`

---

### Codeunit 12.GLCalcAddCurrency

- Depth: 0
- Call path: Codeunit 12.GLCalcAddCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF ((AddCurrencyCode <> '') AND
         (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None)) THEN → IF ((GenJnlLine."Source Currency Code" = AddCurrencyCode) AND UseAddCurrAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752138` — `EXIT(AddCurrAmount);`
- **exit** — IF ((AddCurrencyCode <> '') AND
         (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752140` — `EXIT(ExchangeAmtLCYToFCY2(Amount));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752142` — `EXIT(OldAddCurrAmount);`

---

### Codeunit 12.HandleAddCurrResidualGLEntry

- Depth: 0
- Call path: Codeunit 12.HandleAddCurrResidualGLEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (AddCurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752151` — `EXIT;`
- **record_lookup** — IF ((GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND
         (TotalAmount = 0) AND (TotalAddCurrAmount <> 0) AND
         CheckNonAddCurrCodeOccurred(GenJnlLine."Source Currency Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752182` — `GLAcc.GET(GLEntry."G/L Account No.");`
- **record_validation** — IF ((GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND
         (TotalAmount = 0) AND (TotalAddCurrAmount <> 0) AND
         CheckNonAddCurrCodeOccurred(GenJnlLine."Source Currency Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752183` — `GLAcc.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF ((GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND
         (TotalAmount = 0) AND (TotalAddCurrAmount <> 0) AND
         CheckNonAddCurrCodeOccurred(GenJnlLine."Source Currency Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752184` — `GLAcc.TESTFIELD("Account Type",GLAcc."Account Type"::Posting);`

---

### Codeunit 12.HandleDtldAdjustment

- Depth: 0
- Call path: Codeunit 12.HandleDtldAdjustment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.IncrNextVATEntryNo

- Depth: 0
- Call path: Codeunit 12.IncrNextVATEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InitAmounts

- Depth: 0
- Call path: Codeunit 12.InitAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748047` — `Currency.GET("Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748048` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748066` — `EXIT(Currency."Amount Rounding Precision");`

---

### Codeunit 12.InitBankAccLedgEntry

- Depth: 0
- Call path: Codeunit 12.InitBankAccLedgEntry
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InitCheckLedgEntry

- Depth: 0
- Call path: Codeunit 12.InitCheckLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InitCustLedgEntry

- Depth: 0
- Call path: Codeunit 12.InitCustLedgEntry
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InitGLEntry

- Depth: 0
- Call path: Codeunit 12.InitGLEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (GLAccNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749187` — `GLAcc.GET(GLAccNo);`
- **record_validation** — IF (GLAccNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749188` — `GLAcc.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF (GLAccNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749189` — `GLAcc.TESTFIELD("Account Type",GLAcc."Account Type"::Posting);`

---

### Codeunit 12.InitGLEntryVAT

- Depth: 0
- Call path: Codeunit 12.InitGLEntryVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InitGLEntryVATCopy

- Depth: 0
- Call path: Codeunit 12.InitGLEntryVATCopy
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InitLastDocDate

- Depth: 0
- Call path: Codeunit 12.InitLastDocDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InitVAT

- Depth: 0
- Call path: Codeunit 12.InitVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 325 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748085-2748087` — `WITH GenJnlLine DO
        IF "Gen. Posting Type" <> 0 THEN BEGIN // None
          VATPostingSetup.GET("VAT Bus. Posting Group","VAT Prod. Posting Group");`
- **record_validation** — CASE ("VAT Posting") = "VAT Posting"::"Automatic VAT Entry" → CASE ("VAT Calculation Type") = "VAT Calculation Type"::"Full VAT" → CASE ("Gen. Posting Type") = "Gen. Posting Type"::Sale (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748151` — `VATPostingSetup.TESTFIELD("Sales VAT Account");`
- **record_validation** — CASE ("VAT Posting") = "VAT Posting"::"Automatic VAT Entry" → CASE ("VAT Calculation Type") = "VAT Calculation Type"::"Full VAT" → CASE ("Gen. Posting Type") = "Gen. Posting Type"::Purchase (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748156` — `VATPostingSetup.TESTFIELD("Purchase VAT Account");`

---

### Codeunit 12.InitVendLedgEntry

- Depth: 0
- Call path: Codeunit 12.InitVendLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InsertDtldCustLedgEntry

- Depth: 0
- Call path: Codeunit 12.InsertDtldCustLedgEntry
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InsertDtldCustLedgEntryUnapply

- Depth: 0
- Call path: Codeunit 12.InsertDtldCustLedgEntryUnapply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InsertDtldVendLedgEntry

- Depth: 0
- Call path: Codeunit 12.InsertDtldVendLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InsertDtldVendLedgEntryUnapply

- Depth: 0
- Call path: Codeunit 12.InsertDtldVendLedgEntryUnapply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InsertGLEntry

- Depth: 0
- Call path: Codeunit 12.InsertGLEntry
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749256` — `TempGLEntryBuf.INSERT;`

---

### Codeunit 12.InsertPmtDiscVATForGLEntry

- Depth: 0
- Call path: Codeunit 12.InsertPmtDiscVATForGLEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InsertPmtDiscVATForVATEntry

- Depth: 0
- Call path: Codeunit 12.InsertPmtDiscVATForVATEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749758` — `TempVATEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749759` — `TempVATEntry.SETRANGE("Entry No.",VATEntryModifier,VATEntryModifier + 999999);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749807` — `TempVATEntry.INSERT;`

---

### Codeunit 12.InsertSummarizedVAT

- Depth: 0
- Call path: Codeunit 12.InsertSummarizedVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — IF (TempGLEntryVAT.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748570` — `TempGLEntryVAT.DELETEALL;`

---

### Codeunit 12.InsertTempVATEntry

- Depth: 0
- Call path: Codeunit 12.InsertTempVATEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.InsertVAT

- Depth: 0
- Call path: Codeunit 12.InsertVAT
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 1 |
| Table 114 | READ | 1 |
| Table 320 | READ | 1 |
| Table 254 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") THEN → IF (TaxDetail."Tax Jurisdiction Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748380` — `TaxJurisdiction.GET(TaxDetail."Tax Jurisdiction Code");`
- **record_write** — IF ("Gen. Posting Type" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748488` — `VATEntry.INSERT;`

---

### Codeunit 12.InsertVATEntriesFromTemp

- Depth: 0
- Call path: Codeunit 12.InsertVATEntriesFromTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 254 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752281` — `TempVATEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752282` — `TempVATEntry.SETRANGE("Gen. Bus. Posting Group",GLEntry."Gen. Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752283` — `TempVATEntry.SETRANGE("Gen. Prod. Posting Group",GLEntry."Gen. Prod. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752284` — `TempVATEntry.SETRANGE("VAT Bus. Posting Group",GLEntry."VAT Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752285` — `TempVATEntry.SETRANGE("VAT Prod. Posting Group",GLEntry."VAT Prod. Posting Group");`
- **record_filter** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Payment Discount (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752288` — `TempVATEntry.SETRANGE("Entry No.",0,999999);`
- **record_filter** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Payment Discount Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752290` — `TempVATEntry.SETRANGE("Entry No.",1000000,1999999);`
- **record_filter** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Payment Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752292` — `TempVATEntry.SETRANGE("Entry No.",2000000,2999999)`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752298` — `VATEntry.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752306` — `TempVATEntry.DELETEALL;`

---

### Codeunit 12.IsNotPayment

- Depth: 0
- Call path: Codeunit 12.IsNotPayment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752577-2752580` — `EXIT(DocumentType IN [DocumentType::Invoice,
                            DocumentType::"Credit Memo",
                            DocumentType::"Finance Charge Memo",
                            DocumentType::Reminder]);`

---

### Codeunit 12.IsTempGLEntryBufEmpty

- Depth: 0
- Call path: Codeunit 12.IsTempGLEntryBufEmpty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752585` — `EXIT(TempGLEntryBuf.ISEMPTY);`

---

### Codeunit 12.IsVATAdjustment

- Depth: 0
- Call path: Codeunit 12.IsVATAdjustment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752592-2752594` — `EXIT(EntryType IN [DtldCVLedgEntryBuf."Entry Type"::"Payment Discount (VAT Adjustment)",
                         DtldCVLedgEntryBuf."Entry Type"::"Payment Tolerance (VAT Adjustment)",
                         DtldCVLedgEntryBuf."Entry Type"::"Payment Discount Tolerance (VAT Adjustment)"]);`

---

### Codeunit 12.IsVATExcluded

- Depth: 0
- Call path: Codeunit 12.IsVATExcluded
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752601-2752603` — `EXIT(EntryType IN [DtldCVLedgEntryBuf."Entry Type"::"Payment Discount (VAT Excl.)",
                         DtldCVLedgEntryBuf."Entry Type"::"Payment Tolerance (VAT Excl.)",
                         DtldCVLedgEntryBuf."Entry Type"::"Payment Discount Tolerance (VAT Excl.)"]);`

---

### Codeunit 12.PostApply

- Depth: 0
- Call path: Codeunit 12.PostApply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.PostBankAcc

- Depth: 0
- Call path: Codeunit 12.PostBankAcc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 270 | READ | 1 |
| Table 272 | READ | 11 |
| Table 277 | READ | 1 |
| Table 271 | WRITE | 1 |
| Table 272 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748781-2748782` — `WITH GenJnlLine DO BEGIN
        BankAcc.GET("Account No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748783` — `BankAcc.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF ("Currency Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748785` — `BankAcc.TESTFIELD("Currency Code",'')`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748790` — `BankAcc.TESTFIELD("Bank Acc. Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748791` — `BankAccPostingGr.GET(BankAcc."Bank Acc. Posting Group");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748808` — `BankAccLedgEntry.INSERT;`
- **error** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → IF (BankAcc."Currency Code" <> "Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748820` — `ERROR(BankPaymentTypeMustNotBeFilledErr);`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Computer Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748826` — `CheckLedgEntry.RESET;`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Computer Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748828` — `CheckLedgEntry.SETCURRENTKEY("Bank Account No.","Entry Status","Document No.");`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Computer Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748829` — `CheckLedgEntry.SETRANGE("Bank Account No.","Account No.");`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Computer Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748830` — `CheckLedgEntry.SETRANGE("Entry Status",CheckLedgEntry."Entry Status"::Printed);`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Computer Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748832` — `CheckLedgEntry.SETRANGE("Document No.","Document No.");`
- **record_write** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Computer Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748838` — `CheckLedgEntry2.MODIFY;`
- **error** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" → IF ("Document No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748844` — `ERROR(DocNoMustBeEnteredErr,"Bank Payment Type");`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748845` — `CheckLedgEntry.RESET;`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748854` — `CheckLedgEntry.SETRANGE("Bank Account No.","Account No.");`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748855-2748859` — `CheckLedgEntry.SETFILTER(
                  "Entry Status",'%1|%2|%3',
                  CheckLedgEntry."Entry Status"::Printed,
                  CheckLedgEntry."Entry Status"::Posted,
                  CheckLedgEntry."Entry Status"::"Financially Voided");`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748861` — `CheckLedgEntry.SETRANGE("Document No.","Document No.");`
- **error** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" → IF (CheckLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748863` — `ERROR(CheckAlreadyExistsErr,"Document No.");`
- **record_write** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748872` — `CheckLedgEntry.INSERT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748878` — `BankAccPostingGr.TESTFIELD("G/L Bank Account No.");`

---

### Codeunit 12.PostCust

- Depth: 0
- Call path: Codeunit 12.PostCust
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 92 | READ | 1 |
| Table 21 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748628-2748629` — `WITH GenJnlLine DO BEGIN
        Cust.GET("Account No.");`
- **record_validation** — IF ("Posting Group" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748633` — `Cust.TESTFIELD("Customer Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748636` — `CustPostingGr.GET("Posting Group");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748649` — `TempDtldCVLedgEntryBuf.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748682` — `CustLedgEntry.INSERT;`

---

### Codeunit 12.PostDtldAdjustment

- Depth: 0
- Call path: Codeunit 12.PostDtldAdjustment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((GenJnlLine."Bal. Account No." <> '') AND
         ((AdjAmount[ArrayIndex] <> 0) OR (AdjAmount[ArrayIndex + 1] <> 0)) AND
         ((TotalAmountLCY + AdjAmount[ArrayIndex] <> 0) OR (TotalAmountAddCurr + AdjAmount[ArrayIndex + 1] <> 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752542` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752545` — `EXIT(FALSE);`

---

### Codeunit 12.PostDtldCustLedgEntries

- Depth: 0
- Call path: Codeunit 12.PostDtldCustLedgEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 379 | READ | 1 |
| Table 383 | READ | 3 |
| Table 383 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750436` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750443` — `DtldCVLedgEntryBuf.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750469` — `DtldLedgEntryInserted := NOT DtldCVLedgEntryBuf.ISEMPTY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750470` — `DtldCVLedgEntryBuf.DELETEALL;`

---

### Codeunit 12.PostDtldCustLedgEntry

- Depth: 0
- Call path: Codeunit 12.PostDtldCustLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.PostDtldCustLedgEntryUnapply

- Depth: 0
- Call path: Codeunit 12.PostDtldCustLedgEntryUnapply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND
         ((AddCurrencyCode = '') OR (DtldCVLedgEntryBuf."Additional-Currency Amount" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750489` — `EXIT;`

---

### Codeunit 12.PostDtldCustVATAdjustment

- Depth: 0
- Call path: Codeunit 12.PostDtldCustVATAdjustment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 254 | READ | 5 |
| Table 320 | READ | 1 |
| Table 325 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751153-2751154` — `WITH DtldCVLedgEntryBuf DO BEGIN
        VATEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751155` — `VATEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751156` — `VATEntry.SETRANGE("Transaction No.",OriginalTransactionNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751157` — `VATEntry.SETRANGE("VAT Bus. Posting Group","VAT Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751158` — `VATEntry.SETRANGE("VAT Prod. Posting Group","VAT Prod. Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751159` — `VATEntry.FINDFIRST;`
- **record_lookup** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
          VATPostingSetup."VAT Calculation Type"::"Full VAT" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751165` — `VATPostingSetup.GET("VAT Bus. Posting Group","VAT Prod. Posting Group");`
- **record_validation** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
          VATPostingSetup."VAT Calculation Type"::"Full VAT" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751166` — `VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");`
- **record_lookup** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751175` — `TaxJurisdiction.GET("Tax Jurisdiction Code");`

---

### Codeunit 12.PostDtldCVLedgEntry

- Depth: 0
- Call path: Codeunit 12.PostDtldCVLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.PostDtldVendLedgEntries

- Depth: 0
- Call path: Codeunit 12.PostDtldVendLedgEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 380 | READ | 1 |
| Table 383 | READ | 3 |
| Table 383 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750946` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750953` — `DtldCVLedgEntryBuf.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750979` — `DtldLedgEntryInserted := NOT DtldCVLedgEntryBuf.ISEMPTY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750980` — `DtldCVLedgEntryBuf.DELETEALL;`

---

### Codeunit 12.PostDtldVendLedgEntry

- Depth: 0
- Call path: Codeunit 12.PostDtldVendLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.PostDtldVendLedgEntryUnapply

- Depth: 0
- Call path: Codeunit 12.PostDtldVendLedgEntryUnapply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND
         ((AddCurrencyCode = '') OR (DtldCVLedgEntryBuf."Additional-Currency Amount" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750999` — `EXIT;`

---

### Codeunit 12.PostDtldVendVATAdjustment

- Depth: 0
- Call path: Codeunit 12.PostDtldVendVATAdjustment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 254 | READ | 5 |
| Table 320 | READ | 1 |
| Table 325 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751188-2751189` — `WITH DtldCVLedgEntryBuf DO BEGIN
        VATEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751190` — `VATEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751191` — `VATEntry.SETRANGE("Transaction No.",OriginalTransactionNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751192` — `VATEntry.SETRANGE("VAT Bus. Posting Group","VAT Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751193` — `VATEntry.SETRANGE("VAT Prod. Posting Group","VAT Prod. Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751194` — `VATEntry.FINDFIRST;`
- **record_lookup** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
          VATPostingSetup."VAT Calculation Type"::"Full VAT" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751200` — `VATPostingSetup.GET("VAT Bus. Posting Group","VAT Prod. Posting Group");`
- **record_validation** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
          VATPostingSetup."VAT Calculation Type"::"Full VAT" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751201` — `VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");`
- **record_lookup** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751207` — `VATPostingSetup.GET("VAT Bus. Posting Group","VAT Prod. Posting Group");`
- **record_validation** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751208` — `VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");`
- **record_lookup** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751216` — `TaxJurisdiction.GET("Tax Jurisdiction Code");`

---

### Codeunit 12.PostFixedAsset

- Depth: 0
- Call path: Codeunit 12.PostFixedAsset
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5637 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF ("FA Posting Group" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748948` — `FAGLPostBuf.INSERT;`

---

### Codeunit 12.PostGenJnlLine

- Depth: 0
- Call path: Codeunit 12.PostGenJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.PostGLAcc

- Depth: 0
- Call path: Codeunit 12.PostGLAcc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748582-2748583` — `WITH GenJnlLine DO BEGIN
        GLAcc.GET("Account No.");`
- **record_validation** — IF (NOT "System-Created Entry") THEN → IF ("Posting Date" = NORMALDATE("Posting Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748590` — `GLAcc.TESTFIELD("Direct Posting",TRUE);`
- **error** — IF (GLAcc."Omit Default Descr. in Jnl.") THEN → IF (DELCHR(Description,'=',' ') = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748593-2748597` — `ERROR(
              DescriptionMustNotBeBlankErr,
              GLAcc.FIELDCAPTION("Omit Default Descr. in Jnl."),
              GLAcc."No.",
              FIELDCAPTION(Description));`

---

### Codeunit 12.PostICPartner

- Depth: 0
- Call path: Codeunit 12.PostICPartner
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 413 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748968-2748970` — `WITH GenJnlLine DO BEGIN
        IF "Account No." <> ICPartner.Code THEN
          ICPartner.GET("Account No.");`
- **record_validation** — IF (("Document Type" = "Document Type"::"Credit Memo") XOR (Amount > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748972` — `ICPartner.TESTFIELD("Receivables Account");`
- **record_validation** — IF (("Document Type" = "Document Type"::"Credit Memo") XOR (Amount > 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748975` — `ICPartner.TESTFIELD("Payables Account");`

---

### Codeunit 12.PostJob

- Depth: 0
- Call path: Codeunit 12.PostJob
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.PostPmtDiscountVATByUnapply

- Depth: 0
- Call path: Codeunit 12.PostPmtDiscountVATByUnapply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.PostUnapply

- Depth: 0
- Call path: Codeunit 12.PostUnapply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 254 | READ | 6 |
| Table 320 | READ | 1 |
| Table 325 | READ | 2 |
| Table 254 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751808` — `VATEntry.SETCURRENTKEY(Type,"Bill-to/Pay-to No.","Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751809` — `VATEntry.SETRANGE(Type,VATEntryType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751810` — `VATEntry.SETRANGE("Bill-to/Pay-to No.",BilltoPaytoNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751811` — `VATEntry.SETRANGE("Transaction No.",TransactionNo);`
- **record_lookup** — IF (VATEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751813` — `VATPostingSetup.GET(VATEntry."VAT Bus. Posting Group",VATEntry."VAT Prod. Posting Group");`
- **record_lookup** — IF (VATEntry.FINDSET) THEN → IF (VATEntry."Unrealized VAT Entry No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751822` — `VATPostingSetup.GET(VATEntry."VAT Bus. Posting Group",VATEntry."VAT Prod. Posting Group");`
- **record_validation** — IF (VATEntry.FINDSET) THEN → IF (VATEntry."Unrealized VAT Entry No." <> 0) THEN → IF (VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) ELSE → IF (VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751838` — `VATEntry.TESTFIELD("Tax Jurisdiction Code");`
- **record_lookup** — IF (VATEntry.FINDSET) THEN → IF (VATEntry."Unrealized VAT Entry No." <> 0) THEN → IF (VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) ELSE → IF (VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751839` — `TaxJurisdiction.GET(VATEntry."Tax Jurisdiction Code");`
- **record_write** — IF (VATEntry.FINDSET) THEN → IF (VATEntry."Unrealized VAT Entry No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751844` — `VATEntry2.INSERT;`
- **record_write** — IF (VATEntry.FINDSET) THEN → IF (VATEntry."Unrealized VAT Entry No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751847` — `TempVATEntry.DELETE;`

---

### Codeunit 12.PostUnrealizedVAT

- Depth: 0
- Call path: Codeunit 12.PostUnrealizedVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.PostUnrealVATByUnapply

- Depth: 0
- Call path: Codeunit 12.PostUnrealVATByUnapply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.PostUnrealVATEntry

- Depth: 0
- Call path: Codeunit 12.PostUnrealVATEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 254 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751383` — `VATEntry.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751394` — `VATEntry2.MODIFY;`

---

### Codeunit 12.PostVAT

- Depth: 0
- Call path: Codeunit 12.PostVAT
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.PostVend

- Depth: 0
- Call path: Codeunit 12.PostVend
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 1 |
| Table 93 | READ | 1 |
| Table 25 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748708-2748709` — `WITH GenJnlLine DO BEGIN
        Vend.GET("Account No.");`
- **record_validation** — IF ("Posting Group" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748713` — `Vend.TESTFIELD("Vendor Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748716` — `VendPostingGr.GET("Posting Group");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748729` — `TempDtldCVLedgEntryBuf.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748762` — `VendLedgEntry.INSERT;`

---

### Codeunit 12.PrepareTempCustLedgEntry

- Depth: 0
- Call path: Codeunit 12.PrepareTempCustLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 30

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 16 |
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750357` — `OldCustLedgEntry.RESET;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750358` — `OldCustLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750359` — `OldCustLedgEntry.SETRANGE("Document No.",GenJnlLine."Applies-to Doc. No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750360` — `OldCustLedgEntry.SETRANGE("Document Type",GenJnlLine."Applies-to Doc. Type");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750361` — `OldCustLedgEntry.SETRANGE("Customer No.",NewCVLedgEntryBuf."CV No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750362` — `OldCustLedgEntry.SETRANGE(Open,TRUE);`
- **record_lookup** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750364` — `OldCustLedgEntry.FINDFIRST;`
- **record_validation** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750365` — `OldCustLedgEntry.TESTFIELD(Positive,NOT NewCVLedgEntryBuf.Positive);`
- **record_write** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750371` — `TempOldCustLedgEntry.INSERT;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750374` — `OldCustLedgEntry.RESET;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750375` — `OldCustLedgEntry.SETCURRENTKEY("Customer No.","Applies-to ID",Open,Positive,"Due Date");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750376` — `TempOldCustLedgEntry.SETCURRENTKEY("Customer No.","Applies-to ID",Open,Positive,"Due Date");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750377` — `OldCustLedgEntry.SETRANGE("Customer No.",NewCVLedgEntryBuf."CV No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750378` — `OldCustLedgEntry.SETRANGE("Applies-to ID",GenJnlLine."Applies-to ID");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750379` — `OldCustLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750380` — `OldCustLedgEntry.SETFILTER("Entry No.",'<>%1',NewCVLedgEntryBuf."Entry No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750382` — `OldCustLedgEntry.SETFILTER("Amount to Apply",'<>%1',0);`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750385` — `OldCustLedgEntry.SETFILTER("Posting Date",'..%1',GenJnlLine."Posting Date");`
- **record_lookup** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750388` — `SalesSetup.GET;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750390` — `OldCustLedgEntry.SETRANGE("Currency Code",NewCVLedgEntryBuf."Currency Code");`
- **record_write** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750399` — `TempOldCustLedgEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750403` — `TempOldCustLedgEntry.SETRANGE(Positive,NewCVLedgEntryBuf."Remaining Amount" > 0);`
- **record_filter** — IF (TempOldCustLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750407` — `TempOldCustLedgEntry.SETRANGE(Positive);`
- **record_lookup** — IF (TempOldCustLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750408` — `TempOldCustLedgEntry.FIND('-');`
- **record_calculation** — IF (TempOldCustLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750409-2750410` — `REPEAT
            TempOldCustLedgEntry.CALCFIELDS("Remaining Amount");`
- **record_filter** — IF (TempOldCustLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750417` — `TempOldCustLedgEntry.SETRANGE(Positive,RemainingAmount < 0);`
- **record_filter** — IF (TempOldCustLedgEntry.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750419` — `TempOldCustLedgEntry.SETRANGE(Positive);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750421` — `EXIT(TempOldCustLedgEntry.FIND('-'));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750421` — `EXIT(TempOldCustLedgEntry.FIND('-'));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750423` — `EXIT(TRUE);`

---

### Codeunit 12.PrepareTempVendLedgEntry

- Depth: 0
- Call path: Codeunit 12.PrepareTempVendLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 30

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 25 | READ | 16 |
| Table 312 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750869` — `OldVendLedgEntry.RESET;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750870` — `OldVendLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750871` — `OldVendLedgEntry.SETRANGE("Document No.",GenJnlLine."Applies-to Doc. No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750872` — `OldVendLedgEntry.SETRANGE("Document Type",GenJnlLine."Applies-to Doc. Type");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750873` — `OldVendLedgEntry.SETRANGE("Vendor No.",NewCVLedgEntryBuf."CV No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750874` — `OldVendLedgEntry.SETRANGE(Open,TRUE);`
- **record_lookup** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750875` — `OldVendLedgEntry.FINDFIRST;`
- **record_validation** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750876` — `OldVendLedgEntry.TESTFIELD(Positive,NOT NewCVLedgEntryBuf.Positive);`
- **record_write** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750882` — `TempOldVendLedgEntry.INSERT;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750885` — `OldVendLedgEntry.RESET;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750886` — `OldVendLedgEntry.SETCURRENTKEY("Vendor No.","Applies-to ID",Open,Positive,"Due Date");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750887` — `TempOldVendLedgEntry.SETCURRENTKEY("Vendor No.","Applies-to ID",Open,Positive,"Due Date");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750888` — `OldVendLedgEntry.SETRANGE("Vendor No.",NewCVLedgEntryBuf."CV No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750889` — `OldVendLedgEntry.SETRANGE("Applies-to ID",GenJnlLine."Applies-to ID");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750890` — `OldVendLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750891` — `OldVendLedgEntry.SETFILTER("Entry No.",'<>%1',NewCVLedgEntryBuf."Entry No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750893` — `OldVendLedgEntry.SETFILTER("Amount to Apply",'<>%1',0);`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750896` — `OldVendLedgEntry.SETFILTER("Posting Date",'..%1',GenJnlLine."Posting Date");`
- **record_lookup** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750899` — `PurchSetup.GET;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750901` — `OldVendLedgEntry.SETRANGE("Currency Code",NewCVLedgEntryBuf."Currency Code");`
- **record_write** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750910` — `TempOldVendLedgEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750914` — `TempOldVendLedgEntry.SETRANGE(Positive,NewCVLedgEntryBuf."Remaining Amount" > 0);`
- **record_filter** — IF (TempOldVendLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750918` — `TempOldVendLedgEntry.SETRANGE(Positive);`
- **record_lookup** — IF (TempOldVendLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750919` — `TempOldVendLedgEntry.FIND('-');`
- **record_calculation** — IF (TempOldVendLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750920-2750921` — `REPEAT
            TempOldVendLedgEntry.CALCFIELDS("Remaining Amount");`
- **record_filter** — IF (TempOldVendLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750928` — `TempOldVendLedgEntry.SETRANGE(Positive,RemainingAmount < 0);`
- **record_filter** — IF (TempOldVendLedgEntry.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750930` — `TempOldVendLedgEntry.SETRANGE(Positive);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750931` — `EXIT(TempOldVendLedgEntry.FIND('-'));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750931` — `EXIT(TempOldVendLedgEntry.FIND('-'));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750933` — `EXIT(TRUE);`

---

### Codeunit 12.ProcessTempVATEntry

- Depth: 0
- Call path: Codeunit 12.ProcessTempVATEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Source-level effects by branch**

- **exit** — IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN
              [DtldCVLedgEntryBuf."Entry Type"::"Payment Discount (VAT Excl.)",
               DtldCVLedgEntryBuf."Entry Type"::"Payment Tolerance (VAT Excl.)",
               DtldCVLedgEntryBuf."Entry Type"::"Payment Discount Tolerance (VAT Excl.)"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751995` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751997` — `TempVATEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751998` — `TempVATEntry.SETRANGE("Entry No.",0,999999);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751999` — `TempVATEntry.SETRANGE("Gen. Bus. Posting Group",DtldCVLedgEntryBuf."Gen. Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752000` — `TempVATEntry.SETRANGE("Gen. Prod. Posting Group",DtldCVLedgEntryBuf."Gen. Prod. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752001` — `TempVATEntry.SETRANGE("VAT Bus. Posting Group",DtldCVLedgEntryBuf."VAT Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752002` — `TempVATEntry.SETRANGE("VAT Prod. Posting Group",DtldCVLedgEntryBuf."VAT Prod. Posting Group");`
- **record_filter** — IF (i > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752018` — `TempVATEntry.RESET;`
- **record_filter** — IF (i > 0) THEN → IF (i > 1) THEN → IF (EntryNoBegin[i - 1] < TempVATEntry."Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752021` — `TempVATEntry.SETRANGE("Entry No.",EntryNoBegin[i - 1],TempVATEntry."Entry No.")`
- **record_filter** — IF (i > 0) THEN → IF (i > 1) THEN → IF (EntryNoBegin[i - 1] < TempVATEntry."Entry No.") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752023` — `TempVATEntry.SETRANGE("Entry No.",TempVATEntry."Entry No.",EntryNoBegin[i - 1]);`
- **record_filter** — IF (i > 0) THEN → IF (i > 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752025` — `TempVATEntry.SETRANGE("Entry No.",TempVATEntry."Entry No.");`
- **record_lookup** — IF (i > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752026` — `TempVATEntry.FINDSET;`
- **record_write** — IF (i > 0) THEN → CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Payment Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752031` — `TempVATEntry.RENAME(TempVATEntry."Entry No." + 2000000);`
- **record_write** — IF (i > 0) THEN → CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Payment Discount Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752033` — `TempVATEntry.RENAME(TempVATEntry."Entry No." + 1000000);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752041` — `TempVATEntry.SETRANGE("Entry No.",0,999999);`

---

### Codeunit 12.ReadGLSetup

- Depth: 0
- Call path: Codeunit 12.ReadGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.RunWithCheck

- Depth: 0
- Call path: Codeunit 12.RunWithCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747945` — `EXIT(GLEntryNo);`

---

### Codeunit 12.RunWithoutCheck

- Depth: 0
- Call path: Codeunit 12.RunWithoutCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747955` — `EXIT(GLEntryNo);`

---

### Codeunit 12.SetAddCurrForUnapplication

- Depth: 0
- Call path: Codeunit 12.SetAddCurrForUnapplication
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.SetGLRegReverse

- Depth: 0
- Call path: Codeunit 12.SetGLRegReverse
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.SetOverDimErr

- Depth: 0
- Call path: Codeunit 12.SetOverDimErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.StartPosting

- Depth: 0
- Call path: Codeunit 12.StartPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 17 | READ | 1 |
| Table 254 | READ | 1 |
| Table 45 | READ | 1 |
| Table 50 | READ | 3 |
| Table 80 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749013` — `AccountingPeriod.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749014` — `AccountingPeriod.SETCURRENTKEY(Closed);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749015` — `AccountingPeriod.SETRANGE(Closed,FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749016` — `AccountingPeriod.FINDFIRST;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2749046` — `TempGLEntryBuf.DELETEALL;`

---

### Codeunit 12.SummarizeVAT

- Depth: 0
- Call path: Codeunit 12.SummarizeVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748551` — `TempGLEntryVAT.MODIFY;`
- **record_write** — IF (NOT InsertedTempVAT OR NOT SummarizeGLEntries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2748559` — `TempGLEntryVAT.INSERT;`

---

### Codeunit 12.TotalVATAmountOnJnlLines

- Depth: 0
- Call path: Codeunit 12.TotalVATAmountOnJnlLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752267` — `EXIT(TotalVATAmount);`

---

### Codeunit 12.TransferCommentLine

- Depth: 0
- Call path: Codeunit 12.TransferCommentLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50027 | READ | 12 |
| Table 50027 | WRITE | 1 |
| Table 50028 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752734-2752735` — `WITH GenJnlLine DO BEGIN
        lRec_GenJnlLine_Comment.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752736` — `lRec_GenJnlLine_Comment.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752737` — `lRec_GenJnlLine_Comment.SETRANGE("Journal Batch Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752738` — `lRec_GenJnlLine_Comment.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752739` — `lRec_GenJnlLine_Comment.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752740` — `lRec_GenJnlLine_Comment.SETRANGE("Document Line No.","Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752753` — `lRec_GLEntry_Comment.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752755` — `lRec_GenJnlLine_Comment.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752756` — `lRec_GenJnlLine_Comment.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752757` — `lRec_GenJnlLine_Comment.SETRANGE("Journal Batch Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752758` — `lRec_GenJnlLine_Comment.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752759` — `lRec_GenJnlLine_Comment.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752760` — `lRec_GenJnlLine_Comment.SETRANGE("Document Line No.","Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752761` — `lRec_GenJnlLine_Comment.DELETEALL;`

---

### Codeunit 12.UnapplyCustLedgEntry

- Depth: 0
- Call path: Codeunit 12.UnapplyCustLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 28

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 254 | READ | 7 |
| Table 379 | READ | 13 |
| Table 92 | READ | 1 |
| Table 379 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751487` — `Cust.GET(DtldCustLedgEntry."Customer No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751489` — `CustPostingGr.GET(GenJnlLine."Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751496` — `DtldCustLedgEntry.TESTFIELD("Entry Type",DtldCustLedgEntry."Entry Type"::Application);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751498` — `DtldCustLedgEntry2.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751499` — `DtldCustLedgEntry2.FINDLAST;`
- **record_filter** — IF (DtldCustLedgEntry."Transaction No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751502` — `DtldCustLedgEntry2.SETCURRENTKEY("Application No.","Customer No.","Entry Type");`
- **record_filter** — IF (DtldCustLedgEntry."Transaction No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751503` — `DtldCustLedgEntry2.SETRANGE("Application No.",DtldCustLedgEntry."Application No.");`
- **record_filter** — IF (DtldCustLedgEntry."Transaction No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751505` — `DtldCustLedgEntry2.SETCURRENTKEY("Transaction No.","Customer No.","Entry Type");`
- **record_filter** — IF (DtldCustLedgEntry."Transaction No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751506` — `DtldCustLedgEntry2.SETRANGE("Transaction No.",DtldCustLedgEntry."Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751508` — `DtldCustLedgEntry2.SETRANGE("Customer No.",DtldCustLedgEntry."Customer No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751509` — `DtldCustLedgEntry2.SETFILTER("Entry Type",'>%1',DtldCustLedgEntry."Entry Type"::"Initial Entry");`
- **record_lookup** — IF (DtldCustLedgEntry."Transaction No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751512` — `DtldCustLedgEntry2.FINDSET;`
- **record_validation** — IF (DtldCustLedgEntry."Transaction No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751513-2751514` — `REPEAT
          DtldCustLedgEntry2.TESTFIELD(Unapplied,FALSE);`
- **record_lookup** — IF (DtldCustLedgEntry."Transaction No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751523` — `DtldCustLedgEntry2.FINDSET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751533` — `DtldCustLedgEntry2.FINDSET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751534` — `TempInvPostBuf.DELETEALL;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751535-2751536` — `REPEAT
        DtldCustLedgEntry2.TESTFIELD(Unapplied,FALSE);`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751545` — `TempVATEntry2.SETRANGE("VAT Bus. Posting Group",DtldCustLedgEntry2."VAT Bus. Posting Group");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751546` — `TempVATEntry2.SETRANGE("VAT Prod. Posting Group",DtldCustLedgEntry2."VAT Prod. Posting Group");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751547` — `TempVATEntry2.SETRANGE("Gen. Prod. Posting Group",DtldCustLedgEntry2."Gen. Prod. Posting Group");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751549` — `TempVATEntry2.RESET;`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751558` — `VATEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751559` — `VATEntry.SETRANGE("Transaction No.",DtldCustLedgEntry2."Transaction No.");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751560` — `VATEntry.SETRANGE("VAT Bus. Posting Group",DtldCustLedgEntry2."VAT Bus. Posting Group");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751561` — `VATEntry.SETRANGE("VAT Prod. Posting Group",DtldCustLedgEntry2."VAT Prod. Posting Group");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751562` — `VATEntry.SETRANGE("Gen. Prod. Posting Group",DtldCustLedgEntry2."Gen. Prod. Posting Group");`
- **record_write** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751571` — `TempVATEntry2.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751592` — `DtldCustLedgEntry2.MODIFY;`

---

### Codeunit 12.UnapplyVendLedgEntry

- Depth: 0
- Call path: Codeunit 12.UnapplyVendLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 28

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 1 |
| Table 254 | READ | 7 |
| Table 380 | READ | 13 |
| Table 93 | READ | 1 |
| Table 380 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751634` — `Vend.GET(DtldVendLedgEntry."Vendor No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751636` — `VendPostingGr.GET(GenJnlLine."Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751643` — `DtldVendLedgEntry.TESTFIELD("Entry Type",DtldVendLedgEntry."Entry Type"::Application);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751645` — `DtldVendLedgEntry2.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751646` — `DtldVendLedgEntry2.FINDLAST;`
- **record_filter** — IF (DtldVendLedgEntry."Transaction No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751649` — `DtldVendLedgEntry2.SETCURRENTKEY("Application No.","Vendor No.","Entry Type");`
- **record_filter** — IF (DtldVendLedgEntry."Transaction No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751650` — `DtldVendLedgEntry2.SETRANGE("Application No.",DtldVendLedgEntry."Application No.");`
- **record_filter** — IF (DtldVendLedgEntry."Transaction No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751652` — `DtldVendLedgEntry2.SETCURRENTKEY("Transaction No.","Vendor No.","Entry Type");`
- **record_filter** — IF (DtldVendLedgEntry."Transaction No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751653` — `DtldVendLedgEntry2.SETRANGE("Transaction No.",DtldVendLedgEntry."Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751655` — `DtldVendLedgEntry2.SETRANGE("Vendor No.",DtldVendLedgEntry."Vendor No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751656` — `DtldVendLedgEntry2.SETFILTER("Entry Type",'>%1',DtldVendLedgEntry."Entry Type"::"Initial Entry");`
- **record_lookup** — IF (DtldVendLedgEntry."Transaction No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751659` — `DtldVendLedgEntry2.FINDSET;`
- **record_validation** — IF (DtldVendLedgEntry."Transaction No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751660-2751661` — `REPEAT
          DtldVendLedgEntry2.TESTFIELD(Unapplied,FALSE);`
- **record_lookup** — IF (DtldVendLedgEntry."Transaction No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751670` — `DtldVendLedgEntry2.FINDSET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751679` — `DtldVendLedgEntry2.FINDSET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751680` — `TempInvPostBuf.DELETEALL;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751681-2751682` — `REPEAT
        DtldVendLedgEntry2.TESTFIELD(Unapplied,FALSE);`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751691` — `TempVATEntry2.SETRANGE("VAT Bus. Posting Group",DtldVendLedgEntry2."VAT Bus. Posting Group");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751692` — `TempVATEntry2.SETRANGE("VAT Prod. Posting Group",DtldVendLedgEntry2."VAT Prod. Posting Group");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751693` — `TempVATEntry2.SETRANGE("Gen. Prod. Posting Group",DtldVendLedgEntry2."Gen. Prod. Posting Group");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751695` — `TempVATEntry2.RESET;`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751704` — `VATEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751705` — `VATEntry.SETRANGE("Transaction No.",DtldVendLedgEntry2."Transaction No.");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751706` — `VATEntry.SETRANGE("VAT Bus. Posting Group",DtldVendLedgEntry2."VAT Bus. Posting Group");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751707` — `VATEntry.SETRANGE("VAT Prod. Posting Group",DtldVendLedgEntry2."VAT Prod. Posting Group");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751708` — `VATEntry.SETRANGE("Gen. Prod. Posting Group",DtldVendLedgEntry2."Gen. Prod. Posting Group");`
- **record_write** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751717` — `TempVATEntry2.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751738` — `DtldVendLedgEntry2.MODIFY;`

---

### Codeunit 12.UpdateCalcInterest

- Depth: 0
- Call path: Codeunit 12.UpdateCalcInterest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 5 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752110-2752112` — `WITH CVLedgEntryBuf DO BEGIN
        IF CustLedgEntry.GET("Closed by Entry No.") THEN BEGIN
          CVLedgEntryBuf2.TRANSFERFIELDS(CustLedgEntry);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752115` — `CustLedgEntry.SETCURRENTKEY("Closed by Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752116` — `CustLedgEntry.SETRANGE("Closed by Entry No.","Entry No.");`

---

### Codeunit 12.UpdateCalcInterest2

- Depth: 0
- Call path: Codeunit 12.UpdateCalcInterest2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.UpdateCheckAmounts

- Depth: 0
- Call path: Codeunit 12.UpdateCheckAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.UpdateCustLedgEntry

- Depth: 0
- Call path: Codeunit 12.UpdateCustLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 1 |
| Table 21 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (DtldCustLedgEntry."Entry Type" <> DtldCustLedgEntry."Entry Type"::Application) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752059` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752061` — `CustLedgEntry.GET(DtldCustLedgEntry."Cust. Ledger Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752077` — `CustLedgEntry.MODIFY;`

---

### Codeunit 12.UpdateDOPaymentTransactEntry

- Depth: 0
- Call path: Codeunit 12.UpdateDOPaymentTransactEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752332-2752334` — `WITH GenJnlLine DO BEGIN
        IF CustLedgEntryNo = 0 THEN
          EXIT;`
- **error** — IF (CrCardTransactionEntryNo <> 0) THEN → CASE ("Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752343` — `ERROR(IncorrectDocTypeErr,"Document Type");`

---

### Codeunit 12.UpdateGLEntryNo

- Depth: 0
- Call path: Codeunit 12.UpdateGLEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.UpdateTotalAmounts

- Depth: 0
- Call path: Codeunit 12.UpdateTotalAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.UpdateVendLedgEntry

- Depth: 0
- Call path: Codeunit 12.UpdateVendLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 25 | READ | 1 |
| Table 25 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (DtldVendLedgEntry."Entry Type" <> DtldVendLedgEntry."Entry Type"::Application) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752085` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752087` — `VendLedgEntry.GET(DtldVendLedgEntry."Vendor Ledger Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2752102` — `VendLedgEntry.MODIFY;`

---

### Codeunit 12.VendPostApplyVendLedgEntry

- Depth: 0
- Call path: Codeunit 12.VendPostApplyVendLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 1 |
| Table 25 | READ | 1 |
| Table 93 | READ | 1 |
| Table 25 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750824` — `Vend.GET(VendLedgEntry."Vendor No.");`
- **record_validation** — IF ("Posting Group" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750828` — `Vend.TESTFIELD("Vendor Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750831` — `VendPostingGr.GET("Posting Group");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750838-2750840` — `VendLedgEntry.CALCFIELDS(
          Amount,"Amount (LCY)","Remaining Amount","Remaining Amt. (LCY)",
          "Original Amount","Original Amt. (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2750845` — `VendLedgEntry.MODIFY(TRUE);`

---

### Codeunit 12.VendUnrealizedVAT

- Depth: 0
- Call path: Codeunit 12.VendUnrealizedVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 254 | READ | 6 |
| Table 320 | READ | 2 |
| Table 325 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751249` — `VATEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751250` — `VATEntry2.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751251` — `VATEntry2.SETRANGE("Transaction No.",VendLedgEntry2."Transaction No.");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751254-2751255` — `REPEAT
          VATPostingSetup.GET(VATEntry2."VAT Bus. Posting Group",VATEntry2."VAT Prod. Posting Group");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751267-2751268` — `REPEAT
          VATPostingSetup.GET(VATEntry2."VAT Bus. Posting Group",VATEntry2."VAT Prod. Posting Group");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN → IF (VATPart > 0) THEN → CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" → IF ((VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751299` — `TaxJurisdiction.GET(VATEntry2."Tax Jurisdiction Code");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN → IF (VATPart > 0) THEN → CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" → IF ((VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2751305` — `TaxJurisdiction.GET(VATEntry2."Tax Jurisdiction Code");`

---

### Table 330.ExchangeAmount

- Depth: 1
- Call path: Codeunit 12.ApplyCustLedgEntry → Table 330.ExchangeAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ((FromCurrencyCode = ToCurrencyCode) OR (Amount = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69952` — `EXIT(Amount);`
- **record_lookup** — IF (ToCurrencyCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69959` — `ToCurrency.GET(ToCurrencyCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69964` — `EXIT(Amount);`

---

### Table 330.ExchangeAmtLCYToFCY

- Depth: 1
- Call path: Codeunit 12.CalcAddCurrForUnapplication → Table 330.ExchangeAmtLCYToFCY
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
- Call path: Codeunit 12.CalcAddCurrForUnapplication → Table 330.ExchangeRate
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

### Table 382.CopyFromCustLedgEntry

- Depth: 1
- Call path: Codeunit 12.ApplyCustLedgEntry → Table 382.CopyFromCustLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 382.CopyFromVendLedgEntry

- Depth: 1
- Call path: Codeunit 12.ApplyVendLedgEntry → Table 382.CopyFromVendLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 382.CopyToCustLedgEntry

- Depth: 1
- Call path: Codeunit 12.ApplyCustLedgEntry → Table 382.CopyToCustLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 382.CopyToVendLedgEntry

- Depth: 1
- Call path: Codeunit 12.ApplyVendLedgEntry → Table 382.CopyToVendLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 383.CopyFromCVLedgEntryBuf

- Depth: 1
- Call path: Codeunit 12.CalcAmtLCYAdjustment → Table 383.CopyFromCVLedgEntryBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 383.InitFromGenJnlLine

- Depth: 1
- Call path: Codeunit 12.CalcAmtLCYAdjustment → Table 383.InitFromGenJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 383.InsertDtldCVLedgEntry

- Depth: 1
- Call path: Codeunit 12.CalcAmtLCYAdjustment → Table 383.InsertDtldCVLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 23

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 383 | READ | 18 |
| Table 383 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF ((DtldCVLedgEntryBuf.Amount = 0) AND
         (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND
         (DtldCVLedgEntryBuf."Additional-Currency Amount" = 0) AND
         (NOT InsertZeroAmout)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78752` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78754` — `DtldCVLedgEntryBuf.TESTFIELD("Entry Type" );`
- **record_filter** — IF (NextDtldBufferEntryNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78760` — `DtldCVLedgEntryBuf.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78767` — `DtldCVLedgEntryBuf.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78768` — `DtldCVLedgEntryBuf.SETRANGE("CV Ledger Entry No.",CVLedgEntryBuf."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78769` — `DtldCVLedgEntryBuf.SETRANGE("Entry Type",NewDtldCVLedgEntryBuf."Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78770` — `DtldCVLedgEntryBuf.SETRANGE("Posting Date",NewDtldCVLedgEntryBuf."Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78771` — `DtldCVLedgEntryBuf.SETRANGE("Document Type",NewDtldCVLedgEntryBuf."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78772` — `DtldCVLedgEntryBuf.SETRANGE("Document No.",NewDtldCVLedgEntryBuf."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78773` — `DtldCVLedgEntryBuf.SETRANGE("CV No.",NewDtldCVLedgEntryBuf."CV No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78774` — `DtldCVLedgEntryBuf.SETRANGE("Gen. Posting Type",NewDtldCVLedgEntryBuf."Gen. Posting Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78775-78776` — `DtldCVLedgEntryBuf.SETRANGE(
        "Gen. Bus. Posting Group",NewDtldCVLedgEntryBuf."Gen. Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78777-78778` — `DtldCVLedgEntryBuf.SETRANGE(
        "Gen. Prod. Posting Group",NewDtldCVLedgEntryBuf."Gen. Prod. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78779-78780` — `DtldCVLedgEntryBuf.SETRANGE(
        "VAT Bus. Posting Group",NewDtldCVLedgEntryBuf."VAT Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78781-78782` — `DtldCVLedgEntryBuf.SETRANGE(
        "VAT Prod. Posting Group",NewDtldCVLedgEntryBuf."VAT Prod. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78783` — `DtldCVLedgEntryBuf.SETRANGE("Tax Area Code",NewDtldCVLedgEntryBuf."Tax Area Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78784` — `DtldCVLedgEntryBuf.SETRANGE("Tax Liable",NewDtldCVLedgEntryBuf."Tax Liable");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78785` — `DtldCVLedgEntryBuf.SETRANGE("Tax Group Code",NewDtldCVLedgEntryBuf."Tax Group Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78786` — `DtldCVLedgEntryBuf.SETRANGE("Use Tax",NewDtldCVLedgEntryBuf."Use Tax");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78787-78788` — `DtldCVLedgEntryBuf.SETRANGE(
        "Tax Jurisdiction Code",NewDtldCVLedgEntryBuf."Tax Jurisdiction Code");`
- **record_write** — IF (DtldCVLedgEntryBuf.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78799` — `DtldCVLedgEntryBuf.MODIFY;`
- **record_write** — IF (DtldCVLedgEntryBuf.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78804` — `DtldCVLedgEntryBuf.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78816` — `DtldCVLedgEntryBuf.RESET;`

---

## 4. Condition-to-data lineage

### Codeunit 12.ABSMax

IF condition: ABS(Decimal1) > ABS(Decimal2)
- Source: AllObjects.txt:2752359
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Decimal1, Decimal2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.ABSMin

IF condition: ABS(Decimal1) < ABS(Decimal2)
- Source: AllObjects.txt:2752352
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Decimal1, Decimal2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.ApplyCustLedgEntry

IF condition: NewCVLedgEntryBuf."Amount to Apply" = 0
- Source: AllObjects.txt:2750176
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCVLedgEntryBuf."Amount to Apply"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT          ((Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") AND           GenJnlLine."Allow Application")
- Source: AllObjects.txt:2750180
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to Doc. No. [Field 36, Code20]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to ID [Field 48, Code50]
  - Cust -> Table 18 (Customer).Application Method [Field 80, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Allow Application [Field 62, Boolean]
- Option member: Application Method::Apply to Oldest - unverified; allowed values: Manual, Apply to Oldes
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No.", GenJnlLine."Applies-to ID", Cust."Application Method", GenJnlLine."Allow Application"
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No.", GenJnlLine."Applies-to ID", Cust."Application Method", GenJnlLine."Allow Application"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)
- Source: AllObjects.txt:2750193
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True
    - ApplyingDate := GenJnlLine."Posting Date" (source line 2750191)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine, NewCVLedgEntryBuf, TempOldCustLedgEntry, Cust
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True
    - ApplyingDate := GenJnlLine."Posting Date" (source line 2750191)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine, NewCVLedgEntryBuf, TempOldCustLedgEntry, Cust
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False
    - ApplyingDate := GenJnlLine."Posting Date" (source line 2750191)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine, NewCVLedgEntryBuf, TempOldCustLedgEntry, Cust
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OldCVLedgEntryBuf.Open
- Source: AllObjects.txt:2750209
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Open [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True
    - Unresolved incoming values: OldCVLedgEntryBuf.Open
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True
    - Unresolved incoming values: OldCVLedgEntryBuf.Open
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True
    - Unresolved incoming values: OldCVLedgEntryBuf.Open
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntry.Prepayment)
- Source: AllObjects.txt:2750221
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unrealized VAT [Field 48, Boolean]
  - GLSetup -> Table 98 (General Ledger Setup).Prepayment Unrealized VAT [Field 151, Boolean]
  - TempOldCustLedgEntry -> Table 21 (Cust. Ledger Entry).Prepayment [Field 90, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT", TempOldCustLedgEntry.Prepayment
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT", TempOldCustLedgEntry.Prepayment
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT", TempOldCustLedgEntry.Prepayment
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsNotPayment(TempOldCustLedgEntry."Document Type")
- Source: AllObjects.txt:2750224
- Table field references:
  - TempOldCustLedgEntry -> Table 21 (Cust. Ledger Entry).Document Type [Field 5, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True
    - Unresolved incoming values: TempOldCustLedgEntry."Document Type"
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True
    - Unresolved incoming values: TempOldCustLedgEntry."Document Type"
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True
    - Unresolved incoming values: TempOldCustLedgEntry."Document Type"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Applies-to Doc. No." <> ''
- Source: AllObjects.txt:2750238
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to Doc. No. [Field 36, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True -> IF (IsNotPayment(TempOldCustLedgEntry."Document Type")) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No."
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True -> IF (IsNotPayment(TempOldCustLedgEntry."Document Type")) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No."
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True -> IF (IsNotPayment(TempOldCustLedgEntry."Document Type")) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempOldCustLedgEntry.GETFILTER(Positive) <> ''
- Source: AllObjects.txt:2750241
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True -> IF (IsNotPayment(TempOldCustLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False
    - Unresolved incoming values: Positive
  - Incoming path 2: IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True -> IF (IsNotPayment(TempOldCustLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False
    - Unresolved incoming values: Positive
  - Incoming path 3: IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True -> IF (IsNotPayment(TempOldCustLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False
    - Unresolved incoming values: Positive
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempOldCustLedgEntry.NEXT = 1
- Source: AllObjects.txt:2750242
- Table field references:
  - TempOldCustLedgEntry.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True -> IF (IsNotPayment(TempOldCustLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (TempOldCustLedgEntry.GETFILTER(Positive) <> '') = True
    - Unresolved incoming values: TempOldCustLedgEntry.NEXT
  - Incoming path 2: IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True -> IF (IsNotPayment(TempOldCustLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (TempOldCustLedgEntry.GETFILTER(Positive) <> '') = True
    - Unresolved incoming values: TempOldCustLedgEntry.NEXT
  - Incoming path 3: IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True -> IF (IsNotPayment(TempOldCustLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (TempOldCustLedgEntry.GETFILTER(Positive) <> '') = True
    - Unresolved incoming values: TempOldCustLedgEntry.NEXT
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewCVLedgEntryBuf.Open
- Source: AllObjects.txt:2750251
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Open [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True -> IF (IsNotPayment(TempOldCustLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (TempOldCustLedgEntry.GETFILTER(Positive) <> '') = False
    - Unresolved incoming values: NewCVLedgEntryBuf.Open
  - Incoming path 2: IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True -> IF (IsNotPayment(TempOldCustLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (TempOldCustLedgEntry.GETFILTER(Positive) <> '') = False
    - Unresolved incoming values: NewCVLedgEntryBuf.Open
  - Incoming path 3: IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldCustLedgEntr…) = True -> IF (IsNotPayment(TempOldCustLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (TempOldCustLedgEntry.GETFILTER(Positive) <> '') = False
    - Unresolved incoming values: NewCVLedgEntryBuf.Open
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NewCVLedgEntryBuf.Open
- Source: AllObjects.txt:2750272
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Open [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: NewCVLedgEntryBuf.Open
  - Incoming path 2: CASE 
    - Unresolved incoming values: NewCVLedgEntryBuf.Open
  - Incoming path 3: CASE 
    - Unresolved incoming values: NewCVLedgEntryBuf.Open
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unrealized VAT" OR          (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Prepayment)
- Source: AllObjects.txt:2750275
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unrealized VAT [Field 48, Boolean]
  - GLSetup -> Table 98 (General Ledger Setup).Prepayment Unrealized VAT [Field 151, Boolean]
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Prepayment [Field 90, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT NewCVLedgEntryBuf.Open) = True -> CASE 
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT", NewCVLedgEntryBuf.Prepayment
  - Incoming path 2: CASE  -> IF (NOT NewCVLedgEntryBuf.Open) = True -> CASE 
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT", NewCVLedgEntryBuf.Prepayment
  - Incoming path 3: CASE  -> IF (NOT NewCVLedgEntryBuf.Open) = True -> CASE 
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT", NewCVLedgEntryBuf.Prepayment
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsNotPayment(NewCVLedgEntryBuf."Document Type") AND            (NewRemainingAmtBeforeAppln - NewCVLedgEntryBuf."Remaining Amount" <> 0)
- Source: AllObjects.txt:2750278
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Document Type [Field 5, Option]
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT NewCVLedgEntryBuf.Open) = True -> CASE  -> IF (GLSetup."Unrealized VAT" OR          (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Pre…) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Document Type", NewRemainingAmtBeforeAppln, NewCVLedgEntryBuf."Remaining Amount"
  - Incoming path 2: CASE  -> IF (NOT NewCVLedgEntryBuf.Open) = True -> CASE  -> IF (GLSetup."Unrealized VAT" OR          (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Pre…) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Document Type", NewRemainingAmtBeforeAppln, NewCVLedgEntryBuf."Remaining Amount"
  - Incoming path 3: CASE  -> IF (NOT NewCVLedgEntryBuf.Open) = True -> CASE  -> IF (GLSetup."Unrealized VAT" OR          (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Pre…) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Document Type", NewRemainingAmtBeforeAppln, NewCVLedgEntryBuf."Remaining Amount"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.ApplyVendLedgEntry

IF condition: NewCVLedgEntryBuf."Amount to Apply" = 0
- Source: AllObjects.txt:2750694
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCVLedgEntryBuf."Amount to Apply"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT          ((Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") AND           GenJnlLine."Allow Application")
- Source: AllObjects.txt:2750698
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to Doc. No. [Field 36, Code20]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to ID [Field 48, Code50]
  - Vend -> Table 23 (Vendor).Application Method [Field 80, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Allow Application [Field 62, Boolean]
- Option member: Application Method::Apply to Oldest - unverified; allowed values: Manual, Apply to Oldes
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No.", GenJnlLine."Applies-to ID", Vend."Application Method", GenJnlLine."Allow Application"
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No.", GenJnlLine."Applies-to ID", Vend."Application Method", GenJnlLine."Allow Application"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)
- Source: AllObjects.txt:2750711
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True
    - ApplyingDate := GenJnlLine."Posting Date" (source line 2750709)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine, NewCVLedgEntryBuf, TempOldVendLedgEntry, Vend
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True
    - ApplyingDate := GenJnlLine."Posting Date" (source line 2750709)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine, NewCVLedgEntryBuf, TempOldVendLedgEntry, Vend
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False
    - ApplyingDate := GenJnlLine."Posting Date" (source line 2750709)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine, NewCVLedgEntryBuf, TempOldVendLedgEntry, Vend
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntry.Prepayment)
- Source: AllObjects.txt:2750735
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unrealized VAT [Field 48, Boolean]
  - GLSetup -> Table 98 (General Ledger Setup).Prepayment Unrealized VAT [Field 151, Boolean]
  - TempOldVendLedgEntry -> Table 25 (Vendor Ledger Entry).Prepayment [Field 90, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True
    - TempOldVendLedgEntry.Prepayment := Prepayment (source line 2750728)
      - Upstream Prepayment has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT"
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True
    - TempOldVendLedgEntry.Prepayment := Prepayment (source line 2750728)
      - Upstream Prepayment has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT"
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True
    - TempOldVendLedgEntry.Prepayment := Prepayment (source line 2750728)
      - Upstream Prepayment has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsNotPayment(TempOldVendLedgEntry."Document Type")
- Source: AllObjects.txt:2750738
- Table field references:
  - TempOldVendLedgEntry -> Table 25 (Vendor Ledger Entry).Document Type [Field 5, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True
    - TempOldVendLedgEntry."Document Type" := "Document Type" (source line 2750728)
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True
    - TempOldVendLedgEntry."Document Type" := "Document Type" (source line 2750728)
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True
    - TempOldVendLedgEntry."Document Type" := "Document Type" (source line 2750728)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Applies-to Doc. No." <> ''
- Source: AllObjects.txt:2750752
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to Doc. No. [Field 36, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No."
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No."
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No."
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempOldVendLedgEntry.GETFILTER(Positive) <> ''
- Source: AllObjects.txt:2750755
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False
    - Unresolved incoming values: Positive
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempOldVendLedgEntry.NEXT = 1
- Source: AllObjects.txt:2750756
- Table field references:
  - TempOldVendLedgEntry.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (TempOldVendLedgEntry.GETFILTER(Positive) <> '') = True
    - Unresolved incoming values: TempOldVendLedgEntry.NEXT
  - Incoming path 2: IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (TempOldVendLedgEntry.GETFILTER(Positive) <> '') = True
    - Unresolved incoming values: TempOldVendLedgEntry.NEXT
  - Incoming path 3: IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (TempOldVendLedgEntry.GETFILTER(Positive) <> '') = True
    - Unresolved incoming values: TempOldVendLedgEntry.NEXT
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewCVLedgEntryBuf.Open
- Source: AllObjects.txt:2750765
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Open [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (TempOldVendLedgEntry.GETFILTER(Positive) <> '') = False
    - Unresolved incoming values: NewCVLedgEntryBuf.Open
  - Incoming path 2: IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (TempOldVendLedgEntry.GETFILTER(Positive) <> '') = False
    - Unresolved incoming values: NewCVLedgEntryBuf.Open
  - Incoming path 3: IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (TempOldVendLedgEntry.GETFILTER(Positive) <> '') = False
    - Unresolved incoming values: NewCVLedgEntryBuf.Open
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unrealized VAT" OR          (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Prepayment)
- Source: AllObjects.txt:2750786
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unrealized VAT [Field 48, Boolean]
  - GLSetup -> Table 98 (General Ledger Setup).Prepayment Unrealized VAT [Field 151, Boolean]
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Prepayment [Field 90, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = True
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT", NewCVLedgEntryBuf.Prepayment
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = True
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT", NewCVLedgEntryBuf.Prepayment
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = True
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT", NewCVLedgEntryBuf.Prepayment
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsNotPayment(NewCVLedgEntryBuf."Document Type") AND            (NewRemainingAmtBeforeAppln - NewCVLedgEntryBuf."Remaining Amount" <> 0)
- Source: AllObjects.txt:2750789
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Document Type [Field 5, Option]
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (GLSetup."Unrealized VAT" OR          (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Pre…) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Document Type", NewRemainingAmtBeforeAppln, NewCVLedgEntryBuf."Remaining Amount"
  - Incoming path 2: IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (GLSetup."Unrealized VAT" OR          (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Pre…) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Document Type", NewRemainingAmtBeforeAppln, NewCVLedgEntryBuf."Remaining Amount"
  - Incoming path 3: IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True -> IF (IsNotPayment(TempOldVendLedgEntry."Document Type")) = True -> IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (GLSetup."Unrealized VAT" OR          (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Pre…) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Document Type", NewRemainingAmtBeforeAppln, NewCVLedgEntryBuf."Remaining Amount"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcAddCurrForUnapplication

IF condition: AddCurrencyCode = ''
- Source: AllObjects.txt:2751874
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcAmtLCYAdjustment

IF condition: CVLedgEntryBuf."Currency Code" = ''
- Source: AllObjects.txt:2750076
- Table field references:
  - CVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CVLedgEntryBuf."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AdjustedAmountLCY <> CVLedgEntryBuf."Remaining Amt. (LCY)"
- Source: AllObjects.txt:2750082
- Table field references:
  - CVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amt. (LCY) [Field 16, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CVLedgEntryBuf."Currency Code" = '') = True
    - AdjustedAmountLCY := ROUND(CVLedgEntryBuf."Remaining Amount" / CVLedgEntryBuf."Adjusted Currency Factor") (source line 2750079)
      - Upstream CVLedgEntryBuf."Remaining Amount" has no tracked assignment on this path
      - Upstream CVLedgEntryBuf."Adjusted Currency Factor" has no tracked assignment on this path
    - Unresolved incoming values: CVLedgEntryBuf."Remaining Amt. (LCY)"
  - Incoming path 2: IF (CVLedgEntryBuf."Currency Code" = '') = False
    - AdjustedAmountLCY := ROUND(CVLedgEntryBuf."Remaining Amount" / CVLedgEntryBuf."Adjusted Currency Factor") (source line 2750079)
      - Upstream CVLedgEntryBuf."Remaining Amount" has no tracked assignment on this path
      - Upstream CVLedgEntryBuf."Adjusted Currency Factor" has no tracked assignment on this path
    - Unresolved incoming values: CVLedgEntryBuf."Remaining Amt. (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcApplication

IF condition: AppliedAmount = 0
- Source: AllObjects.txt:2750035
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AppliedAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OldCVLedgEntryBuf.Open
- Source: AllObjects.txt:2750045
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Open [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AppliedAmount = 0) = True
    - OldCVLedgEntryBuf.Open := OldCVLedgEntryBuf."Remaining Amount" <> 0 (source line 2750044)
      - Upstream OldCVLedgEntryBuf."Remaining Amount" has no tracked assignment on this path
  - Incoming path 2: IF (AppliedAmount = 0) = False
    - OldCVLedgEntryBuf.Open := OldCVLedgEntryBuf."Remaining Amount" <> 0 (source line 2750044)
      - Upstream OldCVLedgEntryBuf."Remaining Amount" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NewCVLedgEntryBuf.Open AND NOT AllApplied
- Source: AllObjects.txt:2750062
- Table field references:
  - NewCVLedgEntryBuf.Open AND NOT AllApplied: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AppliedAmount = 0) = True -> IF (NOT OldCVLedgEntryBuf.Open) = True
    - Unresolved incoming values: NewCVLedgEntryBuf.Open AND NOT AllApplied
  - Incoming path 2: IF (AppliedAmount = 0) = False -> IF (NOT OldCVLedgEntryBuf.Open) = True
    - Unresolved incoming values: NewCVLedgEntryBuf.Open AND NOT AllApplied
  - Incoming path 3: IF (AppliedAmount = 0) = True -> IF (NOT OldCVLedgEntryBuf.Open) = False
    - Unresolved incoming values: NewCVLedgEntryBuf.Open AND NOT AllApplied
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcCurrencyApplnRounding

IF condition: ((NewCVLedgEntryBuf."Document Type" <> NewCVLedgEntryBuf."Document Type"::Payment) AND           (NewCVLedgEntryBuf."Document Type" <> NewCVLedgEntryBuf."Document Type"::Refund)) OR          (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEn…
- Source: AllObjects.txt:2749902
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Document Type [Field 5, Option]
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Option member: Document Type::Payment - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Refund - unverified; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCVLedgEntryBuf."Document Type", NewCVLedgEntryBuf."Currency Code", OldCVLedgEntryBuf."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ApplnRounding = 0) OR (ABS(ApplnRounding) > ApplnRoundingPrecision)
- Source: AllObjects.txt:2749911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((NewCVLedgEntryBuf."Document Type" <> NewCVLedgEntryBuf."Document Type"::Payment) AND           (N…) = True
    - Unresolved incoming values: ApplnRounding, ApplnRoundingPrecision
  - Incoming path 2: IF (((NewCVLedgEntryBuf."Document Type" <> NewCVLedgEntryBuf."Document Type"::Payment) AND           (N…) = False
    - Unresolved incoming values: ApplnRounding, ApplnRoundingPrecision
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcCurrencyRealizedGainLoss

IF condition: CVLedgEntryBuf."Currency Code" = ''
- Source: AllObjects.txt:2750016
- Table field references:
  - CVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CVLedgEntryBuf."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RealizedGainLossLCY <> 0
- Source: AllObjects.txt:2750022
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CVLedgEntryBuf."Currency Code" = '') = True
    - RealizedGainLossLCY := AppliedAmountLCY - ROUND(AppliedAmount / CVLedgEntryBuf."Original Currency Factor") (source line 2750020)
      - Upstream AppliedAmountLCY has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - Incoming path 2: IF (CVLedgEntryBuf."Currency Code" = '') = False
    - RealizedGainLossLCY := AppliedAmountLCY - ROUND(AppliedAmount / CVLedgEntryBuf."Original Currency Factor") (source line 2750020)
      - Upstream AppliedAmountLCY has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RealizedGainLossLCY < 0
- Source: AllObjects.txt:2750023
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CVLedgEntryBuf."Currency Code" = '') = True -> IF (RealizedGainLossLCY <> 0) = True
    - RealizedGainLossLCY := AppliedAmountLCY - ROUND(AppliedAmount / CVLedgEntryBuf."Original Currency Factor") (source line 2750020)
      - Upstream AppliedAmountLCY has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - Incoming path 2: IF (CVLedgEntryBuf."Currency Code" = '') = False -> IF (RealizedGainLossLCY <> 0) = True
    - RealizedGainLossLCY := AppliedAmountLCY - ROUND(AppliedAmount / CVLedgEntryBuf."Original Currency Factor") (source line 2750020)
      - Upstream AppliedAmountLCY has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcCurrencyUnrealizedGainLoss

IF condition: (CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)
- Source: AllObjects.txt:2749986
- Table field references:
  - CVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CVLedgEntryBuf."Currency Code", RemainingAmountBeforeAppln
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer
- Source: AllObjects.txt:2749990
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::Customer - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = True
    - Unresolved incoming values: GenJnlLine."Account Type"
  - Incoming path 2: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = False
    - Unresolved incoming values: GenJnlLine."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UnRealizedGainLossLCY <> 0
- Source: AllObjects.txt:2750001
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = True -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True
    - UnRealizedGainLossLCY := ROUND(             DtldCustLedgEntry.GetUnrealizedGainLossAmount(CVLedgEntryBuf."Entry No.") *             ABS(AppliedAmount / RemainingAmountBeforeAppln)) (source line 2749991)
      - Upstream CVLedgEntryBuf."Entry No." has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - Incoming path 2: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True
    - UnRealizedGainLossLCY := ROUND(             DtldCustLedgEntry.GetUnrealizedGainLossAmount(CVLedgEntryBuf."Entry No.") *             ABS(AppliedAmount / RemainingAmountBeforeAppln)) (source line 2749991)
      - Upstream CVLedgEntryBuf."Entry No." has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - Incoming path 3: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = True -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False
    - UnRealizedGainLossLCY := ROUND(             DtldVendLedgEntry.GetUnrealizedGainLossAmount(CVLedgEntryBuf."Entry No.") *             ABS(AppliedAmount / RemainingAmountBeforeAppln)) (source line 2749996)
      - Upstream CVLedgEntryBuf."Entry No." has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UnRealizedGainLossLCY < 0
- Source: AllObjects.txt:2750002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = True -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True -> IF (UnRealizedGainLossLCY <> 0) = True
    - UnRealizedGainLossLCY := ROUND(             DtldCustLedgEntry.GetUnrealizedGainLossAmount(CVLedgEntryBuf."Entry No.") *             ABS(AppliedAmount / RemainingAmountBeforeAppln)) (source line 2749991)
      - Upstream CVLedgEntryBuf."Entry No." has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - Incoming path 2: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True -> IF (UnRealizedGainLossLCY <> 0) = True
    - UnRealizedGainLossLCY := ROUND(             DtldCustLedgEntry.GetUnrealizedGainLossAmount(CVLedgEntryBuf."Entry No.") *             ABS(AppliedAmount / RemainingAmountBeforeAppln)) (source line 2749991)
      - Upstream CVLedgEntryBuf."Entry No." has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - Incoming path 3: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = True -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (UnRealizedGainLossLCY <> 0) = True
    - UnRealizedGainLossLCY := ROUND(             DtldVendLedgEntry.GetUnrealizedGainLossAmount(CVLedgEntryBuf."Entry No.") *             ABS(AppliedAmount / RemainingAmountBeforeAppln)) (source line 2749996)
      - Upstream CVLedgEntryBuf."Entry No." has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcLCYToAddCurr

IF condition: AddCurrencyCode = ''
- Source: AllObjects.txt:2752195
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtDisc

IF condition: (PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,TRUE,TRUE) AND           ((OldCVLedgEntryBuf2."Amount to Apply" = 0) OR PaymentExceedsLiability) OR           (PaymentToleranceMgt.CheckCalcP…
- Source: AllObjects.txt:2749455
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ToleratedPaymentExceedsLiability := ABS(NewCVLedgEntryBuf."Remaining Amount" + PmtTolAmtToBeApplied) >= MinimalPossibleLiability (source line 2749453)
      - Upstream NewCVLedgEntryBuf."Remaining Amount" has no tracked assignment on this path
      - Upstream PmtTolAmtToBeApplied has no tracked assignment on this path
    - Unresolved incoming values: NewCVLedgEntryBuf, OldCVLedgEntryBuf2, ApplnRoundingPrecision, OldCVLedgEntryBuf2."Amount to Apply", PaymentExceedsLiability
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) AND (AddCurrencyCode <> '')
- Source: AllObjects.txt:2749468
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,T…) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND            (PmtDiscLCY <> 0)
- Source: AllObjects.txt:2749473
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Excl. VAT [Field 28, Boolean]
  - GLSetup -> Table 98 (General Ledger Setup).Adjust for Payment Disc. [Field 49, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,T…) = True -> IF ((NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) AND (AddCurrencyCode <> '')) = True
    - PmtDiscLCY := ROUND(             (NewCVLedgEntryBuf."Original Amount" + PmtDisc) / NewCVLedgEntryBuf."Original Currency Factor") -           NewCVLedgEntryBuf."Original Amt. (LCY)" (source line 2749461)
      - Upstream NewCVLedgEntryBuf."Original Amount" has no tracked assignment on this path
      - Upstream PmtDisc has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc."
  - Incoming path 2: IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,T…) = True -> IF ((NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) AND (AddCurrencyCode <> '')) = False
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc.", PmtDiscLCY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtDiscIfAdjVAT

IF condition: OldCVLedgEntryBuf."Original Amt. (LCY)" = 0
- Source: AllObjects.txt:2749505
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Original Amt. (LCY) [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldCVLedgEntryBuf."Original Amt. (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")
- Source: AllObjects.txt:2749508
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True
    - Unresolved incoming values: AddCurrencyCode, OldCVLedgEntryBuf."Currency Code"
  - Incoming path 2: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = False
    - Unresolved incoming values: AddCurrencyCode, OldCVLedgEntryBuf."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OriginalAmountAddCurr <> 0
- Source: AllObjects.txt:2749515
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True
    - OriginalAmountAddCurr := OldCVLedgEntryBuf.Amount (source line 2749509)
      - Upstream OldCVLedgEntryBuf.Amount has no tracked assignment on this path
  - Incoming path 2: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = False -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True
    - OriginalAmountAddCurr := OldCVLedgEntryBuf.Amount (source line 2749509)
      - Upstream OldCVLedgEntryBuf.Amount has no tracked assignment on this path
  - Incoming path 3: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = False
    - OriginalAmountAddCurr := CalcLCYToAddCurr(OldCVLedgEntryBuf."Original Amt. (LCY)") (source line 2749511)
      - Upstream OldCVLedgEntryBuf."Original Amt. (LCY)" has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldCVLedgEntryBuf."Transaction No." = NextTransactionNo
- Source: AllObjects.txt:2749522
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Transaction No. [Field 53, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Transaction No.", NextTransactionNo
  - Incoming path 2: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = False -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Transaction No.", NextTransactionNo
  - Incoming path 3: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = False -> IF (OriginalAmountAddCurr <> 0) = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Transaction No.", NextTransactionNo
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry2.FINDSET
- Source: AllObjects.txt:2749524
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True
    - Unresolved incoming values: VATEntry2.FINDSET
  - Incoming path 2: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = False -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True
    - Unresolved incoming values: VATEntry2.FINDSET
  - Incoming path 3: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = False -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True
    - Unresolved incoming values: VATEntry2.FINDSET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax"
- Source: AllObjects.txt:2749529
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Option member: VAT Calculation Type::Sales Tax - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True
    - Unresolved incoming values: VATEntry2."VAT Calculation Type"
  - Incoming path 2: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = False -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True
    - Unresolved incoming values: VATEntry2."VAT Calculation Type"
  - Incoming path 3: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = False -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True
    - Unresolved incoming values: VATEntry2."VAT Calculation Type"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."Adjust for Payment Discount"
- Source: AllObjects.txt:2749536
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).Adjust for Payment Discount [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True
    - VATPostingSetup."Adjust for Payment Discount" := TaxJurisdiction."Adjust for Payment Discount" (source line 2749533)
      - Upstream TaxJurisdiction."Adjust for Payment Discount" has no tracked assignment on this path
  - Incoming path 2: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = False -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True
    - VATPostingSetup."Adjust for Payment Discount" := TaxJurisdiction."Adjust for Payment Discount" (source line 2749533)
      - Upstream TaxJurisdiction."Adjust for Payment Discount" has no tracked assignment on this path
  - Incoming path 3: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = False -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True
    - VATPostingSetup."Adjust for Payment Discount" := TaxJurisdiction."Adjust for Payment Discount" (source line 2749533)
      - Upstream TaxJurisdiction."Adjust for Payment Discount" has no tracked assignment on this path
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastConnectionNo <> VATEntry2."Sales Tax Connection No."
- Source: AllObjects.txt:2749537
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Sales Tax Connection No. [Field 37, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True
    - LastConnectionNo := 0 (source line 2749526)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - Incoming path 2: IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True
    - LastConnectionNo := 0 (source line 2749526)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - Incoming path 3: IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = False -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True
    - LastConnectionNo := 0 (source line 2749526)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastConnectionNo <> 0
- Source: AllObjects.txt:2749538
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - LastConnectionNo := 0 (source line 2749526)
  - Incoming path 2: IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - LastConnectionNo := 0 (source line 2749526)
  - Incoming path 3: IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - LastConnectionNo := 0 (source line 2749526)
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: EntryType
- Source: AllObjects.txt:2749562
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PmtDiscAddCurr2 <> 0) AND (PmtDiscLCY2 = 0)
- Source: AllObjects.txt:2749586
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (LastConnectionNo <> 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: PmtDiscAddCurr2, PmtDiscLCY2
  - Incoming path 2: IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (LastConnectionNo <> 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: PmtDiscAddCurr2, PmtDiscLCY2
  - Incoming path 3: IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (LastConnectionNo <> 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: PmtDiscAddCurr2, PmtDiscLCY2
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry2.Type <> 0
- Source: AllObjects.txt:2749593
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Type [Field 7, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: VATEntry2.Type
  - Incoming path 2: CASE 
    - Unresolved incoming values: VATEntry2.Type
  - Incoming path 3: CASE 
    - Unresolved incoming values: VATEntry2.Type
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastConnectionNo <> 0
- Source: AllObjects.txt:2749606
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (VATEntry2.Type <> 0) = True -> CASE 
    - Unresolved incoming values: LastConnectionNo
  - Incoming path 2: CASE  -> IF (VATEntry2.Type <> 0) = True -> CASE 
    - Unresolved incoming values: LastConnectionNo
  - Incoming path 3: CASE  -> IF (VATEntry2.Type <> 0) = True -> CASE 
    - Unresolved incoming values: LastConnectionNo
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtDiscTolerance

IF condition: NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance"
- Source: AllObjects.txt:2749621
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Accepted Pmt. Disc. Tolerance [Field 82, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode
- Source: AllObjects.txt:2749632
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance") = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", AddCurrencyCode
  - Incoming path 2: IF (NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance") = False
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND (PmtDiscTolLCY <> 0)
- Source: AllObjects.txt:2749637
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Excl. VAT [Field 28, Boolean]
  - GLSetup -> Table 98 (General Ledger Setup).Adjust for Payment Disc. [Field 49, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance") = True -> IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) = True
    - PmtDiscTolLCY := ROUND(           (NewCVLedgEntryBuf."Original Amount" + PmtDiscTol) / NewCVLedgEntryBuf."Original Currency Factor") -         NewCVLedgEntryBuf."Original Amt. (LCY)" (source line 2749625)
      - Upstream NewCVLedgEntryBuf."Original Amount" has no tracked assignment on this path
      - Upstream PmtDiscTol has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc."
  - Incoming path 2: IF (NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance") = False -> IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) = True
    - PmtDiscTolLCY := ROUND(           (NewCVLedgEntryBuf."Original Amount" + PmtDiscTol) / NewCVLedgEntryBuf."Original Currency Factor") -         NewCVLedgEntryBuf."Original Amt. (LCY)" (source line 2749625)
      - Upstream NewCVLedgEntryBuf."Original Amount" has no tracked assignment on this path
      - Upstream PmtDiscTol has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc."
  - Incoming path 3: IF (NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance") = True -> IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) = False
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc.", PmtDiscTolLCY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtDiscVATAmounts

CASE condition: VATEntry2."VAT Calculation Type"
- Source: AllObjects.txt:2749687
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR              (VATEntry2."Additional-Currency Amount" + VATEntry2."Add.-Currency Unrealized Amt." <> 0)
- Source: AllObjects.txt:2749690
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Amount [Field 9, Decimal]
  - VATEntry2 -> Table 254 (VAT Entry).Unrealized Amount [Field 22, Decimal]
  - VATEntry2 -> Table 254 (VAT Entry).Additional-Currency Amount [Field 43, Decimal]
  - VATEntry2 -> Table 254 (VAT Entry).Add.-Currency Unrealized Amt. [Field 45, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Normal VAT",         VATEnt…
    - Unresolved incoming values: VATEntry2.Amount, VATEntry2."Unrealized Amount", VATEntry2."Additional-Currency Amount", VATEntry2."Add.-Currency Unrealized Amt."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATBase = 0) AND                (VATEntry2."VAT Calculation Type" <> VATEntry2."VAT Calculation Type"::"Full VAT")
- Source: AllObjects.txt:2749693
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Option member: VAT Calculation Type::Full VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Normal VAT",         VATEnt… -> IF ((VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR              (VATEntry2."Additional-Curr…) = True
    - Unresolved incoming values: VATBase, VATEntry2."VAT Calculation Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATBaseAddCurr = 0) AND                (VATEntry2."VAT Calculation Type" <> VATEntry2."VAT Calculation Type"::"Full VAT")
- Source: AllObjects.txt:2749704
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Option member: VAT Calculation Type::Full VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Normal VAT",         VATEnt… -> IF ((VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR              (VATEntry2."Additional-Curr…) = True -> IF ((VATBase = 0) AND                (VATEntry2."VAT Calculation Type" <> VATEntry2."VAT Calculation Ty…) = True
    - Unresolved incoming values: VATBaseAddCurr, VATEntry2."VAT Calculation Type"
  - Incoming path 2: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Normal VAT",         VATEnt… -> IF ((VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR              (VATEntry2."Additional-Curr…) = True -> IF ((VATBase = 0) AND                (VATEntry2."VAT Calculation Type" <> VATEntry2."VAT Calculation Ty…) = False
    - Unresolved incoming values: VATBaseAddCurr, VATEntry2."VAT Calculation Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax"
- Source: AllObjects.txt:2749723
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Type [Field 7, Option]
  - VATEntry2 -> Table 254 (VAT Entry).Use Tax [Field 32, Boolean]
- Option member: Type::Purchase - resolved; allowed values: [, Purchase, Sale, Settlement]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax")
    - Unresolved incoming values: VATEntry2.Type, VATEntry2."Use Tax"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR                (VATEntry2."Additional-Currency Amount" + VATEntry2."Add.-Currency Unrealized Amt." <> 0)
- Source: AllObjects.txt:2749728
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Amount [Field 9, Decimal]
  - VATEntry2 -> Table 254 (VAT Entry).Unrealized Amount [Field 22, Decimal]
  - VATEntry2 -> Table 254 (VAT Entry).Additional-Currency Amount [Field 43, Decimal]
  - VATEntry2 -> Table 254 (VAT Entry).Add.-Currency Unrealized Amt. [Field 45, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax") -> IF ((VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") = False
    - Unresolved incoming values: VATEntry2.Amount, VATEntry2."Unrealized Amount", VATEntry2."Additional-Currency Amount", VATEntry2."Add.-Currency Unrealized Amt."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATBase = 0
- Source: AllObjects.txt:2749731
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax") -> IF ((VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") = False -> IF ((VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR                (VATEntry2."Additional-Cu…) = True
    - Unresolved incoming values: VATBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATBaseAddCurr = 0
- Source: AllObjects.txt:2749741
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax") -> IF ((VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") = False -> IF ((VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR                (VATEntry2."Additional-Cu…) = True -> IF (VATBase = 0) = True
    - Unresolved incoming values: VATBaseAddCurr
  - Incoming path 2: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax") -> IF ((VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") = False -> IF ((VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR                (VATEntry2."Additional-Cu…) = True -> IF (VATBase = 0) = False
    - Unresolved incoming values: VATBaseAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtDiscVATBases

CASE condition: VATEntry2."VAT Calculation Type"
- Source: AllObjects.txt:2749651
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtTolerance

IF condition: OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0
- Source: AllObjects.txt:2749414
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Accepted Payment Tolerance [Field 81, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldCVLedgEntryBuf2."Accepted Payment Tolerance"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode
- Source: AllObjects.txt:2749427
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", AddCurrencyCode
  - Incoming path 2: IF (OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0) = False
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND (PmtTolLCY <> 0)
- Source: AllObjects.txt:2749432
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Excl. VAT [Field 28, Boolean]
  - GLSetup -> Table 98 (General Ledger Setup).Adjust for Payment Disc. [Field 49, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0) = True -> IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) = True
    - PmtTolLCY := ROUND(           (NewCVLedgEntryBuf."Original Amount" + PmtTol) / NewCVLedgEntryBuf."Original Currency Factor") -         NewCVLedgEntryBuf."Original Amt. (LCY)" (source line 2749419)
      - Upstream NewCVLedgEntryBuf."Original Amount" has no tracked assignment on this path
      - Upstream PmtTol has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc."
  - Incoming path 2: IF (OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0) = False -> IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) = True
    - PmtTolLCY := ROUND(           (NewCVLedgEntryBuf."Original Amount" + PmtTol) / NewCVLedgEntryBuf."Original Currency Factor") -         NewCVLedgEntryBuf."Original Amt. (LCY)" (source line 2749419)
      - Upstream NewCVLedgEntryBuf."Original Amount" has no tracked assignment on this path
      - Upstream PmtTol has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc."
  - Incoming path 3: IF (OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0) = True -> IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) = False
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc.", PmtTolLCY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtTolerancePossible

CASE condition: "Account Type"
- Source: AllObjects.txt:2749397
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalculateCurrentBalance

IF condition: (AccountNo <> '') AND (BalAccountNo <> '')
- Source: AllObjects.txt:2752484
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountNo, BalAccountNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountNo = BalAccountNo
- Source: AllObjects.txt:2752487
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AccountNo <> '') AND (BalAccountNo <> '')) = True
    - Unresolved incoming values: AccountNo, BalAccountNo
  - Incoming path 2: IF ((AccountNo <> '') AND (BalAccountNo <> '')) = False
    - Unresolved incoming values: AccountNo, BalAccountNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT InclVATAmount
- Source: AllObjects.txt:2752490
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AccountNo <> '') AND (BalAccountNo <> '')) = True -> IF (AccountNo = BalAccountNo) = True
    - Unresolved incoming values: InclVATAmount
  - Incoming path 2: IF ((AccountNo <> '') AND (BalAccountNo <> '')) = False -> IF (AccountNo = BalAccountNo) = True
    - Unresolved incoming values: InclVATAmount
  - Incoming path 3: IF ((AccountNo <> '') AND (BalAccountNo <> '')) = True -> IF (AccountNo = BalAccountNo) = False
    - Unresolved incoming values: InclVATAmount
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BalAccountNo <> ''
- Source: AllObjects.txt:2752493
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AccountNo <> '') AND (BalAccountNo <> '')) = True -> IF (AccountNo = BalAccountNo) = True -> IF (NOT InclVATAmount) = True
    - Unresolved incoming values: BalAccountNo
  - Incoming path 2: IF ((AccountNo <> '') AND (BalAccountNo <> '')) = False -> IF (AccountNo = BalAccountNo) = True -> IF (NOT InclVATAmount) = True
    - Unresolved incoming values: BalAccountNo
  - Incoming path 3: IF ((AccountNo <> '') AND (BalAccountNo <> '')) = True -> IF (AccountNo = BalAccountNo) = False -> IF (NOT InclVATAmount) = True
    - Unresolved incoming values: BalAccountNo
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CaptureOrRefundCreditCardPmnt

CASE condition: "Document Type"
- Source: AllObjects.txt:2752316
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CheckDimValueForDisposal

IF condition: ((GenJnlLine.Amount = 0) OR (GenJnlLine."Amount (LCY)" = 0)) AND          (GenJnlLine."FA Posting Type" = GenJnlLine."FA Posting Type"::Disposal)
- Source: AllObjects.txt:2752446
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Amount [Field 13, Decimal]
  - GenJnlLine.Amount (LCY) FA Posting Type: unresolved (field_not_found)
  - GenJnlLine -> Table 81 (Gen. Journal Line).FA Posting Type [Field 5601, Option]
- Option member: FA Posting Type::Disposal - resolved; allowed values: [, Acquisition Cost, Depreciation, Write-Down, Appreciation, Custom 1, Custom 2, Disposal, Maintenance]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.Amount, GenJnlLine."Amount (LCY)", GenJnlLine."FA Posting Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID")
- Source: AllObjects.txt:2752451
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((GenJnlLine.Amount = 0) OR (GenJnlLine."Amount (LCY)" = 0)) AND          (GenJnlLine."FA Posting T…) = True
    - Unresolved incoming values: TableID, AccNo, GenJnlLine."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CheckGLAccDimError

IF condition: DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID")
- Source: AllObjects.txt:2752469
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableID, AccNo, GenJnlLine."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Line No." <> 0
- Source: AllObjects.txt:2752472
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Line No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID")) = True
    - Unresolved incoming values: GenJnlLine."Line No."
  - Incoming path 2: IF (DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID")) = False
    - Unresolved incoming values: GenJnlLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CheckPostUnrealizedVAT

IF condition: CheckCurrentBalance AND (CurrentBalance = 0) OR NOT CheckCurrentBalance
- Source: AllObjects.txt:2749120
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CheckCurrentBalance, CurrentBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CheckPurchExtDocNo

IF condition: NOT (PurchSetup."Ext. Doc. No. Mandatory" OR (GenJnlLine."External Document No." <> ''))
- Source: AllObjects.txt:2752425
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Ext. Doc. No. Mandatory [Field 8, Boolean]
  - GenJnlLine -> Table 81 (Gen. Journal Line).External Document No. [Field 77, Code100]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Ext. Doc. No. Mandatory", GenJnlLine."External Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OldVendLedgEntry.ISEMPTY
- Source: AllObjects.txt:2752434
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (PurchSetup."Ext. Doc. No. Mandatory" OR (GenJnlLine."External Document No." <> ''))) = True
    - Unresolved incoming values: OldVendLedgEntry.ISEMPTY
  - Incoming path 2: IF (NOT (PurchSetup."Ext. Doc. No. Mandatory" OR (GenJnlLine."External Document No." <> ''))) = False
    - Unresolved incoming values: OldVendLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CheckSalesExtDocNo

IF condition: NOT SalesSetup."Ext. Doc. No. Mandatory"
- Source: AllObjects.txt:2752406
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Ext. Doc. No. Mandatory [Field 8, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Ext. Doc. No. Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Document Type" IN          [GenJnlLine."Document Type"::Invoice,           GenJnlLine."Document Type"::"Credit Memo",           GenJnlLine."Document Type"::Payment,           GenJnlLine."Document Type"::Refund,           GenJnl…
- Source: AllObjects.txt:2752409
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document Type [Field 6, Option]
- Option member: Document Type::Invoice - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Payment - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Refund - unverified; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type:: - unverified; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesSetup."Ext. Doc. No. Mandatory") = True
    - Unresolved incoming values: GenJnlLine."Document Type"
  - Incoming path 2: IF (NOT SalesSetup."Ext. Doc. No. Mandatory") = False
    - Unresolved incoming values: GenJnlLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.Code

IF condition: CheckLine
- Source: AllObjects.txt:2747966
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CheckLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OverrideDimErr
- Source: AllObjects.txt:2747967
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True
    - Unresolved incoming values: OverrideDimErr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bill-to/Pay-to No." = ''
- Source: AllObjects.txt:2747974
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = False
  - Incoming path 3: IF (CheckLine) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2747975
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Date" = 0D
- Source: AllObjects.txt:2747981
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor])
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor])
  - Incoming path 3: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Due Date" = 0D
- Source: AllObjects.txt:2747983
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True
  - Incoming path 3: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextEntryNo = 0
- Source: AllObjects.txt:2747990
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - Incoming path 3: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account No." <> ''
- Source: AllObjects.txt:2747995
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True
  - Incoming path 2: IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True
  - Incoming path 3: IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Account No." <> '') AND              (NOT "System-Created Entry") AND              ("Account Type" IN               ["Account Type"::Customer,                "Account Type"::Vendor,                "Account Type"::"Fixed Asset"])
- Source: AllObjects.txt:2747996
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF ("Account No." <> '') = True
  - Incoming path 2: IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF ("Account No." <> '') = True
  - Incoming path 3: IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF ("Account No." <> '') = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." <> ''
- Source: AllObjects.txt:2748007
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CreateGLEntriesForTotalAmounts

IF condition: FINDSET
- Source: AllObjects.txt:2752660
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLEntryInserted AND LedgEntryInserted
- Source: AllObjects.txt:2752670
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - GLEntryInserted := TRUE (source line 2752665)
    - Unresolved incoming values: LedgEntryInserted
  - Incoming path 2: IF (FINDSET) = False
    - GLEntryInserted := TRUE (source line 2752665)
    - Unresolved incoming values: LedgEntryInserted
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CreateGLEntriesForTotalAmountsUnapply

IF condition: FINDSET
- Source: AllObjects.txt:2752639
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CreateGLEntry

IF condition: UseAmountAddCurr
- Source: AllObjects.txt:2749268
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseAmountAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CustPostApplyCustLedgEntry

IF condition: NextEntryNo = 0
- Source: AllObjects.txt:2750308
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NextEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Group" = ''
- Source: AllObjects.txt:2750316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextEntryNo = 0) = True
  - Incoming path 2: IF (NextEntryNo = 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldLedgEntryInserted
- Source: AllObjects.txt:2750340
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextEntryNo = 0) = True -> IF ("Posting Group" = '') = True
    - Unresolved incoming values: DtldLedgEntryInserted
  - Incoming path 2: IF (NextEntryNo = 0) = False -> IF ("Posting Group" = '') = True
    - Unresolved incoming values: DtldLedgEntryInserted
  - Incoming path 3: IF (NextEntryNo = 0) = True -> IF ("Posting Group" = '') = False
    - Unresolved incoming values: DtldLedgEntryInserted
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTempGLEntryBufEmpty
- Source: AllObjects.txt:2750341
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextEntryNo = 0) = True -> IF ("Posting Group" = '') = True -> IF (DtldLedgEntryInserted) = True
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - Incoming path 2: IF (NextEntryNo = 0) = False -> IF ("Posting Group" = '') = True -> IF (DtldLedgEntryInserted) = True
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - Incoming path 3: IF (NextEntryNo = 0) = True -> IF ("Posting Group" = '') = False -> IF (DtldLedgEntryInserted) = True
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CustUnrealizedVAT

IF condition: VATEntry2.FINDSET
- Source: AllObjects.txt:2750603
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VATEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,VATPostingSetup."Unrealized VAT Type"::"Last (Fully Paid)"]
- Source: AllObjects.txt:2750606
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).Unrealized VAT Type [Field 5, Option]
- Option member: Unrealized VAT Type::Last - resolved; allowed values: [, Percentage, First, Last, First (Fully Paid), Last (Fully Paid)]
- Option member: Unrealized VAT Type::Last (Fully Paid) - unverified; allowed values: [, Percentage, First, Last, First (Fully Paid), Last (Fully Paid)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True
    - Unresolved incoming values: VATPostingSetup."Unrealized VAT Type"
  - Incoming path 2: IF (VATEntry2.FINDSET) = False
    - Unresolved incoming values: VATPostingSetup."Unrealized VAT Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First,VATPostingSetup."Unrealized VAT Type"::"First (Fully Paid)"]
- Source: AllObjects.txt:2750610
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).Unrealized VAT Type [Field 5, Option]
- Option member: Unrealized VAT Type::First - resolved; allowed values: [, Percentage, First, Last, First (Fully Paid), Last (Fully Paid)]
- Option member: Unrealized VAT Type::First (Fully Paid) - resolved; allowed values: [, Percentage, First, Last, First (Fully Paid), Last (Fully Paid)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True
    - Unresolved incoming values: VATPostingSetup."Unrealized VAT Type"
  - Incoming path 2: IF (VATEntry2.FINDSET) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True
    - Unresolved incoming values: VATPostingSetup."Unrealized VAT Type"
  - Incoming path 3: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False
    - Unresolved incoming values: VATPostingSetup."Unrealized VAT Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry2.FINDSET
- Source: AllObjects.txt:2750615
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True
    - Unresolved incoming values: VATEntry2.FINDSET
  - Incoming path 2: IF (VATEntry2.FINDSET) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True
    - Unresolved incoming values: VATEntry2.FINDSET
  - Incoming path 3: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True
    - Unresolved incoming values: VATEntry2.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastConnectionNo <> VATEntry2."Sales Tax Connection No."
- Source: AllObjects.txt:2750619
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Sales Tax Connection No. [Field 37, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True
    - LastConnectionNo := 0 (source line 2750616)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - Incoming path 2: IF (VATEntry2.FINDSET) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True
    - LastConnectionNo := 0 (source line 2750616)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - Incoming path 3: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True
    - LastConnectionNo := 0 (source line 2750616)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPart > 0
- Source: AllObjects.txt:2750632
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / CustLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               CustLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 2750624)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream CustLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - Incoming path 2: IF (VATEntry2.FINDSET) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / CustLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               CustLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 2750624)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream CustLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - Incoming path 3: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / CustLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               CustLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 2750624)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream CustLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATEntry2."VAT Calculation Type"
- Source: AllObjects.txt:2750633
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPart = 1
- Source: AllObjects.txt:2750649
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (VATPart > 0) = True -> CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Normal VAT",               …
    - Unresolved incoming values: VATPart
  - Incoming path 2: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (VATPart > 0) = True -> CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax")
    - Unresolved incoming values: VATPart
  - Incoming path 3: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (VATPart > 0) = True -> CASE VATEntry2."VAT Calculation Type" unmatched
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / CustLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               CustLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 2750624)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream CustLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.ExchangeAccounts

IF condition: ("Currency Code" <> '') AND NOT "System-Created Entry"
- Source: AllObjects.txt:2749174
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.ExchangeAmtLCYToFCY2

IF condition: UseCurrFactorOnly
- Source: AllObjects.txt:2752235
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseCurrFactorOnly
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.FindAmtForAppln

IF condition: OldCVLedgEntryBuf2.GETFILTER(Positive) <> ''
- Source: AllObjects.txt:2749921
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldCVLedgEntryBuf2."Amount to Apply" <> 0
- Source: AllObjects.txt:2749922
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True
    - Unresolved incoming values: OldCVLedgEntryBuf2."Amount to Apply"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,FALSE,FALSE) AND               (ABS(OldCVLedgEntryBuf2."Amount to Apply") >=                ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCV…
- Source: AllObjects.txt:2749923
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Pmt. Disc. Possible [Field 77, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True
    - Unresolved incoming values: NewCVLedgEntryBuf, OldCVLedgEntryBuf2, ApplnRoundingPrecision, OldCVLedgEntryBuf2."Amount to Apply", OldCVLedgEntryBuf2."Remaining Amount", OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldCVLedgEntryBuf2."Amount to Apply" <> 0
- Source: AllObjects.txt:2749933
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = False
    - Unresolved incoming values: OldCVLedgEntryBuf2."Amount to Apply"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,FALSE,FALSE) AND               (ABS(OldCVLedgEntryBuf2."Amount to Apply") >=                ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCV…
- Source: AllObjects.txt:2749934
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Pmt. Disc. Possible [Field 77, Decimal]
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Accepted Pmt. Disc. Tolerance [Field 82, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = False -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True
    - Unresolved incoming values: NewCVLedgEntryBuf, OldCVLedgEntryBuf2, ApplnRoundingPrecision, OldCVLedgEntryBuf2."Amount to Apply", OldCVLedgEntryBuf2."Remaining Amount", OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible", NewCVLedgEntryBuf."Remaining Amount", OldCVLedgEntryBuf."Accepted Pmt. Disc. Tolerance"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingPrecision) AND          (ApplnRoundingPrecision <> 0) AND          (OldCVLedgEntryBuf2."Amount to Apply" <> 0)
- Source: AllObjects.txt:2749952
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True -> IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,F…) = True
    - Unresolved incoming values: OldCVLedgEntryBuf2."Remaining Amount", OldCVLedgEntryBuf2."Amount to Apply", ApplnRoundingPrecision
  - Incoming path 2: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True -> IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,F…) = False
    - Unresolved incoming values: OldCVLedgEntryBuf2."Remaining Amount", OldCVLedgEntryBuf2."Amount to Apply", ApplnRoundingPrecision
  - Incoming path 3: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = False
    - Unresolved incoming values: OldCVLedgEntryBuf2."Remaining Amount", OldCVLedgEntryBuf2."Amount to Apply", ApplnRoundingPrecision
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code"
- Source: AllObjects.txt:2749958
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True -> IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,F…) = True -> IF ((ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingP…) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", OldCVLedgEntryBuf2."Currency Code"
  - Incoming path 2: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True -> IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,F…) = False -> IF ((ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingP…) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", OldCVLedgEntryBuf2."Currency Code"
  - Incoming path 3: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = False -> IF ((ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingP…) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", OldCVLedgEntryBuf2."Currency Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppliedAmount = -OldCVLedgEntryBuf2."Remaining Amount"
- Source: AllObjects.txt:2749963
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True -> IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,F…) = True -> IF ((ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingP…) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = False
    - AppliedAmount := AppliedAmount - (OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") (source line 2749956)
      - Depends on AppliedAmount assigned AppliedAmount - (OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") at line 2749956
      - Upstream OldCVLedgEntryBuf2."Remaining Amount" has no tracked assignment on this path
    - Unresolved incoming values: OldCVLedgEntryBuf2."Remaining Amount"
  - Incoming path 2: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True -> IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,F…) = False -> IF ((ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingP…) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = False
    - AppliedAmount := AppliedAmount - (OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") (source line 2749956)
      - Depends on AppliedAmount assigned AppliedAmount - (OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") at line 2749956
      - Upstream OldCVLedgEntryBuf2."Remaining Amount" has no tracked assignment on this path
    - Unresolved incoming values: OldCVLedgEntryBuf2."Remaining Amount"
  - Incoming path 3: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = False -> IF ((ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingP…) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = False
    - AppliedAmount := AppliedAmount - (OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") (source line 2749956)
      - Depends on AppliedAmount assigned AppliedAmount - (OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") at line 2749956
      - Upstream OldCVLedgEntryBuf2."Remaining Amount" has no tracked assignment on this path
    - Unresolved incoming values: OldCVLedgEntryBuf2."Remaining Amount"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewCVLedgEntryBuf."Currency Code" <> ''
- Source: AllObjects.txt:2749971
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True -> IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,F…) = True -> IF ((ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingP…) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = False -> IF (AppliedAmount = -OldCVLedgEntryBuf2."Remaining Amount") = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code"
  - Incoming path 2: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True -> IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,F…) = False -> IF ((ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingP…) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = False -> IF (AppliedAmount = -OldCVLedgEntryBuf2."Remaining Amount") = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code"
  - Incoming path 3: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = False -> IF ((ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingP…) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = False -> IF (AppliedAmount = -OldCVLedgEntryBuf2."Remaining Amount") = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.FinishPosting

IF condition: TempGLEntryBuf.FINDSET
- Source: AllObjects.txt:2749076
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGLEntryBuf.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrencyCode = ''
- Source: AllObjects.txt:2749079
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempGLEntryBuf.FINDSET) = True
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLReg."To Entry No." = 0
- Source: AllObjects.txt:2749089
- Table field references:
  - GLReg -> Table 45 (G/L Register).To Entry No. [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = True
    - Unresolved incoming values: GLReg."To Entry No."
  - Incoming path 2: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = False
    - Unresolved incoming values: GLReg."To Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostAccSetup.GET
- Source: AllObjects.txt:2749101
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = True -> IF (GLReg."To Entry No." = 0) = True
    - Unresolved incoming values: CostAccSetup.GET
  - Incoming path 2: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = False -> IF (GLReg."To Entry No." = 0) = True
    - Unresolved incoming values: CostAccSetup.GET
  - Incoming path 3: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = True -> IF (GLReg."To Entry No." = 0) = False
    - Unresolved incoming values: CostAccSetup.GET
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostAccSetup."Auto Transfer from G/L"
- Source: AllObjects.txt:2749102
- Table field references:
  - CostAccSetup -> Table 1108 (Cost Accounting Setup).Auto Transfer from G/L [Field 100, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = True -> IF (GLReg."To Entry No." = 0) = True -> IF (CostAccSetup.GET) = True
    - Unresolved incoming values: CostAccSetup."Auto Transfer from G/L"
  - Incoming path 2: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = False -> IF (GLReg."To Entry No." = 0) = True -> IF (CostAccSetup.GET) = True
    - Unresolved incoming values: CostAccSetup."Auto Transfer from G/L"
  - Incoming path 3: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = True -> IF (GLReg."To Entry No." = 0) = False -> IF (CostAccSetup.GET) = True
    - Unresolved incoming values: CostAccSetup."Auto Transfer from G/L"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.Fn_CalcAddCurrFactor

IF condition: Denominator = 0
- Source: AllObjects.txt:2752715
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Denominator
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Numerator <> 0
- Source: AllObjects.txt:2752718
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Denominator = 0) = True
    - Unresolved incoming values: Numerator
  - Incoming path 2: IF (Denominator = 0) = False
    - Unresolved incoming values: Numerator
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: AllObjects.txt:2752721
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Denominator = 0) = True -> IF (Numerator <> 0) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (Denominator = 0) = False -> IF (Numerator <> 0) = False
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetAdjAmountOffset

IF condition: (Amount > 0) OR (Amount = 0) AND (AmountACY > 0)
- Source: AllObjects.txt:2752550
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amount, AmountACY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetAppliedAmountFromBuffers

IF condition: ((NewCVLedgEntryBuf."Document Type" = NewCVLedgEntryBuf."Document Type"::Payment) AND           (OldCVLedgEntryBuf."Document Type" = OldCVLedgEntryBuf."Document Type"::"Credit Memo")) OR          ((NewCVLedgEntryBuf."Document Type" = NewCV…
- Source: AllObjects.txt:2752702
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Document Type [Field 5, Option]
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Document Type [Field 5, Option]
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
- Option member: Document Type::Payment - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Refund - unverified; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Invoice - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCVLedgEntryBuf."Document Type", OldCVLedgEntryBuf."Document Type", NewCVLedgEntryBuf."Remaining Amount", OldCVLedgEntryBuf."Amount to Apply"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetApplnRoundPrecision

IF condition: NewCVLedgEntryBuf."Currency Code" <> ''
- Source: AllObjects.txt:2752369
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:2752375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Currency Code" <> '') = True
    - CurrencyCode := NewCVLedgEntryBuf."Currency Code" (source line 2752370)
      - Upstream NewCVLedgEntryBuf."Currency Code" has no tracked assignment on this path
  - Incoming path 2: IF (NewCVLedgEntryBuf."Currency Code" <> '') = False
    - CurrencyCode := OldCVLedgEntryBuf."Currency Code" (source line 2752372)
      - Upstream OldCVLedgEntryBuf."Currency Code" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplnCurrency.GET(CurrencyCode) AND (ApplnCurrency."Appln. Rounding Precision" <> 0)
- Source: AllObjects.txt:2752379
- Table field references:
  - ApplnCurrency -> Table 4 (Currency).Appln. Rounding Precision [Field 44, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Currency Code" <> '') = True -> IF (CurrencyCode = '') = True
    - Unresolved incoming values: CurrencyCode, ApplnCurrency."Appln. Rounding Precision"
  - Incoming path 2: IF (NewCVLedgEntryBuf."Currency Code" <> '') = False -> IF (CurrencyCode = '') = True
    - Unresolved incoming values: CurrencyCode, ApplnCurrency."Appln. Rounding Precision"
  - Incoming path 3: IF (NewCVLedgEntryBuf."Currency Code" <> '') = True -> IF (CurrencyCode = '') = False
    - CurrencyCode := NewCVLedgEntryBuf."Currency Code" (source line 2752370)
      - Upstream NewCVLedgEntryBuf."Currency Code" has no tracked assignment on this path
    - Unresolved incoming values: ApplnCurrency."Appln. Rounding Precision"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetCurrency

IF condition: Currency.Code <> CurrencyCode
- Source: AllObjects.txt:2752501
- Table field references:
  - Currency -> Table 4 (Currency).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Currency.Code, CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:2752502
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Currency.Code <> CurrencyCode) = True
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetCurrencyExchRate

IF condition: AddCurrencyCode = ''
- Source: AllObjects.txt:2752205
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Reversing Entry"
- Source: AllObjects.txt:2752214
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Reversing Entry [Field 108, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddCurrencyCode = '') = True
    - Unresolved incoming values: GenJnlLine."Reversing Entry"
  - Incoming path 2: IF (AddCurrencyCode = '') = False
    - Unresolved incoming values: GenJnlLine."Reversing Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NewCurrencyDate <> CurrencyDate) OR          UseCurrFactorOnly
- Source: AllObjects.txt:2752216
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddCurrencyCode = '') = True -> IF (GenJnlLine."Reversing Entry") = True
    - NewCurrencyDate := NewCurrencyDate - 1 (source line 2752215)
      - Depends on NewCurrencyDate assigned NewCurrencyDate - 1 at line 2752215
    - Unresolved incoming values: CurrencyDate, UseCurrFactorOnly
  - Incoming path 2: IF (AddCurrencyCode = '') = False -> IF (GenJnlLine."Reversing Entry") = True
    - NewCurrencyDate := NewCurrencyDate - 1 (source line 2752215)
      - Depends on NewCurrencyDate assigned NewCurrencyDate - 1 at line 2752215
    - Unresolved incoming values: CurrencyDate, UseCurrFactorOnly
  - Incoming path 3: IF (AddCurrencyCode = '') = True -> IF (GenJnlLine."Reversing Entry") = False
    - NewCurrencyDate := GenJnlLine."Posting Date" (source line 2752213)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: CurrencyDate, UseCurrFactorOnly
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."FA Add.-Currency Factor" <> 0) AND          (GenJnlLine."FA Add.-Currency Factor" <> CurrencyFactor)
- Source: AllObjects.txt:2752224
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).FA Add.-Currency Factor [Field 98, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddCurrencyCode = '') = True -> IF (GenJnlLine."Reversing Entry") = True -> IF ((NewCurrencyDate <> CurrencyDate) OR          UseCurrFactorOnly) = True
    - CurrencyFactor := CurrExchRate.ExchangeRate(CurrencyDate,AddCurrencyCode) (source line 2752221)
      - Upstream CurrencyDate has no tracked assignment on this path
      - Upstream AddCurrencyCode has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."FA Add.-Currency Factor"
  - Incoming path 2: IF (AddCurrencyCode = '') = False -> IF (GenJnlLine."Reversing Entry") = True -> IF ((NewCurrencyDate <> CurrencyDate) OR          UseCurrFactorOnly) = True
    - CurrencyFactor := CurrExchRate.ExchangeRate(CurrencyDate,AddCurrencyCode) (source line 2752221)
      - Upstream CurrencyDate has no tracked assignment on this path
      - Upstream AddCurrencyCode has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."FA Add.-Currency Factor"
  - Incoming path 3: IF (AddCurrencyCode = '') = True -> IF (GenJnlLine."Reversing Entry") = False -> IF ((NewCurrencyDate <> CurrencyDate) OR          UseCurrFactorOnly) = True
    - CurrencyFactor := CurrExchRate.ExchangeRate(CurrencyDate,AddCurrencyCode) (source line 2752221)
      - Upstream CurrencyDate has no tracked assignment on this path
      - Upstream AddCurrencyCode has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."FA Add.-Currency Factor"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetDtldCustLedgEntryAccNo

CASE condition: "Entry Type"
- Source: AllObjects.txt:2750510
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Pmt. Disc. Tolerance Posting"
- Source: AllObjects.txt:2750537
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Tolerance Posting [Field 92, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Payment Tolerance Posting"
- Source: AllObjects.txt:2750544
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Payment Tolerance Posting [Field 99, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Payment Tolerance Posting"
- Source: AllObjects.txt:2750554
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Payment Tolerance Posting [Field 99, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Pmt. Disc. Tolerance Posting"
- Source: AllObjects.txt:2750564
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Tolerance Posting [Field 92, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Unapply
- Source: AllObjects.txt:2750574
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Entry Type" IN ("Entry Type"::"Payment Discount (VAT Adjustment)",           "Entry Type"::"Paymen…
    - Unresolved incoming values: Unapply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetDtldVendLedgEntryAccNo

CASE condition: "Entry Type"
- Source: AllObjects.txt:2751020
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Pmt. Disc. Tolerance Posting"
- Source: AllObjects.txt:2751046
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Tolerance Posting [Field 92, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Payment Tolerance Posting"
- Source: AllObjects.txt:2751053
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Payment Tolerance Posting [Field 99, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Payment Tolerance Posting"
- Source: AllObjects.txt:2751062
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Payment Tolerance Posting [Field 99, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Pmt. Disc. Tolerance Posting"
- Source: AllObjects.txt:2751072
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Tolerance Posting [Field 92, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Unapply
- Source: AllObjects.txt:2751082
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Entry Type" IN ("Entry Type"::"Payment Discount (VAT Adjustment)",           "Entry Type"::"Paymen…
    - Unresolved incoming values: Unapply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetGLSetup

IF condition: GLSetupRead
- Source: AllObjects.txt:2752387
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GLCalcAddCurrency

IF condition: (AddCurrencyCode <> '') AND          (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None)
- Source: AllObjects.txt:2752134
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Additional-Currency Posting [Field 95, Option]
- Option member: Additional-Currency Posting::None - resolved; allowed values: None, Amount Only, Additional-Currency Amount Only
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AddCurrencyCode, GenJnlLine."Additional-Currency Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Source Currency Code" = AddCurrencyCode) AND UseAddCurrAmount
- Source: AllObjects.txt:2752137
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Source Currency Code [Field 99, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AddCurrencyCode <> '') AND          (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additi…) = True
    - Unresolved incoming values: GenJnlLine."Source Currency Code", AddCurrencyCode, UseAddCurrAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.HandleAddCurrResidualGLEntry

IF condition: AddCurrencyCode = ''
- Source: AllObjects.txt:2752150
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND          (TotalAmount = 0) AND (TotalAddCurrAmount <> 0) AND          CheckNonAddCurrCodeOccurred(GenJnlLine."Source Currency Code")
- Source: AllObjects.txt:2752156
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Additional-Currency Posting [Field 95, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Source Currency Code [Field 99, Code10]
- Option member: Additional-Currency Posting::None - resolved; allowed values: None, Amount Only, Additional-Currency Amount Only
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddCurrencyCode = '') = True
    - TotalAmount := TotalAmount + Amount (source line 2752154)
      - Depends on TotalAmount assigned TotalAmount + Amount at line 2752154
      - Upstream Amount has no tracked assignment on this path
    - TotalAddCurrAmount := TotalAddCurrAmount + AmountAddCurr (source line 2752153)
      - Depends on TotalAddCurrAmount assigned TotalAddCurrAmount + AmountAddCurr at line 2752153
      - Upstream AmountAddCurr has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Additional-Currency Posting", GenJnlLine."Source Currency Code"
  - Incoming path 2: IF (AddCurrencyCode = '') = False
    - TotalAmount := TotalAmount + Amount (source line 2752154)
      - Depends on TotalAmount assigned TotalAmount + Amount at line 2752154
      - Upstream Amount has no tracked assignment on this path
    - TotalAddCurrAmount := TotalAddCurrAmount + AmountAddCurr (source line 2752153)
      - Depends on TotalAddCurrAmount assigned TotalAddCurrAmount + AmountAddCurr at line 2752153
      - Upstream AmountAddCurr has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Additional-Currency Posting", GenJnlLine."Source Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAddCurrAmount < 0
- Source: AllObjects.txt:2752175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddCurrencyCode = '') = True -> IF ((GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND    …) = True
    - Unresolved incoming values: TotalAddCurrAmount
  - Incoming path 2: IF (AddCurrencyCode = '') = False -> IF ((GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND    …) = True
    - Unresolved incoming values: TotalAddCurrAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.HandleDtldAdjustment

IF condition: NOT PostDtldAdjustment(            GenJnlLine,GLEntry,AdjAmount,            TotalAmountLCY,TotalAmountAddCurr,GLAccNo,            GetAdjAmountOffset(TotalAmountLCY,TotalAmountAddCurr))
- Source: AllObjects.txt:2752520
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine, GLEntry, AdjAmount, TotalAmountLCY, TotalAmountAddCurr, GLAccNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InitAmounts

IF condition: NOT "System-Created Entry"
- Source: AllObjects.txt:2748049
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Additional-Currency Posting" = "Additional-Currency Posting"::None
- Source: AllObjects.txt:2748056
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True
  - Incoming path 2: IF (NOT "System-Created Entry") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Amount <> ROUND(Amount,Currency."Amount Rounding Precision")
- Source: AllObjects.txt:2748057
- Table field references:
  - Currency -> Table 4 (Currency).Amount Rounding Precision [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True
    - Unresolved incoming values: Amount, Currency."Amount Rounding Precision"
  - Incoming path 2: IF (NOT "System-Created Entry") = False -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True
    - Unresolved incoming values: Amount, Currency."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Amount (LCY)" <> ROUND("Amount (LCY)")
- Source: AllObjects.txt:2748061
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True -> IF (Amount <> ROUND(Amount,Currency."Amount Rounding Precision")) = True
  - Incoming path 2: IF (NOT "System-Created Entry") = False -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True -> IF (Amount <> ROUND(Amount,Currency."Amount Rounding Precision")) = True
  - Incoming path 3: IF (NOT "System-Created Entry") = True -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True -> IF (Amount <> ROUND(Amount,Currency."Amount Rounding Precision")) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InitBankAccLedgEntry

IF condition: GenJnlLine."Transaction Information" <> ''
- Source: AllObjects.txt:2750096
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Transaction Information [Field 1222, Text100]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Transaction Information"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InitCustLedgEntry

IF condition: GenJnlLine."Transaction Information" <> ''
- Source: AllObjects.txt:2750113
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Transaction Information [Field 1222, Text100]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Transaction Information"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InitGLEntry

IF condition: GLAccNo <> ''
- Source: AllObjects.txt:2749186
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLAccNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT             ((GLAccNo = GenJnlLine."Account No.") AND              (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L Account")) OR             ((GLAccNo = GenJnlLine."Bal. Account No.") AND              (GenJnlLine."Bal. Ac…
- Source: AllObjects.txt:2749192
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
- Option member: Account Type::G/L Account - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Option member: Bal. Account Type::G/L Account - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLAccNo <> '') = True
    - Unresolved incoming values: GLAccNo, GenJnlLine."Account No.", GenJnlLine."Account Type", GenJnlLine."Bal. Account No.", GenJnlLine."Bal. Account Type", FADimAlreadyChecked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InitGLEntryVAT

IF condition: UseAmtAddCurr
- Source: AllObjects.txt:2749217
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseAmtAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InitVAT

CASE condition: "VAT Posting"
- Source: AllObjects.txt:2748089
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: AllObjects.txt:2748093
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Difference" <> 0
- Source: AllObjects.txt:2748095
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: AllObjects.txt:2748099
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT") -> IF ("VAT Difference" <> 0) = True
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: AllObjects.txt:2748109
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT") -> IF ("VAT Difference" <> 0) = False
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Gen. Posting Type"
- Source: AllObjects.txt:2748119
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Difference" <> 0
- Source: AllObjects.txt:2748121
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Reverse Charge VAT") -> CASE "Gen. Posting Type" IN ("Gen. Posting Type"::Purchase)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: AllObjects.txt:2748123
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Reverse Charge VAT") -> CASE "Gen. Posting Type" IN ("Gen. Posting Type"::Purchase) -> IF ("VAT Difference" <> 0) = True
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: AllObjects.txt:2748132
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Reverse Charge VAT") -> CASE "Gen. Posting Type" IN ("Gen. Posting Type"::Purchase) -> IF ("VAT Difference" <> 0) = False
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Gen. Posting Type"
- Source: AllObjects.txt:2748148
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: AllObjects.txt:2748163
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Full VAT") -> CASE "Gen. Posting Type" IN ("Gen. Posting Type"::Sale)
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 2: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Full VAT") -> CASE "Gen. Posting Type" IN ("Gen. Posting Type"::Purchase)
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 3: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Full VAT") -> CASE "Gen. Posting Type" unmatched
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND                          "Use Tax"
- Source: AllObjects.txt:2748170
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: AllObjects.txt:2748188
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF (("Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND                          "Use Tax") = True
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 2: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF (("Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND                          "Use Tax") = False
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Gen. Posting Type" <> "Gen. Posting Type"::Settlement
- Source: AllObjects.txt:2748196
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Manual VAT Entry")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: AllObjects.txt:2748199
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Manual VAT Entry") -> IF ("Gen. Posting Type" <> "Gen. Posting Type"::Settlement) = True
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InsertGLEntry

IF condition: Amount <> ROUND(Amount)
- Source: AllObjects.txt:2749243
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurrResiduals
- Source: AllObjects.txt:2749260
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Amount <> ROUND(Amount)) = True
    - Unresolved incoming values: CalcAddCurrResiduals
  - Incoming path 2: IF (Amount <> ROUND(Amount)) = False
    - Unresolved incoming values: CalcAddCurrResiduals
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InsertPmtDiscVATForGLEntry

CASE condition: EntryType
- Source: AllObjects.txt:2749814
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATEntry2.Type
- Source: AllObjects.txt:2749837
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Type [Field 7, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATEntry2."VAT Calculation Type"
- Source: AllObjects.txt:2749839
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry2."Use Tax"
- Source: AllObjects.txt:2749857
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Use Tax [Field 32, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryType unmatched -> CASE VATEntry2.Type IN (VATEntry2.Type::Purchase) -> CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax")
    - Unresolved incoming values: VATEntry2."Use Tax"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATEntry2."VAT Calculation Type"
- Source: AllObjects.txt:2749871
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InsertPmtDiscVATForVATEntry

IF condition: TempVATEntry.FINDLAST
- Source: AllObjects.txt:2749760
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempVATEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry2."Tax on Tax"
- Source: AllObjects.txt:2749788
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Tax on Tax [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempVATEntry.FINDLAST) = True
    - Unresolved incoming values: VATEntry2."Tax on Tax"
  - Incoming path 2: IF (TempVATEntry.FINDLAST) = False
    - Unresolved incoming values: VATEntry2."Tax on Tax"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrencyCode = ''
- Source: AllObjects.txt:2749801
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempVATEntry.FINDLAST) = True -> IF (VATEntry2."Tax on Tax") = True
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 2: IF (TempVATEntry.FINDLAST) = False -> IF (VATEntry2."Tax on Tax") = True
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 3: IF (TempVATEntry.FINDLAST) = True -> IF (VATEntry2."Tax on Tax") = False
    - Unresolved incoming values: AddCurrencyCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InsertSummarizedVAT

IF condition: TempGLEntryVAT.FINDSET
- Source: AllObjects.txt:2748566
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGLEntryVAT.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InsertVAT

IF condition: VATEntry.Type = VATEntry.Type::Sale
- Source: AllObjects.txt:2748353
- Table field references:
  - VATEntry -> Table 254 (VAT Entry).Type [Field 7, Option]
- Option member: Type::Sale - resolved; allowed values: [, Purchase, Sale, Settlement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VATEntry.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_SalesPostedInvoice.GET(VATEntry."Document No.")
- Source: AllObjects.txt:2748354
- Table field references:
  - VATEntry -> Table 254 (VAT Entry).Document No. [Field 5, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True
    - Unresolved incoming values: VATEntry."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")
- Source: AllObjects.txt:2748358
- Table field references:
  - VATEntry -> Table 254 (VAT Entry).Document No. [Field 5, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False
    - Unresolved incoming values: VATEntry."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Difference" = 0
- Source: AllObjects.txt:2748366
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = True
  - Incoming path 2: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = True
  - Incoming path 3: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: AllObjects.txt:2748369
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = False
  - Incoming path 2: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = False
  - Incoming path 3: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = False -> IF ("VAT Difference" = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: AllObjects.txt:2748378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True
  - Incoming path 2: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True
  - Incoming path 3: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = False -> IF ("VAT Difference" = 0) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Tax Jurisdiction Code" <> ''
- Source: AllObjects.txt:2748379
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Tax Jurisdiction Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TaxDetail."Tax Jurisdiction Code"
  - Incoming path 2: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TaxDetail."Tax Jurisdiction Code"
  - Incoming path 3: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = False -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TaxDetail."Tax Jurisdiction Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Gen. Posting Type" <> "Gen. Posting Type"::Settlement
- Source: AllObjects.txt:2748381
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (TaxDetail."Tax Jurisdiction Code" <> '') = True
  - Incoming path 2: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (TaxDetail."Tax Jurisdiction Code" <> '') = True
  - Incoming path 3: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = False -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (TaxDetail."Tax Jurisdiction Code" <> '') = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrencyCode <> ''
- Source: AllObjects.txt:2748389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (TaxDetail."Tax Jurisdiction Code" <> '') = True -> IF ("Gen. Posting Type" <> "Gen. Posting Type"::Settlement) = True
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 2: IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (TaxDetail."Tax Jurisdiction Code" <> '') = True -> IF ("Gen. Posting Type" <> "Gen. Posting Type"::Settlement) = True
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 3: IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = False -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (TaxDetail."Tax Jurisdiction Code" <> '') = True -> IF ("Gen. Posting Type" <> "Gen. Posting Type"::Settlement) = True
    - Unresolved incoming values: AddCurrencyCode
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrencyCode <> SrcCurrCode
- Source: AllObjects.txt:2748390
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (TaxDetail."Tax Jurisdiction Code" <> '') = True -> IF ("Gen. Posting Type" <> "Gen. Posting Type"::Settlement) = True -> IF (AddCurrencyCode <> '') = True
    - Unresolved incoming values: AddCurrencyCode, SrcCurrCode
  - Incoming path 2: IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (TaxDetail."Tax Jurisdiction Code" <> '') = True -> IF ("Gen. Posting Type" <> "Gen. Posting Type"::Settlement) = True -> IF (AddCurrencyCode <> '') = True
    - Unresolved incoming values: AddCurrencyCode, SrcCurrCode
  - Incoming path 3: IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = False -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (TaxDetail."Tax Jurisdiction Code" <> '') = True -> IF ("Gen. Posting Type" <> "Gen. Posting Type"::Settlement) = True -> IF (AddCurrencyCode <> '') = True
    - Unresolved incoming values: AddCurrencyCode, SrcCurrCode
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Prepayment Unrealized VAT" AND NOT GLSetup."Unrealized VAT" AND            (VATPostingSetup."Unrealized VAT Type" > 0)
- Source: AllObjects.txt:2748420
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Prepayment Unrealized VAT [Field 151, Boolean]
  - GLSetup -> Table 98 (General Ledger Setup).Unrealized VAT [Field 48, Boolean]
  - VATPostingSetup -> Table 325 (VAT Posting Setup).Unrealized VAT Type [Field 5, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> CASE 
    - Unresolved incoming values: GLSetup."Prepayment Unrealized VAT", GLSetup."Unrealized VAT", VATPostingSetup."Unrealized VAT Type"
  - Incoming path 2: CASE 
    - Unresolved incoming values: GLSetup."Prepayment Unrealized VAT", GLSetup."Unrealized VAT", VATPostingSetup."Unrealized VAT Type"
  - Incoming path 3: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> CASE 
    - Unresolved incoming values: GLSetup."Prepayment Unrealized VAT", GLSetup."Unrealized VAT", VATPostingSetup."Unrealized VAT Type"
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Gen. Posting Type" <> 0
- Source: AllObjects.txt:2748426
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Posting"
- Source: AllObjects.txt:2748427
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Gen. Posting Type" = "Gen. Posting Type"::Settlement
- Source: AllObjects.txt:2748437
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE "VAT Posting" IN ("VAT Posting"::"Manual VAT Entry")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UnrealizedVAT
- Source: AllObjects.txt:2748450
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE 
    - UnrealizedVAT := Prepayment (source line 2748423)
      - Upstream Prepayment has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE 
    - UnrealizedVAT := Prepayment (source line 2748423)
      - Upstream Prepayment has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE 
    - UnrealizedVAT := Prepayment (source line 2748423)
      - Upstream Prepayment has no tracked assignment on this path
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrencyCode = ''
- Source: AllObjects.txt:2748466
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE  -> IF (UnrealizedVAT) = True -> CASE 
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 2: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE  -> IF (UnrealizedVAT) = True -> CASE 
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 3: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE  -> IF (UnrealizedVAT) = True -> CASE 
    - Unresolved incoming values: AddCurrencyCode
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UnrealizedVAT
- Source: AllObjects.txt:2748472
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE  -> IF (UnrealizedVAT) = True -> CASE  -> IF (AddCurrencyCode = '') = False
    - UnrealizedVAT := Prepayment (source line 2748423)
      - Upstream Prepayment has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE  -> IF (UnrealizedVAT) = True -> CASE  -> IF (AddCurrencyCode = '') = False
    - UnrealizedVAT := Prepayment (source line 2748423)
      - Upstream Prepayment has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE  -> IF (UnrealizedVAT) = True -> CASE  -> IF (AddCurrencyCode = '') = False
    - UnrealizedVAT := Prepayment (source line 2748423)
      - Upstream Prepayment has no tracked assignment on this path
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GLEntryVATAmount <> 0) OR            ((SrcCurrGLEntryVATAmt <> 0) AND (SrcCurrCode = AddCurrencyCode))
- Source: AllObjects.txt:2748494
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (UnrealizedVAT) = True -> CASE  -> IF (AddCurrencyCode = '') = True -> CASE  -> CASE 
    - Unresolved incoming values: GLEntryVATAmount, SrcCurrGLEntryVATAmt, SrcCurrCode, AddCurrencyCode
  - Incoming path 2: CASE  -> IF (UnrealizedVAT) = True -> CASE  -> IF (AddCurrencyCode = '') = True -> CASE  -> CASE 
    - Unresolved incoming values: GLEntryVATAmount, SrcCurrGLEntryVATAmt, SrcCurrCode, AddCurrencyCode
  - Incoming path 3: CASE  -> IF (UnrealizedVAT) = True -> CASE  -> IF (AddCurrencyCode = '') = True -> CASE  -> CASE 
    - Unresolved incoming values: GLEntryVATAmount, SrcCurrGLEntryVATAmt, SrcCurrCode, AddCurrencyCode
  - 102 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Gen. Posting Type"
- Source: AllObjects.txt:2748497
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATPostingSetup."VAT Calculation Type"
- Source: AllObjects.txt:2748499
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).VAT Calculation Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Tax"
- Source: AllObjects.txt:2748512
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Gen. Posting Type" <> 0) = False -> CASE  -> IF ((GLEntryVATAmount <> 0) OR            ((SrcCurrGLEntryVATAmt <> 0) AND (SrcCurrCode = AddCurrencyCo…) = True -> CASE "Gen. Posting Type" IN ("Gen. Posting Type"::Purchase) -> CASE VATPostingSetup."VAT Calculation Type" IN (VATPostingSetup."VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATPostingSetup."VAT Calculation Type"
- Source: AllObjects.txt:2748522
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).VAT Calculation Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InsertVATEntriesFromTemp

CASE condition: DtldCVLedgEntryBuf."Entry Type"
- Source: AllObjects.txt:2752286
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Entry Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATEntry.FINDSET
- Source: AllObjects.txt:2752294
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DtldCVLedgEntryBuf."Entry Type" IN (DtldCVLedgEntryBuf."Entry Type"::"Payment Discount (VAT Excl.)")
    - Unresolved incoming values: TempVATEntry.FINDSET
  - Incoming path 2: CASE DtldCVLedgEntryBuf."Entry Type" IN (DtldCVLedgEntryBuf."Entry Type"::"Payment Discount Tolerance (V…
    - Unresolved incoming values: TempVATEntry.FINDSET
  - Incoming path 3: CASE DtldCVLedgEntryBuf."Entry Type" IN (DtldCVLedgEntryBuf."Entry Type"::"Payment Tolerance (VAT Excl.)…
    - Unresolved incoming values: TempVATEntry.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry."Unrealized VAT Entry No." = 0
- Source: AllObjects.txt:2752300
- Table field references:
  - VATEntry -> Table 254 (VAT Entry).Unrealized VAT Entry No. [Field 38, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DtldCVLedgEntryBuf."Entry Type" IN (DtldCVLedgEntryBuf."Entry Type"::"Payment Discount (VAT Excl.)") -> IF (TempVATEntry.FINDSET) = True
    - Unresolved incoming values: VATEntry."Unrealized VAT Entry No."
  - Incoming path 2: CASE DtldCVLedgEntryBuf."Entry Type" IN (DtldCVLedgEntryBuf."Entry Type"::"Payment Discount Tolerance (V… -> IF (TempVATEntry.FINDSET) = True
    - Unresolved incoming values: VATEntry."Unrealized VAT Entry No."
  - Incoming path 3: CASE DtldCVLedgEntryBuf."Entry Type" IN (DtldCVLedgEntryBuf."Entry Type"::"Payment Tolerance (VAT Excl.)… -> IF (TempVATEntry.FINDSET) = True
    - Unresolved incoming values: VATEntry."Unrealized VAT Entry No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostApply

IF condition: NOT BlockPaymentTolerance
- Source: AllObjects.txt:2751417
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BlockPaymentTolerance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT BlockPaymentTolerance
- Source: AllObjects.txt:2751426
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT BlockPaymentTolerance) = True
    - Unresolved incoming values: BlockPaymentTolerance
  - Incoming path 2: IF (NOT BlockPaymentTolerance) = False
    - Unresolved incoming values: BlockPaymentTolerance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostBankAcc

IF condition: "Currency Code" = ''
- Source: AllObjects.txt:2748784
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc."Currency Code" <> ''
- Source: AllObjects.txt:2748787
- Table field references:
  - BankAcc -> Table 270 (Bank Account).Currency Code [Field 22, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Currency Code" = '') = False
    - Unresolved incoming values: BankAcc."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc."Currency Code" <> ''
- Source: AllObjects.txt:2748799
- Table field references:
  - BankAcc -> Table 270 (Bank Account).Currency Code [Field 22, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Currency Code" = '') = True
    - Unresolved incoming values: BankAcc."Currency Code"
  - Incoming path 2: IF ("Currency Code" = '') = False -> IF (BankAcc."Currency Code" <> '') = True
    - Unresolved incoming values: BankAcc."Currency Code"
  - Incoming path 3: IF ("Currency Code" = '') = False -> IF (BankAcc."Currency Code" <> '') = False
    - Unresolved incoming values: BankAcc."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR            (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))
- Source: AllObjects.txt:2748815
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Currency Code" = '') = True -> IF (BankAcc."Currency Code" <> '') = True
  - Incoming path 2: IF ("Currency Code" = '') = False -> IF (BankAcc."Currency Code" <> '') = True -> IF (BankAcc."Currency Code" <> '') = True
  - Incoming path 3: IF ("Currency Code" = '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF (BankAcc."Currency Code" <> '') = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc."Currency Code" <> "Currency Code"
- Source: AllObjects.txt:2748819
- Table field references:
  - BankAcc -> Table 270 (Bank Account).Currency Code [Field 22, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Currency Code" = '') = True -> IF (BankAcc."Currency Code" <> '') = True -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True
    - Unresolved incoming values: BankAcc."Currency Code"
  - Incoming path 2: IF ("Currency Code" = '') = False -> IF (BankAcc."Currency Code" <> '') = True -> IF (BankAcc."Currency Code" <> '') = True -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True
    - Unresolved incoming values: BankAcc."Currency Code"
  - Incoming path 3: IF ("Currency Code" = '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF (BankAcc."Currency Code" <> '') = True -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True
    - Unresolved incoming values: BankAcc."Currency Code"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Bank Payment Type"
- Source: AllObjects.txt:2748821
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckLedgEntry.FINDSET
- Source: AllObjects.txt:2748833
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Currency Code" = '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Computer Check")
    - Unresolved incoming values: CheckLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." = ''
- Source: AllObjects.txt:2748843
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Currency Code" = '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextCheckEntryNo = 0
- Source: AllObjects.txt:2748846
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BankAcc."Currency Code" <> '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = True
    - Unresolved incoming values: NextCheckEntryNo
  - Incoming path 2: IF (BankAcc."Currency Code" <> '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = False
    - Unresolved incoming values: NextCheckEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckLedgEntry.FINDLAST
- Source: AllObjects.txt:2748848
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BankAcc."Currency Code" <> '') = False -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = True -> IF (NextCheckEntryNo = 0) = True
    - Unresolved incoming values: CheckLedgEntry.FINDLAST
  - Incoming path 2: IF (BankAcc."Currency Code" <> '') = False -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = False -> IF (NextCheckEntryNo = 0) = True
    - Unresolved incoming values: CheckLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckLedgEntry.FINDFIRST
- Source: AllObjects.txt:2748862
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = True -> IF (NextCheckEntryNo = 0) = True -> IF (CheckLedgEntry.FINDLAST) = True
    - Unresolved incoming values: CheckLedgEntry.FINDFIRST
  - Incoming path 2: IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = False -> IF (NextCheckEntryNo = 0) = True -> IF (CheckLedgEntry.FINDLAST) = True
    - Unresolved incoming values: CheckLedgEntry.FINDFIRST
  - Incoming path 3: IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = True -> IF (NextCheckEntryNo = 0) = True -> IF (CheckLedgEntry.FINDLAST) = False
    - Unresolved incoming values: CheckLedgEntry.FINDFIRST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc."Currency Code" <> ''
- Source: AllObjects.txt:2748868
- Table field references:
  - BankAcc -> Table 270 (Bank Account).Currency Code [Field 22, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = True -> IF (NextCheckEntryNo = 0) = True -> IF (CheckLedgEntry.FINDLAST) = True -> IF (CheckLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: BankAcc."Currency Code"
  - Incoming path 2: IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = False -> IF (NextCheckEntryNo = 0) = True -> IF (CheckLedgEntry.FINDLAST) = True -> IF (CheckLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: BankAcc."Currency Code"
  - Incoming path 3: IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = True -> IF (NextCheckEntryNo = 0) = True -> IF (CheckLedgEntry.FINDLAST) = False -> IF (CheckLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: BankAcc."Currency Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostCust

IF condition: "Posting Group" = ''
- Source: AllObjects.txt:2748632
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Cust."Block Payment Tolerance"
- Source: AllObjects.txt:2748644
- Table field references:
  - Cust -> Table 18 (Customer).Block Payment Tolerance [Field 116, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True
    - Unresolved incoming values: Cust."Block Payment Tolerance"
  - Incoming path 2: IF ("Posting Group" = '') = False
    - Unresolved incoming values: Cust."Block Payment Tolerance"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: AllObjects.txt:2748660
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = True
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Cust."Block Payment Tolerance") = True
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Recurring Method" = 0
- Source: AllObjects.txt:2748668
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Cust."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsNotPayment("Document Type")
- Source: AllObjects.txt:2748669
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Cust."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldLedgEntryInserted
- Source: AllObjects.txt:2748690
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True
    - Unresolved incoming values: DtldLedgEntryInserted
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Cust."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True
    - Unresolved incoming values: DtldLedgEntryInserted
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True
    - Unresolved incoming values: DtldLedgEntryInserted
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTempGLEntryBufEmpty
- Source: AllObjects.txt:2748691
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True -> IF (DtldLedgEntryInserted) = True
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Cust."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True -> IF (DtldLedgEntryInserted) = True
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True -> IF (DtldLedgEntryInserted) = True
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostDtldAdjustment

IF condition: (GenJnlLine."Bal. Account No." <> '') AND          ((AdjAmount[ArrayIndex] <> 0) OR (AdjAmount[ArrayIndex + 1] <> 0)) AND          ((TotalAmountLCY + AdjAmount[ArrayIndex] <> 0) OR (TotalAmountAddCurr + AdjAmount[ArrayIndex + 1] <> 0))
- Source: AllObjects.txt:2752530
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Bal. Account No.", AdjAmount, ArrayIndex, TotalAmountLCY, TotalAmountAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostDtldCustLedgEntries

IF condition: GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer
- Source: AllObjects.txt:2750435
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::Customer - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCustLedgEntry.FINDLAST
- Source: AllObjects.txt:2750438
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = True
    - Unresolved incoming values: DtldCustLedgEntry.FINDLAST
  - Incoming path 2: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = False
    - Unresolved incoming values: DtldCustLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCVLedgEntryBuf.FINDSET
- Source: AllObjects.txt:2750444
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = True -> IF (DtldCustLedgEntry.FINDLAST) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDSET
  - Incoming path 2: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = False -> IF (DtldCustLedgEntry.FINDLAST) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDSET
  - Incoming path 3: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = True -> IF (DtldCustLedgEntry.FINDLAST) = False
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LedgEntryInserted
- Source: AllObjects.txt:2750445
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = True -> IF (DtldCustLedgEntry.FINDLAST) = True -> IF (DtldCVLedgEntryBuf.FINDSET) = True
    - Unresolved incoming values: LedgEntryInserted
  - Incoming path 2: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = False -> IF (DtldCustLedgEntry.FINDLAST) = True -> IF (DtldCVLedgEntryBuf.FINDSET) = True
    - Unresolved incoming values: LedgEntryInserted
  - Incoming path 3: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = True -> IF (DtldCustLedgEntry.FINDLAST) = False -> IF (DtldCVLedgEntryBuf.FINDSET) = True
    - Unresolved incoming values: LedgEntryInserted
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((DtldCVLedgEntryBuf."Amount (LCY)" <> 0) OR               (DtldCVLedgEntryBuf."VAT Amount (LCY)" <> 0)) OR              ((AddCurrencyCode <> '') AND (DtldCVLedgEntryBuf."Additional-Currency Amount" <> 0))
- Source: AllObjects.txt:2750458
- Table field references:
  - DtldCVLedgEntryBuf.Amount (LCY) VAT Amount (LCY) Additional-Currency Amount: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = True -> IF (DtldCustLedgEntry.FINDLAST) = True -> IF (DtldCVLedgEntryBuf.FINDSET) = True -> IF (LedgEntryInserted) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf."Amount (LCY)", DtldCVLedgEntryBuf."VAT Amount (LCY)", AddCurrencyCode, DtldCVLedgEntryBuf."Additional-Currency Amount"
  - Incoming path 2: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = False -> IF (DtldCustLedgEntry.FINDLAST) = True -> IF (DtldCVLedgEntryBuf.FINDSET) = True -> IF (LedgEntryInserted) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf."Amount (LCY)", DtldCVLedgEntryBuf."VAT Amount (LCY)", AddCurrencyCode, DtldCVLedgEntryBuf."Additional-Currency Amount"
  - Incoming path 3: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = True -> IF (DtldCustLedgEntry.FINDLAST) = False -> IF (DtldCVLedgEntryBuf.FINDSET) = True -> IF (LedgEntryInserted) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf."Amount (LCY)", DtldCVLedgEntryBuf."VAT Amount (LCY)", AddCurrencyCode, DtldCVLedgEntryBuf."Additional-Currency Amount"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostDtldCustLedgEntryUnapply

IF condition: (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          ((AddCurrencyCode = '') OR (DtldCVLedgEntryBuf."Additional-Currency Amount" = 0))
- Source: AllObjects.txt:2750486
- Table field references:
  - DtldCVLedgEntryBuf.Amount (LCY) Additional-Currency Amount: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCVLedgEntryBuf."Amount (LCY)", AddCurrencyCode, DtldCVLedgEntryBuf."Additional-Currency Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostDtldCustVATAdjustment

CASE condition: VATPostingSetup."VAT Calculation Type"
- Source: AllObjects.txt:2751161
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).VAT Calculation Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostDtldCVLedgEntry

IF condition: NOT Unapply
- Source: AllObjects.txt:2751104
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unapply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Unapply
- Source: AllObjects.txt:2751112
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Unapply) = True
    - Unresolved incoming values: Unapply
  - Incoming path 2: IF (NOT Unapply) = False
    - Unresolved incoming values: Unapply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Unapply
- Source: AllObjects.txt:2751130
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Unapply) = True -> IF (NOT Unapply) = True
    - Unresolved incoming values: Unapply
  - Incoming path 2: IF (NOT Unapply) = False -> IF (NOT Unapply) = True
    - Unresolved incoming values: Unapply
  - Incoming path 3: IF (NOT Unapply) = True -> IF (NOT Unapply) = False
    - Unresolved incoming values: Unapply
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Unapply
- Source: AllObjects.txt:2751136
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Unapply) = True -> IF (NOT Unapply) = True -> IF (NOT Unapply) = True
    - Unresolved incoming values: Unapply
  - Incoming path 2: IF (NOT Unapply) = False -> IF (NOT Unapply) = True -> IF (NOT Unapply) = True
    - Unresolved incoming values: Unapply
  - Incoming path 3: IF (NOT Unapply) = True -> IF (NOT Unapply) = False -> IF (NOT Unapply) = True
    - Unresolved incoming values: Unapply
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostDtldVendLedgEntries

IF condition: GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor
- Source: AllObjects.txt:2750945
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::Vendor - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldVendLedgEntry.FINDLAST
- Source: AllObjects.txt:2750948
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = True
    - Unresolved incoming values: DtldVendLedgEntry.FINDLAST
  - Incoming path 2: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = False
    - Unresolved incoming values: DtldVendLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCVLedgEntryBuf.FINDSET
- Source: AllObjects.txt:2750954
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = True -> IF (DtldVendLedgEntry.FINDLAST) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDSET
  - Incoming path 2: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = False -> IF (DtldVendLedgEntry.FINDLAST) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDSET
  - Incoming path 3: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = True -> IF (DtldVendLedgEntry.FINDLAST) = False
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LedgEntryInserted
- Source: AllObjects.txt:2750955
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = True -> IF (DtldVendLedgEntry.FINDLAST) = True -> IF (DtldCVLedgEntryBuf.FINDSET) = True
    - Unresolved incoming values: LedgEntryInserted
  - Incoming path 2: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = False -> IF (DtldVendLedgEntry.FINDLAST) = True -> IF (DtldCVLedgEntryBuf.FINDSET) = True
    - Unresolved incoming values: LedgEntryInserted
  - Incoming path 3: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = True -> IF (DtldVendLedgEntry.FINDLAST) = False -> IF (DtldCVLedgEntryBuf.FINDSET) = True
    - Unresolved incoming values: LedgEntryInserted
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((DtldCVLedgEntryBuf."Amount (LCY)" <> 0) OR               (DtldCVLedgEntryBuf."VAT Amount (LCY)" <> 0)) OR              ((AddCurrencyCode <> '') AND (DtldCVLedgEntryBuf."Additional-Currency Amount" <> 0))
- Source: AllObjects.txt:2750968
- Table field references:
  - DtldCVLedgEntryBuf.Amount (LCY) VAT Amount (LCY) Additional-Currency Amount: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = True -> IF (DtldVendLedgEntry.FINDLAST) = True -> IF (DtldCVLedgEntryBuf.FINDSET) = True -> IF (LedgEntryInserted) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf."Amount (LCY)", DtldCVLedgEntryBuf."VAT Amount (LCY)", AddCurrencyCode, DtldCVLedgEntryBuf."Additional-Currency Amount"
  - Incoming path 2: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = False -> IF (DtldVendLedgEntry.FINDLAST) = True -> IF (DtldCVLedgEntryBuf.FINDSET) = True -> IF (LedgEntryInserted) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf."Amount (LCY)", DtldCVLedgEntryBuf."VAT Amount (LCY)", AddCurrencyCode, DtldCVLedgEntryBuf."Additional-Currency Amount"
  - Incoming path 3: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = True -> IF (DtldVendLedgEntry.FINDLAST) = False -> IF (DtldCVLedgEntryBuf.FINDSET) = True -> IF (LedgEntryInserted) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf."Amount (LCY)", DtldCVLedgEntryBuf."VAT Amount (LCY)", AddCurrencyCode, DtldCVLedgEntryBuf."Additional-Currency Amount"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostDtldVendLedgEntryUnapply

IF condition: (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          ((AddCurrencyCode = '') OR (DtldCVLedgEntryBuf."Additional-Currency Amount" = 0))
- Source: AllObjects.txt:2750996
- Table field references:
  - DtldCVLedgEntryBuf.Amount (LCY) Additional-Currency Amount: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCVLedgEntryBuf."Amount (LCY)", AddCurrencyCode, DtldCVLedgEntryBuf."Additional-Currency Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostDtldVendVATAdjustment

CASE condition: VATPostingSetup."VAT Calculation Type"
- Source: AllObjects.txt:2751196
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).VAT Calculation Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Tax"
- Source: AllObjects.txt:2751217
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE VATPostingSetup."VAT Calculation Type" IN (VATPostingSetup."VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostFixedAsset

IF condition: "Original General Journal Line"
- Source: AllObjects.txt:2748924
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Net Disposal"
- Source: AllObjects.txt:2748937
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Original General Journal Line") = True
  - Incoming path 2: IF ("Original General Journal Line") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Automatic Entry" AND NOT "Net Disposal"
- Source: AllObjects.txt:2748941
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Original General Journal Line") = True -> IF ("Net Disposal") = True
  - Incoming path 2: IF ("Original General Journal Line") = False -> IF ("Net Disposal") = True
  - Incoming path 3: IF ("Original General Journal Line") = True -> IF ("Net Disposal") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NetDisposalNo > 1
- Source: AllObjects.txt:2748943
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Original General Journal Line") = True -> IF ("Net Disposal") = True -> IF ("Automatic Entry" AND NOT "Net Disposal") = True
    - Unresolved incoming values: NetDisposalNo
  - Incoming path 2: IF ("Original General Journal Line") = False -> IF ("Net Disposal") = True -> IF ("Automatic Entry" AND NOT "Net Disposal") = True
    - Unresolved incoming values: NetDisposalNo
  - Incoming path 3: IF ("Original General Journal Line") = True -> IF ("Net Disposal") = False -> IF ("Automatic Entry" AND NOT "Net Disposal") = True
    - Unresolved incoming values: NetDisposalNo
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "FA Posting Group" <> ''
- Source: AllObjects.txt:2748945
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Original General Journal Line") = True -> IF ("Net Disposal") = True -> IF ("Automatic Entry" AND NOT "Net Disposal") = True -> IF (NetDisposalNo > 1) = True
  - Incoming path 2: IF ("Original General Journal Line") = False -> IF ("Net Disposal") = True -> IF ("Automatic Entry" AND NOT "Net Disposal") = True -> IF (NetDisposalNo > 1) = True
  - Incoming path 3: IF ("Original General Journal Line") = True -> IF ("Net Disposal") = False -> IF ("Automatic Entry" AND NOT "Net Disposal") = True -> IF (NetDisposalNo > 1) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostGLAcc

IF condition: NOT "System-Created Entry"
- Source: AllObjects.txt:2748588
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Date" = NORMALDATE("Posting Date")
- Source: AllObjects.txt:2748589
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc."Omit Default Descr. in Jnl."
- Source: AllObjects.txt:2748591
- Table field references:
  - GLAcc -> Table 15 (G/L Account).Omit Default Descr. in Jnl. [Field 70, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True -> IF ("Posting Date" = NORMALDATE("Posting Date")) = True
    - Unresolved incoming values: GLAcc."Omit Default Descr. in Jnl."
  - Incoming path 2: IF (NOT "System-Created Entry") = True -> IF ("Posting Date" = NORMALDATE("Posting Date")) = False
    - Unresolved incoming values: GLAcc."Omit Default Descr. in Jnl."
  - Incoming path 3: IF (NOT "System-Created Entry") = False
    - Unresolved incoming values: GLAcc."Omit Default Descr. in Jnl."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DELCHR(Description,'=',' ') = ''
- Source: AllObjects.txt:2748592
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True -> IF ("Posting Date" = NORMALDATE("Posting Date")) = True -> IF (GLAcc."Omit Default Descr. in Jnl.") = True
    - Unresolved incoming values: Description
  - Incoming path 2: IF (NOT "System-Created Entry") = True -> IF ("Posting Date" = NORMALDATE("Posting Date")) = False -> IF (GLAcc."Omit Default Descr. in Jnl.") = True
    - Unresolved incoming values: Description
  - Incoming path 3: IF (NOT "System-Created Entry") = False -> IF (GLAcc."Omit Default Descr. in Jnl.") = True
    - Unresolved incoming values: Description
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Additional-Currency Posting" =            "Additional-Currency Posting"::"Additional-Currency Amount Only"
- Source: AllObjects.txt:2748602
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True -> IF ("Posting Date" = NORMALDATE("Posting Date")) = True -> IF (GLAcc."Omit Default Descr. in Jnl.") = True -> IF (DELCHR(Description,'=',' ') = '') = True
  - Incoming path 2: IF (NOT "System-Created Entry") = True -> IF ("Posting Date" = NORMALDATE("Posting Date")) = False -> IF (GLAcc."Omit Default Descr. in Jnl.") = True -> IF (DELCHR(Description,'=',' ') = '') = True
  - Incoming path 3: IF (NOT "System-Created Entry") = False -> IF (GLAcc."Omit Default Descr. in Jnl.") = True -> IF (DELCHR(Description,'=',' ') = '') = True
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostICPartner

IF condition: ("Document Type" = "Document Type"::"Credit Memo") XOR (Amount > 0)
- Source: AllObjects.txt:2748971
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostJob

IF condition: JobLine
- Source: AllObjects.txt:2748989
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostUnapply

IF condition: VATEntry.FINDSET
- Source: AllObjects.txt:2751812
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VATEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND            (VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")
- Source: AllObjects.txt:2751814
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).Adjust for Payment Discount [Field 6, Boolean]
  - VATEntry -> Table 254 (VAT Entry).Document Type [Field 6, Option]
  - VATPostingSetup -> Table 325 (VAT Posting Setup).VAT Calculation Type [Field 3, Option]
- Option member: VAT Calculation Type::Reverse Charge VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.FINDSET) = True
    - Unresolved incoming values: VATPostingSetup."Adjust for Payment Discount", VATEntry."Document Type", VATPostingSetup."VAT Calculation Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry."Unrealized VAT Entry No." <> 0
- Source: AllObjects.txt:2751821
- Table field references:
  - VATEntry -> Table 254 (VAT Entry).Unrealized VAT Entry No. [Field 38, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = True
    - Unresolved incoming values: VATEntry."Unrealized VAT Entry No."
  - Incoming path 2: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = False
    - Unresolved incoming values: VATEntry."Unrealized VAT Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."VAT Calculation Type" IN                  [VATPostingSetup."VAT Calculation Type"::"Normal VAT",                   VATPostingSetup."VAT Calculation Type"::"Full VAT"]
- Source: AllObjects.txt:2751823
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).VAT Calculation Type [Field 3, Option]
- Option member: VAT Calculation Type::Normal VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Option member: VAT Calculation Type::Full VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = True -> IF (VATEntry."Unrealized VAT Entry No." <> 0) = True
    - Unresolved incoming values: VATPostingSetup."VAT Calculation Type"
  - Incoming path 2: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = False -> IF (VATEntry."Unrealized VAT Entry No." <> 0) = True
    - Unresolved incoming values: VATPostingSetup."VAT Calculation Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT"
- Source: AllObjects.txt:2751829
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).VAT Calculation Type [Field 3, Option]
- Option member: VAT Calculation Type::Reverse Charge VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = True -> IF (VATEntry."Unrealized VAT Entry No." <> 0) = True -> IF (VATPostingSetup."VAT Calculation Type" IN                  [VATPostingSetup."VAT Calculation Type":…) = False
    - Unresolved incoming values: VATPostingSetup."VAT Calculation Type"
  - Incoming path 2: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = False -> IF (VATEntry."Unrealized VAT Entry No." <> 0) = True -> IF (VATPostingSetup."VAT Calculation Type" IN                  [VATPostingSetup."VAT Calculation Type":…) = False
    - Unresolved incoming values: VATPostingSetup."VAT Calculation Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry2."Unrealized VAT Entry No." = 0
- Source: AllObjects.txt:2751845
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Unrealized VAT Entry No. [Field 38, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = True -> IF (VATEntry."Unrealized VAT Entry No." <> 0) = True -> IF (VATPostingSetup."VAT Calculation Type" IN                  [VATPostingSetup."VAT Calculation Type":…) = True
    - Unresolved incoming values: VATEntry2."Unrealized VAT Entry No."
  - Incoming path 2: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = False -> IF (VATEntry."Unrealized VAT Entry No." <> 0) = True -> IF (VATPostingSetup."VAT Calculation Type" IN                  [VATPostingSetup."VAT Calculation Type":…) = True
    - Unresolved incoming values: VATEntry2."Unrealized VAT Entry No."
  - Incoming path 3: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = True -> IF (VATEntry."Unrealized VAT Entry No." <> 0) = True -> IF (VATPostingSetup."VAT Calculation Type" IN                  [VATPostingSetup."VAT Calculation Type":…) = False -> IF (VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VA…) = True
    - Unresolved incoming values: VATEntry2."Unrealized VAT Entry No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND                (VATPostingSetup."VAT Calculation Type" =                 VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT") AND    …
- Source: AllObjects.txt:2751851
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).Adjust for Payment Discount [Field 6, Boolean]
  - VATEntry -> Table 254 (VAT Entry).Document Type [Field 6, Option]
  - VATPostingSetup -> Table 325 (VAT Posting Setup).VAT Calculation Type [Field 3, Option]
  - VATEntry -> Table 254 (VAT Entry).Unrealized VAT Entry No. [Field 38, Integer]
- Option member: VAT Calculation Type::Reverse Charge VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = True -> IF (VATEntry."Unrealized VAT Entry No." <> 0) = True -> IF (VATPostingSetup."VAT Calculation Type" IN                  [VATPostingSetup."VAT Calculation Type":…) = True -> IF (VATEntry2."Unrealized VAT Entry No." = 0) = True
    - Unresolved incoming values: VATPostingSetup."Adjust for Payment Discount", VATEntry."Document Type", VATPostingSetup."VAT Calculation Type", VATEntry."Unrealized VAT Entry No."
  - Incoming path 2: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = False -> IF (VATEntry."Unrealized VAT Entry No." <> 0) = True -> IF (VATPostingSetup."VAT Calculation Type" IN                  [VATPostingSetup."VAT Calculation Type":…) = True -> IF (VATEntry2."Unrealized VAT Entry No." = 0) = True
    - Unresolved incoming values: VATPostingSetup."Adjust for Payment Discount", VATEntry."Document Type", VATPostingSetup."VAT Calculation Type", VATEntry."Unrealized VAT Entry No."
  - Incoming path 3: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = True -> IF (VATEntry."Unrealized VAT Entry No." <> 0) = True -> IF (VATPostingSetup."VAT Calculation Type" IN                  [VATPostingSetup."VAT Calculation Type":…) = False -> IF (VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VA…) = True -> IF (VATEntry2."Unrealized VAT Entry No." = 0) = True
    - Unresolved incoming values: VATPostingSetup."Adjust for Payment Discount", VATEntry."Document Type", VATPostingSetup."VAT Calculation Type", VATEntry."Unrealized VAT Entry No."
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATEntryType
- Source: AllObjects.txt:2751856
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostUnrealizedVAT

IF condition: CheckUnrealizedCust
- Source: AllObjects.txt:2749108
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CheckUnrealizedCust
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckUnrealizedVend
- Source: AllObjects.txt:2749112
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckUnrealizedCust) = True
    - Unresolved incoming values: CheckUnrealizedVend
  - Incoming path 2: IF (CheckUnrealizedCust) = False
    - Unresolved incoming values: CheckUnrealizedVend
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostUnrealVATByUnapply

CASE condition: VATEntry.Type
- Source: AllObjects.txt:2751758
- Table field references:
  - VATEntry -> Table 254 (VAT Entry).Type [Field 7, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostVAT

IF condition: "Gen. Posting Type" = "Gen. Posting Type"::Settlement
- Source: AllObjects.txt:2748235
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND                  ("Gen. Posting Type" = "Gen. Posting Type"::Settlement)
- Source: AllObjects.txt:2748261
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Gen. Posting Type" = "Gen. Posting Type"::Settlement) = True
  - Incoming path 2: IF ("Gen. Posting Type" = "Gen. Posting Type"::Settlement) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetailFound
- Source: AllObjects.txt:2748288
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Gen. Posting Type" = "Gen. Posting Type"::Settlement) = True -> IF (("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND                  ("Gen. Posting Type" = "Ge…) = False
    - Unresolved incoming values: TaxDetailFound
  - Incoming path 2: IF ("Gen. Posting Type" = "Gen. Posting Type"::Settlement) = False -> IF (("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND                  ("Gen. Posting Type" = "Ge…) = False
    - Unresolved incoming values: TaxDetailFound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetailFound
- Source: AllObjects.txt:2748309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Gen. Posting Type" = "Gen. Posting Type"::Settlement) = True -> IF (("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND                  ("Gen. Posting Type" = "Ge…) = True
    - Unresolved incoming values: TaxDetailFound
  - Incoming path 2: IF ("Gen. Posting Type" = "Gen. Posting Type"::Settlement) = False -> IF (("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND                  ("Gen. Posting Type" = "Ge…) = True
    - Unresolved incoming values: TaxDetailFound
  - Incoming path 3: IF ("Gen. Posting Type" = "Gen. Posting Type"::Settlement) = True -> IF (("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND                  ("Gen. Posting Type" = "Ge…) = False -> IF (TaxDetailFound) = True
    - Unresolved incoming values: TaxDetailFound
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostVend

IF condition: "Posting Group" = ''
- Source: AllObjects.txt:2748712
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Vend."Block Payment Tolerance"
- Source: AllObjects.txt:2748724
- Table field references:
  - Vend -> Table 23 (Vendor).Block Payment Tolerance [Field 116, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True
    - Unresolved incoming values: Vend."Block Payment Tolerance"
  - Incoming path 2: IF ("Posting Group" = '') = False
    - Unresolved incoming values: Vend."Block Payment Tolerance"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: AllObjects.txt:2748740
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = True
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Vend."Block Payment Tolerance") = True
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Recurring Method" = 0
- Source: AllObjects.txt:2748748
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsNotPayment("Document Type")
- Source: AllObjects.txt:2748749
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldLedgEntryInserted
- Source: AllObjects.txt:2748767
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True
    - DtldLedgEntryInserted := PostDtldVendLedgEntries(GenJnlLine,TempDtldCVLedgEntryBuf,VendPostingGr,TRUE) (source line 2748765)
      - Upstream GenJnlLine has no tracked assignment on this path
      - Upstream TempDtldCVLedgEntryBuf has no tracked assignment on this path
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True
    - DtldLedgEntryInserted := PostDtldVendLedgEntries(GenJnlLine,TempDtldCVLedgEntryBuf,VendPostingGr,TRUE) (source line 2748765)
      - Upstream GenJnlLine has no tracked assignment on this path
      - Upstream TempDtldCVLedgEntryBuf has no tracked assignment on this path
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True
    - DtldLedgEntryInserted := PostDtldVendLedgEntries(GenJnlLine,TempDtldCVLedgEntryBuf,VendPostingGr,TRUE) (source line 2748765)
      - Upstream GenJnlLine has no tracked assignment on this path
      - Upstream TempDtldCVLedgEntryBuf has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTempGLEntryBufEmpty
- Source: AllObjects.txt:2748768
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True -> IF (DtldLedgEntryInserted) = True
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True -> IF (DtldLedgEntryInserted) = True
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True -> IF (DtldLedgEntryInserted) = True
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PrepareTempCustLedgEntry

IF condition: GenJnlLine."Applies-to Doc. No." <> ''
- Source: AllObjects.txt:2750355
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to Doc. No. [Field 36, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldCustLedgEntry."Posting Date" > ApplyingDate
- Source: AllObjects.txt:2750366
- Table field references:
  - OldCustLedgEntry -> Table 21 (Cust. Ledger Entry).Posting Date [Field 4, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = True
    - Unresolved incoming values: OldCustLedgEntry."Posting Date", ApplyingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")
- Source: AllObjects.txt:2750381
- Table field references:
  - Cust -> Table 18 (Customer).Application Method [Field 80, Option]
- Option member: Application Method::Apply to Oldest - unverified; allowed values: Manual, Apply to Oldes
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = False
    - Unresolved incoming values: Cust."Application Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust."Application Method" = Cust."Application Method"::"Apply to Oldest"
- Source: AllObjects.txt:2750384
- Table field references:
  - Cust -> Table 18 (Customer).Application Method [Field 80, Option]
- Option member: Application Method::Apply to Oldest - unverified; allowed values: Manual, Apply to Oldes
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = True
    - Unresolved incoming values: Cust."Application Method"
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = False
    - Unresolved incoming values: Cust."Application Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None
- Source: AllObjects.txt:2750389
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Appln. between Currencies [Field 25, Option]
- Option member: Appln. between Currencies::None - resolved; allowed values: None, EMU, All
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = True -> IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") = True
    - Unresolved incoming values: SalesSetup."Appln. between Currencies"
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = False -> IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") = True
    - Unresolved incoming values: SalesSetup."Appln. between Currencies"
  - Incoming path 3: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = True -> IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") = False
    - Unresolved incoming values: SalesSetup."Appln. between Currencies"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldCustLedgEntry.FINDSET(FALSE,FALSE)
- Source: AllObjects.txt:2750391
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = True -> IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") = True -> IF (SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None) = True
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = False -> IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") = True -> IF (SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None) = True
  - Incoming path 3: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = True -> IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") = False -> IF (SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempOldCustLedgEntry.FIND('-')
- Source: AllObjects.txt:2750405
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (OldCustLedgEntry."Posting Date" > ApplyingDate) = True
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (OldCustLedgEntry."Posting Date" > ApplyingDate) = False
  - Incoming path 3: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = True -> IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") = True -> IF (SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None) = True -> IF (OldCustLedgEntry.FINDSET(FALSE,FALSE)) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PaymentToleranceMgt.CheckCalcPmtDiscCVCust(NewCVLedgEntryBuf,TempOldCustLedgEntry,0,FALSE,FALSE)
- Source: AllObjects.txt:2750413
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (OldCustLedgEntry."Posting Date" > ApplyingDate) = True -> IF (TempOldCustLedgEntry.FIND('-')) = True
    - Unresolved incoming values: NewCVLedgEntryBuf, TempOldCustLedgEntry
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (OldCustLedgEntry."Posting Date" > ApplyingDate) = False -> IF (TempOldCustLedgEntry.FIND('-')) = True
    - Unresolved incoming values: NewCVLedgEntryBuf, TempOldCustLedgEntry
  - Incoming path 3: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = True -> IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") = True -> IF (SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None) = True -> IF (OldCustLedgEntry.FINDSET(FALSE,FALSE)) = True -> IF (TempOldCustLedgEntry.FIND('-')) = True
    - Unresolved incoming values: NewCVLedgEntryBuf, TempOldCustLedgEntry
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PrepareTempVendLedgEntry

IF condition: GenJnlLine."Applies-to Doc. No." <> ''
- Source: AllObjects.txt:2750867
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to Doc. No. [Field 36, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldVendLedgEntry."Posting Date" > ApplyingDate
- Source: AllObjects.txt:2750877
- Table field references:
  - OldVendLedgEntry -> Table 25 (Vendor Ledger Entry).Posting Date [Field 4, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = True
    - Unresolved incoming values: OldVendLedgEntry."Posting Date", ApplyingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")
- Source: AllObjects.txt:2750892
- Table field references:
  - Vend -> Table 23 (Vendor).Application Method [Field 80, Option]
- Option member: Application Method::Apply to Oldest - unverified; allowed values: Manual, Apply to Oldes
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = False
    - Unresolved incoming values: Vend."Application Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend."Application Method" = Vend."Application Method"::"Apply to Oldest"
- Source: AllObjects.txt:2750895
- Table field references:
  - Vend -> Table 23 (Vendor).Application Method [Field 80, Option]
- Option member: Application Method::Apply to Oldest - unverified; allowed values: Manual, Apply to Oldes
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = True
    - Unresolved incoming values: Vend."Application Method"
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = False
    - Unresolved incoming values: Vend."Application Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None
- Source: AllObjects.txt:2750900
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Appln. between Currencies [Field 21, Option]
- Option member: Appln. between Currencies::None - resolved; allowed values: None, EMU, All
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = True -> IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") = True
    - Unresolved incoming values: PurchSetup."Appln. between Currencies"
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = False -> IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") = True
    - Unresolved incoming values: PurchSetup."Appln. between Currencies"
  - Incoming path 3: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = True -> IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") = False
    - Unresolved incoming values: PurchSetup."Appln. between Currencies"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldVendLedgEntry.FINDSET(FALSE,FALSE)
- Source: AllObjects.txt:2750902
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = True -> IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") = True -> IF (PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None) = True
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = False -> IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") = True -> IF (PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None) = True
  - Incoming path 3: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = True -> IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") = False -> IF (PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempOldVendLedgEntry.FIND('-')
- Source: AllObjects.txt:2750916
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (OldVendLedgEntry."Posting Date" > ApplyingDate) = True
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (OldVendLedgEntry."Posting Date" > ApplyingDate) = False
  - Incoming path 3: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = True -> IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") = True -> IF (PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None) = True -> IF (OldVendLedgEntry.FINDSET(FALSE,FALSE)) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PaymentToleranceMgt.CheckCalcPmtDiscCVVend(NewCVLedgEntryBuf,TempOldVendLedgEntry,0,FALSE,FALSE)
- Source: AllObjects.txt:2750924
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (OldVendLedgEntry."Posting Date" > ApplyingDate) = True -> IF (TempOldVendLedgEntry.FIND('-')) = True
    - Unresolved incoming values: NewCVLedgEntryBuf, TempOldVendLedgEntry
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (OldVendLedgEntry."Posting Date" > ApplyingDate) = False -> IF (TempOldVendLedgEntry.FIND('-')) = True
    - Unresolved incoming values: NewCVLedgEntryBuf, TempOldVendLedgEntry
  - Incoming path 3: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = True -> IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") = True -> IF (PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None) = True -> IF (OldVendLedgEntry.FINDSET(FALSE,FALSE)) = True -> IF (TempOldVendLedgEntry.FIND('-')) = True
    - Unresolved incoming values: NewCVLedgEntryBuf, TempOldVendLedgEntry
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.ProcessTempVATEntry

IF condition: NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Discount (VAT Excl.)",                DtldCVLedgEntryBuf."Entry Type"::"Payment Tolerance (VAT Excl.)",                DtldCVLedgEntryBuf."Ent…
- Source: AllObjects.txt:2751990
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Entry Type [Field 3, Option]
- Option member: Entry Type::Payment Discount (VAT Excl.) - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Option member: Entry Type::Payment Tolerance (VAT Excl.) - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Option member: Entry Type::Payment Discount Tolerance (VAT Excl.) - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCVLedgEntryBuf."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATEntry.FINDSET
- Source: AllObjects.txt:2752003
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True
    - Unresolved incoming values: TempVATEntry.FINDSET
  - Incoming path 2: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = False
    - Unresolved incoming values: TempVATEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i > 0
- Source: AllObjects.txt:2752017
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = True
    - i := 0 (source line 2752015)
  - Incoming path 2: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = False -> IF (TempVATEntry.FINDSET) = True
    - i := 0 (source line 2752015)
  - Incoming path 3: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = False
    - i := 0 (source line 2752015)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i > 1
- Source: AllObjects.txt:2752019
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = True -> IF (i > 0) = True
    - i := 0 (source line 2752015)
  - Incoming path 2: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = False -> IF (TempVATEntry.FINDSET) = True -> IF (i > 0) = True
    - i := 0 (source line 2752015)
  - Incoming path 3: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = False -> IF (i > 0) = True
    - i := 0 (source line 2752015)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryNoBegin[i - 1] < TempVATEntry."Entry No."
- Source: AllObjects.txt:2752020
- Table field references:
  - TempVATEntry -> Table 254 (VAT Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = True -> IF (i > 0) = True -> IF (i > 1) = True
    - i := 0 (source line 2752015)
    - Unresolved incoming values: EntryNoBegin, TempVATEntry."Entry No."
  - Incoming path 2: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = False -> IF (TempVATEntry.FINDSET) = True -> IF (i > 0) = True -> IF (i > 1) = True
    - i := 0 (source line 2752015)
    - Unresolved incoming values: EntryNoBegin, TempVATEntry."Entry No."
  - Incoming path 3: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = False -> IF (i > 0) = True -> IF (i > 1) = True
    - i := 0 (source line 2752015)
    - Unresolved incoming values: EntryNoBegin, TempVATEntry."Entry No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DtldCVLedgEntryBuf."Entry Type"
- Source: AllObjects.txt:2752029
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Entry Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryNoBegin[3] > 0
- Source: AllObjects.txt:2752046
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = True -> IF (i > 0) = True -> IF (i > 1) = True -> IF (EntryNoBegin[i - 1] < TempVATEntry."Entry No.") = True -> CASE DtldCVLedgEntryBuf."Entry Type" IN (DtldCVLedgEntryBuf."Entry Type"::"Payment Tolerance (VAT Excl.)…
    - Unresolved incoming values: EntryNoBegin
  - Incoming path 2: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = True -> IF (i > 0) = True -> IF (i > 1) = True -> IF (EntryNoBegin[i - 1] < TempVATEntry."Entry No.") = True -> CASE DtldCVLedgEntryBuf."Entry Type" IN (DtldCVLedgEntryBuf."Entry Type"::"Payment Discount Tolerance (V…
    - Unresolved incoming values: EntryNoBegin
  - Incoming path 3: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = True -> IF (i > 0) = True -> IF (i > 1) = True -> IF (EntryNoBegin[i - 1] < TempVATEntry."Entry No.") = True -> CASE DtldCVLedgEntryBuf."Entry Type" unmatched
    - Unresolved incoming values: EntryNoBegin
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.StartPosting

IF condition: GlobalGLEntry.FINDLAST
- Source: AllObjects.txt:2749002
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GlobalGLEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GenJnlTemplate.GET("Journal Template Name")
- Source: AllObjects.txt:2749021
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalGLEntry.FINDLAST) = True
  - Incoming path 2: IF (GlobalGLEntry.FINDLAST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry.FINDLAST
- Source: AllObjects.txt:2749025
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalGLEntry.FINDLAST) = True -> IF (NOT GenJnlTemplate.GET("Journal Template Name")) = True
    - Unresolved incoming values: VATEntry.FINDLAST
  - Incoming path 2: IF (GlobalGLEntry.FINDLAST) = False -> IF (NOT GenJnlTemplate.GET("Journal Template Name")) = True
    - Unresolved incoming values: VATEntry.FINDLAST
  - Incoming path 3: IF (GlobalGLEntry.FINDLAST) = True -> IF (NOT GenJnlTemplate.GET("Journal Template Name")) = False
    - Unresolved incoming values: VATEntry.FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLReg.FINDLAST
- Source: AllObjects.txt:2749033
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalGLEntry.FINDLAST) = True -> IF (NOT GenJnlTemplate.GET("Journal Template Name")) = True -> IF (VATEntry.FINDLAST) = True
    - Unresolved incoming values: GLReg.FINDLAST
  - Incoming path 2: IF (GlobalGLEntry.FINDLAST) = False -> IF (NOT GenJnlTemplate.GET("Journal Template Name")) = True -> IF (VATEntry.FINDLAST) = True
    - Unresolved incoming values: GLReg.FINDLAST
  - Incoming path 3: IF (GlobalGLEntry.FINDLAST) = True -> IF (NOT GenJnlTemplate.GET("Journal Template Name")) = False -> IF (VATEntry.FINDLAST) = True
    - Unresolved incoming values: GLReg.FINDLAST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.SummarizeVAT

IF condition: SummarizeGLEntries
- Source: AllObjects.txt:2748542
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SummarizeGLEntries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGLEntryVAT.FINDSET
- Source: AllObjects.txt:2748543
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SummarizeGLEntries) = True
    - Unresolved incoming values: TempGLEntryVAT.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT InsertedTempVAT OR NOT SummarizeGLEntries
- Source: AllObjects.txt:2748555
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SummarizeGLEntries) = True -> IF (TempGLEntryVAT.FINDSET) = True
    - Unresolved incoming values: InsertedTempVAT, SummarizeGLEntries
  - Incoming path 2: IF (SummarizeGLEntries) = True -> IF (TempGLEntryVAT.FINDSET) = False
    - Unresolved incoming values: InsertedTempVAT, SummarizeGLEntries
  - Incoming path 3: IF (SummarizeGLEntries) = False
    - Unresolved incoming values: InsertedTempVAT, SummarizeGLEntries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.TotalVATAmountOnJnlLines

IF condition: FINDSET
- Source: AllObjects.txt:2752262
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.TransferCommentLine

IF condition: lRec_GenJnlLine_Comment.FINDSET
- Source: AllObjects.txt:2752741
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_GenJnlLine_Comment.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UnapplyCustLedgEntry

IF condition: GenJnlLine."Document Date" = 0D
- Source: AllObjects.txt:2751477
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document Date [Field 76, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Document Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextEntryNo = 0
- Source: AllObjects.txt:2751480
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False
    - Unresolved incoming values: NextEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCustLedgEntry."Transaction No." = 0
- Source: AllObjects.txt:2751501
- Table field references:
  - DtldCustLedgEntry -> Table 379 (Detailed Cust. Ledg. Entry).Transaction No. [Field 13, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = True
    - Unresolved incoming values: DtldCustLedgEntry."Transaction No."
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False -> IF (NextEntryNo = 0) = True
    - Unresolved incoming values: DtldCustLedgEntry."Transaction No."
  - Incoming path 3: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = False
    - Unresolved incoming values: DtldCustLedgEntry."Transaction No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCustLedgEntry."Transaction No." <> 0
- Source: AllObjects.txt:2751510
- Table field references:
  - DtldCustLedgEntry -> Table 379 (Detailed Cust. Ledg. Entry).Transaction No. [Field 13, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF (DtldCustLedgEntry."Transaction No." = 0) = True
    - Unresolved incoming values: DtldCustLedgEntry."Transaction No."
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False -> IF (NextEntryNo = 0) = True -> IF (DtldCustLedgEntry."Transaction No." = 0) = True
    - Unresolved incoming values: DtldCustLedgEntry."Transaction No."
  - Incoming path 3: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = False -> IF (DtldCustLedgEntry."Transaction No." = 0) = True
    - Unresolved incoming values: DtldCustLedgEntry."Transaction No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsVATAdjustment(DtldCustLedgEntry2."Entry Type")
- Source: AllObjects.txt:2751515
- Table field references:
  - DtldCustLedgEntry2 -> Table 379 (Detailed Cust. Ledg. Entry).Entry Type [Field 3, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True
    - Unresolved incoming values: DtldCustLedgEntry2."Entry Type"
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False -> IF (NextEntryNo = 0) = True -> IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True
    - Unresolved incoming values: DtldCustLedgEntry2."Entry Type"
  - Incoming path 3: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = False -> IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True
    - Unresolved incoming values: DtldCustLedgEntry2."Entry Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")
- Source: AllObjects.txt:2751544
- Table field references:
  - DtldCustLedgEntry2 -> Table 379 (Detailed Cust. Ledg. Entry).Transaction No. [Field 13, Integer]
  - DtldCustLedgEntry2 -> Table 379 (Detailed Cust. Ledg. Entry).Entry Type [Field 3, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldCustLedgEntry2."Entry Type")) = True
    - Unresolved incoming values: DtldCustLedgEntry2."Transaction No.", DtldCustLedgEntry2."Entry Type"
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False -> IF (NextEntryNo = 0) = True -> IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldCustLedgEntry2."Entry Type")) = True
    - Unresolved incoming values: DtldCustLedgEntry2."Transaction No.", DtldCustLedgEntry2."Entry Type"
  - Incoming path 3: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = False -> IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldCustLedgEntry2."Entry Type")) = True
    - Unresolved incoming values: DtldCustLedgEntry2."Transaction No.", DtldCustLedgEntry2."Entry Type"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATEntry2.FINDFIRST
- Source: AllObjects.txt:2751548
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldCustLedgEntry2."Entry Type")) = True -> IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) = True
    - Unresolved incoming values: TempVATEntry2.FINDFIRST
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False -> IF (NextEntryNo = 0) = True -> IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldCustLedgEntry2."Entry Type")) = True -> IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) = True
    - Unresolved incoming values: TempVATEntry2.FINDFIRST
  - Incoming path 3: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = False -> IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldCustLedgEntry2."Entry Type")) = True -> IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) = True
    - Unresolved incoming values: TempVATEntry2.FINDFIRST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATEntry2.FINDLAST
- Source: AllObjects.txt:2751550
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextEntryNo = 0) = True -> IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldCustLedgEntry2."Entry Type")) = True -> IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) = True -> IF (NOT TempVATEntry2.FINDFIRST) = True
    - Unresolved incoming values: TempVATEntry2.FINDLAST
  - Incoming path 2: IF (NextEntryNo = 0) = True -> IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldCustLedgEntry2."Entry Type")) = True -> IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) = True -> IF (NOT TempVATEntry2.FINDFIRST) = True
    - Unresolved incoming values: TempVATEntry2.FINDLAST
  - Incoming path 3: IF (NextEntryNo = 0) = False -> IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldCustLedgEntry2."Entry Type")) = True -> IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) = True -> IF (NOT TempVATEntry2.FINDFIRST) = True
    - Unresolved incoming values: TempVATEntry2.FINDLAST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry.FINDSET
- Source: AllObjects.txt:2751563
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldCustLedgEntry2."Entry Type")) = True -> IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) = True -> IF (NOT TempVATEntry2.FINDFIRST) = True -> IF (TempVATEntry2.FINDLAST) = True
    - Unresolved incoming values: VATEntry.FINDSET
  - Incoming path 2: IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldCustLedgEntry2."Entry Type")) = True -> IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) = True -> IF (NOT TempVATEntry2.FINDFIRST) = True -> IF (TempVATEntry2.FINDLAST) = True
    - Unresolved incoming values: VATEntry.FINDSET
  - Incoming path 3: IF (DtldCustLedgEntry."Transaction No." = 0) = True -> IF (DtldCustLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldCustLedgEntry2."Entry Type")) = True -> IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) = True -> IF (NOT TempVATEntry2.FINDFIRST) = True -> IF (TempVATEntry2.FINDLAST) = True
    - Unresolved incoming values: VATEntry.FINDSET
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (DtldCVLedgEntryBuf."Entry Type" IN [                                                     DtldCVLedgEntryBuf."Entry Type"::"Initial Entry",                                                     DtldCVLedgEntryBuf."Entry Type"::Applicatio…
- Source: AllObjects.txt:2751580
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Entry Type [Field 3, Option]
- Option member: Entry Type::Initial Entry - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Option member: Entry Type::Application - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: DtldCVLedgEntryBuf."Entry Type"
  - Incoming path 2: CASE 
    - Unresolved incoming values: DtldCVLedgEntryBuf."Entry Type"
  - Incoming path 3: CASE 
    - Unresolved incoming values: DtldCVLedgEntryBuf."Entry Type"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTempGLEntryBufEmpty
- Source: AllObjects.txt:2751599
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN [                                                     DtldC…) = True -> CASE 
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - Incoming path 2: CASE  -> IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN [                                                     DtldC…) = True -> CASE 
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - Incoming path 3: CASE  -> IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN [                                                     DtldC…) = True -> CASE 
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UnapplyVendLedgEntry

IF condition: GenJnlLine."Document Date" = 0D
- Source: AllObjects.txt:2751624
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document Date [Field 76, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Document Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextEntryNo = 0
- Source: AllObjects.txt:2751627
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False
    - Unresolved incoming values: NextEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldVendLedgEntry."Transaction No." = 0
- Source: AllObjects.txt:2751648
- Table field references:
  - DtldVendLedgEntry -> Table 380 (Detailed Vendor Ledg. Entry).Transaction No. [Field 13, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = True
    - Unresolved incoming values: DtldVendLedgEntry."Transaction No."
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False -> IF (NextEntryNo = 0) = True
    - Unresolved incoming values: DtldVendLedgEntry."Transaction No."
  - Incoming path 3: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = False
    - Unresolved incoming values: DtldVendLedgEntry."Transaction No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldVendLedgEntry."Transaction No." <> 0
- Source: AllObjects.txt:2751657
- Table field references:
  - DtldVendLedgEntry -> Table 380 (Detailed Vendor Ledg. Entry).Transaction No. [Field 13, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF (DtldVendLedgEntry."Transaction No." = 0) = True
    - Unresolved incoming values: DtldVendLedgEntry."Transaction No."
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False -> IF (NextEntryNo = 0) = True -> IF (DtldVendLedgEntry."Transaction No." = 0) = True
    - Unresolved incoming values: DtldVendLedgEntry."Transaction No."
  - Incoming path 3: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = False -> IF (DtldVendLedgEntry."Transaction No." = 0) = True
    - Unresolved incoming values: DtldVendLedgEntry."Transaction No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsVATAdjustment(DtldVendLedgEntry2."Entry Type")
- Source: AllObjects.txt:2751662
- Table field references:
  - DtldVendLedgEntry2 -> Table 380 (Detailed Vendor Ledg. Entry).Entry Type [Field 3, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True
    - Unresolved incoming values: DtldVendLedgEntry2."Entry Type"
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False -> IF (NextEntryNo = 0) = True -> IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True
    - Unresolved incoming values: DtldVendLedgEntry2."Entry Type"
  - Incoming path 3: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = False -> IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True
    - Unresolved incoming values: DtldVendLedgEntry2."Entry Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")
- Source: AllObjects.txt:2751690
- Table field references:
  - DtldVendLedgEntry2 -> Table 380 (Detailed Vendor Ledg. Entry).Transaction No. [Field 13, Integer]
  - DtldVendLedgEntry2 -> Table 380 (Detailed Vendor Ledg. Entry).Entry Type [Field 3, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldVendLedgEntry2."Entry Type")) = True
    - Unresolved incoming values: DtldVendLedgEntry2."Transaction No.", DtldVendLedgEntry2."Entry Type"
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False -> IF (NextEntryNo = 0) = True -> IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldVendLedgEntry2."Entry Type")) = True
    - Unresolved incoming values: DtldVendLedgEntry2."Transaction No.", DtldVendLedgEntry2."Entry Type"
  - Incoming path 3: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = False -> IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldVendLedgEntry2."Entry Type")) = True
    - Unresolved incoming values: DtldVendLedgEntry2."Transaction No.", DtldVendLedgEntry2."Entry Type"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATEntry2.FINDFIRST
- Source: AllObjects.txt:2751694
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldVendLedgEntry2."Entry Type")) = True -> IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) = True
    - Unresolved incoming values: TempVATEntry2.FINDFIRST
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False -> IF (NextEntryNo = 0) = True -> IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldVendLedgEntry2."Entry Type")) = True -> IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) = True
    - Unresolved incoming values: TempVATEntry2.FINDFIRST
  - Incoming path 3: IF (GenJnlLine."Document Date" = 0D) = True -> IF (NextEntryNo = 0) = False -> IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldVendLedgEntry2."Entry Type")) = True -> IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) = True
    - Unresolved incoming values: TempVATEntry2.FINDFIRST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATEntry2.FINDLAST
- Source: AllObjects.txt:2751696
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextEntryNo = 0) = True -> IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldVendLedgEntry2."Entry Type")) = True -> IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) = True -> IF (NOT TempVATEntry2.FINDFIRST) = True
    - Unresolved incoming values: TempVATEntry2.FINDLAST
  - Incoming path 2: IF (NextEntryNo = 0) = True -> IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldVendLedgEntry2."Entry Type")) = True -> IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) = True -> IF (NOT TempVATEntry2.FINDFIRST) = True
    - Unresolved incoming values: TempVATEntry2.FINDLAST
  - Incoming path 3: IF (NextEntryNo = 0) = False -> IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldVendLedgEntry2."Entry Type")) = True -> IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) = True -> IF (NOT TempVATEntry2.FINDFIRST) = True
    - Unresolved incoming values: TempVATEntry2.FINDLAST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry.FINDSET
- Source: AllObjects.txt:2751709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldVendLedgEntry2."Entry Type")) = True -> IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) = True -> IF (NOT TempVATEntry2.FINDFIRST) = True -> IF (TempVATEntry2.FINDLAST) = True
    - Unresolved incoming values: VATEntry.FINDSET
  - Incoming path 2: IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldVendLedgEntry2."Entry Type")) = True -> IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) = True -> IF (NOT TempVATEntry2.FINDFIRST) = True -> IF (TempVATEntry2.FINDLAST) = True
    - Unresolved incoming values: VATEntry.FINDSET
  - Incoming path 3: IF (DtldVendLedgEntry."Transaction No." = 0) = True -> IF (DtldVendLedgEntry."Transaction No." <> 0) = True -> IF (IsVATAdjustment(DtldVendLedgEntry2."Entry Type")) = True -> IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) = True -> IF (NOT TempVATEntry2.FINDFIRST) = True -> IF (TempVATEntry2.FINDLAST) = True
    - Unresolved incoming values: VATEntry.FINDSET
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (DtldCVLedgEntryBuf."Entry Type" IN [                                                     DtldCVLedgEntryBuf."Entry Type"::"Initial Entry",                                                     DtldCVLedgEntryBuf."Entry Type"::Applicatio…
- Source: AllObjects.txt:2751726
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Entry Type [Field 3, Option]
- Option member: Entry Type::Initial Entry - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Option member: Entry Type::Application - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: DtldCVLedgEntryBuf."Entry Type"
  - Incoming path 2: CASE 
    - Unresolved incoming values: DtldCVLedgEntryBuf."Entry Type"
  - Incoming path 3: CASE 
    - Unresolved incoming values: DtldCVLedgEntryBuf."Entry Type"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTempGLEntryBufEmpty
- Source: AllObjects.txt:2751745
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN [                                                     DtldC…) = True -> CASE 
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - Incoming path 2: CASE  -> IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN [                                                     DtldC…) = True -> CASE 
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - Incoming path 3: CASE  -> IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN [                                                     DtldC…) = True -> CASE 
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UpdateCalcInterest

IF condition: CustLedgEntry.FINDSET
- Source: AllObjects.txt:2752117
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CustLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UpdateCheckAmounts

IF condition: PostingDate = NORMALDATE(PostingDate)
- Source: AllObjects.txt:2749332
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrencyCode <> ''
- Source: AllObjects.txt:2749344
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate = NORMALDATE(PostingDate)) = True
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 2: IF (PostingDate = NORMALDATE(PostingDate)) = False
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostingDate = NORMALDATE(PostingDate)
- Source: AllObjects.txt:2749345
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate = NORMALDATE(PostingDate)) = True -> IF (AddCurrencyCode <> '') = True
    - Unresolved incoming values: PostingDate
  - Incoming path 2: IF (PostingDate = NORMALDATE(PostingDate)) = False -> IF (AddCurrencyCode <> '') = True
    - Unresolved incoming values: PostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UpdateCustLedgEntry

IF condition: DtldCustLedgEntry."Entry Type" <> DtldCustLedgEntry."Entry Type"::Application
- Source: AllObjects.txt:2752058
- Table field references:
  - DtldCustLedgEntry -> Table 379 (Detailed Cust. Ledg. Entry).Entry Type [Field 3, Option]
- Option member: Entry Type::Application - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCustLedgEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CustLedgEntry.Open
- Source: AllObjects.txt:2752065
- Table field references:
  - CustLedgEntry -> Table 21 (Cust. Ledger Entry).Open [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DtldCustLedgEntry."Entry Type" <> DtldCustLedgEntry."Entry Type"::Application) = True
    - Unresolved incoming values: CustLedgEntry.Open
  - Incoming path 2: IF (DtldCustLedgEntry."Entry Type" <> DtldCustLedgEntry."Entry Type"::Application) = False
    - Unresolved incoming values: CustLedgEntry.Open
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UpdateDOPaymentTransactEntry

IF condition: CrCardTransactionEntryNo <> 0
- Source: AllObjects.txt:2752336
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CrCardTransactionEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Document Type"
- Source: AllObjects.txt:2752337
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UpdateGLEntryNo

IF condition: SavedEntryNo <> 0
- Source: AllObjects.txt:2752608
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SavedEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UpdateTotalAmounts

IF condition: FINDFIRST
- Source: AllObjects.txt:2752619
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UpdateVendLedgEntry

IF condition: DtldVendLedgEntry."Entry Type" <> DtldVendLedgEntry."Entry Type"::Application
- Source: AllObjects.txt:2752084
- Table field references:
  - DtldVendLedgEntry -> Table 380 (Detailed Vendor Ledg. Entry).Entry Type [Field 3, Option]
- Option member: Entry Type::Application - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldVendLedgEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VendLedgEntry.Open
- Source: AllObjects.txt:2752091
- Table field references:
  - VendLedgEntry -> Table 25 (Vendor Ledger Entry).Open [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DtldVendLedgEntry."Entry Type" <> DtldVendLedgEntry."Entry Type"::Application) = True
    - Unresolved incoming values: VendLedgEntry.Open
  - Incoming path 2: IF (DtldVendLedgEntry."Entry Type" <> DtldVendLedgEntry."Entry Type"::Application) = False
    - Unresolved incoming values: VendLedgEntry.Open
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.VendPostApplyVendLedgEntry

IF condition: NextEntryNo = 0
- Source: AllObjects.txt:2750819
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NextEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Group" = ''
- Source: AllObjects.txt:2750827
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextEntryNo = 0) = True
  - Incoming path 2: IF (NextEntryNo = 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldLedgEntryInserted
- Source: AllObjects.txt:2750852
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextEntryNo = 0) = True -> IF ("Posting Group" = '') = True
    - Unresolved incoming values: DtldLedgEntryInserted
  - Incoming path 2: IF (NextEntryNo = 0) = False -> IF ("Posting Group" = '') = True
    - Unresolved incoming values: DtldLedgEntryInserted
  - Incoming path 3: IF (NextEntryNo = 0) = True -> IF ("Posting Group" = '') = False
    - Unresolved incoming values: DtldLedgEntryInserted
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTempGLEntryBufEmpty
- Source: AllObjects.txt:2750853
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextEntryNo = 0) = True -> IF ("Posting Group" = '') = True -> IF (DtldLedgEntryInserted) = True
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - Incoming path 2: IF (NextEntryNo = 0) = False -> IF ("Posting Group" = '') = True -> IF (DtldLedgEntryInserted) = True
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - Incoming path 3: IF (NextEntryNo = 0) = True -> IF ("Posting Group" = '') = False -> IF (DtldLedgEntryInserted) = True
    - Unresolved incoming values: IsTempGLEntryBufEmpty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.VendUnrealizedVAT

IF condition: VATEntry2.FINDSET
- Source: AllObjects.txt:2751253
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VATEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,VATPostingSetup."Unrealized VAT Type"::"Last (Fully Paid)"]
- Source: AllObjects.txt:2751256
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).Unrealized VAT Type [Field 5, Option]
- Option member: Unrealized VAT Type::Last - resolved; allowed values: [, Percentage, First, Last, First (Fully Paid), Last (Fully Paid)]
- Option member: Unrealized VAT Type::Last (Fully Paid) - unverified; allowed values: [, Percentage, First, Last, First (Fully Paid), Last (Fully Paid)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True
    - Unresolved incoming values: VATPostingSetup."Unrealized VAT Type"
  - Incoming path 2: IF (VATEntry2.FINDSET) = False
    - Unresolved incoming values: VATPostingSetup."Unrealized VAT Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First,VATPostingSetup."Unrealized VAT Type"::"First (Fully Paid)"]
- Source: AllObjects.txt:2751260
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).Unrealized VAT Type [Field 5, Option]
- Option member: Unrealized VAT Type::First - resolved; allowed values: [, Percentage, First, Last, First (Fully Paid), Last (Fully Paid)]
- Option member: Unrealized VAT Type::First (Fully Paid) - resolved; allowed values: [, Percentage, First, Last, First (Fully Paid), Last (Fully Paid)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True
    - Unresolved incoming values: VATPostingSetup."Unrealized VAT Type"
  - Incoming path 2: IF (VATEntry2.FINDSET) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True
    - Unresolved incoming values: VATPostingSetup."Unrealized VAT Type"
  - Incoming path 3: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False
    - Unresolved incoming values: VATPostingSetup."Unrealized VAT Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry2.FINDSET
- Source: AllObjects.txt:2751265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True
    - Unresolved incoming values: VATEntry2.FINDSET
  - Incoming path 2: IF (VATEntry2.FINDSET) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True
    - Unresolved incoming values: VATEntry2.FINDSET
  - Incoming path 3: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True
    - Unresolved incoming values: VATEntry2.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastConnectionNo <> VATEntry2."Sales Tax Connection No."
- Source: AllObjects.txt:2751269
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Sales Tax Connection No. [Field 37, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True
    - LastConnectionNo := 0 (source line 2751266)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - Incoming path 2: IF (VATEntry2.FINDSET) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True
    - LastConnectionNo := 0 (source line 2751266)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - Incoming path 3: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True
    - LastConnectionNo := 0 (source line 2751266)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPart > 0
- Source: AllObjects.txt:2751282
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / VendLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               VendLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 2751274)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream VendLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - Incoming path 2: IF (VATEntry2.FINDSET) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / VendLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               VendLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 2751274)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream VendLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - Incoming path 3: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / VendLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               VendLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 2751274)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream VendLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATEntry2."VAT Calculation Type"
- Source: AllObjects.txt:2751283
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax"
- Source: AllObjects.txt:2751298
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Type [Field 7, Option]
  - VATEntry2 -> Table 254 (VAT Entry).Use Tax [Field 32, Boolean]
- Option member: Type::Purchase - resolved; allowed values: [, Purchase, Sale, Settlement]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = False -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = False -> IF (VATPart > 0) = True -> CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax")
    - Unresolved incoming values: VATEntry2.Type, VATEntry2."Use Tax"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPart = 1
- Source: AllObjects.txt:2751311
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (VATPart > 0) = True -> CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Normal VAT",               …
    - Unresolved incoming values: VATPart
  - Incoming path 2: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (VATPart > 0) = True -> CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Reverse Charge VAT")
    - Unresolved incoming values: VATPart
  - Incoming path 3: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (VATPart > 0) = True -> CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax") -> IF ((VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") = True
    - Unresolved incoming values: VATPart
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATEntry2."VAT Calculation Type" =                 VATEntry2."VAT Calculation Type"::"Reverse Charge VAT") OR                ((VATEntry2."VAT Calculation Type" =                  VATEntry2."VAT Calculation Type"::"Sales Tax") AND         …
- Source: AllObjects.txt:2751334
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
  - VATEntry2 -> Table 254 (VAT Entry).Type [Field 7, Option]
  - VATEntry2 -> Table 254 (VAT Entry).Use Tax [Field 32, Boolean]
- Option member: VAT Calculation Type::Reverse Charge VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Option member: VAT Calculation Type::Sales Tax - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Option member: Type::Purchase - resolved; allowed values: [, Purchase, Sale, Settlement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (VATPart > 0) = True -> CASE 
    - Unresolved incoming values: VATEntry2."VAT Calculation Type", VATEntry2.Type, VATEntry2."Use Tax"
  - Incoming path 2: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (VATPart > 0) = True -> CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax") -> CASE 
    - Unresolved incoming values: VATEntry2."VAT Calculation Type", VATEntry2.Type, VATEntry2."Use Tax"
  - Incoming path 3: CASE 
    - Unresolved incoming values: VATEntry2."VAT Calculation Type", VATEntry2.Type, VATEntry2."Use Tax"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmount

IF condition: (FromCurrencyCode = ToCurrencyCode) OR (Amount = 0)
- Source: AllObjects.txt:69951
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromCurrencyCode, ToCurrencyCode, Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToCurrencyCode <> ''
- Source: AllObjects.txt:69958
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromCurrencyCode = ToCurrencyCode) OR (Amount = 0)) = True
    - Unresolved incoming values: ToCurrencyCode
  - Incoming path 2: IF ((FromCurrencyCode = ToCurrencyCode) OR (Amount = 0)) = False
    - Unresolved incoming values: ToCurrencyCode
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

### Table 383.InsertDtldCVLedgEntry

IF condition: (DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (DtldCVLedgEntryBuf."Additional-Currency Amount" = 0) AND          (NOT InsertZeroAmout)
- Source: AllObjects.txt:78747
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Amount [Field 7, Decimal]
  - DtldCVLedgEntryBuf.Amount (LCY) Additional-Currency Amount: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCVLedgEntryBuf.Amount, DtldCVLedgEntryBuf."Amount (LCY)", DtldCVLedgEntryBuf."Additional-Currency Amount", InsertZeroAmout
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextDtldBufferEntryNo = 0
- Source: AllObjects.txt:78759
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = True
    - Unresolved incoming values: NextDtldBufferEntryNo
  - Incoming path 2: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = False
    - Unresolved incoming values: NextDtldBufferEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCVLedgEntryBuf.FINDLAST
- Source: AllObjects.txt:78761
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = True -> IF (NextDtldBufferEntryNo = 0) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDLAST
  - Incoming path 2: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = False -> IF (NextDtldBufferEntryNo = 0) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCVLedgEntryBuf.FINDFIRST
- Source: AllObjects.txt:78790
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = True -> IF (NextDtldBufferEntryNo = 0) = True -> IF (DtldCVLedgEntryBuf.FINDLAST) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDFIRST
  - Incoming path 2: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = False -> IF (NextDtldBufferEntryNo = 0) = True -> IF (DtldCVLedgEntryBuf.FINDLAST) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDFIRST
  - Incoming path 3: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = True -> IF (NextDtldBufferEntryNo = 0) = True -> IF (DtldCVLedgEntryBuf.FINDLAST) = False
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDFIRST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCVLedgEntryBuf."Entry Type" = DtldCVLedgEntryBuf."Entry Type"::"Initial Entry"
- Source: AllObjects.txt:78812
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Entry Type [Field 3, Option]
- Option member: Entry Type::Initial Entry - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = True -> IF (NextDtldBufferEntryNo = 0) = True -> IF (DtldCVLedgEntryBuf.FINDLAST) = True -> IF (DtldCVLedgEntryBuf.FINDFIRST) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf."Entry Type"
  - Incoming path 2: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = False -> IF (NextDtldBufferEntryNo = 0) = True -> IF (DtldCVLedgEntryBuf.FINDLAST) = True -> IF (DtldCVLedgEntryBuf.FINDFIRST) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf."Entry Type"
  - Incoming path 3: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = True -> IF (NextDtldBufferEntryNo = 0) = True -> IF (DtldCVLedgEntryBuf.FINDLAST) = False -> IF (DtldCVLedgEntryBuf.FINDFIRST) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf."Entry Type"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1108 — Cost Accounting Setup | READ | 1 | 0 |
| Table 112 — Sales Invoice Header | READ | 1 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 1 | 1 |
| Table 15 — G/L Account | READ | 3 | 0 |
| Table 17 — G/L Entry | READ | 1 | 0 |
| Table 18 — Customer | READ | 3 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 24 | 0 |
| Table 23 — Vendor | READ | 3 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 24 | 0 |
| Table 252 — General Posting Setup | READ | 6 | 0 |
| Table 254 — VAT Entry | READ | 54 | 0 |
| Table 270 — Bank Account | READ | 1 | 0 |
| Table 272 — Check Ledger Entry | READ | 11 | 0 |
| Table 277 — Bank Account Posting Group | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 2 | 0 |
| Table 320 — Tax Jurisdiction | READ | 8 | 0 |
| Table 325 — VAT Posting Setup | READ | 11 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 14 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | READ | 14 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | READ | 32 | 0 |
| Table 4 — Currency | READ | 6 | 0 |
| Table 413 — IC Partner | READ | 1 | 0 |
| Table 45 — G/L Register | READ | 1 | 0 |
| Table 50 — Accounting Period | READ | 3 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | READ | 12 | 1 |
| Table 80 — Gen. Journal Template | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 3 | 0 |
| Table 93 — Vendor Posting Group | READ | 3 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 15 — G/L Account | REF | 1 | 0 |
| Table 15 — G/L Account | RELATION | 1 | 0 |
| Table 18 — Customer | RELATION | 4 | 0 |
| Table 2000000120 — User | RELATION | 2 | 0 |
| Table 21 — Cust. Ledger Entry | RELATION | 1 | 0 |
| Table 23 — Vendor | RELATION | 2 | 0 |
| Table 230 — Source Code | RELATION | 2 | 0 |
| Table 231 — Reason Code | RELATION | 2 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 1 | 0 |
| Table 320 — Tax Jurisdiction | RELATION | 1 | 0 |
| Table 321 — Tax Group | RELATION | 1 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 2 | 0 |
| Table 349 — Dimension Value | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 5 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 1 | 0 |
| Table 1053 — Line Fee Note on Report Hist. | VAR | 1 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 1 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 1 |
| Table 15 — G/L Account | VAR | 3 | 0 |
| Table 17 — G/L Entry | VAR | 24 | 0 |
| Table 18 — Customer | VAR | 5 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 14 | 0 |
| Table 23 — Vendor | VAR | 5 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 14 | 0 |
| Table 252 — General Posting Setup | VAR | 2 | 0 |
| Table 253 — G/L Entry - VAT Entry Link | VAR | 2 | 0 |
| Table 254 — VAT Entry | VAR | 24 | 0 |
| Table 270 — Bank Account | VAR | 1 | 0 |
| Table 271 — Bank Account Ledger Entry | VAR | 3 | 0 |
| Table 272 — Check Ledger Entry | VAR | 3 | 0 |
| Table 277 — Bank Account Posting Group | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 2 | 0 |
| Table 320 — Tax Jurisdiction | VAR | 8 | 0 |
| Table 322 — Tax Detail | VAR | 2 | 0 |
| Table 325 — VAT Posting Setup | VAR | 13 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 3 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 11 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 11 | 0 |
| Table 382 — CV Ledger Entry Buffer | VAR | 53 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 37 | 0 |
| Table 4 — Currency | VAR | 12 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 45 — G/L Register | VAR | 4 | 0 |
| Table 49 — Invoice Post. Buffer | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | VAR | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | VAR | 1 | 1 |
| Table 5637 — FA G/L Posting Buffer | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 106 | 0 |
| Table 92 — Customer Posting Group | VAR | 7 | 0 |
| Table 93 — Vendor Posting Group | VAR | 7 | 0 |
| Table 98 — General Ledger Setup | VAR | 2 | 0 |
| Table 17 — G/L Entry | WRITE | 1 | 0 |
| Table 21 — Cust. Ledger Entry | WRITE | 4 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 4 | 0 |
| Table 254 — VAT Entry | WRITE | 5 | 0 |
| Table 271 — Bank Account Ledger Entry | WRITE | 1 | 0 |
| Table 272 — Check Ledger Entry | WRITE | 2 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | WRITE | 1 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | WRITE | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | WRITE | 4 | 0 |
| Table 45 — G/L Register | WRITE | 2 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | WRITE | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | WRITE | 1 | 1 |
| Table 5637 — FA G/L Posting Buffer | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 12.ApplyCustLedgEntry | CHANGED | Codeunit 12.CalcAmtLCYAdjustment | MODIFIED_STANDARD |
| Codeunit 12.ApplyCustLedgEntry | CHANGED | Codeunit 12.CalcCurrencyUnrealizedGainLoss | MODIFIED_STANDARD |
| Codeunit 12.ApplyCustLedgEntry | CHANGED | Codeunit 12.CustUnrealizedVAT | MODIFIED_STANDARD |
| Codeunit 12.ApplyCustLedgEntry | CHANGED | Codeunit 12.IsNotPayment | MODIFIED_STANDARD |
| Codeunit 12.ApplyCustLedgEntry | CHANGED | Codeunit 12.PostApply | MODIFIED_STANDARD |
| Codeunit 12.ApplyCustLedgEntry | CHANGED | Codeunit 12.PrepareTempCustLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.ApplyCustLedgEntry | CHANGED | Codeunit 12.UpdateCalcInterest | MODIFIED_STANDARD |
| Codeunit 12.ApplyCustLedgEntry | CHANGED | Codeunit 12.UpdateCalcInterest2 | MODIFIED_STANDARD |
| Codeunit 12.ApplyCustLedgEntry | CHANGED | Table 330.ExchangeAmount | MODIFIED_STANDARD |
| Codeunit 12.ApplyCustLedgEntry | CHANGED | Table 382.CopyFromCustLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.ApplyCustLedgEntry | CHANGED | Table 382.CopyToCustLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.CalcAmtLCYAdjustment | MODIFIED_STANDARD | Table 383.CopyFromCVLedgEntryBuf | STANDARD_UNCHANGED |
| Codeunit 12.CalcAmtLCYAdjustment | MODIFIED_STANDARD | Table 383.InitFromGenJnlLine | STANDARD_UNCHANGED |
| Codeunit 12.CalcAmtLCYAdjustment | MODIFIED_STANDARD | Table 383.InsertDtldCVLedgEntry | STANDARD_UNCHANGED |
| Codeunit 12.CalcPmtDiscIfAdjVAT | MODIFIED_STANDARD | Table 383.CopyFromCVLedgEntryBuf | STANDARD_UNCHANGED |
| Codeunit 12.CalcPmtDiscIfAdjVAT | MODIFIED_STANDARD | Table 383.InsertDtldCVLedgEntry | STANDARD_UNCHANGED |
| Codeunit 12.CreateGLEntry | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CreateGLEntryBalAcc | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CreateGLEntryForTotalAmounts | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CreateGLEntryFromVATEntry | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CreateGLEntryGainLoss | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CreateGLEntryVAT | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CreateGLEntryVATCollectAdj | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CustPostApplyCustLedgEntry | MODIFIED_STANDARD | Codeunit 12.ApplyCustLedgEntry | CHANGED |
| Codeunit 12.Fn_CalcAddCurrFactor | ADDED | Codeunit 12.CalcLCYToAddCurr | MODIFIED_STANDARD |
| Codeunit 12.GetApplnRoundPrecision | CHANGED | Codeunit 12.Code | MODIFIED_STANDARD |
| Codeunit 12.HandleAddCurrResidualGLEntry | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.InsertGLEntry | CHANGED | Codeunit 12.HandleAddCurrResidualGLEntry | MODIFIED_STANDARD |
| Codeunit 12.InsertGLEntry | CHANGED | Codeunit 12.TransferCommentLine | ADDED |
| Codeunit 12.InsertGLEntry | CHANGED | Codeunit 12.UpdateCheckAmounts | MODIFIED_STANDARD |
| Codeunit 12.InsertPmtDiscVATForGLEntry | MODIFIED_STANDARD | Table 383.CopyFromCVLedgEntryBuf | STANDARD_UNCHANGED |
| Codeunit 12.InsertPmtDiscVATForGLEntry | MODIFIED_STANDARD | Table 383.InsertDtldCVLedgEntry | STANDARD_UNCHANGED |
| Codeunit 12.InsertSummarizedVAT | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.InsertVAT | CHANGED | Codeunit 12.Code | MODIFIED_STANDARD |
| Codeunit 12.InsertVAT | CHANGED | Codeunit 12.CreateGLEntry | MODIFIED_STANDARD |
| Codeunit 12.InsertVAT | CHANGED | Codeunit 12.InitGLEntryVAT | MODIFIED_STANDARD |
| Codeunit 12.InsertVAT | CHANGED | Codeunit 12.IsNotPayment | MODIFIED_STANDARD |
| Codeunit 12.InsertVAT | CHANGED | Table 330.ExchangeRate | MODIFIED_STANDARD |
| Codeunit 12.PostApply | MODIFIED_STANDARD | Codeunit 12.GetApplnRoundPrecision | CHANGED |
| Codeunit 12.PostBankAcc | CHANGED | Codeunit 12.CreateGLEntryBalAcc | MODIFIED_STANDARD |
| Codeunit 12.PostBankAcc | CHANGED | Codeunit 12.InitCheckLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.CalcPmtDiscPossible | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.CalcPmtTolerancePossible | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.CheckSalesExtDocNo | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.IsNotPayment | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.IsTempGLEntryBufEmpty | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.PostDtldCustLedgEntries | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.UpdateDOPaymentTransactEntry | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Table 382.CopyFromCustLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Table 382.CopyToCustLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostDtldCustLedgEntries | MODIFIED_STANDARD | Codeunit 12.InsertDtldCustLedgEntry | CHANGED |
| Codeunit 12.PostFixedAsset | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.PostFixedAsset | MODIFIED_STANDARD | Codeunit 12.PostVAT | CHANGED |
| Codeunit 12.PostGLAcc | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.PostGLAcc | MODIFIED_STANDARD | Codeunit 12.PostVAT | CHANGED |
| Codeunit 12.PostGenJnlLine | MODIFIED_STANDARD | Codeunit 12.PostBankAcc | CHANGED |
| Codeunit 12.PostGenJnlLine | MODIFIED_STANDARD | Codeunit 12.PostCust | CHANGED |
| Codeunit 12.PostGenJnlLine | MODIFIED_STANDARD | Codeunit 12.PostVend | CHANGED |
| Codeunit 12.PostVAT | CHANGED | Codeunit 12.CalcLCYToAddCurr | MODIFIED_STANDARD |
| Codeunit 12.PostVAT | CHANGED | Codeunit 12.Fn_CalcAddCurrFactor | ADDED |
| Codeunit 12.PostVAT | CHANGED | Codeunit 12.InsertSummarizedVAT | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.ApplyVendLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.CalcPmtDiscPossible | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.CalcPmtTolerancePossible | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.CheckPurchExtDocNo | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.InitVendLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.IsNotPayment | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.IsTempGLEntryBufEmpty | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.PostDtldVendLedgEntries | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Table 382.CopyFromVendLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Table 382.CopyToVendLedgEntry | MODIFIED_STANDARD |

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

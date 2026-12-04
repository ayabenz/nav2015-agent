# NAV Business Process: Codeunit 12

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 12`
- Maximum call depth: `2`
- Procedures discovered: `280`
- CALL edges: `545`
- Procedures with condition analysis: `280`
- Table metadata loaded: `141`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 280 |
| Call edges | 545 |
| Tables referenced | 183 |
| Unresolved call targets | 0 |
| Table usage READ | 1265 |
| Table usage REF | 86 |
| Table usage RELATION | 412 |
| Table usage SOURCE | 5 |
| Table usage VAR | 1119 |
| Table usage WRITE | 162 |
| Source effect commit | 1 |
| Source effect error | 56 |
| Source effect exit | 273 |
| Source effect message | 1 |
| Source effect object_run | 1 |
| Source effect record_calculation | 12 |
| Source effect record_filter | 266 |
| Source effect record_lookup | 123 |
| Source effect record_validation | 58 |
| Source effect record_write | 69 |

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

### Codeunit 1001.PostGenJnlLine

- Depth: 1
- Call path: Codeunit 12.PostJob → Codeunit 1001.PostGenJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1001 | READ | 1 |
| Table 167 | READ | 1 |
| Table 242 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (GenJnlLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2834989` — `EXIT;`
- **exit** — IF (GenJnlLine."Job No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2834991` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2834992` — `SourceCodeSetup.GET;`
- **exit** — IF (GenJnlLine."Source Code" = SourceCodeSetup."Job G/L WIP") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2834994` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2834995` — `GenJnlLine.TESTFIELD("Job Task No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2834996` — `GenJnlLine.TESTFIELD("Job Quantity");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2834999` — `Job.GET(GenJnlLine."Job No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2835000` — `GenJnlLine.TESTFIELD("Job Currency Code",Job."Currency Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2835001` — `JT.GET(GenJnlLine."Job No.",GenJnlLine."Job Task No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2835002` — `JT.TESTFIELD("Job Task Type",JT."Job Task Type"::Posting);`

---

### Codeunit 11.CheckPurchDocNoIsNotUsed

- Depth: 1
- Call path: Codeunit 12.PostVend → Codeunit 11.CheckPurchDocNoIsNotUsed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 25 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747786` — `OldVendLedgEntry.SETRANGE("Document No.",DocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747787` — `OldVendLedgEntry.SETRANGE("Document Type",DocType);`
- **error** — IF (OldVendLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747789` — `ERROR(PurchDocAlreadyExistsErr,OldVendLedgEntry."Document Type",DocNo);`

---

### Codeunit 11.CheckSalesDocNoIsNotUsed

- Depth: 1
- Call path: Codeunit 12.PostCust → Codeunit 11.CheckSalesDocNoIsNotUsed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747776` — `OldCustLedgEntry.SETRANGE("Document No.",DocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747777` — `OldCustLedgEntry.SETRANGE("Document Type",DocType);`
- **error** — IF (OldCustLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747779` — `ERROR(SalesDocAlreadyExistsErr,OldCustLedgEntry."Document Type",DocNo);`

---

### Codeunit 11.RunCheck

- Depth: 1
- Call path: Codeunit 12.Code → Codeunit 11.RunCheck
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1108 | READ | 1 |
| Table 18 | READ | 2 |
| Table 23 | READ | 2 |
| Table 3 | READ | 1 |
| Table 410 | READ | 1 |
| Table 413 | READ | 6 |
| Table 50 | READ | 1 |
| Table 80 | READ | 1 |
| Table 13 | REF | 1 |
| Table 167 | REF | 1 |
| Table 5071 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747414-2747416` — `WITH GenJnlLine DO BEGIN
        IF EmptyLine THEN
          EXIT;`
- **record_lookup** — IF ("Posting Date" <> NORMALDATE("Posting Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747428` — `AccountingPeriod.GET(NORMALDATE("Posting Date") + 1);`
- **record_validation** — IF ("Posting Date" <> NORMALDATE("Posting Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747429` — `AccountingPeriod.TESTFIELD("New Fiscal Year",TRUE);`
- **record_validation** — IF ("Posting Date" <> NORMALDATE("Posting Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747430` — `AccountingPeriod.TESTFIELD("Date Locked",TRUE);`
- **error** — IF (("Account Type" IN
            ["Account Type"::Customer,
             "Account Type"::Vendor,
             "Account Type"::"Fixed Asset",
             "Account Type"::"IC Partner"]) AND
           ("Bal. Account Type" IN
            ["Bal. Account Type"::Customer,
             "Bal. Account Type"::Vendor,
             "Bal. Account Type"::"Fixed Asset",
             "Bal. Account Type"::"IC Partner"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747456-2747458` — `ERROR(
            Text002,
            FIELDCAPTION("Account Type"),FIELDCAPTION("Bal. Account Type"));`
- **error** — IF (("Recurring Method" IN
            ["Recurring Method"::"B  Balance","Recurring Method"::"RB Reversing Balance"]) AND
           ("Currency Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747482-2747484` — `ERROR(
            Text004,
            FIELDCAPTION("Currency Code"),FIELDCAPTION("Recurring Method"),"Recurring Method");`
- **error** — IF ("Account No." <> '') THEN → CASE ("Account Type") = "Account Type"::"G/L Account" → IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND
                   ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")) THEN → IF ("VAT Amount" + "VAT Base Amount" <> Amount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747498-2747500` — `ERROR(
                      Text005,FIELDCAPTION("VAT Amount"),FIELDCAPTION("VAT Base Amount"),
                      FIELDCAPTION(Amount));`
- **error** — IF ("Account No." <> '') THEN → CASE ("Account Type") = "Account Type"::"G/L Account" → IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND
                   ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")) THEN → IF ("Currency Code" <> '') THEN → IF ("VAT Amount (LCY)" + "VAT Base Amount (LCY)" <> "Amount (LCY)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747503-2747505` — `ERROR(
                        Text005,FIELDCAPTION("VAT Amount (LCY)"),
                        FIELDCAPTION("VAT Base Amount (LCY)"),FIELDCAPTION("Amount (LCY)"));`
- **error** — IF ("Account No." <> '') THEN → CASE ("Account Type") = "Account Type"::Customer,"Account Type"::Vendor → IF ((("Account Type" = "Account Type"::Customer) AND
                    ("Bal. Gen. Posting Type" = "Bal. Gen. Posting Type"::Purchase)) OR
                   (("Account Type" = "Account Type"::Vendor) AND
                    ("Bal. Gen. Posting Type" = "Bal. Gen. Posting Type"::Sale))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747521-2747525` — `ERROR(
                    STRSUBSTNO(
                      Text010,
                      FIELDCAPTION("Account Type"),"Account Type",
                      FIELDCAPTION("Bal. Gen. Posting Type"),"Bal. Gen. Posting Type"));`
- **record_lookup** — IF ("Account No." <> '') THEN → CASE ("Account Type") = "Account Type"::"IC Partner" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747562` — `ICPartner.GET("Account No.");`
- **error** — IF ("Bal. Account No." <> '') THEN → CASE ("Bal. Account Type") = "Bal. Account Type"::"G/L Account" → IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND
                   ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")) THEN → IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747582-2747584` — `ERROR(
                      Text006,FIELDCAPTION("Bal. VAT Amount"),FIELDCAPTION("Bal. VAT Base Amount"),
                      FIELDCAPTION(Amount));`
- **error** — IF ("Bal. Account No." <> '') THEN → CASE ("Bal. Account Type") = "Bal. Account Type"::"G/L Account" → IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND
                   ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")) THEN → IF ("Currency Code" <> '') THEN → IF ("Bal. VAT Amount (LCY)" + "Bal. VAT Base Amount (LCY)" <> -"Amount (LCY)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747587-2747589` — `ERROR(
                        Text006,FIELDCAPTION("Bal. VAT Amount (LCY)"),
                        FIELDCAPTION("Bal. VAT Base Amount (LCY)"),FIELDCAPTION("Amount (LCY)"));`
- **error** — IF ("Bal. Account No." <> '') THEN → CASE ("Bal. Account Type") = "Bal. Account Type"::Customer,"Bal. Account Type"::Vendor → IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND
                    ("Gen. Posting Type" = "Gen. Posting Type"::Purchase)) OR
                   (("Bal. Account Type" = "Bal. Account Type"::Vendor) AND
                    ("Gen. Posting Type" = "Gen. Posting Type"::Sale))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747605-2747609` — `ERROR(
                    STRSUBSTNO(
                      Text010,
                      FIELDCAPTION("Bal. Account Type"),"Bal. Account Type",
                      FIELDCAPTION("Gen. Posting Type"),"Gen. Posting Type"));`
- **record_lookup** — IF ("Bal. Account No." <> '') THEN → CASE ("Bal. Account Type") = "Bal. Account Type"::"IC Partner" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747656` — `ICPartner.GET("Bal. Account No.");`
- **record_validation** — IF ("IC Partner G/L Acc. No." <> '') THEN → IF (ICGLAcount.GET("IC Partner G/L Acc. No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747665` — `ICGLAcount.TESTFIELD(Blocked,FALSE);`
- **object_run** — IF (("Account Type" = "Account Type"::"Fixed Asset") OR
           ("Bal. Account Type" = "Bal. Account Type"::"Fixed Asset")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747694` — `CODEUNIT.RUN(CODEUNIT::"FA Jnl.-Check Line",GenJnlLine);`
- **exit** — IF (OverrideDimErr) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747704` — `EXIT;`
- **error** — IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747707-2747710` — `ERROR(
            Text011,
            TABLECAPTION,"Journal Template Name","Journal Batch Name","Line No.",
            DimMgt.GetDimCombErr);`
- **error** — IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) THEN → IF ("Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747724-2747727` — `ERROR(
              Text012,
              TABLECAPTION,"Journal Template Name","Journal Batch Name","Line No.",
              DimMgt.GetDimValuePostingErr)`
- **error** — IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) THEN → IF ("Line No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747729` — `ERROR(DimMgt.GetDimValuePostingErr);`

---

### Codeunit 11.SetOverDimErr

- Depth: 1
- Call path: Codeunit 12.Code → Codeunit 11.SetOverDimErr
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 1105.GetGLEntries

- Depth: 1
- Call path: Codeunit 12.FinishPosting → Codeunit 1105.GetGLEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1105 | READ | 3 |
| Table 17 | READ | 5 |
| Table 242 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2841982` — `SourceCodeSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2841983` — `SourceCodeSetup.TESTFIELD("G/L Entry to CA");`
- **exit** — IF (NOT BatchRun) THEN → IF (NOT CostAccSetup."Auto Transfer from G/L") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2841987` — `EXIT;`
- **record_write** — IF (NOT BatchRun) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2841988` — `TempCostJnlLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2841993` — `CostRegister.SETCURRENTKEY(Source);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2841994` — `CostRegister.SETRANGE(Source,CostRegister.Source::"Transfer from G/L");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842003` — `GLEntry.SETRANGE("Entry No.",FirstGLEntryNo,LastGLEntryNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842004` — `GLEntry.SETFILTER("Posting Date",'%1..',CostAccSetup."Starting Date for G/L Transfer");`
- **record_filter** — IF (NOT SkipGLEntry(GLEntry)) THEN → CASE (TRUE) = GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),
              GetCostObjectCode(GLEntry."Dimension Set ID",CostObjectCode) → IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842034` — `TempCostJnlLine.RESET;`
- **record_filter** — IF (NOT SkipGLEntry(GLEntry)) THEN → CASE (TRUE) = GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),
              GetCostObjectCode(GLEntry."Dimension Set ID",CostObjectCode) → IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842035` — `TempCostJnlLine.SETRANGE("Cost Type No.",CostType."No.");`
- **record_filter** — IF (NOT SkipGLEntry(GLEntry)) THEN → CASE (TRUE) = GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),
              GetCostObjectCode(GLEntry."Dimension Set ID",CostObjectCode) → IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) THEN → IF (CostCenterCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842037` — `TempCostJnlLine.SETRANGE("Cost Center Code",CostCenterCode)`
- **record_filter** — IF (NOT SkipGLEntry(GLEntry)) THEN → CASE (TRUE) = GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),
              GetCostObjectCode(GLEntry."Dimension Set ID",CostObjectCode) → IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) THEN → IF (CostCenterCode <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842039` — `TempCostJnlLine.SETRANGE("Cost Object Code",CostObjectCode);`
- **record_filter** — IF (NOT SkipGLEntry(GLEntry)) THEN → CASE (TRUE) = GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),
              GetCostObjectCode(GLEntry."Dimension Set ID",CostObjectCode) → IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842040` — `TempCostJnlLine.SETRANGE("Posting Date",PostingDate);`
- **error** — IF (NoOfJnlLines = 0) THEN → IF (BatchRun) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842060` — `ERROR(Text005);`
- **exit** — IF (NoOfJnlLines = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842062` — `EXIT;`

---

### Codeunit 225.CheckAgainstApplnCurrency

- Depth: 1
- Call path: Codeunit 12.PrepareTempCustLedgEntry → Codeunit 225.CheckAgainstApplnCurrency
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 312 | READ | 1 |
| Table 4 | READ | 4 |
| Table 98 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (ApplnCurrencyCode = CompareCurrencyCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783283` — `EXIT(TRUE);`
- **record_lookup** — CASE (AccType) = AccType::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783288` — `SalesSetup.GET;`
- **error** — CASE (AccType) = AccType::Customer → CASE (CurrencyAppln) = CurrencyAppln::No → IF (ApplnCurrencyCode <> CompareCurrencyCode) THEN → IF (Message) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783295` — `ERROR(Text006)`
- **exit** — CASE (AccType) = AccType::Customer → CASE (CurrencyAppln) = CurrencyAppln::No → IF (ApplnCurrencyCode <> CompareCurrencyCode) THEN → IF (Message) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783297` — `EXIT(FALSE);`
- **record_lookup** — CASE (AccType) = AccType::Customer → CASE (CurrencyAppln) = CurrencyAppln::EMU (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783301` — `GLSetup.GET;`
- **error** — CASE (AccType) = AccType::Customer → CASE (CurrencyAppln) = CurrencyAppln::EMU → IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") THEN → IF (Message) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783308` — `ERROR(Text007)`
- **exit** — CASE (AccType) = AccType::Customer → CASE (CurrencyAppln) = CurrencyAppln::EMU → IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") THEN → IF (Message) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783310` — `EXIT(FALSE);`
- **record_lookup** — CASE (AccType) = AccType::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783316` — `PurchSetup.GET;`
- **error** — CASE (AccType) = AccType::Vendor → CASE (CurrencyAppln) = CurrencyAppln::No → IF (ApplnCurrencyCode <> CompareCurrencyCode) THEN → IF (Message) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783323` — `ERROR(Text006)`
- **exit** — CASE (AccType) = AccType::Vendor → CASE (CurrencyAppln) = CurrencyAppln::No → IF (ApplnCurrencyCode <> CompareCurrencyCode) THEN → IF (Message) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783325` — `EXIT(FALSE);`
- **record_lookup** — CASE (AccType) = AccType::Vendor → CASE (CurrencyAppln) = CurrencyAppln::EMU (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783329` — `GLSetup.GET;`
- **error** — CASE (AccType) = AccType::Vendor → CASE (CurrencyAppln) = CurrencyAppln::EMU → IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") THEN → IF (Message) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783336` — `ERROR(Text007)`
- **exit** — CASE (AccType) = AccType::Vendor → CASE (CurrencyAppln) = CurrencyAppln::EMU → IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") THEN → IF (Message) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783338` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2783344` — `EXIT(TRUE);`

---

### Codeunit 398.CalculateTax

- Depth: 1
- Call path: Codeunit 12.InitVAT → Codeunit 398.CalculateTax
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 319 | READ | 4 |
| Table 322 | READ | 9 |

**Source-level effects by branch**

- **exit** — IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR
         ((Amount = 0) AND (Quantity = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797710` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797719` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797720` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797730` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797731` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797733` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797735` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797737` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797739` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797740` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797758` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797775-2797778` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`

---

### Codeunit 398.GetSalesTaxLine

- Depth: 1
- Call path: Codeunit 12.PostVAT → Codeunit 398.GetSalesTaxLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **error** — IF (NOT Initialised) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798110` — `ERROR(Text003);`
- **exit** — IF (FirstLine) THEN → IF (NOT TMPTaxDetail.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798115` — `EXIT(FALSE);`
- **exit** — IF (FirstLine) ELSE → IF (TMPTaxDetail.NEXT = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798122` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798141` — `EXIT(TRUE);`

---

### Codeunit 398.InitSalesTaxLines

- Depth: 1
- Call path: Codeunit 12.PostVAT → Codeunit 398.InitSalesTaxLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 319 | READ | 4 |
| Table 322 | READ | 9 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797996` — `TMPTaxDetail.DELETEALL;`
- **exit** — IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798001` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798003` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798004` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798014` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798015` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798017` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798019` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798021` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798023` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798024` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_write** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798048` — `TMPTaxDetail.INSERT;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798051` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **record_write** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798070` — `TMPTaxDetail.INSERT;`
- **record_write** — IF (TaxAreaLine.FIND('+')) THEN → IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) THEN → IF (TMPTaxDetail.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798081` — `TMPTaxDetail.MODIFY;`
- **error** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798086-2798089` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`
- **error** — IF (TaxAmount <> DesiredTaxAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798093-2798098` — `ERROR(
          Text001 +
          Text004,
          TaxAreaCode,GenJnlLine.FIELDCAPTION("Tax Area Code"),
          TaxGroupCode,GenJnlLine.FIELDCAPTION("Tax Group Code"),
          TaxAmount,DesiredTaxAmount);`

---

### Codeunit 398.ReverseCalculateTax

- Depth: 1
- Call path: Codeunit 12.InitVAT → Codeunit 398.ReverseCalculateTax
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 319 | READ | 4 |
| Table 322 | READ | 9 |

**Source-level effects by branch**

- **exit** — IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR
         ((Amount = 0) AND (Quantity = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797804` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797813` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797814` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797828` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797829` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797831` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797833` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797835` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797837` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797838` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797930` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797950-2797953` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`

---

### Codeunit 408.CheckDimValuePosting

- Depth: 1
- Call path: Codeunit 12.CheckDimValueForDisposal → Codeunit 408.CheckDimValuePosting
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 5 |
| Table 480 | READ | 7 |

**Source-level effects by branch**

- **exit** — IF (NOT CheckBlockedDimAndValues(DimSetID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799160` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799161` — `DefaultDim.SETFILTER("Value Posting",'<>%1',DefaultDim."Value Posting"::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799162` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799163` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799165-2799167` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799169-2799170` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799172-2799173` — `REPEAT
                DimSetEntry.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799193` — `EXIT(FALSE);`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799197` — `DimVal.SETRANGE(DimVal."Dimension Code",DefaultDim."Dimension Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799199` — `DimVal.SETFILTER(DimVal.Code,DefaultDim."Prohibit Dimension Value Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799201` — `DimVal.SETRANGE(DimVal.Code,DimSetEntry."Dimension Value Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN → IF (DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799206` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') THEN → IF (NOT DimSetEntry.FINDFIRST OR
                           (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799236` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') ELSE → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799253` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"No Code" → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799273` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799281` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799282` — `EXIT(TRUE);`

---

### Codeunit 408.GetDimValuePostingErr

- Depth: 1
- Call path: Codeunit 12.CheckDimValueForDisposal → Codeunit 408.GetDimValuePostingErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799885` — `EXIT(DimValuePostingErr);`

---

### Codeunit 408.TypeToTableID1

- Depth: 1
- Call path: Codeunit 12.CheckDimValueForDisposal → Codeunit 408.TypeToTableID1
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | REF | 1 |
| Table 18 | REF | 1 |
| Table 23 | REF | 1 |
| Table 270 | REF | 1 |
| Table 413 | REF | 1 |
| Table 5600 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (Type) = Type::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799535` — `EXIT(DATABASE::"G/L Account");`
- **exit** — CASE (Type) = Type::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799537` — `EXIT(DATABASE::Customer);`
- **exit** — CASE (Type) = Type::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799539` — `EXIT(DATABASE::Vendor);`
- **exit** — CASE (Type) = Type::"Bank Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799541` — `EXIT(DATABASE::"Bank Account");`
- **exit** — CASE (Type) = Type::"Fixed Asset" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799543` — `EXIT(DATABASE::"Fixed Asset");`
- **exit** — CASE (Type) = Type::"IC Partner" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799545` — `EXIT(DATABASE::"IC Partner");`

---

### Codeunit 408.UpdateGenJnlLineDim

- Depth: 1
- Call path: Codeunit 12.CreateGLEntriesForTotalAmounts → Codeunit 408.UpdateGenJnlLineDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.UpdateGenJnlLineDimFromCustLedgEntry

- Depth: 1
- Call path: Codeunit 12.PostDtldCustLedgEntries → Codeunit 408.UpdateGenJnlLineDimFromCustLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (DtldCustLedgEntry."Cust. Ledger Entry No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800679` — `CustLedgEntry.GET(DtldCustLedgEntry."Cust. Ledger Entry No.");`

---

### Codeunit 408.UpdateGenJnlLineDimFromVendLedgEntry

- Depth: 1
- Call path: Codeunit 12.PostDtldVendLedgEntries → Codeunit 408.UpdateGenJnlLineDimFromVendLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (DtldVendLedgEntry."Vendor Ledger Entry No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800689` — `VendLedgEntry.GET(DtldVendLedgEntry."Vendor Ledger Entry No.");`

---

### Codeunit 426.CalcMaxPmtTolerance

- Depth: 1
- Call path: Codeunit 12.CalcPmtTolerancePossible → Codeunit 426.CalcMaxPmtTolerance
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809348` — `GLSetup.GET;`
- **record_lookup** — IF (CurrencyCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809354` — `Currency.GET(CurrencyCode);`

---

### Codeunit 426.CalcRemainingPmtDisc

- Depth: 1
- Call path: Codeunit 12.PostApply → Codeunit 426.CalcRemainingPmtDisc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 426.CheckCalcPmtDisc

- Depth: 1
- Call path: Codeunit 12.CalcPmtDisc → Codeunit 426.CheckCalcPmtDisc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,
                                                 NewCVLedgEntryBuf."Document Type"::Payment]) AND
          (((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::"Credit Memo") AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date")) OR
           ((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::Invoice) AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date"))))) THEN → IF (CheckFilter) THEN → IF (CheckAmount) THEN → IF ((OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') OR
               (ABS(NewCVLedgEntryBuf."Remaining Amount") + ApplnRoundingPrecision >=
                ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809397` — `EXIT(TRUE);`
- **exit** — IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,
                                                 NewCVLedgEntryBuf."Document Type"::Payment]) AND
          (((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::"Credit Memo") AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date")) OR
           ((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::Invoice) AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date"))))) THEN → IF (CheckFilter) THEN → IF (CheckAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809399` — `EXIT(FALSE);`
- **exit** — IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,
                                                 NewCVLedgEntryBuf."Document Type"::Payment]) AND
          (((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::"Credit Memo") AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date")) OR
           ((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::Invoice) AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date"))))) THEN → IF (CheckFilter) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809402` — `EXIT(OldCVLedgEntryBuf2.GETFILTER(Positive) <> '');`
- **exit** — IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,
                                                 NewCVLedgEntryBuf."Document Type"::Payment]) AND
          (((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::"Credit Memo") AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date")) OR
           ((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::Invoice) AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date"))))) THEN → IF (CheckAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809405-2809406` — `EXIT((ABS(NewCVLedgEntryBuf."Remaining Amount") + ApplnRoundingPrecision >=
                ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible")));`
- **exit** — IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,
                                                 NewCVLedgEntryBuf."Document Type"::Payment]) AND
          (((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::"Credit Memo") AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date")) OR
           ((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::Invoice) AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date"))))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809408` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809410` — `EXIT(FALSE);`

---

### Codeunit 426.CheckCalcPmtDiscCVCust

- Depth: 1
- Call path: Codeunit 12.PrepareTempCustLedgEntry → Codeunit 426.CheckCalcPmtDiscCVCust
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809419-2809421` — `EXIT(
        CheckCalcPmtDisc(
          NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,CheckFilter,CheckAmount));`

---

### Codeunit 426.CheckCalcPmtDiscCVVend

- Depth: 1
- Call path: Codeunit 12.PrepareTempVendLedgEntry → Codeunit 426.CheckCalcPmtDiscCVVend
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809457-2809459` — `EXIT(
        CheckCalcPmtDisc(
          NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,CheckFilter,CheckAmount));`

---

### Codeunit 5607.AdjustGLEntry

- Depth: 1
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5607.AdjustGLEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5632.FindFirstGLAcc

- Depth: 1
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5632.FindFirstGLAcc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877505` — `EXIT(FAInsertLedgEntry.FindFirstGLAcc(FAGLPostBuf));`

---

### Codeunit 5632.GenJnlPostLine

- Depth: 1
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5632.GenJnlPostLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877124-2877126` — `WITH GenJnlLine DO BEGIN
        IF "Account No." = '' THEN
          EXIT;`

---

### Codeunit 5632.GetNextGLAcc

- Depth: 1
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5632.GetNextGLAcc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877510` — `EXIT(FAInsertLedgEntry.GetNextGLAcc(FAGLPostBuf));`

---

### Codeunit 5632.UpdateRegNo

- Depth: 1
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5632.UpdateRegNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5617 | READ | 1 |
| Table 5617 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (FAReg.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877574` — `FAReg.MODIFY;`

---

### Codeunit 825.CaptureGenJnlLine

- Depth: 1
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.CaptureGenJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 829 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825849` — `GenJnlLine.TESTFIELD("Credit Card No.");`
- **error** — IF (NOT IsValidBalancingAccountNo(GenJnlLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825851` — `ERROR(Text011,GenJnlLine."Bal. Account No.");`
- **exit** — IF (DOPaymentTransLogMgt.FindCapturedButNotFinishedEntr(
           GenJnlLine."Account No.",
           GenJnlLine."Applies-to Doc. No.",
           AmountToCapture,
           GenJnlLine."Currency Code",
           GenJnlLine."Credit Card No.",
           DOPaymentTransLogEntry)) THEN → IF (VerifDocAgainstAlreadPostdTran(
             GenJnlLine."Document Type",
             GenJnlLine."Currency Code",
             AmountToCapture,
             GenJnlLine."Credit Card No.",
             DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825869` — `EXIT(DOPaymentTransLogEntry."Entry No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825873` — `DOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825887` — `EXIT(CaptureTransLogEntryNo);`

---

### Codeunit 825.CheckGenJnlLine

- Depth: 1
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.CheckGenJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 825.RefundGenJnlLine

- Depth: 1
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.RefundGenJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 6 |
| Table 829 | READ | 6 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825956` — `GenJnlLine.TESTFIELD("Credit Card No.");`
- **error** — IF (NOT IsValidBalancingAccountNo(GenJnlLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825958` — `ERROR(Text011,GenJnlLine."Bal. Account No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825960` — `GenJnlLine.TESTFIELD(Amount);`
- **exit** — IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(
           RefundDOPaymentTransLogEntry."Document Type"::Refund,
           GenJnlLine."Document No.",
           RefundDOPaymentTransLogEntry)) THEN → IF (VerifDocAgainstAlreadPostdTran(
             GenJnlLine."Document Type",
             GenJnlLine."Currency Code",
             AmountToRefund,
             GenJnlLine."Credit Card No.",
             RefundDOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825975` — `EXIT(RefundDOPaymentTransLogEntry."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825977` — `CustLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825978` — `CustLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825979` — `CustLedgEntry.SETRANGE("Document No.",GenJnlLine."Applies-to Doc. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825980` — `CustLedgEntry.SETRANGE("Document Type",GenJnlLine."Applies-to Doc. Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825981` — `CustLedgEntry.SETRANGE("Customer No.",GenJnlLine."Account No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825982` — `CustLedgEntry.SETRANGE(Open,TRUE);`
- **exit** — IF (NOT CustLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825984` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825986` — `CaptureDOPaymentTransLogEntry.SETCURRENTKEY("Cust. Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825987` — `CaptureDOPaymentTransLogEntry.SETRANGE("Cust. Ledger Entry No.",CustLedgEntry."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825988` — `CaptureDOPaymentTransLogEntry.SETRANGE("Transaction Type",CaptureDOPaymentTransLogEntry."Transaction Type"::Capture);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825989` — `CaptureDOPaymentTransLogEntry.SETRANGE("Transaction Result",CaptureDOPaymentTransLogEntry."Transaction Result"::Success);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825990-2825994` — `CaptureDOPaymentTransLogEntry.SETFILTER(
        "Transaction Status",
        '%1|%2',
        CaptureDOPaymentTransLogEntry."Transaction Status"::" ",
        CaptureDOPaymentTransLogEntry."Transaction Status"::Refunded);`
- **error** — IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") THEN → IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825998` — `ERROR(Text005,GenJnlLine.FIELDCAPTION("Applies-to Doc. No."),GenJnlLine.TABLECAPTION,GenJnlLine."Line No.");`
- **record_validation** — IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") THEN → IF (FindCurrencyCode(GenJnlLine."Currency Code") <> CaptureDOPaymentTransLogEntry."Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826001` — `GenJnlLine.TESTFIELD("Currency Code",RefundDOPaymentTransLogEntry."Currency Code");`
- **error** — IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") THEN → IF (AmountToRefund > RemainingCapturedAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826005` — `ERROR(Text010,RemainingCapturedAmount,CaptureDOPaymentTransLogEntry."Transaction Type");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826027` — `EXIT(RefundTransLogEntryNo);`

---

### Codeunit 825.UpdateTransactEntryAfterPost

- Depth: 1
- Call path: Codeunit 12.UpdateDOPaymentTransactEntry → Codeunit 825.UpdateTransactEntryAfterPost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 1 |
| Table 829 | READ | 1 |
| Table 829 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826142` — `DOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826143` — `CustLedgEntry.GET(RelatedCustLedgerEntryNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826154` — `DOPaymentTransLogEntry.MODIFY;`

---

### Table 1053.Save

- Depth: 1
- Call path: Codeunit 12.PostCust → Table 1053.Save
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 292 | READ | 1 |
| Table 293 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT Customer.GET(CustLedgerEntry."Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:104406` — `EXIT;`
- **exit** — IF (NOT ReminderTerms.GET(Customer."Reminder Terms Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:104409` — `EXIT;`
- **exit** — IF (NOT ReminderTerms."Post Add. Fee per Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:104412` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:104414` — `ReminderLevel.SETRANGE("Reminder Terms Code",ReminderTerms.Code);`

---

### Table 17.CopyFromGenJnlLine

- Depth: 1
- Call path: Codeunit 12.HandleAddCurrResidualGLEntry → Table 17.CopyFromGenJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 17.CopyPostingGroupsFromDtldCVBuf

- Depth: 1
- Call path: Codeunit 12.CreateGLEntryVAT → Table 17.CopyPostingGroupsFromDtldCVBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 17.CopyPostingGroupsFromGenJnlLine

- Depth: 1
- Call path: Codeunit 12.InitVAT → Table 17.CopyPostingGroupsFromGenJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 17.CopyPostingGroupsFromGLEntry

- Depth: 1
- Call path: Codeunit 12.PostFixedAsset → Table 17.CopyPostingGroupsFromGLEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 17.CopyPostingGroupsFromVATEntry

- Depth: 1
- Call path: Codeunit 12.CreateGLEntryFromVATEntry → Table 17.CopyPostingGroupsFromVATEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 18.CheckBlockedCustOnJnls

- Depth: 1
- Call path: Codeunit 12.CustPostApplyCustLedgEntry → Table 18.CheckBlockedCustOnJnls
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 21.CopyFromGenJnlLine

- Depth: 1
- Call path: Codeunit 12.InitCustLedgEntry → Table 21.CopyFromGenJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 21.GetOriginalCurrencyFactor

- Depth: 1
- Call path: Codeunit 12.CustUnrealizedVAT → Table 21.GetOriginalCurrencyFactor
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Original Currency Factor" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:5111` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:5112` — `EXIT("Original Currency Factor");`

---

### Table 23.CheckBlockedVendOnJnls

- Depth: 1
- Call path: Codeunit 12.PostVend → Table 23.CheckBlockedVendOnJnls
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 25.CopyFromGenJnlLine

- Depth: 1
- Call path: Codeunit 12.InitVendLedgEntry → Table 25.CopyFromGenJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 25.GetOriginalCurrencyFactor

- Depth: 1
- Call path: Codeunit 12.VendUnrealizedVAT → Table 25.GetOriginalCurrencyFactor
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Original Currency Factor" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:6886` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:6887` — `EXIT("Original Currency Factor");`

---

### Table 252.GetPurchPmtDiscountAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldVendLedgEntryAccNo → Table 252.GetPurchPmtDiscountAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Debit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:58687` — `EXIT("Purch. Pmt. Disc. Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:58690` — `EXIT("Purch. Pmt. Disc. Credit Acc.");`

---

### Table 252.GetPurchPmtToleranceAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldVendLedgEntryAccNo → Table 252.GetPurchPmtToleranceAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Debit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:58697` — `EXIT("Purch. Pmt. Tol. Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:58700` — `EXIT("Purch. Pmt. Tol. Credit Acc.");`

---

### Table 252.GetSalesPmtDiscountAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldCustLedgEntryAccNo → Table 252.GetSalesPmtDiscountAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Debit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:58667` — `EXIT("Sales Pmt. Disc. Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:58670` — `EXIT("Sales Pmt. Disc. Credit Acc.");`

---

### Table 252.GetSalesPmtToleranceAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldCustLedgEntryAccNo → Table 252.GetSalesPmtToleranceAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Debit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:58677` — `EXIT("Sales Pmt. Tol. Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:58680` — `EXIT("Sales Pmt. Tol. Credit Acc.");`

---

### Table 253.InsertLink

- Depth: 1
- Call path: Codeunit 12.InsertVAT → Table 253.InsertLink
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 253 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:58745` — `GLEntryVatEntryLink.INSERT;`

---

### Table 254.CopyFromGenJnlLine

- Depth: 1
- Call path: Codeunit 12.InsertVAT → Table 254.CopyFromGenJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 254.GetUnRealizedVATPart

- Depth: 1
- Call path: Codeunit 12.CustUnrealizedVAT → Table 254.GetUnRealizedVATPart
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Source-level effects by branch**

- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → IF ((UnrealizedVatType = UnrealizedVatType::" ") OR
           (("Remaining Unrealized Amount" = 0) AND
            ("Remaining Unrealized Base" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59056` — `EXIT(0);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → IF (ABS(Paid) = ABS(Full)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59059` — `EXIT(1);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::Percentage → IF (ABS(Full) = ABS(Paid) - ABS(SettledAmount)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59065` — `EXIT(1);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::Percentage (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59066` — `EXIT(ABS(SettledAmount) / (ABS(Full) - (ABS(Paid) - ABS(SettledAmount))));`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::First → IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59071` — `EXIT(1);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::First → IF (ABS(Paid) < ABS(TotalUnrealVATAmountFirst)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59073` — `EXIT(ABS(SettledAmount) / ABS(TotalUnrealVATAmountFirst));`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::First (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59074` — `EXIT(1);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::"First (Fully Paid)" → IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59079` — `EXIT(1);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::"First (Fully Paid)" → IF (ABS(Paid) < ABS(TotalUnrealVATAmountFirst)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59081` — `EXIT(0);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::"First (Fully Paid)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59082` — `EXIT(1);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::"Last (Fully Paid)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59085` — `EXIT(0);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::Last → IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59089` — `EXIT(0);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::Last → IF (ABS(Paid) > ABS(Full) - ABS(TotalUnrealVATAmountLast)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59091` — `EXIT((ABS(Paid) - (ABS(Full) - ABS(TotalUnrealVATAmountLast))) / ABS(TotalUnrealVATAmountLast));`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::Last (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59092` — `EXIT(0);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59096` — `EXIT(0);`

---

### Table 271.CopyFromGenJnlLine

- Depth: 1
- Call path: Codeunit 12.InitBankAccLedgEntry → Table 271.CopyFromGenJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 271.UpdateDebitCredit

- Depth: 1
- Call path: Codeunit 12.PostBankAcc → Table 271.UpdateDebitCredit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 272.CopyFromBankAccLedgEntry

- Depth: 1
- Call path: Codeunit 12.InitCheckLedgEntry → Table 272.CopyFromBankAccLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 320.GetPurchAccount

- Depth: 1
- Call path: Codeunit 12.InsertPmtDiscVATForGLEntry → Table 320.GetPurchAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Unrealized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69114` — `EXIT("Unreal. Tax Acc. (Purchases)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69117` — `EXIT("Tax Account (Purchases)");`

---

### Table 320.GetRevChargeAccount

- Depth: 1
- Call path: Codeunit 12.InsertPmtDiscVATForGLEntry → Table 320.GetRevChargeAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Unrealized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69124` — `EXIT("Unreal. Rev. Charge (Purch.)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69127` — `EXIT("Reverse Charge (Purchases)");`

---

### Table 320.GetSalesAccount

- Depth: 1
- Call path: Codeunit 12.CustUnrealizedVAT → Table 320.GetSalesAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Unrealized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69104` — `EXIT("Unreal. Tax Acc. (Sales)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69107` — `EXIT("Tax Account (Sales)");`

---

### Table 325.GetPurchAccount

- Depth: 1
- Call path: Codeunit 12.InsertPmtDiscVATForGLEntry → Table 325.GetPurchAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Unrealized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69534` — `EXIT("Purch. VAT Unreal. Account");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69537` — `EXIT("Purchase VAT Account");`

---

### Table 325.GetRevChargeAccount

- Depth: 1
- Call path: Codeunit 12.InsertPmtDiscVATForGLEntry → Table 325.GetRevChargeAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Unrealized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69544` — `EXIT("Reverse Chrg. VAT Unreal. Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69547` — `EXIT("Reverse Chrg. VAT Acc.");`

---

### Table 325.GetSalesAccount

- Depth: 1
- Call path: Codeunit 12.CustUnrealizedVAT → Table 325.GetSalesAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Unrealized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69524` — `EXIT("Sales VAT Unreal. Account");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69527` — `EXIT("Sales VAT Account");`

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

### Table 330.ExchangeAmtFCYToLCY

- Depth: 1
- Call path: Codeunit 12.InsertVAT → Table 330.ExchangeAmtFCYToLCY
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

### Table 330.ExchangeAmtLCYToFCYOnlyFactor

- Depth: 1
- Call path: Codeunit 12.ExchangeAmtLCYToFCY2 → Table 330.ExchangeAmtLCYToFCYOnlyFactor
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69932` — `EXIT(Amount);`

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

### Table 379.GetUnrealizedGainLossAmount

- Depth: 1
- Call path: Codeunit 12.CalcCurrencyUnrealizedGainLoss → Table 379.GetUnrealizedGainLossAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:77850` — `EXIT("Amount (LCY)");`

---

### Table 379.SetZeroTransNo

- Depth: 1
- Call path: Codeunit 12.CustPostApplyCustLedgEntry → Table 379.SetZeroTransNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 379 | READ | 4 |
| Table 379 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:77826` — `DtldCustLedgEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:77827` — `DtldCustLedgEntry.SETRANGE("Transaction No.",TransactionNo);`
- **record_write** — IF (DtldCustLedgEntry.FINDSET(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:77833` — `DtldCustLedgEntry.MODIFY;`

---

### Table 380.GetUnrealizedGainLossAmount

- Depth: 1
- Call path: Codeunit 12.CalcCurrencyUnrealizedGainLoss → Table 380.GetUnrealizedGainLossAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78044` — `EXIT("Amount (LCY)");`

---

### Table 380.SetZeroTransNo

- Depth: 1
- Call path: Codeunit 12.PostVend → Table 380.SetZeroTransNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 380 | READ | 4 |
| Table 380 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78020` — `DtldVendLedgEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78021` — `DtldVendLedgEntry.SETRANGE("Transaction No.",TransactionNo);`
- **record_write** — IF (DtldVendLedgEntry.FINDSET(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78027` — `DtldVendLedgEntry.MODIFY;`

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

### Table 382.RecalculateAmounts

- Depth: 1
- Call path: Codeunit 12.PostApply → Table 382.RecalculateAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (ToCurrencyCode = FromCurrencyCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:78594` — `EXIT;`

---

### Table 383.CopyFromCVLedgEntryBuf

- Depth: 1
- Call path: Codeunit 12.CalcAmtLCYAdjustment → Table 383.CopyFromCVLedgEntryBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 383.CopyPostingGroupsFromVATEntry

- Depth: 1
- Call path: Codeunit 12.CalcPmtDiscIfAdjVAT → Table 383.CopyPostingGroupsFromVATEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 383.InitDtldCVLedgEntryBuf

- Depth: 1
- Call path: Codeunit 12.CalcApplication → Table 383.InitDtldCVLedgEntryBuf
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

### Table 4.GetGainLossAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldCustLedgEntryAccNo → Table 4.GetGainLossAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Unrealized Loss" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:447` — `EXIT("Unrealized Losses Acc.");`
- **exit** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Unrealized Gain" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:452` — `EXIT("Unrealized Gains Acc.");`
- **exit** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Realized Loss" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:457` — `EXIT("Realized Losses Acc.");`
- **exit** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Realized Gain" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:462` — `EXIT("Realized Gains Acc.");`
- **error** — CASE (DtldCVLedgEntryBuf."Entry Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:465` — `ERROR(IncorrectEntryTypeErr,DtldCVLedgEntryBuf."Entry Type");`

---

### Table 4.InitRoundingPrecision

- Depth: 1
- Call path: Codeunit 12.InitAmounts → Table 4.InitRoundingPrecision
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

### Table 4.VATRoundingDirection

- Depth: 1
- Call path: Codeunit 12.CalcVATAmountFromVATEntry → Table 4.VATRoundingDirection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Nearest (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:415` — `EXIT('=');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Up (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:417` — `EXIT('>');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Down (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:419` — `EXIT('<');`

---

### Table 92.GetApplRoundingAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldCustLedgEntryAccNo → Table 92.GetApplRoundingAccount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Debit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38295` — `EXIT("Debit Curr. Appln. Rndg. Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38298` — `EXIT("Credit Curr. Appln. Rndg. Acc.");`

---

### Table 92.GetPmtDiscountAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldCustLedgEntryAccNo → Table 92.GetPmtDiscountAccount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Debit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38265` — `EXIT("Payment Disc. Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38268` — `EXIT("Payment Disc. Credit Acc.");`

---

### Table 92.GetPmtToleranceAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldCustLedgEntryAccNo → Table 92.GetPmtToleranceAccount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Debit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38275` — `EXIT("Payment Tolerance Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38278` — `EXIT("Payment Tolerance Credit Acc.");`

---

### Table 92.GetReceivablesAccount

- Depth: 1
- Call path: Codeunit 12.CustPostApplyCustLedgEntry → Table 92.GetReceivablesAccount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38258` — `EXIT("Receivables Account");`

---

### Table 92.GetRoundingAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldCustLedgEntryAccNo → Table 92.GetRoundingAccount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Debit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38285` — `EXIT("Debit Rounding Account");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38288` — `EXIT("Credit Rounding Account");`

---

### Table 93.GetApplRoundingAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldVendLedgEntryAccNo → Table 93.GetApplRoundingAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Debit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38438` — `EXIT("Debit Curr. Appln. Rndg. Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38441` — `EXIT("Credit Curr. Appln. Rndg. Acc.");`

---

### Table 93.GetPayablesAccount

- Depth: 1
- Call path: Codeunit 12.PostDtldVendLedgEntries → Table 93.GetPayablesAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38401` — `EXIT("Payables Account");`

---

### Table 93.GetPmtDiscountAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldVendLedgEntryAccNo → Table 93.GetPmtDiscountAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Debit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38408` — `EXIT("Payment Disc. Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38411` — `EXIT("Payment Disc. Credit Acc.");`

---

### Table 93.GetPmtToleranceAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldVendLedgEntryAccNo → Table 93.GetPmtToleranceAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Debit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38418` — `EXIT("Payment Tolerance Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38421` — `EXIT("Payment Tolerance Credit Acc.");`

---

### Table 93.GetRoundingAccount

- Depth: 1
- Call path: Codeunit 12.GetDtldVendLedgEntryAccNo → Table 93.GetRoundingAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Debit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38428` — `EXIT("Debit Rounding Account");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:38431` — `EXIT("Credit Rounding Account");`

---

### Codeunit 1004.FromGenJnlLineToJnlLine

- Depth: 2
- Call path: Codeunit 12.PostJob → Codeunit 1001.PostGenJnlLine → Codeunit 1004.FromGenJnlLineToJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1001 | READ | 1 |
| Table 167 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2836229` — `JobTask.GET(GenJnlLine."Job No.",GenJnlLine."Job Task No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2836247` — `Job.GET(JobJnlLine."Job No.");`

---

### Codeunit 1012.RunWithCheck

- Depth: 2
- Call path: Codeunit 12.PostJob → Codeunit 1001.PostGenJnlLine → Codeunit 1012.RunWithCheck
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2838058` — `EXIT(JobLedgEntryNo);`

---

### Codeunit 1012.SetGLEntryNo

- Depth: 2
- Call path: Codeunit 12.PostJob → Codeunit 1001.PostGenJnlLine → Codeunit 1012.SetGLEntryNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 11.CheckGenJnlLineDocType

- Depth: 2
- Call path: Codeunit 12.Code → Codeunit 11.RunCheck → Codeunit 11.CheckGenJnlLineDocType
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 11.DateNotAllowed

- Depth: 2
- Call path: Codeunit 12.Code → Codeunit 11.RunCheck → Codeunit 11.DateNotAllowed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) THEN → IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747745` — `GLSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747752` — `EXIT((PostingDate < AllowPostingFrom) OR (PostingDate > AllowPostingTo));`

---

### Codeunit 1100.CheckValidCCAndCOInGLEntry

- Depth: 2
- Call path: Codeunit 12.Code → Codeunit 11.RunCheck → Codeunit 1100.CheckValidCCAndCOInGLEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1108 | READ | 1 |
| Table 1112 | READ | 1 |
| Table 1113 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT CostAccSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2840722` — `EXIT;`
- **exit** — IF (NOT CostAccSetup."Check G/L Postings") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2840724` — `EXIT;`
- **error** — IF (CostCenterCode <> '') THEN → IF (NOT CostCenter.GET(CostCenterCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2840731` — `ERROR(Text013,CostCenter.TABLECAPTION,CostCenterCode);`
- **error** — IF (CostCenterCode <> '') THEN → IF (CostCenter.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2840733` — `ERROR(Text014,CostCenter.TABLECAPTION,CostCenterCode);`
- **error** — IF (CostCenterCode <> '') THEN → IF (NOT (CostCenter."Line Type" IN [CostCenter."Line Type"::"Cost Center",CostCenter."Line Type"::"Begin-Total"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2840735` — `ERROR(Text015,CostCenter.TABLECAPTION,CostCenterCode);`
- **error** — IF (CostObjectCode <> '') THEN → IF (NOT CostObject.GET(CostObjectCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2840740` — `ERROR(Text013,CostObject.TABLECAPTION,CostObjectCode);`
- **error** — IF (CostObjectCode <> '') THEN → IF (CostObject.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2840742` — `ERROR(Text014,CostObject.TABLECAPTION,CostObjectCode);`
- **error** — IF (CostObjectCode <> '') THEN → IF (NOT (CostObject."Line Type" IN [CostObject."Line Type"::"Cost Object",CostObject."Line Type"::"Begin-Total"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2840744` — `ERROR(Text015,CostObject.TABLECAPTION,CostObjectCode);`

---

### Codeunit 1105.GetCostAccSetup

- Depth: 2
- Call path: Codeunit 12.FinishPosting → Codeunit 1105.GetGLEntries → Codeunit 1105.GetCostAccSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1108 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GotCostAccSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842140` — `CostAccSetup.GET;`

---

### Codeunit 1105.GetCostCenterCode

- Depth: 2
- Call path: Codeunit 12.FinishPosting → Codeunit 1105.GetGLEntries → Codeunit 1105.GetCostCenterCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842185` — `EXIT(CostCenterCode <> '');`

---

### Codeunit 1105.GetCostObjectCode

- Depth: 2
- Call path: Codeunit 12.FinishPosting → Codeunit 1105.GetGLEntries → Codeunit 1105.GetCostObjectCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842191` — `EXIT(CostObjectCode <> '');`

---

### Codeunit 1105.InsertCostJournalLine

- Depth: 2
- Call path: Codeunit 12.FinishPosting → Codeunit 1105.GetGLEntries → Codeunit 1105.InsertCostJournalLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842072` — `SourceCodeSetup.GET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842091` — `TempCostJnlLine.INSERT;`

---

### Codeunit 1105.ModifyCostJournalLine

- Depth: 2
- Call path: Codeunit 12.FinishPosting → Codeunit 1105.GetGLEntries → Codeunit 1105.ModifyCostJournalLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842109` — `TempCostJnlLine.MODIFY;`

---

### Codeunit 1105.PostCostJournalLines

- Depth: 2
- Call path: Codeunit 12.FinishPosting → Codeunit 1105.GetGLEntries → Codeunit 1105.PostCostJournalLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842122` — `TempCostJnlLine.RESET;`
- **record_lookup** — IF (TempCostJnlLine.COUNT > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842125` — `JournalLineCount := 10000 * 100000 DIV TempCostJnlLine.COUNT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842126` — `TempCostJnlLine.SETCURRENTKEY("G/L Entry No.");`

---

### Codeunit 1105.SkipGLEntry

- Depth: 2
- Call path: Codeunit 12.FinishPosting → Codeunit 1105.GetGLEntries → Codeunit 1105.SkipGLEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842157` — `GLAcc.GET(GLEntry."G/L Account No.");`
- **exit** — CASE (TRUE) = GLEntry.Amount = 0,
        IsBalanceSheetAccount(GLAcc),
        NOT IsLinkedToCostType(GLAcc),
        NOT IsNormalDate(GLEntry."Posting Date") (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2842163` — `EXIT(TRUE);`

---

### Codeunit 408.CheckBlockedDimAndValues

- Depth: 2
- Call path: Codeunit 12.CheckDimValueForDisposal → Codeunit 408.CheckDimValuePosting → Codeunit 408.CheckBlockedDimAndValues
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (DimSetID = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799994` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799995` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799996` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800003` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800006` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimIDComb

- Depth: 2
- Call path: Codeunit 12.Code → Codeunit 11.RunCheck → Codeunit 408.CheckDimIDComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |
| Table 360 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799134` — `TempDimBuf1.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799135` — `TempDimBuf1.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799136` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799137` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799145` — `TempDimBuf1.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799148` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799149` — `EXIT(CheckDimComb);`

---

### Codeunit 408.GetDimCombErr

- Depth: 2
- Call path: Codeunit 12.Code → Codeunit 11.RunCheck → Codeunit 408.GetDimCombErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799425` — `EXIT(DimCombErr);`

---

### Codeunit 408.UpdateGlobalDimFromDimSetID

- Depth: 2
- Call path: Codeunit 12.CreateGLEntriesForTotalAmounts → Codeunit 408.UpdateGenJnlLineDim → Codeunit 408.UpdateGlobalDimFromDimSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 2 |

---

### Codeunit 5600.DeleteAllGLAcc

- Depth: 2
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5632.GenJnlPostLine → Codeunit 5600.DeleteAllGLAcc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5600.FindFirstGLAcc

- Depth: 2
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5632.FindFirstGLAcc → Codeunit 5600.FindFirstGLAcc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2871578` — `EXIT(FAInsertGLAcc.FindFirstGLAcc(FAGLPostBuf));`

---

### Codeunit 5600.GetNextGLAcc

- Depth: 2
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5632.GetNextGLAcc → Codeunit 5600.GetNextGLAcc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2871583` — `EXIT(FAInsertGLAcc.GetNextGLAcc(FAGLPostBuf));`

---

### Codeunit 5604.CopyFromGenJnlLine

- Depth: 2
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5632.GenJnlPostLine → Codeunit 5604.CopyFromGenJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5632.Code

- Depth: 2
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5632.GenJnlPostLine → Codeunit 5632.Code
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5600 | READ | 1 |
| Table 5611 | READ | 1 |
| Table 5612 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877163` — `DeprBook.GET(DeprBookCode);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877164` — `FA.GET(FANo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877165` — `FA.TESTFIELD(Blocked,FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877166` — `FA.TESTFIELD(Inactive,FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877167` — `FADeprBook.GET(FANo,DeprBookCode);`
- **record_validation** — IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877171` — `FADeprBook.TESTFIELD("FA Posting Group");`

---

### Codeunit 5632.MaintenanceCode

- Depth: 2
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5632.GenJnlPostLine → Codeunit 5632.MaintenanceCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5600 | READ | 1 |
| Table 5611 | READ | 1 |
| Table 5612 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877198` — `DeprBook.GET(DeprBookCode);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877199` — `FA.GET(FANo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877200` — `FADeprBook.GET(FANo,DeprBookCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2877204-2877206` — `WITH MaintenanceLedgEntry DO
        IF ("FA Posting Group" = '') AND ("G/L Entry No." > 0) THEN BEGIN
          FADeprBook.TESTFIELD("FA Posting Group");`

---

### Codeunit 5640.DuplicateGenJnlLine

- Depth: 2
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5632.GenJnlPostLine → Codeunit 5640.DuplicateGenJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5611 | READ | 4 |
| Table 5612 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2878460` — `DeprBook.GET("Depreciation Book Code");`
- **exit** — IF (("Duplicate in Depreciation Book" = '') AND
           (NOT "Use Duplication List")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2878466` — `EXIT;`
- **record_lookup** — IF ("Duplicate in Depreciation Book" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2878469` — `DeprBook.GET("Duplicate in Depreciation Book");`
- **exit** — IF ("Duplicate in Depreciation Book" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2878471` — `EXIT;`
- **record_lookup** — IF ("Use Duplication List") THEN → IF (DeprBook.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2878475-2878478` — `REPEAT
              IF DeprBook."Part of Duplication List" AND (DeprBook.Code <> "Depreciation Book Code") THEN
                IF FADeprBook.GET("Account No.",DeprBook.Code) THEN
                  CreateLine(TRUE,GenJnlLine,FAJnlLine2);`

---

### Codeunit 5647.CopyFromGenJnlLine

- Depth: 2
- Call path: Codeunit 12.PostFixedAsset → Codeunit 5632.GenJnlPostLine → Codeunit 5647.CopyFromGenJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 825.AuthorizeGenJnlLine

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.CaptureGenJnlLine → Codeunit 825.AuthorizeGenJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 829 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825721` — `GenJnlLine.TESTFIELD("Credit Card No.");`
- **error** — IF (NOT IsValidBalancingAccountNo(GenJnlLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825723` — `ERROR(Text011,GenJnlLine."Bal. Account No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825746` — `EXIT(DOPaymentTransLogEntryNo);`

---

### Codeunit 825.CalcRemainingCapturedAmount

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.RefundGenJnlLine → Codeunit 825.CalcRemainingCapturedAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826343` — `EXIT(CaptureDOPaymentTransLogEntry.Amount - Amount);`

---

### Codeunit 825.CheckCreditCardData

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.CheckGenJnlLine → Codeunit 825.CheckCreditCardData
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 827 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826197` — `DOPaymentCreditCard.GET(CreditCardNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826198` — `DOPaymentCreditCard.TESTFIELD("Card Holder Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826199` — `DOPaymentCreditCard.TESTFIELD("Expiry Date");`
- **error** — IF (IntValue1 > IntValue2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826205` — `ERROR(Text006,CreditCardNo,DOPaymentCreditCard.FIELDCAPTION("No."));`
- **error** — IF (IntValue1 = IntValue2) THEN → IF (IntValue1 > IntValue2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826211` — `ERROR(Text006,CreditCardNo,DOPaymentCreditCard.FIELDCAPTION("No."));`

---

### Codeunit 825.FinalizeTransLogAfterCapt

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.CaptureGenJnlLine → Codeunit 825.FinalizeTransLogAfterCapt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 829 | READ | 2 |
| Table 829 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826560` — `DOPaymentTransLogEntry.GET(TransLogEntryNo);`
- **record_write** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826563` — `DOPaymentTransLogEntry.MODIFY;`
- **record_write** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) THEN → IF (DOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Failed) THEN → IF (AuthDOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826568` — `AuthDOPaymentTransLogEntry.MODIFY;`

---

### Codeunit 825.FinalizeTransLogAfterRefu

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.RefundGenJnlLine → Codeunit 825.FinalizeTransLogAfterRefu
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 829 | READ | 2 |
| Table 829 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826578` — `DOPaymentTransLogEntry.GET(TransLogEntryNo);`
- **record_write** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826580` — `DOPaymentTransLogEntry.MODIFY;`
- **record_lookup** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) THEN → IF (AuthDOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Failed) THEN → IF (DOPaymentTransLogEntryNo > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826584` — `AuthDOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo);`
- **record_write** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) THEN → IF (AuthDOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Failed) THEN → IF (DOPaymentTransLogEntryNo > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826586` — `AuthDOPaymentTransLogEntry.MODIFY;`

---

### Codeunit 825.FindCurrencyCode

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.RefundGenJnlLine → Codeunit 825.FindCurrencyCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826525` — `GLSetup.GET;`
- **record_validation** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826526` — `GLSetup.TESTFIELD("LCY Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826529` — `EXIT(CurrencyCode);`

---

### Codeunit 825.FindCustLedgEntryNoForPayment

- Depth: 2
- Call path: Codeunit 12.UpdateDOPaymentTransactEntry → Codeunit 825.UpdateTransactEntryAfterPost → Codeunit 825.FindCustLedgEntryNoForPayment
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 5 |

**Source-level effects by branch**

- **exit** — IF (DocumentType = DocumentType::Payment) THEN → IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Payment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826538` — `EXIT;`
- **exit** — IF (DocumentType = DocumentType::Refund) THEN → IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Refund) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826542` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826544` — `CustLedgerEntry2.SETRANGE("Document No.",CustLedgerEntry."Document No.");`
- **record_filter** — IF (DocumentType = DocumentType::Payment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826546` — `CustLedgerEntry2.SETRANGE("Document Type",CustLedgerEntry."Document Type"::Payment)`
- **record_filter** — IF (DocumentType = DocumentType::Payment) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826548` — `CustLedgerEntry2.SETRANGE("Document Type",CustLedgerEntry."Document Type"::Refund);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826549` — `CustLedgerEntry2.SETRANGE("Posting Date",CustLedgerEntry."Posting Date");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826550` — `CustLedgerEntry2.FINDLAST;`

---

### Codeunit 825.FinishTransaction

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.CaptureGenJnlLine → Codeunit 825.FinishTransaction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826509` — `COMMIT;`
- **error** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) THEN → IF (DOPaymentTransLogEntry.Amount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826512-2826516` — `ERROR(
            Text002,
            DOPaymentTransLogEntry."Transaction Type",
            DOPaymentTransLogEntry.Amount,
            DOPaymentTransLogEntry."Transaction Description");`
- **error** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826518` — `ERROR(Text003,DOPaymentTransLogEntry."Transaction Type",DOPaymentTransLogEntry."Transaction Description");`

---

### Codeunit 825.GetBasicPaymentInfoForGenJnlLn

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.CaptureGenJnlLine → Codeunit 825.GetBasicPaymentInfoForGenJnlLn
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 825.InitTransaction

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.CaptureGenJnlLine → Codeunit 825.InitTransaction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 825 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (PaymentSetupLoaded) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826494` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826496` — `DOPaymentConnectionSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826497` — `DOPaymentConnectionSetup.TESTFIELD(Active);`
- **message** — IF (NOT TestMessageShown AND DOPaymentConnectionSetup."Run in Test Mode") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826500` — `MESSAGE(Text007);`

---

### Codeunit 825.IsValidBalancingAccountNo

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.CaptureGenJnlLine → Codeunit 825.IsValidBalancingAccountNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (GenJournalLine."Bal. Account Type" <> GenJournalLine."Bal. Account Type"::"Bank Account") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826178` — `EXIT(FALSE);`
- **exit** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826185` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826188` — `EXIT(FALSE);`

---

### Codeunit 825.VerifDocAgainstAlreadPostdTran

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.CaptureGenJnlLine → Codeunit 825.VerifDocAgainstAlreadPostdTran
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **error** — IF (DOPaymentTransLogEntry."Currency Code" <> FindCurrencyCode(DocumentCurrencyCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826441-2826446` — `ERROR(
          Text009,
          DOPaymentTransLogEntry."Transaction Type",
          DocumentType,
          DOPaymentTransLogEntry.FIELDCAPTION("Currency Code"),
          DOPaymentTransLogEntry."Currency Code");`
- **error** — IF (DOPaymentTransLogEntry.Amount <> AmountToVerify) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826449-2826454` — `ERROR(
          Text009,
          DOPaymentTransLogEntry."Transaction Type",
          DocumentType,
          DOPaymentTransLogEntry.FIELDCAPTION(Amount),
          DOPaymentTransLogEntry.Amount);`
- **error** — IF (DOPaymentTransLogEntry."Credit Card No." <> CreditCardNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826457-2826462` — `ERROR(
          Text009,
          DOPaymentTransLogEntry."Transaction Type",
          DocumentType,
          DOPaymentTransLogEntry.FIELDCAPTION("Credit Card No."),
          DOPaymentTransLogEntry."Credit Card No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826464` — `EXIT(TRUE);`

---

### Codeunit 826.CapturePayment

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.CaptureGenJnlLine → Codeunit 826.CapturePayment
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826654-2826661` — `EXIT(
        CreatePayment(
          DOPaymentTransLogEntry,
          CreditCardNo,
          PaymentInfo,
          SourceType,
          SourceNo,
          DOPaymentTransLogEntry."Transaction Type"::Capture));`

---

### Codeunit 826.RefundPayment

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.RefundGenJnlLine → Codeunit 826.RefundPayment
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826666-2826673` — `EXIT(
        CreatePayment(
          ParentDOPaymentTransLogEntry,
          CreditCardNo,
          PaymentInfo,
          SourceType,
          SourceNo,
          ParentDOPaymentTransLogEntry."Transaction Type"::Refund));`

---

### Codeunit 829.FindCapturedButNotFinishedEntr

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.CaptureGenJnlLine → Codeunit 829.FindCapturedButNotFinishedEntr
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2827215` — `EXIT(FALSE);`
- **error** — IF (Amount <> PaidAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2827218` — `ERROR(Text005,Amount,CurrencyCode,DocumentNo,FORMAT(DT2DATE("Transaction Date-Time"),0,4));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2827220` — `EXIT(TRUE);`

---

### Codeunit 829.FindPostingNotFinishedEntry

- Depth: 2
- Call path: Codeunit 12.CaptureOrRefundCreditCardPmnt → Codeunit 825.RefundGenJnlLine → Codeunit 829.FindPostingNotFinishedEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2827196` — `EXIT(FINDFIRST);`

---

### Table 1053.InsertTransLineFeeNoteOnReport

- Depth: 2
- Call path: Codeunit 12.PostCust → Table 1053.Save → Table 1053.InsertTransLineFeeNoteOnReport
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1052 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:104384` — `ReminderTermsTranslation.SETRANGE("Reminder Terms Code",ReminderLevel."Reminder Terms Code");`

---

### Table 18.CustBlockedErrorMessage

- Depth: 2
- Call path: Codeunit 12.CustPostApplyCustLedgEntry → Table 18.CheckBlockedCustOnJnls → Table 18.CustBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:4264` — `ERROR(Text006,Action,Cust2."No.",Cust2.Blocked);`

---

### Table 23.VendBlockedErrorMessage

- Depth: 2
- Call path: Codeunit 12.PostVend → Table 23.CheckBlockedVendOnJnls → Table 23.VendBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:6330` — `ERROR(Text007,Action,Vend2."No.",Vend2.Blocked);`

---

### Table 254.CopyPostingGroupsFromGenJnlLine

- Depth: 2
- Call path: Codeunit 12.InsertVAT → Table 254.CopyFromGenJnlLine → Table 254.CopyPostingGroupsFromGenJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 254.GetUnrealizedVatType

- Depth: 2
- Call path: Codeunit 12.CustUnrealizedVAT → Table 254.GetUnRealizedVATPart → Table 254.GetUnrealizedVatType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 320 | READ | 1 |
| Table 325 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59105` — `TaxJurisdiction.GET("Tax Jurisdiction Code");`
- **record_lookup** — IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:59108` — `VatPostingSetup.GET("VAT Bus. Posting Group","VAT Prod. Posting Group");`

---

### Table 330.ExchangeAmtFCYToFCY

- Depth: 2
- Call path: Codeunit 12.ApplyCustLedgEntry → Table 330.ExchangeAmount → Table 330.ExchangeAmtFCYToFCY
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

### Table 330.FindCurrency

- Depth: 2
- Call path: Codeunit 12.CalcAddCurrForUnapplication → Table 330.ExchangeAmtLCYToFCY → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 377.TranslateObject

- Depth: 2
- Call path: Codeunit 12.CheckDimValueForDisposal → Codeunit 408.CheckDimValuePosting → Table 377.TranslateObject
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Object.GET(ObjectType,ObjectID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:77599` — `EXIT(Object."Object Caption");`

---

### Table 413.CheckICPartner

- Depth: 2
- Call path: Codeunit 12.Code → Codeunit 11.RunCheck → Table 413.CheckICPartner
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 413.CheckICPartnerIndirect

- Depth: 2
- Call path: Codeunit 12.Code → Codeunit 11.RunCheck → Table 413.CheckICPartnerIndirect
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:80344` — `ERROR(Text004,AccountType,AccountNo);`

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

### Codeunit 1001.PostGenJnlLine

IF condition: GenJnlLine."System-Created Entry"
- Source: AllObjects.txt:2834988
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).System-Created Entry [Field 30, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."System-Created Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Job No." = ''
- Source: AllObjects.txt:2834990
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Job No. [Field 42, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."System-Created Entry") = True
    - Unresolved incoming values: GenJnlLine."Job No."
  - Incoming path 2: IF (GenJnlLine."System-Created Entry") = False
    - Unresolved incoming values: GenJnlLine."Job No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Source Code" = SourceCodeSetup."Job G/L WIP"
- Source: AllObjects.txt:2834993
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Source Code [Field 29, Code10]
  - SourceCodeSetup -> Table 242 (Source Code Setup).Job G/L WIP [Field 1001, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."System-Created Entry") = True -> IF (GenJnlLine."Job No." = '') = True
    - Unresolved incoming values: GenJnlLine."Source Code", SourceCodeSetup."Job G/L WIP"
  - Incoming path 2: IF (GenJnlLine."System-Created Entry") = False -> IF (GenJnlLine."Job No." = '') = True
    - Unresolved incoming values: GenJnlLine."Source Code", SourceCodeSetup."Job G/L WIP"
  - Incoming path 3: IF (GenJnlLine."System-Created Entry") = True -> IF (GenJnlLine."Job No." = '') = False
    - Unresolved incoming values: GenJnlLine."Source Code", SourceCodeSetup."Job G/L WIP"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.CheckPurchDocNoIsNotUsed

IF condition: OldVendLedgEntry.FINDFIRST
- Source: AllObjects.txt:2747788
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldVendLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.CheckSalesDocNoIsNotUsed

IF condition: OldCustLedgEntry.FINDFIRST
- Source: AllObjects.txt:2747778
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldCustLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.RunCheck

IF condition: NOT GenJnlTemplateFound
- Source: AllObjects.txt:2747417
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlTemplateFound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate.GET("Journal Template Name")
- Source: AllObjects.txt:2747418
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Date" <> NORMALDATE("Posting Date")
- Source: AllObjects.txt:2747423
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Account Type"::"G/L Account")
- Source: AllObjects.txt:2747424
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DateNotAllowed("Posting Date")
- Source: AllObjects.txt:2747433
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Date" <> 0D
- Source: AllObjects.txt:2747436
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type"::"G/L Account") OR               ("Bal. Account Type" <> "Bal. Account Type"::"G/L Account"))
- Source: AllObjects.txt:2747437
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account Type" IN             ["Account Type"::Customer,              "Account Type"::Vendor,              "Account Type"::"Fixed Asset",              "Account Type"::"IC Partner"]) AND            ("Bal. Account Type" IN             ["Bal…
- Source: AllObjects.txt:2747445
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True
  - Incoming path 2: IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." = ''
- Source: AllObjects.txt:2747460
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True -> IF (("Account Type" IN             ["Account Type"::Customer,              "Account Type"::Vendor,     …) = True
  - Incoming path 2: IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True -> IF (("Account Type" IN             ["Account Type"::Customer,              "Account Type"::Vendor,     …) = True
  - Incoming path 3: IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True -> IF (("Account Type" IN             ["Account Type"::Customer,              "Account Type"::Vendor,     …) = True
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account No." <> '') AND            NOT "System-Created Entry" AND            NOT "Allow Zero-Amount Posting" AND            ("Account Type" <> "Account Type"::"Fixed Asset")
- Source: AllObjects.txt:2747463
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Amount * "Amount (LCY)" < 0
- Source: AllObjects.txt:2747470
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Amount
  - Incoming path 2: CASE 
    - Unresolved incoming values: Amount
  - Incoming path 3: CASE  -> IF (("Account No." <> '') AND            NOT "System-Created Entry" AND            NOT "Allow Zero-Amou…) = True -> CASE 
    - Unresolved incoming values: Amount
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account Type" = "Account Type"::"G/L Account") AND            ("Bal. Account Type" = "Bal. Account Type"::"G/L Account")
- Source: AllObjects.txt:2747473
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Amount * "Amount (LCY)" < 0) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Recurring Method" IN             ["Recurring Method"::"B  Balance","Recurring Method"::"RB Reversing Balance"]) AND            ("Currency Code" <> '')
- Source: AllObjects.txt:2747478
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> IF (("Account Type" = "Account Type"::"G/L Account") AND            ("Bal. Account Type" = "Bal. Accoun…) = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account No." <> ''
- Source: AllObjects.txt:2747486
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Recurring Method" IN             ["Recurring Method"::"B  Balance","Recurring Method"::"RB Revers…) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Account Type"
- Source: AllObjects.txt:2747487
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT Bus. Posting Group" <> '') OR ("VAT Prod. Posting Group" <> '')
- Source: AllObjects.txt:2747490
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")
- Source: AllObjects.txt:2747494
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Amount" + "VAT Base Amount" <> Amount
- Source: AllObjects.txt:2747497
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True
    - Unresolved incoming values: Amount
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = False -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: AllObjects.txt:2747501
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = False -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = True
  - Incoming path 3: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Amount (LCY)" + "VAT Base Amount (LCY)" <> "Amount (LCY)"
- Source: AllObjects.txt:2747502
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = True -> IF ("Currency Code" <> '') = True
  - Incoming path 2: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = False -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = True -> IF ("Currency Code" <> '') = True
  - Incoming path 3: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = False -> IF ("Currency Code" <> '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "Bal. Gen. Posting Type"::Purchase)) OR                    (("Account Type" = "Account Type"::Vendor) AND                     ("Bal. Gen. Post…
- Source: AllObjects.txt:2747516
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)
- Source: AllObjects.txt:2747527
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True
    - Unresolved incoming values: Amount
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Type" = "Account Type"::Customer
- Source: AllObjects.txt:2747531
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True
  - Incoming path 3: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET("Account No.")
- Source: AllObjects.txt:2747532
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = True
  - Incoming path 3: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False -> IF ("Account Type" = "Account Type"::Customer) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Cust."IC Partner Code" <> '') AND (GenJnlTemplate.Type = GenJnlTemplate.Type::Intercompany) AND                        ICPartner.GET(Cust."IC Partner Code")
- Source: AllObjects.txt:2747534
- Table field references:
  - Cust -> Table 18 (Customer).IC Partner Code [Field 119, Code20]
  - GenJnlTemplate -> Table 80 (Gen. Journal Template).Type [Field 9, Option]
- Option member: Type::Intercompany - resolved; allowed values: General, Sales, Purchases, Cash Receipts, Payments, Assets, Intercompany, Jobs
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = True -> IF (Cust.GET("Account No.")) = True
    - Unresolved incoming values: Cust."IC Partner Code", GenJnlTemplate.Type
  - Incoming path 2: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = True -> IF (Cust.GET("Account No.")) = True
    - Unresolved incoming values: Cust."IC Partner Code", GenJnlTemplate.Type
  - Incoming path 3: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False -> IF ("Account Type" = "Account Type"::Customer) = True -> IF (Cust.GET("Account No.")) = True
    - Unresolved incoming values: Cust."IC Partner Code", GenJnlTemplate.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vendor.GET("Account No.")
- Source: AllObjects.txt:2747540
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = False
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = False
  - Incoming path 3: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False -> IF ("Account Type" = "Account Type"::Customer) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Vendor."IC Partner Code" <> '') AND (GenJnlTemplate.Type = GenJnlTemplate.Type::Intercompany) AND                        ICPartner.GET(Vendor."IC Partner Code")
- Source: AllObjects.txt:2747542
- Table field references:
  - Vendor -> Table 23 (Vendor).IC Partner Code [Field 119, Code20]
  - GenJnlTemplate -> Table 80 (Gen. Journal Template).Type [Field 9, Option]
- Option member: Type::Intercompany - resolved; allowed values: General, Sales, Purchases, Cash Receipts, Payments, Assets, Intercompany, Jobs
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = False -> IF (Vendor.GET("Account No.")) = True
    - Unresolved incoming values: Vendor."IC Partner Code", GenJnlTemplate.Type
  - Incoming path 2: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = False -> IF (Vendor.GET("Account No.")) = True
    - Unresolved incoming values: Vendor."IC Partner Code", GenJnlTemplate.Type
  - Incoming path 3: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False -> IF ("Account Type" = "Account Type"::Customer) = False -> IF (Vendor.GET("Account No.")) = True
    - Unresolved incoming values: Vendor."IC Partner Code", GenJnlTemplate.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Amount < 0) AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check")
- Source: AllObjects.txt:2747557
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"Bank Account")
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Journal Template Name" <> ''
- Source: AllObjects.txt:2747564
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"IC Partner")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate.Type <> GenJnlTemplate.Type::Intercompany
- Source: AllObjects.txt:2747565
- Table field references:
  - GenJnlTemplate -> Table 80 (Gen. Journal Template).Type [Field 9, Option]
- Option member: Type::Intercompany - resolved; allowed values: General, Sales, Purchases, Cash Receipts, Payments, Assets, Intercompany, Jobs
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"IC Partner") -> IF ("Journal Template Name" <> '') = True
    - Unresolved incoming values: GenJnlTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." <> ''
- Source: AllObjects.txt:2747570
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 114 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Bal. Account Type"
- Source: AllObjects.txt:2747571
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR                    ("Bal. VAT Bus. Posting Group" <> '') OR ("Bal. VAT Prod. Posting Group" <> '')
- Source: AllObjects.txt:2747574
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")
- Source: AllObjects.txt:2747578
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount
- Source: AllObjects.txt:2747581
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True
    - Unresolved incoming values: Amount
  - Incoming path 2: IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = False -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: AllObjects.txt:2747585
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = True
  - Incoming path 2: CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = False -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = True
  - Incoming path 3: CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. VAT Amount (LCY)" + "Bal. VAT Base Amount (LCY)" <> -"Amount (LCY)"
- Source: AllObjects.txt:2747586
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = True -> IF ("Currency Code" <> '') = True
  - Incoming path 2: IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = False -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = True -> IF ("Currency Code" <> '') = True
  - Incoming path 3: IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = False -> IF ("Currency Code" <> '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type" = "Gen. Posting Type"::Purchase)) OR                    (("Bal. Account Type" = "Bal. Account Type"::Vendor) AND                     ("Gen.…
- Source: AllObjects.txt:2747600
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <> 0
- Source: AllObjects.txt:2747611
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor) -> IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type"…) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor) -> IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type"…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Account Type" = "Bal. Account Type"::Customer) =                      ("Document Type" IN ["Document Type"::Payment,"Document Type"::"Credit Memo"])
- Source: AllObjects.txt:2747612
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor) -> IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type"…) = True -> IF ("Document Type" <> 0) = True
  - Incoming path 2: IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor) -> IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type"…) = False -> IF ("Document Type" <> 0) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

- 23 additional IF/CASE nodes omitted for report size.

### Codeunit 1105.GetGLEntries

IF condition: NOT BatchRun
- Source: AllObjects.txt:2841985
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BatchRun
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CostAccSetup."Auto Transfer from G/L"
- Source: AllObjects.txt:2841986
- Table field references:
  - CostAccSetup -> Table 1108 (Cost Accounting Setup).Auto Transfer from G/L [Field 100, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT BatchRun) = True
    - Unresolved incoming values: CostAccSetup."Auto Transfer from G/L"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostRegister.FINDLAST
- Source: AllObjects.txt:2841995
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT BatchRun) = True -> IF (NOT CostAccSetup."Auto Transfer from G/L") = True
    - Unresolved incoming values: CostRegister.FINDLAST
  - Incoming path 2: IF (NOT BatchRun) = True -> IF (NOT CostAccSetup."Auto Transfer from G/L") = False
    - Unresolved incoming values: CostRegister.FINDLAST
  - Incoming path 3: IF (NOT BatchRun) = False
    - Unresolved incoming values: CostRegister.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLEntry.FINDLAST
- Source: AllObjects.txt:2842000
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT BatchRun) = True -> IF (NOT CostAccSetup."Auto Transfer from G/L") = True -> IF (CostRegister.FINDLAST) = True
    - Unresolved incoming values: GLEntry.FINDLAST
  - Incoming path 2: IF (NOT BatchRun) = True -> IF (NOT CostAccSetup."Auto Transfer from G/L") = False -> IF (CostRegister.FINDLAST) = True
    - Unresolved incoming values: GLEntry.FINDLAST
  - Incoming path 3: IF (NOT BatchRun) = False -> IF (CostRegister.FINDLAST) = True
    - Unresolved incoming values: GLEntry.FINDLAST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLEntry.FINDSET
- Source: AllObjects.txt:2842006
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT BatchRun) = True -> IF (NOT CostAccSetup."Auto Transfer from G/L") = True -> IF (CostRegister.FINDLAST) = True -> IF (GLEntry.FINDLAST) = True
    - Unresolved incoming values: GLEntry.FINDSET
  - Incoming path 2: IF (NOT BatchRun) = True -> IF (NOT CostAccSetup."Auto Transfer from G/L") = False -> IF (CostRegister.FINDLAST) = True -> IF (GLEntry.FINDLAST) = True
    - Unresolved incoming values: GLEntry.FINDSET
  - Incoming path 3: IF (NOT BatchRun) = False -> IF (CostRegister.FINDLAST) = True -> IF (GLEntry.FINDLAST) = True
    - Unresolved incoming values: GLEntry.FINDSET
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SkipGLEntry(GLEntry)
- Source: AllObjects.txt:2842013
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT BatchRun) = True -> IF (NOT CostAccSetup."Auto Transfer from G/L") = True -> IF (CostRegister.FINDLAST) = True -> IF (GLEntry.FINDLAST) = True -> IF (GLEntry.FINDSET) = True
    - Unresolved incoming values: GLEntry
  - Incoming path 2: IF (NOT BatchRun) = True -> IF (NOT CostAccSetup."Auto Transfer from G/L") = False -> IF (CostRegister.FINDLAST) = True -> IF (GLEntry.FINDLAST) = True -> IF (GLEntry.FINDSET) = True
    - Unresolved incoming values: GLEntry
  - Incoming path 3: IF (NOT BatchRun) = False -> IF (CostRegister.FINDLAST) = True -> IF (GLEntry.FINDLAST) = True -> IF (GLEntry.FINDSET) = True
    - Unresolved incoming values: GLEntry
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2842014
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CostType."Combine Entries"
- Source: AllObjects.txt:2842018
- Table field references:
  - CostType -> Table 1103 (Cost Type).Combine Entries [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostType."Combine Entries" <> CostType."Combine Entries"::None
- Source: AllObjects.txt:2842033
- Table field references:
  - CostType -> Table 1103 (Cost Type).Combine Entries [Field 10, Option]
- Option member: Combine Entries::None - resolved; allowed values: None, Day, Month
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostRegister.FINDLAST) = False -> IF (GLEntry.FINDLAST) = False -> IF (GLEntry.FINDSET) = False -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::None)
    - Unresolved incoming values: CostType."Combine Entries"
  - Incoming path 2: IF (CostRegister.FINDLAST) = False -> IF (GLEntry.FINDLAST) = False -> IF (GLEntry.FINDSET) = False -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::Month)
    - Unresolved incoming values: CostType."Combine Entries"
  - Incoming path 3: IF (CostRegister.FINDLAST) = False -> IF (GLEntry.FINDLAST) = False -> IF (GLEntry.FINDSET) = False -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::Day)
    - Unresolved incoming values: CostType."Combine Entries"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostCenterCode <> ''
- Source: AllObjects.txt:2842036
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLEntry.FINDLAST) = False -> IF (GLEntry.FINDSET) = False -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::None) -> IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) = True
    - CostCenterCode := '' (source line 2842010)
  - Incoming path 2: IF (GLEntry.FINDLAST) = False -> IF (GLEntry.FINDSET) = False -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::Month) -> IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) = True
    - Unresolved incoming values: CostCenterCode
  - Incoming path 3: IF (GLEntry.FINDLAST) = False -> IF (GLEntry.FINDSET) = False -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::Day) -> IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) = True
    - Unresolved incoming values: CostCenterCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempCostJnlLine.FINDFIRST
- Source: AllObjects.txt:2842041
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLEntry.FINDSET) = False -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::None) -> IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) = True -> IF (CostCenterCode <> '') = True
    - Unresolved incoming values: TempCostJnlLine.FINDFIRST
  - Incoming path 2: IF (GLEntry.FINDSET) = False -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::Month) -> IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) = True -> IF (CostCenterCode <> '') = True
    - Unresolved incoming values: TempCostJnlLine.FINDFIRST
  - Incoming path 3: IF (GLEntry.FINDSET) = False -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::Day) -> IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) = True -> IF (CostCenterCode <> '') = True
    - Unresolved incoming values: TempCostJnlLine.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BatchRun AND ((GLEntry."Entry No." MOD 100) = 0)
- Source: AllObjects.txt:2842048
- Table field references:
  - GLEntry -> Table 17 (G/L Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::None) -> IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) = True -> IF (CostCenterCode <> '') = True -> IF (TempCostJnlLine.FINDFIRST) = True
    - Unresolved incoming values: BatchRun, GLEntry."Entry No."
  - Incoming path 2: IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::Month) -> IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) = True -> IF (CostCenterCode <> '') = True -> IF (TempCostJnlLine.FINDFIRST) = True
    - Unresolved incoming values: BatchRun, GLEntry."Entry No."
  - Incoming path 3: IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::Day) -> IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) = True -> IF (CostCenterCode <> '') = True -> IF (TempCostJnlLine.FINDFIRST) = True
    - Unresolved incoming values: BatchRun, GLEntry."Entry No."
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoOfJnlLines = 0
- Source: AllObjects.txt:2842057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLEntry.FINDLAST) = True -> IF (GLEntry.FINDSET) = True -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE  -> CASE 
    - Unresolved incoming values: NoOfJnlLines
  - Incoming path 2: IF (GLEntry.FINDLAST) = True -> IF (GLEntry.FINDSET) = True -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE  -> CASE 
    - Unresolved incoming values: NoOfJnlLines
  - Incoming path 3: IF (NOT BatchRun) = True -> CASE 
    - Unresolved incoming values: NoOfJnlLines
  - 71 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BatchRun
- Source: AllObjects.txt:2842058
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLEntry.FINDSET) = True -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE  -> CASE  -> IF (NoOfJnlLines = 0) = True
    - Unresolved incoming values: BatchRun
  - Incoming path 2: IF (GLEntry.FINDSET) = True -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE  -> CASE  -> IF (NoOfJnlLines = 0) = True
    - Unresolved incoming values: BatchRun
  - Incoming path 3: IF (NOT BatchRun) = True -> CASE  -> IF (NoOfJnlLines = 0) = True
    - Unresolved incoming values: BatchRun
  - 71 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 225.CheckAgainstApplnCurrency

IF condition: ApplnCurrencyCode = CompareCurrencyCode
- Source: AllObjects.txt:2783282
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApplnCurrencyCode, CompareCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccType
- Source: AllObjects.txt:2783285
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CurrencyAppln
- Source: AllObjects.txt:2783290
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplnCurrencyCode <> CompareCurrencyCode
- Source: AllObjects.txt:2783293
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::No)
    - Unresolved incoming values: ApplnCurrencyCode, CompareCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Message
- Source: AllObjects.txt:2783294
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::No) -> IF (ApplnCurrencyCode <> CompareCurrencyCode) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Currency.GET(ApplnCurrencyCode)
- Source: AllObjects.txt:2783302
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU)
    - Unresolved incoming values: ApplnCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Currency2.GET(CompareCurrencyCode)
- Source: AllObjects.txt:2783304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True
    - Unresolved incoming values: CompareCurrencyCode
  - Incoming path 2: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = False
    - Unresolved incoming values: CompareCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency"
- Source: AllObjects.txt:2783306
- Table field references:
  - Currency -> Table 4 (Currency).EMU Currency [Field 45, Boolean]
  - Currency2 -> Table 4 (Currency).EMU Currency [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True
    - Currency."EMU Currency" := GLSetup."EMU Currency" (source line 2783303)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
    - Currency2."EMU Currency" := GLSetup."EMU Currency" (source line 2783305)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
  - Incoming path 2: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = False -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True
    - Currency2."EMU Currency" := GLSetup."EMU Currency" (source line 2783305)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
    - Unresolved incoming values: Currency."EMU Currency"
  - Incoming path 3: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = False
    - Currency."EMU Currency" := GLSetup."EMU Currency" (source line 2783303)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
    - Unresolved incoming values: Currency2."EMU Currency"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Message
- Source: AllObjects.txt:2783307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True -> IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") = True
  - Incoming path 2: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = False -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True -> IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") = True
  - Incoming path 3: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = False -> IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CurrencyAppln
- Source: AllObjects.txt:2783318
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplnCurrencyCode <> CompareCurrencyCode
- Source: AllObjects.txt:2783321
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::No)
    - Unresolved incoming values: ApplnCurrencyCode, CompareCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Message
- Source: AllObjects.txt:2783322
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::No) -> IF (ApplnCurrencyCode <> CompareCurrencyCode) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Currency.GET(ApplnCurrencyCode)
- Source: AllObjects.txt:2783330
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU)
    - Unresolved incoming values: ApplnCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Currency2.GET(CompareCurrencyCode)
- Source: AllObjects.txt:2783332
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True
    - Unresolved incoming values: CompareCurrencyCode
  - Incoming path 2: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = False
    - Unresolved incoming values: CompareCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency"
- Source: AllObjects.txt:2783334
- Table field references:
  - Currency -> Table 4 (Currency).EMU Currency [Field 45, Boolean]
  - Currency2 -> Table 4 (Currency).EMU Currency [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True
    - Currency."EMU Currency" := GLSetup."EMU Currency" (source line 2783331)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
    - Currency2."EMU Currency" := GLSetup."EMU Currency" (source line 2783333)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
  - Incoming path 2: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = False -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True
    - Currency2."EMU Currency" := GLSetup."EMU Currency" (source line 2783333)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
    - Unresolved incoming values: Currency."EMU Currency"
  - Incoming path 3: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = False
    - Currency."EMU Currency" := GLSetup."EMU Currency" (source line 2783331)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
    - Unresolved incoming values: Currency2."EMU Currency"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Message
- Source: AllObjects.txt:2783335
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True -> IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") = True
  - Incoming path 2: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = False -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True -> IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") = True
  - Incoming path 3: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = False -> IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.CalculateTax

IF condition: NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity = 0))
- Source: AllObjects.txt:2797707
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Amount, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: AllObjects.txt:2797712
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: AllObjects.txt:2797721
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: AllObjects.txt:2797732
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: AllObjects.txt:2797736
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: AllObjects.txt:2797741
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: AllObjects.txt:2797743
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: AllObjects.txt:2797747
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 2797744)
      - Depends on Amount assigned Amount / ExchangeFactor at line 2797717
      - Depends on TaxAmount assigned 0 at line 2797705
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 2797744)
      - Depends on Amount assigned Amount / ExchangeFactor at line 2797717
      - Depends on TaxAmount assigned 0 at line 2797705
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 2797744)
      - Depends on Amount assigned Amount / ExchangeFactor at line 2797717
      - Depends on TaxAmount assigned 0 at line 2797705
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: AllObjects.txt:2797759
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: AllObjects.txt:2797760
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: AllObjects.txt:2797774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.GetSalesTaxLine

IF condition: NOT Initialised
- Source: AllObjects.txt:2798109
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Initialised
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstLine
- Source: AllObjects.txt:2798112
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Initialised) = True
    - Unresolved incoming values: FirstLine
  - Incoming path 2: IF (NOT Initialised) = False
    - Unresolved incoming values: FirstLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TMPTaxDetail.FIND('-')
- Source: AllObjects.txt:2798113
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Initialised) = True -> IF (FirstLine) = True
  - Incoming path 2: IF (NOT Initialised) = False -> IF (FirstLine) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TMPTaxDetail.NEXT = 0
- Source: AllObjects.txt:2798120
- Table field references:
  - TMPTaxDetail.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Initialised) = True -> IF (FirstLine) = False
    - Unresolved incoming values: TMPTaxDetail.NEXT
  - Incoming path 2: IF (NOT Initialised) = False -> IF (FirstLine) = False
    - Unresolved incoming values: TMPTaxDetail.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainingTaxDetails = 0
- Source: AllObjects.txt:2798131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Initialised) = True -> IF (FirstLine) = True -> IF (NOT TMPTaxDetail.FIND('-')) = True
    - Unresolved incoming values: RemainingTaxDetails
  - Incoming path 2: IF (NOT Initialised) = False -> IF (FirstLine) = True -> IF (NOT TMPTaxDetail.FIND('-')) = True
    - Unresolved incoming values: RemainingTaxDetails
  - Incoming path 3: IF (NOT Initialised) = True -> IF (FirstLine) = True -> IF (NOT TMPTaxDetail.FIND('-')) = False
    - Unresolved incoming values: RemainingTaxDetails
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TaxAmount) > ABS(TotalForAllocation)
- Source: AllObjects.txt:2798134
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Initialised) = True -> IF (FirstLine) = True -> IF (NOT TMPTaxDetail.FIND('-')) = True -> IF (RemainingTaxDetails = 0) = False
    - Unresolved incoming values: TaxAmount, TotalForAllocation
  - Incoming path 2: IF (NOT Initialised) = False -> IF (FirstLine) = True -> IF (NOT TMPTaxDetail.FIND('-')) = True -> IF (RemainingTaxDetails = 0) = False
    - Unresolved incoming values: TaxAmount, TotalForAllocation
  - Incoming path 3: IF (NOT Initialised) = True -> IF (FirstLine) = True -> IF (NOT TMPTaxDetail.FIND('-')) = False -> IF (RemainingTaxDetails = 0) = False
    - Unresolved incoming values: TaxAmount, TotalForAllocation
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.InitSalesTaxLines

IF condition: (TaxAreaCode = '') OR (TaxGroupCode = '')
- Source: AllObjects.txt:2798000
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TaxAreaCode, TaxGroupCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: AllObjects.txt:2798005
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = True
  - Incoming path 2: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: AllObjects.txt:2798016
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 2: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = False -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: AllObjects.txt:2798020
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 2: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 3: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = False
    - Unresolved incoming values: Date
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0))
- Source: AllObjects.txt:2798025
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Tax Below Maximum [Field 5, Decimal]
  - TaxDetail -> Table 322 (Tax Detail).Tax Above Maximum [Field 6, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail."Tax Below Maximum", TaxDetail."Tax Above Maximum"
  - Incoming path 2: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail."Tax Below Maximum", TaxDetail."Tax Above Maximum"
  - Incoming path 3: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = False -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail."Tax Below Maximum", TaxDetail."Tax Above Maximum"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: AllObjects.txt:2798027
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = False -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxLiable
- Source: AllObjects.txt:2798031
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxLiable
  - Incoming path 2: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxLiable
  - Incoming path 3: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = False -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxLiable
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                  (TaxDetail."Maximum Amount/Qty." = 0)
- Source: AllObjects.txt:2798032
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True
    - TaxBaseAmount := Amount + TaxAmount (source line 2798028)
      - Upstream Amount has no tracked assignment on this path
      - Depends on TaxAmount assigned 0 at line 2797992
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True
    - TaxBaseAmount := Amount + TaxAmount (source line 2798028)
      - Upstream Amount has no tracked assignment on this path
      - Depends on TaxAmount assigned 0 at line 2797992
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = False -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True
    - TaxBaseAmount := Amount + TaxAmount (source line 2798028)
      - Upstream Amount has no tracked assignment on this path
      - Depends on TaxAmount assigned 0 at line 2797992
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0))
- Source: AllObjects.txt:2798052
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Tax Below Maximum [Field 5, Decimal]
  - TaxDetail -> Table 322 (Tax Detail).Tax Above Maximum [Field 6, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                  (TaxDetail."Maximum Amo…) = True
    - Unresolved incoming values: TaxDetail."Tax Below Maximum", TaxDetail."Tax Above Maximum"
  - Incoming path 2: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                  (TaxDetail."Maximum Amo…) = True
    - Unresolved incoming values: TaxDetail."Tax Below Maximum", TaxDetail."Tax Above Maximum"
  - Incoming path 3: IF (TaxGroupCode = '') = False -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                  (TaxDetail."Maximum Amo…) = True
    - Unresolved incoming values: TaxDetail."Tax Below Maximum", TaxDetail."Tax Above Maximum"
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxLiable
- Source: AllObjects.txt:2798053
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                  (TaxDetail."Maximum Amo…) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True
    - Unresolved incoming values: TaxLiable
  - Incoming path 2: IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                  (TaxDetail."Maximum Amo…) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True
    - Unresolved incoming values: TaxLiable
  - Incoming path 3: IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                  (TaxDetail."Maximum Amo…) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True
    - Unresolved incoming values: TaxLiable
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                  (TaxDetail."Maximum Amount/Qty." = 0)
- Source: AllObjects.txt:2798054
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                  (TaxDetail."Maximum Amo…) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxLiable) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                  (TaxDetail."Maximum Amo…) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxLiable) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                  (TaxDetail."Maximum Amo…) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxLiable) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)
- Source: AllObjects.txt:2798077
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - TaxAmount := ROUND(TaxAmount) (source line 2798075)
      - Depends on TaxAmount assigned ROUND(TaxAmount) at line 2798075
    - Unresolved incoming values: DesiredTaxAmount
  - Incoming path 2: CASE  -> CASE 
    - TaxAmount := ROUND(TaxAmount) (source line 2798075)
      - Depends on TaxAmount assigned ROUND(TaxAmount) at line 2798075
    - Unresolved incoming values: DesiredTaxAmount
  - Incoming path 3: CASE  -> CASE 
    - TaxAmount := ROUND(TaxAmount) (source line 2798075)
      - Depends on TaxAmount assigned ROUND(TaxAmount) at line 2798075
    - Unresolved incoming values: DesiredTaxAmount
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TMPTaxDetail.FIND('-')
- Source: AllObjects.txt:2798078
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) = True
  - Incoming path 2: CASE  -> CASE  -> IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) = True
  - Incoming path 3: CASE  -> CASE  -> IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) = True
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: AllObjects.txt:2798085
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) = True -> IF (TMPTaxDetail.FIND('-')) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 2: CASE  -> CASE  -> IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) = True -> IF (TMPTaxDetail.FIND('-')) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 3: CASE  -> CASE  -> IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) = True -> IF (TMPTaxDetail.FIND('-')) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAmount <> DesiredTaxAmount
- Source: AllObjects.txt:2798092
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) = True -> IF (TMPTaxDetail.FIND('-')) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TaxAmount, DesiredTaxAmount
  - Incoming path 2: IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) = True -> IF (TMPTaxDetail.FIND('-')) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TaxAmount, DesiredTaxAmount
  - Incoming path 3: IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) = True -> IF (TMPTaxDetail.FIND('-')) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TaxAmount, DesiredTaxAmount
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.ReverseCalculateTax

IF condition: NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity = 0))
- Source: AllObjects.txt:2797801
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Amount := TotalAmount (source line 2797799)
      - Upstream TotalAmount has no tracked assignment on this path
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: AllObjects.txt:2797806
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: AllObjects.txt:2797819
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: AllObjects.txt:2797830
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: AllObjects.txt:2797834
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: AllObjects.txt:2797839
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Maximum Amount/Qty." = 0
- Source: AllObjects.txt:2797844
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: AllObjects.txt:2797852
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount
- Source: AllObjects.txt:2797860
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: AllObjects.txt:2797869
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 2797865)
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 2797865)
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 2797865)
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: AllObjects.txt:2797916
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: AllObjects.txt:2797931
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: AllObjects.txt:2797932
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: AllObjects.txt:2797949
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 2: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 3: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TotalAmount) < MaxTaxAmount
- Source: AllObjects.txt:2797960
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - Incoming path 2: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - Incoming path 3: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAmount = 0
- Source: AllObjects.txt:2797961
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 2: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 3: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: AllObjects.txt:2797973
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True -> IF (TotalAmount = 0) = True -> CASE  -> CASE 
    - Found := TRUE (source line 2797968)
  - Incoming path 2: CASE  -> CASE 
    - Found := TRUE (source line 2797968)
  - Incoming path 3: CASE  -> CASE 
    - Found := TRUE (source line 2797968)
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAmount = 0
- Source: AllObjects.txt:2797974
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True -> IF (TotalAmount = 0) = True -> CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 2: CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 3: CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValuePosting

IF condition: NOT CheckBlockedDimAndValues(DimSetID)
- Source: AllObjects.txt:2799159
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FINDSET
- Source: AllObjects.txt:2799171
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = True
    - Unresolved incoming values: DefaultDim.FINDSET
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False
    - Unresolved incoming values: DefaultDim.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DefaultDim."Value Posting"
- Source: AllObjects.txt:2799174
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Value Posting [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')
- Source: AllObjects.txt:2799177
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory")
    - Unresolved incoming values: DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799178
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Prohibit Dimension Value Code"<>''
- Source: AllObjects.txt:2799196
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Prohibit Dimension Value Code [Field 50001, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: AllObjects.txt:2799198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: AllObjects.txt:2799202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Dimension Value Code" <> ''
- Source: AllObjects.txt:2799216
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code")
    - Unresolved incoming values: DefaultDim."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")
- Source: AllObjects.txt:2799217
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True
    - Unresolved incoming values: DefaultDim."Dimension Value Code", DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799220
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True -> IF (NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSe…) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: AllObjects.txt:2799239
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799240
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: AllObjects.txt:2799259
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code")
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799260
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code") -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID1

CASE condition: Type
- Source: AllObjects.txt:2799533
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGenJnlLineDimFromCustLedgEntry

IF condition: DtldCustLedgEntry."Cust. Ledger Entry No." <> 0
- Source: AllObjects.txt:2800678
- Table field references:
  - DtldCustLedgEntry -> Table 379 (Detailed Cust. Ledg. Entry).Cust. Ledger Entry No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCustLedgEntry."Cust. Ledger Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGenJnlLineDimFromVendLedgEntry

IF condition: DtldVendLedgEntry."Vendor Ledger Entry No." <> 0
- Source: AllObjects.txt:2800688
- Table field references:
  - DtldVendLedgEntry -> Table 380 (Detailed Vendor Ledg. Entry).Vendor Ledger Entry No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldVendLedgEntry."Vendor Ledger Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 426.CalcMaxPmtTolerance

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:2809347
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentTolerancePct = 0)
- Source: AllObjects.txt:2809361
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - MaxPaymentToleranceAmount := GLSetup."Max. Payment Tolerance Amount" (source line 2809349)
      - Upstream GLSetup."Max. Payment Tolerance Amount" has no tracked assignment on this path
    - PaymentTolerancePct := GLSetup."Payment Tolerance %" (source line 2809350)
      - Upstream GLSetup."Payment Tolerance %" has no tracked assignment on this path
    - PaymentAmount := AmountLCY (source line 2809352)
      - Upstream AmountLCY has no tracked assignment on this path
  - Incoming path 2: IF (CurrencyCode = '') = False
    - MaxPaymentToleranceAmount := Currency."Max. Payment Tolerance Amount" (source line 2809355)
      - Upstream Currency."Max. Payment Tolerance Amount" has no tracked assignment on this path
    - PaymentTolerancePct := Currency."Payment Tolerance %" (source line 2809356)
      - Upstream Currency."Payment Tolerance %" has no tracked assignment on this path
    - PaymentAmount := Amount (source line 2809358)
      - Upstream Amount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MaxPaymentToleranceAmount = 0) AND (PaymentTolerancePct > 0)
- Source: AllObjects.txt:2809364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True
    - MaxPaymentToleranceAmount := GLSetup."Max. Payment Tolerance Amount" (source line 2809349)
      - Upstream GLSetup."Max. Payment Tolerance Amount" has no tracked assignment on this path
    - PaymentTolerancePct := GLSetup."Payment Tolerance %" (source line 2809350)
      - Upstream GLSetup."Payment Tolerance %" has no tracked assignment on this path
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True
    - MaxPaymentToleranceAmount := Currency."Max. Payment Tolerance Amount" (source line 2809355)
      - Upstream Currency."Max. Payment Tolerance Amount" has no tracked assignment on this path
    - PaymentTolerancePct := Currency."Payment Tolerance %" (source line 2809356)
      - Upstream Currency."Payment Tolerance %" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::"Credit Memo"
- Source: AllObjects.txt:2809368
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True -> IF ((MaxPaymentToleranceAmount = 0) AND (PaymentTolerancePct > 0)) = False
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True -> IF ((MaxPaymentToleranceAmount = 0) AND (PaymentTolerancePct > 0)) = False
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(MaxPaymentTolerance) > ABS(Amount)
- Source: AllObjects.txt:2809376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True -> IF ((MaxPaymentToleranceAmount = 0) AND (PaymentTolerancePct > 0)) = True
    - MaxPaymentTolerance := ROUND(PaymentTolerancePct * PaymentAmount / 100,AmountRoundingPrecision) (source line 2809365)
      - Upstream PaymentTolerancePct has no tracked assignment on this path
      - Upstream PaymentAmount has no tracked assignment on this path
    - Unresolved incoming values: Amount
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True -> IF ((MaxPaymentToleranceAmount = 0) AND (PaymentTolerancePct > 0)) = True
    - MaxPaymentTolerance := ROUND(PaymentTolerancePct * PaymentAmount / 100,AmountRoundingPrecision) (source line 2809365)
      - Upstream PaymentTolerancePct has no tracked assignment on this path
      - Upstream PaymentAmount has no tracked assignment on this path
    - Unresolved incoming values: Amount
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True -> IF ((MaxPaymentToleranceAmount = 0) AND (PaymentTolerancePct > 0)) = False -> IF (DocumentType = DocumentType::"Credit Memo") = True
    - MaxPaymentTolerance := -MaxPaymentToleranceAmount * Sign (source line 2809369)
      - Depends on MaxPaymentToleranceAmount assigned GLSetup."Max. Payment Tolerance Amount" at line 2809349
      - Upstream Sign has no tracked assignment on this path
    - Unresolved incoming values: Amount
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 426.CalcRemainingPmtDisc

IF condition: ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")
- Source: AllObjects.txt:2809287
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Max. Payment Tolerance [Field 79, Decimal]
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCVLedgEntryBuf."Max. Payment Tolerance", NewCVLedgEntryBuf."Remaining Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",                                                   NewCVLedgEntryBuf."Document Type"::Invoice]) AND            (OldCVLedgEntryBuf."Document Type" IN …
- Source: AllObjects.txt:2809289
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Document Type [Field 5, Option]
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Document Type [Field 5, Option]
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Pmt. Disc. Possible [Field 77, Decimal]
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Pmt. Disc. Possible [Field 77, Decimal]
- Option member: Document Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Invoice - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Invoice - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Refund - unverified; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Document Type", OldCVLedgEntryBuf."Document Type", OldCVLedgEntryBuf."Remaining Pmt. Disc. Possible", NewCVLedgEntryBuf."Remaining Pmt. Disc. Possible"
  - Incoming path 2: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = False
    - Unresolved incoming values: NewCVLedgEntryBuf."Document Type", OldCVLedgEntryBuf."Document Type", OldCVLedgEntryBuf."Remaining Pmt. Disc. Possible", NewCVLedgEntryBuf."Remaining Pmt. Disc. Possible"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldCVLedgEntryBuf."Remaining Amount" <> 0
- Source: AllObjects.txt:2809299
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = True -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Remaining Amount"
  - Incoming path 2: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = False -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Remaining Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code"
- Source: AllObjects.txt:2809313
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = True -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", OldCVLedgEntryBuf2."Currency Code"
  - Incoming path 2: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = False -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", OldCVLedgEntryBuf2."Currency Code"
  - Incoming path 3: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = True -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = False
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", OldCVLedgEntryBuf2."Currency Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldCVLedgEntryBuf."Document Type" IN [OldCVLedgEntryBuf."Document Type"::Invoice,                                                OldCVLedgEntryBuf."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2809321
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Document Type [Field 5, Option]
- Option member: Document Type::Invoice - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = True -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Document Type"
  - Incoming path 2: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = False -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Document Type"
  - Incoming path 3: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = True -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = False -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Document Type"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(OldCVLedgEntryBuf."Remaining Amount") < ABS(OldCVLedgEntryBuf."Max. Payment Tolerance")
- Source: AllObjects.txt:2809324
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Max. Payment Tolerance [Field 79, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = True -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = True -> IF (OldCVLedgEntryBuf."Document Type" IN [OldCVLedgEntryBuf."Document Type"::Invoice,                  …) = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Remaining Amount", OldCVLedgEntryBuf."Max. Payment Tolerance"
  - Incoming path 2: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = False -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = True -> IF (OldCVLedgEntryBuf."Document Type" IN [OldCVLedgEntryBuf."Document Type"::Invoice,                  …) = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Remaining Amount", OldCVLedgEntryBuf."Max. Payment Tolerance"
  - Incoming path 3: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = True -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = False -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = True -> IF (OldCVLedgEntryBuf."Document Type" IN [OldCVLedgEntryBuf."Document Type"::Invoice,                  …) = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Remaining Amount", OldCVLedgEntryBuf."Max. Payment Tolerance"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NewCVLedgEntryBuf.Open
- Source: AllObjects.txt:2809327
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Open [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = True -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = True -> IF (OldCVLedgEntryBuf."Document Type" IN [OldCVLedgEntryBuf."Document Type"::Invoice,                  …) = True -> IF (ABS(OldCVLedgEntryBuf."Remaining Amount") < ABS(OldCVLedgEntryBuf."Max. Payment Tolerance")) = True
    - Unresolved incoming values: NewCVLedgEntryBuf.Open
  - Incoming path 2: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = False -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = True -> IF (OldCVLedgEntryBuf."Document Type" IN [OldCVLedgEntryBuf."Document Type"::Invoice,                  …) = True -> IF (ABS(OldCVLedgEntryBuf."Remaining Amount") < ABS(OldCVLedgEntryBuf."Max. Payment Tolerance")) = True
    - Unresolved incoming values: NewCVLedgEntryBuf.Open
  - Incoming path 3: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = True -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = False -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = True -> IF (OldCVLedgEntryBuf."Document Type" IN [OldCVLedgEntryBuf."Document Type"::Invoice,                  …) = True -> IF (ABS(OldCVLedgEntryBuf."Remaining Amount") < ABS(OldCVLedgEntryBuf."Max. Payment Tolerance")) = True
    - Unresolved incoming values: NewCVLedgEntryBuf.Open
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OldCVLedgEntryBuf.Open
- Source: AllObjects.txt:2809332
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Open [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = True -> IF (OldCVLedgEntryBuf."Document Type" IN [OldCVLedgEntryBuf."Document Type"::Invoice,                  …) = True -> IF (ABS(OldCVLedgEntryBuf."Remaining Amount") < ABS(OldCVLedgEntryBuf."Max. Payment Tolerance")) = True -> IF (NOT NewCVLedgEntryBuf.Open) = True
    - Unresolved incoming values: OldCVLedgEntryBuf.Open
  - Incoming path 2: IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = True -> IF (OldCVLedgEntryBuf."Document Type" IN [OldCVLedgEntryBuf."Document Type"::Invoice,                  …) = True -> IF (ABS(OldCVLedgEntryBuf."Remaining Amount") < ABS(OldCVLedgEntryBuf."Max. Payment Tolerance")) = True -> IF (NOT NewCVLedgEntryBuf.Open) = True
    - Unresolved incoming values: OldCVLedgEntryBuf.Open
  - Incoming path 3: IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True -> IF (OldCVLedgEntryBuf."Remaining Amount" <> 0) = False -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = True -> IF (OldCVLedgEntryBuf."Document Type" IN [OldCVLedgEntryBuf."Document Type"::Invoice,                  …) = True -> IF (ABS(OldCVLedgEntryBuf."Remaining Amount") < ABS(OldCVLedgEntryBuf."Max. Payment Tolerance")) = True -> IF (NOT NewCVLedgEntryBuf.Open) = True
    - Unresolved incoming values: OldCVLedgEntryBuf.Open
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 426.CheckCalcPmtDisc

IF condition: ((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,                                                  NewCVLedgEntryBuf."Document Type"::Payment]) AND           (((OldCVLedgEntryBuf2."Document Type" = OldCVLed…
- Source: AllObjects.txt:2809382
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Document Type [Field 5, Option]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Document Type [Field 5, Option]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Pmt. Disc. Possible [Field 77, Decimal]
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Posting Date [Field 4, Date]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Pmt. Discount Date [Field 38, Date]
- Option member: Document Type::Refund - unverified; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Payment - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Option member: Document Type::Invoice - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCVLedgEntryBuf."Document Type", OldCVLedgEntryBuf2."Document Type", OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible", NewCVLedgEntryBuf."Posting Date", OldCVLedgEntryBuf2."Pmt. Discount Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckFilter
- Source: AllObjects.txt:2809391
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,                 …) = True
    - Unresolved incoming values: CheckFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAmount
- Source: AllObjects.txt:2809392
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,                 …) = True -> IF (CheckFilter) = True
    - Unresolved incoming values: CheckAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') OR                (ABS(NewCVLedgEntryBuf."Remaining Amount") + ApplnRoundingPrecision >=                 ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Remaining Pmt. Disc. Po…
- Source: AllObjects.txt:2809393
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Pmt. Disc. Possible [Field 77, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,                 …) = True -> IF (CheckFilter) = True -> IF (CheckAmount) = True
    - Unresolved incoming values: Positive, NewCVLedgEntryBuf."Remaining Amount", ApplnRoundingPrecision, OldCVLedgEntryBuf2."Remaining Amount", OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAmount
- Source: AllObjects.txt:2809404
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,                 …) = True -> IF (CheckFilter) = True -> IF (CheckAmount) = True -> IF ((OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') OR                (ABS(NewCVLedgEntryBuf."Remaining …) = True
    - Unresolved incoming values: CheckAmount
  - Incoming path 2: IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,                 …) = True -> IF (CheckFilter) = True -> IF (CheckAmount) = True -> IF ((OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') OR                (ABS(NewCVLedgEntryBuf."Remaining …) = False
    - Unresolved incoming values: CheckAmount
  - Incoming path 3: IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,                 …) = True -> IF (CheckFilter) = True -> IF (CheckAmount) = False
    - Unresolved incoming values: CheckAmount
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5632.GenJnlPostLine

IF condition: "FA Posting Date" = 0D
- Source: AllObjects.txt:2877127
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Journal Template Name" = ''
- Source: AllObjects.txt:2877129
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("FA Posting Date" = 0D) = True
  - Incoming path 2: IF ("FA Posting Date" = 0D) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "FA Posting Type" = "FA Posting Type"::Maintenance
- Source: AllObjects.txt:2877142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("FA Posting Date" = 0D) = True -> IF ("Journal Template Name" = '') = True
  - Incoming path 2: IF ("FA Posting Date" = 0D) = False -> IF ("Journal Template Name" = '') = True
  - Incoming path 3: IF ("FA Posting Date" = 0D) = True -> IF ("Journal Template Name" = '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5632.UpdateRegNo

IF condition: FAReg.FINDLAST
- Source: AllObjects.txt:2877572
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FAReg.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CaptureGenJnlLine

IF condition: NOT IsValidBalancingAccountNo(GenJnlLine)
- Source: AllObjects.txt:2825850
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindCapturedButNotFinishedEntr(            GenJnlLine."Account No.",            GenJnlLine."Applies-to Doc. No.",            AmountToCapture,            GenJnlLine."Currency Code",            GenJnlLine."Credit Card No…
- Source: AllObjects.txt:2825854
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to Doc. No. [Field 36, Code20]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Currency Code [Field 12, Code10]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Credit Card No. [Field 827, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True
    - AmountToCapture := ABS(GenJnlLine.Amount) (source line 2825853)
      - Upstream GenJnlLine.Amount has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Account No.", GenJnlLine."Applies-to Doc. No.", GenJnlLine."Currency Code", GenJnlLine."Credit Card No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False
    - AmountToCapture := ABS(GenJnlLine.Amount) (source line 2825853)
      - Upstream GenJnlLine.Amount has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Account No.", GenJnlLine."Applies-to Doc. No.", GenJnlLine."Currency Code", GenJnlLine."Credit Card No.", DOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."Currency Code",              AmountToCapture,              GenJnlLine."Credit Card No.",              DOPaymentTransLogEntry)
- Source: AllObjects.txt:2825862
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document Type [Field 6, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Currency Code [Field 12, Code10]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Credit Card No. [Field 827, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True -> IF (DOPaymentTransLogMgt.FindCapturedButNotFinishedEntr(            GenJnlLine."Account No.",          …) = True
    - AmountToCapture := ABS(GenJnlLine.Amount) (source line 2825853)
      - Upstream GenJnlLine.Amount has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Document Type", GenJnlLine."Currency Code", GenJnlLine."Credit Card No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False -> IF (DOPaymentTransLogMgt.FindCapturedButNotFinishedEntr(            GenJnlLine."Account No.",          …) = True
    - AmountToCapture := ABS(GenJnlLine.Amount) (source line 2825853)
      - Upstream GenJnlLine.Amount has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Document Type", GenJnlLine."Currency Code", GenJnlLine."Credit Card No.", DOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CheckGenJnlLine

IF condition: (("Document Type" <> "Document Type"::Payment) AND ("Document Type" <> "Document Type"::Refund)) OR            ("Document Type" = "Applies-to Doc. Type")
- Source: AllObjects.txt:2825830
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.RefundGenJnlLine

IF condition: NOT IsValidBalancingAccountNo(GenJnlLine)
- Source: AllObjects.txt:2825957
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document Type"::Refund,            GenJnlLine."Document No.",            RefundDOPaymentTransLogEntry)
- Source: AllObjects.txt:2825963
- Table field references:
  - RefundDOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Document Type [Field 2, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document No. [Field 7, Code20]
- Option member: Document Type::Refund - unverified; allowed values: [, Order, Invoice, Payment, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True
    - Unresolved incoming values: RefundDOPaymentTransLogEntry."Document Type", GenJnlLine."Document No.", RefundDOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False
    - Unresolved incoming values: RefundDOPaymentTransLogEntry."Document Type", GenJnlLine."Document No.", RefundDOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."Currency Code",              AmountToRefund,              GenJnlLine."Credit Card No.",              RefundDOPaymentTransLogEntry)
- Source: AllObjects.txt:2825968
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document Type [Field 6, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Currency Code [Field 12, Code10]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Credit Card No. [Field 827, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True
    - AmountToRefund := ABS(GenJnlLine.Amount) (source line 2825961)
      - Upstream GenJnlLine.Amount has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Document Type", GenJnlLine."Currency Code", GenJnlLine."Credit Card No.", RefundDOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True
    - AmountToRefund := ABS(GenJnlLine.Amount) (source line 2825961)
      - Upstream GenJnlLine.Amount has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Document Type", GenJnlLine."Currency Code", GenJnlLine."Credit Card No.", RefundDOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CustLedgEntry.FINDFIRST
- Source: AllObjects.txt:2825983
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - Incoming path 3: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = False
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo"
- Source: AllObjects.txt:2825996
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to Doc. Type [Field 35, Option]
- Option member: Applies-to Doc. Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True -> IF (NOT CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. Type"
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True -> IF (NOT CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. Type"
  - Incoming path 3: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = False -> IF (NOT CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. Type"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CaptureDOPaymentTransLogEntry.FINDFIRST
- Source: AllObjects.txt:2825997
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True
    - Unresolved incoming values: CaptureDOPaymentTransLogEntry.FINDFIRST
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True
    - Unresolved incoming values: CaptureDOPaymentTransLogEntry.FINDFIRST
  - Incoming path 3: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = False -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True
    - Unresolved incoming values: CaptureDOPaymentTransLogEntry.FINDFIRST
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindCurrencyCode(GenJnlLine."Currency Code") <> CaptureDOPaymentTransLogEntry."Currency Code"
- Source: AllObjects.txt:2826000
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Currency Code [Field 12, Code10]
  - CaptureDOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Currency Code [Field 13, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True -> IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) = True
    - Unresolved incoming values: GenJnlLine."Currency Code", CaptureDOPaymentTransLogEntry."Currency Code"
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True -> IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) = True
    - Unresolved incoming values: GenJnlLine."Currency Code", CaptureDOPaymentTransLogEntry."Currency Code"
  - Incoming path 3: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = False -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True -> IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) = True
    - Unresolved incoming values: GenJnlLine."Currency Code", CaptureDOPaymentTransLogEntry."Currency Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AmountToRefund > RemainingCapturedAmount
- Source: AllObjects.txt:2826004
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True -> IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) = True -> IF (FindCurrencyCode(GenJnlLine."Currency Code") <> CaptureDOPaymentTransLogEntry."Currency Code") = True
    - RemainingCapturedAmount := CalcRemainingCapturedAmount(CaptureDOPaymentTransLogEntry) (source line 2826003)
      - Upstream CaptureDOPaymentTransLogEntry has no tracked assignment on this path
    - Unresolved incoming values: AmountToRefund
  - Incoming path 2: IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True -> IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) = True -> IF (FindCurrencyCode(GenJnlLine."Currency Code") <> CaptureDOPaymentTransLogEntry."Currency Code") = True
    - RemainingCapturedAmount := CalcRemainingCapturedAmount(CaptureDOPaymentTransLogEntry) (source line 2826003)
      - Upstream CaptureDOPaymentTransLogEntry has no tracked assignment on this path
    - Unresolved incoming values: AmountToRefund
  - Incoming path 3: IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = False -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True -> IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) = True -> IF (FindCurrencyCode(GenJnlLine."Currency Code") <> CaptureDOPaymentTransLogEntry."Currency Code") = True
    - RemainingCapturedAmount := CalcRemainingCapturedAmount(CaptureDOPaymentTransLogEntry) (source line 2826003)
      - Upstream CaptureDOPaymentTransLogEntry has no tracked assignment on this path
    - Unresolved incoming values: AmountToRefund
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Applies-to Doc. Type" = GenJnlLine."Applies-to Doc. Type"::"Credit Memo"
- Source: AllObjects.txt:2826021
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to Doc. Type [Field 35, Option]
- Option member: Applies-to Doc. Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True -> IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) = True -> IF (FindCurrencyCode(GenJnlLine."Currency Code") <> CaptureDOPaymentTransLogEntry."Currency Code") = True -> IF (AmountToRefund > RemainingCapturedAmount) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. Type"
  - Incoming path 2: IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True -> IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) = True -> IF (FindCurrencyCode(GenJnlLine."Currency Code") <> CaptureDOPaymentTransLogEntry."Currency Code") = True -> IF (AmountToRefund > RemainingCapturedAmount) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. Type"
  - Incoming path 3: IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = False -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True -> IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) = True -> IF (FindCurrencyCode(GenJnlLine."Currency Code") <> CaptureDOPaymentTransLogEntry."Currency Code") = True -> IF (AmountToRefund > RemainingCapturedAmount) = True
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. Type"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.UpdateTransactEntryAfterPost

CASE condition: CustLedgEntry."Document Type"
- Source: AllObjects.txt:2826146
- Table field references:
  - CustLedgEntry -> Table 21 (Cust. Ledger Entry).Document Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1053.Save

IF condition: NOT Customer.GET(CustLedgerEntry."Customer No.")
- Source: AllObjects.txt:104405
- Table field references:
  - CustLedgerEntry -> Table 21 (Cust. Ledger Entry).Customer No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CustLedgerEntry."Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReminderTerms.GET(Customer."Reminder Terms Code")
- Source: AllObjects.txt:104408
- Table field references:
  - Customer -> Table 18 (Customer).Reminder Terms Code [Field 104, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Customer.GET(CustLedgerEntry."Customer No.")) = True
    - Unresolved incoming values: Customer."Reminder Terms Code"
  - Incoming path 2: IF (NOT Customer.GET(CustLedgerEntry."Customer No.")) = False
    - Unresolved incoming values: Customer."Reminder Terms Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReminderTerms."Post Add. Fee per Line"
- Source: AllObjects.txt:104411
- Table field references:
  - ReminderTerms -> Table 292 (Reminder Terms).Post Add. Fee per Line [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Customer.GET(CustLedgerEntry."Customer No.")) = True -> IF (NOT ReminderTerms.GET(Customer."Reminder Terms Code")) = True
    - Unresolved incoming values: ReminderTerms."Post Add. Fee per Line"
  - Incoming path 2: IF (NOT Customer.GET(CustLedgerEntry."Customer No.")) = False -> IF (NOT ReminderTerms.GET(Customer."Reminder Terms Code")) = True
    - Unresolved incoming values: ReminderTerms."Post Add. Fee per Line"
  - Incoming path 3: IF (NOT Customer.GET(CustLedgerEntry."Customer No.")) = True -> IF (NOT ReminderTerms.GET(Customer."Reminder Terms Code")) = False
    - Unresolved incoming values: ReminderTerms."Post Add. Fee per Line"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReminderLevel.FINDSET
- Source: AllObjects.txt:104415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Customer.GET(CustLedgerEntry."Customer No.")) = True -> IF (NOT ReminderTerms.GET(Customer."Reminder Terms Code")) = True -> IF (NOT ReminderTerms."Post Add. Fee per Line") = True
    - Unresolved incoming values: ReminderLevel.FINDSET
  - Incoming path 2: IF (NOT Customer.GET(CustLedgerEntry."Customer No.")) = False -> IF (NOT ReminderTerms.GET(Customer."Reminder Terms Code")) = True -> IF (NOT ReminderTerms."Post Add. Fee per Line") = True
    - Unresolved incoming values: ReminderLevel.FINDSET
  - Incoming path 3: IF (NOT Customer.GET(CustLedgerEntry."Customer No.")) = True -> IF (NOT ReminderTerms.GET(Customer."Reminder Terms Code")) = False -> IF (NOT ReminderTerms."Post Add. Fee per Line") = True
    - Unresolved incoming values: ReminderLevel.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 17.CopyFromGenJnlLine

IF condition: GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L Account"
- Source: AllObjects.txt:2661
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::G/L Account - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"IC Partner") OR          (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Account Type"::"IC Partner")
- Source: AllObjects.txt:2668
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
- Option member: Account Type::IC Partner - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Option member: Bal. Account Type::IC Partner - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L Account") = True
    - Unresolved incoming values: GenJnlLine."Account Type", GenJnlLine."Bal. Account Type"
  - Incoming path 2: IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L Account") = False
    - Unresolved incoming values: GenJnlLine."Account Type", GenJnlLine."Bal. Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 21.GetOriginalCurrencyFactor

IF condition: "Original Currency Factor" = 0
- Source: AllObjects.txt:5110
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 25.GetOriginalCurrencyFactor

IF condition: "Original Currency Factor" = 0
- Source: AllObjects.txt:6885
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 252.GetPurchPmtDiscountAccount

IF condition: Debit
- Source: AllObjects.txt:58685
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 252.GetPurchPmtToleranceAccount

IF condition: Debit
- Source: AllObjects.txt:58695
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 252.GetSalesPmtDiscountAccount

IF condition: Debit
- Source: AllObjects.txt:58665
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 252.GetSalesPmtToleranceAccount

IF condition: Debit
- Source: AllObjects.txt:58675
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 254.GetUnRealizedVATPart

IF condition: (Type <> 0) AND          (Amount = 0) AND          (Base = 0)
- Source: AllObjects.txt:59047
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type, Amount, Base
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND             ("Remaining Unrealized Base" = 0))
- Source: AllObjects.txt:59052
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True
    - UnrealizedVatType := GetUnrealizedVatType (source line 59051)
      - Upstream GetUnrealizedVatType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(Paid) = ABS(Full)
- Source: AllObjects.txt:59058
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = True
    - Unresolved incoming values: Paid, Full
  - Incoming path 2: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False
    - Unresolved incoming values: Paid, Full
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: UnrealizedVatType
- Source: AllObjects.txt:59061
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(Full) = ABS(Paid) - ABS(SettledAmount)
- Source: AllObjects.txt:59064
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::Percentage)
    - Unresolved incoming values: Full, Paid, SettledAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT"
- Source: AllObjects.txt:59070
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::First)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(Paid) < ABS(TotalUnrealVATAmountFirst)
- Source: AllObjects.txt:59072
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::First) -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") = True
    - Unresolved incoming values: Paid, TotalUnrealVATAmountFirst
  - Incoming path 2: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::First) -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") = False
    - Unresolved incoming values: Paid, TotalUnrealVATAmountFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT"
- Source: AllObjects.txt:59078
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::"First (Fully Paid)")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(Paid) < ABS(TotalUnrealVATAmountFirst)
- Source: AllObjects.txt:59080
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::"First (Fully Paid)") -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") = True
    - Unresolved incoming values: Paid, TotalUnrealVATAmountFirst
  - Incoming path 2: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::"First (Fully Paid)") -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") = False
    - Unresolved incoming values: Paid, TotalUnrealVATAmountFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT"
- Source: AllObjects.txt:59088
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::Last)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(Paid) > ABS(Full) - ABS(TotalUnrealVATAmountLast)
- Source: AllObjects.txt:59090
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::Last) -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") = True
    - Unresolved incoming values: Paid, Full, TotalUnrealVATAmountLast
  - Incoming path 2: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::Last) -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") = False
    - Unresolved incoming values: Paid, Full, TotalUnrealVATAmountLast
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 271.UpdateDebitCredit

IF condition: (Amount > 0) AND (NOT Correction) OR          (Amount < 0) AND Correction
- Source: AllObjects.txt:60790
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amount, Correction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 320.GetPurchAccount

IF condition: Unrealized
- Source: AllObjects.txt:69112
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unrealized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 320.GetRevChargeAccount

IF condition: Unrealized
- Source: AllObjects.txt:69122
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unrealized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 320.GetSalesAccount

IF condition: Unrealized
- Source: AllObjects.txt:69102
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unrealized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 325.GetPurchAccount

IF condition: Unrealized
- Source: AllObjects.txt:69532
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unrealized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 325.GetRevChargeAccount

IF condition: Unrealized
- Source: AllObjects.txt:69542
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unrealized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 325.GetSalesAccount

IF condition: Unrealized
- Source: AllObjects.txt:69522
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unrealized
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

### Table 379.SetZeroTransNo

IF condition: DtldCustLedgEntry.FINDSET(TRUE)
- Source: AllObjects.txt:77828
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 380.SetZeroTransNo

IF condition: DtldVendLedgEntry.FINDSET(TRUE)
- Source: AllObjects.txt:78022
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 382.RecalculateAmounts

IF condition: ToCurrencyCode = FromCurrencyCode
- Source: AllObjects.txt:78593
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToCurrencyCode, FromCurrencyCode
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

### Table 4.GetGainLossAccount

CASE condition: DtldCVLedgEntryBuf."Entry Type"
- Source: AllObjects.txt:443
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Entry Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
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

### Table 4.VATRoundingDirection

CASE condition: "VAT Rounding Type"
- Source: AllObjects.txt:413
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 92.GetApplRoundingAccount

IF condition: Debit
- Source: AllObjects.txt:38293
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 92.GetPmtDiscountAccount

IF condition: Debit
- Source: AllObjects.txt:38263
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 92.GetPmtToleranceAccount

IF condition: Debit
- Source: AllObjects.txt:38273
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 92.GetRoundingAccount

IF condition: Debit
- Source: AllObjects.txt:38283
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 93.GetApplRoundingAccount

IF condition: Debit
- Source: AllObjects.txt:38436
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 93.GetPmtDiscountAccount

IF condition: Debit
- Source: AllObjects.txt:38406
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 93.GetPmtToleranceAccount

IF condition: Debit
- Source: AllObjects.txt:38416
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 93.GetRoundingAccount

IF condition: Debit
- Source: AllObjects.txt:38426
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.CheckGenJnlLineDocType

CASE condition: "Document Type"
- Source: AllObjects.txt:2747816
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Applies-to Doc. Type" = "Applies-to Doc. Type"::"Credit Memo") AND                      ("Applies-to Doc. No." <> '')
- Source: AllObjects.txt:2747821
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Payment)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.DateNotAllowed

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: AllObjects.txt:2747738
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: USERID <> ''
- Source: AllObjects.txt:2747739
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(USERID)
- Source: AllObjects.txt:2747740
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: AllObjects.txt:2747744
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True
    - AllowPostingFrom := UserSetup."Allow Posting From" (source line 2747741)
      - Upstream UserSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := UserSetup."Allow Posting To" (source line 2747742)
      - Upstream UserSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
  - Incoming path 3: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllowPostingTo = 0D
- Source: AllObjects.txt:2747749
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 2747747)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 2747747)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 3: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 2747747)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1100.CheckValidCCAndCOInGLEntry

IF condition: NOT CostAccSetup.GET
- Source: AllObjects.txt:2840721
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CostAccSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CostAccSetup."Check G/L Postings"
- Source: AllObjects.txt:2840723
- Table field references:
  - CostAccSetup -> Table 1108 (Cost Accounting Setup).Check G/L Postings [Field 120, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CostAccSetup.GET) = True
    - Unresolved incoming values: CostAccSetup."Check G/L Postings"
  - Incoming path 2: IF (NOT CostAccSetup.GET) = False
    - Unresolved incoming values: CostAccSetup."Check G/L Postings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostCenterCode <> ''
- Source: AllObjects.txt:2840729
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CostAccSetup.GET) = True -> IF (NOT CostAccSetup."Check G/L Postings") = True
    - Unresolved incoming values: CostCenterCode
  - Incoming path 2: IF (NOT CostAccSetup.GET) = False -> IF (NOT CostAccSetup."Check G/L Postings") = True
    - Unresolved incoming values: CostCenterCode
  - Incoming path 3: IF (NOT CostAccSetup.GET) = True -> IF (NOT CostAccSetup."Check G/L Postings") = False
    - Unresolved incoming values: CostCenterCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CostCenter.GET(CostCenterCode)
- Source: AllObjects.txt:2840730
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CostAccSetup.GET) = True -> IF (NOT CostAccSetup."Check G/L Postings") = True -> IF (CostCenterCode <> '') = True
    - Unresolved incoming values: CostCenterCode
  - Incoming path 2: IF (NOT CostAccSetup.GET) = False -> IF (NOT CostAccSetup."Check G/L Postings") = True -> IF (CostCenterCode <> '') = True
    - Unresolved incoming values: CostCenterCode
  - Incoming path 3: IF (NOT CostAccSetup.GET) = True -> IF (NOT CostAccSetup."Check G/L Postings") = False -> IF (CostCenterCode <> '') = True
    - Unresolved incoming values: CostCenterCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostCenter.Blocked
- Source: AllObjects.txt:2840732
- Table field references:
  - CostCenter -> Table 1112 (Cost Center).Blocked [Field 13, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CostAccSetup.GET) = True -> IF (NOT CostAccSetup."Check G/L Postings") = True -> IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True
    - Unresolved incoming values: CostCenter.Blocked
  - Incoming path 2: IF (NOT CostAccSetup.GET) = False -> IF (NOT CostAccSetup."Check G/L Postings") = True -> IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True
    - Unresolved incoming values: CostCenter.Blocked
  - Incoming path 3: IF (NOT CostAccSetup.GET) = True -> IF (NOT CostAccSetup."Check G/L Postings") = False -> IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True
    - Unresolved incoming values: CostCenter.Blocked
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (CostCenter."Line Type" IN [CostCenter."Line Type"::"Cost Center",CostCenter."Line Type"::"Begin-Total"])
- Source: AllObjects.txt:2840734
- Table field references:
  - CostCenter -> Table 1112 (Cost Center).Line Type [Field 12, Option]
- Option member: Line Type::Cost Center - resolved; allowed values: Cost Center, Heading, Total, Begin-Total, End-Total
- Option member: Line Type::Begin-Total - resolved; allowed values: Cost Center, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CostAccSetup.GET) = True -> IF (NOT CostAccSetup."Check G/L Postings") = True -> IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True -> IF (CostCenter.Blocked) = True
    - Unresolved incoming values: CostCenter."Line Type"
  - Incoming path 2: IF (NOT CostAccSetup.GET) = False -> IF (NOT CostAccSetup."Check G/L Postings") = True -> IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True -> IF (CostCenter.Blocked) = True
    - Unresolved incoming values: CostCenter."Line Type"
  - Incoming path 3: IF (NOT CostAccSetup.GET) = True -> IF (NOT CostAccSetup."Check G/L Postings") = False -> IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True -> IF (CostCenter.Blocked) = True
    - Unresolved incoming values: CostCenter."Line Type"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostObjectCode <> ''
- Source: AllObjects.txt:2840738
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CostAccSetup.GET) = True -> IF (NOT CostAccSetup."Check G/L Postings") = True -> IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True -> IF (CostCenter.Blocked) = True -> IF (NOT (CostCenter."Line Type" IN [CostCenter."Line Type"::"Cost Center",CostCenter."Line Type"::"Begi…) = True
    - Unresolved incoming values: CostObjectCode
  - Incoming path 2: IF (NOT CostAccSetup.GET) = False -> IF (NOT CostAccSetup."Check G/L Postings") = True -> IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True -> IF (CostCenter.Blocked) = True -> IF (NOT (CostCenter."Line Type" IN [CostCenter."Line Type"::"Cost Center",CostCenter."Line Type"::"Begi…) = True
    - Unresolved incoming values: CostObjectCode
  - Incoming path 3: IF (NOT CostAccSetup.GET) = True -> IF (NOT CostAccSetup."Check G/L Postings") = False -> IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True -> IF (CostCenter.Blocked) = True -> IF (NOT (CostCenter."Line Type" IN [CostCenter."Line Type"::"Cost Center",CostCenter."Line Type"::"Begi…) = True
    - Unresolved incoming values: CostObjectCode
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CostObject.GET(CostObjectCode)
- Source: AllObjects.txt:2840739
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CostAccSetup."Check G/L Postings") = True -> IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True -> IF (CostCenter.Blocked) = True -> IF (NOT (CostCenter."Line Type" IN [CostCenter."Line Type"::"Cost Center",CostCenter."Line Type"::"Begi…) = True -> IF (CostObjectCode <> '') = True
    - Unresolved incoming values: CostObjectCode
  - Incoming path 2: IF (NOT CostAccSetup."Check G/L Postings") = True -> IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True -> IF (CostCenter.Blocked) = True -> IF (NOT (CostCenter."Line Type" IN [CostCenter."Line Type"::"Cost Center",CostCenter."Line Type"::"Begi…) = True -> IF (CostObjectCode <> '') = True
    - Unresolved incoming values: CostObjectCode
  - Incoming path 3: IF (NOT CostAccSetup."Check G/L Postings") = False -> IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True -> IF (CostCenter.Blocked) = True -> IF (NOT (CostCenter."Line Type" IN [CostCenter."Line Type"::"Cost Center",CostCenter."Line Type"::"Begi…) = True -> IF (CostObjectCode <> '') = True
    - Unresolved incoming values: CostObjectCode
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostObject.Blocked
- Source: AllObjects.txt:2840741
- Table field references:
  - CostObject -> Table 1113 (Cost Object).Blocked [Field 10, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True -> IF (CostCenter.Blocked) = True -> IF (NOT (CostCenter."Line Type" IN [CostCenter."Line Type"::"Cost Center",CostCenter."Line Type"::"Begi…) = True -> IF (CostObjectCode <> '') = True -> IF (NOT CostObject.GET(CostObjectCode)) = True
    - Unresolved incoming values: CostObject.Blocked
  - Incoming path 2: IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True -> IF (CostCenter.Blocked) = True -> IF (NOT (CostCenter."Line Type" IN [CostCenter."Line Type"::"Cost Center",CostCenter."Line Type"::"Begi…) = True -> IF (CostObjectCode <> '') = True -> IF (NOT CostObject.GET(CostObjectCode)) = True
    - Unresolved incoming values: CostObject.Blocked
  - Incoming path 3: IF (CostCenterCode <> '') = True -> IF (NOT CostCenter.GET(CostCenterCode)) = True -> IF (CostCenter.Blocked) = True -> IF (NOT (CostCenter."Line Type" IN [CostCenter."Line Type"::"Cost Center",CostCenter."Line Type"::"Begi…) = True -> IF (CostObjectCode <> '') = True -> IF (NOT CostObject.GET(CostObjectCode)) = True
    - Unresolved incoming values: CostObject.Blocked
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (CostObject."Line Type" IN [CostObject."Line Type"::"Cost Object",CostObject."Line Type"::"Begin-Total"])
- Source: AllObjects.txt:2840743
- Table field references:
  - CostObject -> Table 1113 (Cost Object).Line Type [Field 9, Option]
- Option member: Line Type::Cost Object - resolved; allowed values: Cost Object, Heading, Total, Begin-Total, End-Total
- Option member: Line Type::Begin-Total - resolved; allowed values: Cost Object, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CostObject."Line Type"
  - Incoming path 2: CASE 
    - Unresolved incoming values: CostObject."Line Type"
  - Incoming path 3: CASE 
    - Unresolved incoming values: CostObject."Line Type"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1105.GetCostAccSetup

IF condition: NOT GotCostAccSetup
- Source: AllObjects.txt:2842139
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GotCostAccSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1105.InsertCostJournalLine

IF condition: CostAccMgt.CostCenterExists(CostCenterCode)
- Source: AllObjects.txt:2842084
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CostCenterCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostAccMgt.CostObjectExists(CostObjectCode)
- Source: AllObjects.txt:2842086
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccMgt.CostCenterExists(CostCenterCode)) = True
    - Unresolved incoming values: CostObjectCode
  - Incoming path 2: IF (CostAccMgt.CostCenterExists(CostCenterCode)) = False
    - Unresolved incoming values: CostObjectCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1105.PostCostJournalLines

IF condition: TempCostJnlLine.COUNT > 0
- Source: AllObjects.txt:2842124
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempCostJnlLine.COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempCostJnlLine.FINDSET
- Source: AllObjects.txt:2842127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempCostJnlLine.COUNT > 0) = True
    - Unresolved incoming values: TempCostJnlLine.FINDSET
  - Incoming path 2: IF (TempCostJnlLine.COUNT > 0) = False
    - Unresolved incoming values: TempCostJnlLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1105.SkipGLEntry

CASE condition: TRUE
- Source: AllObjects.txt:2842158
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckBlockedDimAndValues

IF condition: DimSetID = 0
- Source: AllObjects.txt:2799993
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:2799997
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetID = 0) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetID = 0) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimIDComb

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:2799138
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGlobalDimFromDimSetID

IF condition: GLSetupShortcutDimCode[1] <> ''
- Source: AllObjects.txt:2799033
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])
- Source: AllObjects.txt:2799034
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[2] <> ''
- Source: AllObjects.txt:2799036
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = True
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = False
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (GLSetupShortcutDimCode[1] <> '') = False
    - Unresolved incoming values: GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[2])
- Source: AllObjects.txt:2799037
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = True -> IF (GLSetupShortcutDimCode[2] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
  - Incoming path 2: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = False -> IF (GLSetupShortcutDimCode[2] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
  - Incoming path 3: IF (GLSetupShortcutDimCode[1] <> '') = False -> IF (GLSetupShortcutDimCode[2] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5604.CopyFromGenJnlLine

IF condition: "Document Date" = 0D
- Source: AllObjects.txt:2872771
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5632.Code

IF condition: (FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)
- Source: AllObjects.txt:2877170
- Table field references:
  - FALedgEntry -> Table 5601 (FA Ledger Entry).FA Posting Group [Field 27, Code10]
  - FALedgEntry -> Table 5601 (FA Ledger Entry).G/L Entry No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FALedgEntry."FA Posting Group", FALedgEntry."G/L Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeprUntilDate
- Source: AllObjects.txt:2877174
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = True
    - Unresolved incoming values: DeprUntilDate
  - Incoming path 2: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = False
    - Unresolved incoming values: DeprUntilDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FAPostingType = FAPostingType::Disposal
- Source: AllObjects.txt:2877176
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = True -> IF (DeprUntilDate) = True
    - Unresolved incoming values: FAPostingType
  - Incoming path 2: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = False -> IF (DeprUntilDate) = True
    - Unresolved incoming values: FAPostingType
  - Incoming path 3: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = True -> IF (DeprUntilDate) = False
    - Unresolved incoming values: FAPostingType
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostBudget
- Source: AllObjects.txt:2877179
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = True -> IF (DeprUntilDate) = True -> IF (FAPostingType = FAPostingType::Disposal) = False
    - Unresolved incoming values: PostBudget
  - Incoming path 2: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = False -> IF (DeprUntilDate) = True -> IF (FAPostingType = FAPostingType::Disposal) = False
    - Unresolved incoming values: PostBudget
  - Incoming path 3: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = True -> IF (DeprUntilDate) = False -> IF (FAPostingType = FAPostingType::Disposal) = False
    - Unresolved incoming values: PostBudget
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DeprLine
- Source: AllObjects.txt:2877181
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = True -> IF (DeprUntilDate) = True -> IF (FAPostingType = FAPostingType::Disposal) = False -> IF (PostBudget) = True
    - Unresolved incoming values: DeprLine
  - Incoming path 2: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = False -> IF (DeprUntilDate) = True -> IF (FAPostingType = FAPostingType::Disposal) = False -> IF (PostBudget) = True
    - Unresolved incoming values: DeprLine
  - Incoming path 3: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = True -> IF (DeprUntilDate) = False -> IF (FAPostingType = FAPostingType::Disposal) = False -> IF (PostBudget) = True
    - Unresolved incoming values: DeprLine
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeprAcqCost
- Source: AllObjects.txt:2877188
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = True -> IF (DeprUntilDate) = True -> IF (FAPostingType = FAPostingType::Disposal) = True
    - Unresolved incoming values: DeprAcqCost
  - Incoming path 2: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = False -> IF (DeprUntilDate) = True -> IF (FAPostingType = FAPostingType::Disposal) = True
    - Unresolved incoming values: DeprAcqCost
  - Incoming path 3: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = True -> IF (DeprUntilDate) = False -> IF (FAPostingType = FAPostingType::Disposal) = True
    - Unresolved incoming values: DeprAcqCost
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostBudget
- Source: AllObjects.txt:2877191
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = True -> IF (DeprUntilDate) = True -> IF (FAPostingType = FAPostingType::Disposal) = True -> IF (DeprAcqCost) = True
    - Unresolved incoming values: PostBudget
  - Incoming path 2: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = False -> IF (DeprUntilDate) = True -> IF (FAPostingType = FAPostingType::Disposal) = True -> IF (DeprAcqCost) = True
    - Unresolved incoming values: PostBudget
  - Incoming path 3: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = True -> IF (DeprUntilDate) = False -> IF (FAPostingType = FAPostingType::Disposal) = True -> IF (DeprAcqCost) = True
    - Unresolved incoming values: PostBudget
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5632.MaintenanceCode

IF condition: NOT DeprBook."Allow Identical Document No." AND (MaintenanceLedgEntry."Journal Batch Name" <> '')
- Source: AllObjects.txt:2877202
- Table field references:
  - DeprBook -> Table 5611 (Depreciation Book).Allow Identical Document No. [Field 48, Boolean]
  - MaintenanceLedgEntry -> Table 5625 (Maintenance Ledger Entry).Journal Batch Name [Field 25, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DeprBook."Allow Identical Document No.", MaintenanceLedgEntry."Journal Batch Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostBudget
- Source: AllObjects.txt:2877209
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DeprBook."Allow Identical Document No." AND (MaintenanceLedgEntry."Journal Batch Name" <> '')) = True
    - Unresolved incoming values: PostBudget
  - Incoming path 2: IF (NOT DeprBook."Allow Identical Document No." AND (MaintenanceLedgEntry."Journal Batch Name" <> '')) = False
    - Unresolved incoming values: PostBudget
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostBudget
- Source: AllObjects.txt:2877214
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DeprBook."Allow Identical Document No." AND (MaintenanceLedgEntry."Journal Batch Name" <> '')) = True -> IF (PostBudget) = True
    - Unresolved incoming values: PostBudget
  - Incoming path 2: IF (NOT DeprBook."Allow Identical Document No." AND (MaintenanceLedgEntry."Journal Batch Name" <> '')) = False -> IF (PostBudget) = True
    - Unresolved incoming values: PostBudget
  - Incoming path 3: IF (NOT DeprBook."Allow Identical Document No." AND (MaintenanceLedgEntry."Journal Batch Name" <> '')) = True -> IF (PostBudget) = False
    - Unresolved incoming values: PostBudget
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5640.DuplicateGenJnlLine

IF condition: "Insurance No." <> ''
- Source: AllObjects.txt:2878461
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")
- Source: AllObjects.txt:2878463
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Insurance No." <> '') = True
  - Incoming path 2: IF ("Insurance No." <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Duplicate in Depreciation Book" <> ''
- Source: AllObjects.txt:2878468
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Insurance No." <> '') = True -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = True
  - Incoming path 2: IF ("Insurance No." <> '') = False -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = True
  - Incoming path 3: IF ("Insurance No." <> '') = True -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Duplication List"
- Source: AllObjects.txt:2878473
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Insurance No." <> '') = True -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = True -> IF ("Duplicate in Depreciation Book" <> '') = True
  - Incoming path 2: IF ("Insurance No." <> '') = False -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = True -> IF ("Duplicate in Depreciation Book" <> '') = True
  - Incoming path 3: IF ("Insurance No." <> '') = True -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = False -> IF ("Duplicate in Depreciation Book" <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeprBook.FIND('-')
- Source: AllObjects.txt:2878474
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Insurance No." <> '') = True -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = True -> IF ("Duplicate in Depreciation Book" <> '') = True -> IF ("Use Duplication List") = True
  - Incoming path 2: IF ("Insurance No." <> '') = False -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = True -> IF ("Duplicate in Depreciation Book" <> '') = True -> IF ("Use Duplication List") = True
  - Incoming path 3: IF ("Insurance No." <> '') = True -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = False -> IF ("Duplicate in Depreciation Book" <> '') = True -> IF ("Use Duplication List") = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5647.CopyFromGenJnlLine

IF condition: "Document Date" = 0D
- Source: AllObjects.txt:2879889
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.AuthorizeGenJnlLine

IF condition: NOT IsValidBalancingAccountNo(GenJnlLine)
- Source: AllObjects.txt:2825722
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo)
- Source: AllObjects.txt:2825744
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           GenJnlLine."Credit Card No.",           PaymentInfo,           DOPaymentTransLogEntry."Document Type"::Payment,           GenJnlLine."Document No.") (source line 2825736)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream GenJnlLine."Credit Card No." has no tracked assignment on this path
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           GenJnlLine."Credit Card No.",           PaymentInfo,           DOPaymentTransLogEntry."Document Type"::Payment,           GenJnlLine."Document No.") (source line 2825736)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream GenJnlLine."Credit Card No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CheckCreditCardData

IF condition: IntValue1 > IntValue2
- Source: AllObjects.txt:2826204
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IntValue1, IntValue2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IntValue1 = IntValue2
- Source: AllObjects.txt:2826207
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IntValue1 > IntValue2) = True
    - Unresolved incoming values: IntValue1, IntValue2
  - Incoming path 2: IF (IntValue1 > IntValue2) = False
    - Unresolved incoming values: IntValue1, IntValue2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IntValue1 > IntValue2
- Source: AllObjects.txt:2826210
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IntValue1 > IntValue2) = True -> IF (IntValue1 = IntValue2) = True
    - Unresolved incoming values: IntValue1, IntValue2
  - Incoming path 2: IF (IntValue1 > IntValue2) = False -> IF (IntValue1 = IntValue2) = True
    - Unresolved incoming values: IntValue1, IntValue2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FinalizeTransLogAfterCapt

IF condition: DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success
- Source: AllObjects.txt:2826559
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Success - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Failed
- Source: AllObjects.txt:2826565
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Failed - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) = True
    - Unresolved incoming values: DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AuthDOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo)
- Source: AllObjects.txt:2826566
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) = True -> IF (DOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Failed) = True
    - Unresolved incoming values: DOPaymentTransLogEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FinalizeTransLogAfterRefu

IF condition: DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success
- Source: AllObjects.txt:2826577
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Success - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AuthDOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Failed
- Source: AllObjects.txt:2826582
- Table field references:
  - AuthDOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Failed - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) = True
    - Unresolved incoming values: AuthDOPaymentTransLogEntry."Transaction Result", DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntryNo > 0
- Source: AllObjects.txt:2826583
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) = True -> IF (AuthDOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Fai…) = True
    - Unresolved incoming values: DOPaymentTransLogEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FindCurrencyCode

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:2826524
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FindCustLedgEntryNoForPayment

IF condition: DocumentType = DocumentType::Payment
- Source: AllObjects.txt:2826536
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Payment
- Source: AllObjects.txt:2826537
- Table field references:
  - CustLedgerEntry -> Table 21 (Cust. Ledger Entry).Document Type [Field 5, Option]
- Option member: Document Type::Payment - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Payment) = True
    - Unresolved incoming values: CustLedgerEntry."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Refund
- Source: AllObjects.txt:2826540
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Payment) = True -> IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Payment) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (DocumentType = DocumentType::Payment) = True -> IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Payment) = False
    - Unresolved incoming values: DocumentType
  - Incoming path 3: IF (DocumentType = DocumentType::Payment) = False
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Refund
- Source: AllObjects.txt:2826541
- Table field references:
  - CustLedgerEntry -> Table 21 (Cust. Ledger Entry).Document Type [Field 5, Option]
- Option member: Document Type::Refund - unverified; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Payment) = True -> IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Payment) = True -> IF (DocumentType = DocumentType::Refund) = True
    - Unresolved incoming values: CustLedgerEntry."Document Type"
  - Incoming path 2: IF (DocumentType = DocumentType::Payment) = True -> IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Payment) = False -> IF (DocumentType = DocumentType::Refund) = True
    - Unresolved incoming values: CustLedgerEntry."Document Type"
  - Incoming path 3: IF (DocumentType = DocumentType::Payment) = False -> IF (DocumentType = DocumentType::Refund) = True
    - Unresolved incoming values: CustLedgerEntry."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Payment
- Source: AllObjects.txt:2826545
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Payment) = True -> IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Payment) = True -> IF (DocumentType = DocumentType::Refund) = True -> IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Refund) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (DocumentType = DocumentType::Payment) = True -> IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Payment) = False -> IF (DocumentType = DocumentType::Refund) = True -> IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Refund) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 3: IF (DocumentType = DocumentType::Payment) = False -> IF (DocumentType = DocumentType::Refund) = True -> IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Refund) = True
    - Unresolved incoming values: DocumentType
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FinishTransaction

IF condition: DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed
- Source: AllObjects.txt:2826510
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Failed - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.Amount <> 0
- Source: AllObjects.txt:2826511
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Amount [Field 9, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) = True
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.InitTransaction

IF condition: PaymentSetupLoaded
- Source: AllObjects.txt:2826493
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PaymentSetupLoaded
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TestMessageShown AND DOPaymentConnectionSetup."Run in Test Mode"
- Source: AllObjects.txt:2826499
- Table field references:
  - DOPaymentConnectionSetup -> Table 825 (DO Payment Connection Setup).Run in Test Mode [Field 4, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PaymentSetupLoaded) = True
    - Unresolved incoming values: TestMessageShown, DOPaymentConnectionSetup."Run in Test Mode"
  - Incoming path 2: IF (PaymentSetupLoaded) = False
    - Unresolved incoming values: TestMessageShown, DOPaymentConnectionSetup."Run in Test Mode"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.IsValidBalancingAccountNo

IF condition: GenJournalLine."Bal. Account Type" <> GenJournalLine."Bal. Account Type"::"Bank Account"
- Source: AllObjects.txt:2826177
- Table field references:
  - GenJournalLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
- Option member: Bal. Account Type::Bank Account - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJournalLine."Bal. Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:2826184
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJournalLine."Bal. Account Type" <> GenJournalLine."Bal. Account Type"::"Bank Account") = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (GenJournalLine."Bal. Account Type" <> GenJournalLine."Bal. Account Type"::"Bank Account") = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.VerifDocAgainstAlreadPostdTran

IF condition: DOPaymentTransLogEntry."Currency Code" <> FindCurrencyCode(DocumentCurrencyCode)
- Source: AllObjects.txt:2826440
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Currency Code [Field 13, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentTransLogEntry."Currency Code", DocumentCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.Amount <> AmountToVerify
- Source: AllObjects.txt:2826448
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Amount [Field 9, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Currency Code" <> FindCurrencyCode(DocumentCurrencyCode)) = True
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount, AmountToVerify
  - Incoming path 2: IF (DOPaymentTransLogEntry."Currency Code" <> FindCurrencyCode(DocumentCurrencyCode)) = False
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount, AmountToVerify
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry."Credit Card No." <> CreditCardNo
- Source: AllObjects.txt:2826456
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Credit Card No. [Field 5, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Currency Code" <> FindCurrencyCode(DocumentCurrencyCode)) = True -> IF (DOPaymentTransLogEntry.Amount <> AmountToVerify) = True
    - Unresolved incoming values: DOPaymentTransLogEntry."Credit Card No.", CreditCardNo
  - Incoming path 2: IF (DOPaymentTransLogEntry."Currency Code" <> FindCurrencyCode(DocumentCurrencyCode)) = False -> IF (DOPaymentTransLogEntry.Amount <> AmountToVerify) = True
    - Unresolved incoming values: DOPaymentTransLogEntry."Credit Card No.", CreditCardNo
  - Incoming path 3: IF (DOPaymentTransLogEntry."Currency Code" <> FindCurrencyCode(DocumentCurrencyCode)) = True -> IF (DOPaymentTransLogEntry.Amount <> AmountToVerify) = False
    - Unresolved incoming values: DOPaymentTransLogEntry."Credit Card No.", CreditCardNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 829.FindCapturedButNotFinishedEntr

IF condition: NOT FINDFIRST
- Source: AllObjects.txt:2827214
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Amount <> PaidAmount
- Source: AllObjects.txt:2827217
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
    - Unresolved incoming values: Amount, PaidAmount
  - Incoming path 2: IF (NOT FINDFIRST) = False
    - Unresolved incoming values: Amount, PaidAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1053.InsertTransLineFeeNoteOnReport

IF condition: ReminderTerms."Note About Line Fee on Report" <> ''
- Source: AllObjects.txt:104374
- Table field references:
  - ReminderTerms -> Table 292 (Reminder Terms).Note About Line Fee on Report [Field 8, Text150]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReminderTerms."Note About Line Fee on Report"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReminderTermsTranslation.GET(ReminderTerms.Code,DefaultLanguageCode)
- Source: AllObjects.txt:104376
- Table field references:
  - ReminderTerms -> Table 292 (Reminder Terms).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReminderTerms."Note About Line Fee on Report" <> '') = True
    - DefaultLanguageCode := Language.GetUserLanguage (source line 104375)
      - Upstream Language.GetUserLanguage has no tracked assignment on this path
    - Unresolved incoming values: ReminderTerms.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReminderTermsTranslation.FINDSET
- Source: AllObjects.txt:104385
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReminderTerms."Note About Line Fee on Report" <> '') = True -> IF (NOT ReminderTermsTranslation.GET(ReminderTerms.Code,DefaultLanguageCode)) = True
    - Unresolved incoming values: ReminderTermsTranslation.FINDSET
  - Incoming path 2: IF (ReminderTerms."Note About Line Fee on Report" <> '') = True -> IF (NOT ReminderTermsTranslation.GET(ReminderTerms.Code,DefaultLanguageCode)) = False
    - Unresolved incoming values: ReminderTermsTranslation.FINDSET
  - Incoming path 3: IF (ReminderTerms."Note About Line Fee on Report" <> '') = False
    - Unresolved incoming values: ReminderTermsTranslation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 18.CustBlockedErrorMessage

IF condition: Transaction
- Source: AllObjects.txt:4260
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 23.VendBlockedErrorMessage

IF condition: Transaction
- Source: AllObjects.txt:6326
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 254.GetUnrealizedVatType

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: AllObjects.txt:59104
- Assignment provenance: path_specific; symbolic only, not evaluated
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

### Table 377.TranslateObject

IF condition: Object.GET(ObjectType,ObjectID)
- Source: AllObjects.txt:77598
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ObjectType, ObjectID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 413.CheckICPartnerIndirect

IF condition: Blocked
- Source: AllObjects.txt:80343
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1001 — Job Task | READ | 10 | 0 |
| Table 1003 — Job Planning Line | READ | 17 | 0 |
| Table 1022 — Job Planning Line Invoice | READ | 2 | 0 |
| Table 1052 — Reminder Terms Translation | READ | 4 | 0 |
| Table 1103 — Cost Type | READ | 16 | 0 |
| Table 1105 — Cost Register | READ | 3 | 0 |
| Table 1108 — Cost Accounting Setup | READ | 19 | 0 |
| Table 111 — Sales Shipment Line | READ | 5 | 0 |
| Table 1111 — Cost Budget Register | READ | 6 | 0 |
| Table 1112 — Cost Center | READ | 4 | 0 |
| Table 1113 — Cost Object | READ | 4 | 0 |
| Table 112 — Sales Invoice Header | READ | 8 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 2 | 1 |
| Table 122 — Purch. Inv. Header | READ | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 1 | 0 |
| Table 14 — Location | READ | 1 | 0 |
| Table 15 — G/L Account | READ | 20 | 0 |
| Table 167 — Job | READ | 11 | 0 |
| Table 169 — Job Ledger Entry | READ | 17 | 0 |
| Table 17 — G/L Entry | READ | 14 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 179 — Reversal Entry | READ | 8 | 0 |
| Table 18 — Customer | READ | 52 | 1 |
| Table 2000000006 — Company | READ | 1 | 0 |
| Table 203 — Res. Ledger Entry | READ | 1 | 0 |
| Table 208 — Job Posting Group | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 153 | 0 |
| Table 210 — Job Journal Line | READ | 3 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 224 — Order Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 23 — Vendor | READ | 14 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 241 — Job Register | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 6 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 136 | 0 |
| Table 252 — General Posting Setup | READ | 6 | 0 |
| Table 254 — VAT Entry | READ | 54 | 0 |
| Table 27 — Item | READ | 4 | 0 |
| Table 270 — Bank Account | READ | 3 | 0 |
| Table 272 — Check Ledger Entry | READ | 18 | 0 |
| Table 277 — Bank Account Posting Group | READ | 1 | 0 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 288 — Vendor Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 3 | 0 |
| Table 292 — Reminder Terms | READ | 1 | 0 |
| Table 293 — Reminder Level | READ | 3 | 0 |
| Table 3 — Payment Terms | READ | 1 | 0 |
| Table 300 — Reminder/Fin. Charge Entry | READ | 5 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 6 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 7 | 0 |
| Table 319 — Tax Area Line | READ | 12 | 0 |
| Table 32 — Item Ledger Entry | READ | 1 | 0 |
| Table 320 — Tax Jurisdiction | READ | 9 | 0 |
| Table 322 — Tax Detail | READ | 28 | 0 |
| Table 325 — VAT Posting Setup | READ | 28 | 0 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 349 — Dimension Value | READ | 8 | 0 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 27 | 0 |
| Table 36 — Sales Header | READ | 5 | 0 |
| Table 37 — Sales Line | READ | 29 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 18 | 0 |
| Table 38 — Purchase Header | READ | 2 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | READ | 18 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | READ | 32 | 0 |
| Table 39 — Purchase Line | READ | 11 | 0 |
| Table 4 — Currency | READ | 25 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 11 | 0 |
| Table 414 — IC Outbox Transaction | READ | 2 | 0 |
| Table 418 — IC Inbox Transaction | READ | 2 | 0 |
| Table 45 — G/L Register | READ | 1 | 0 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 460 — Purchase Prepayment % | READ | 2 | 0 |
| Table 480 — Dimension Set Entry | READ | 41 | 1 |
| Table 50 — Accounting Period | READ | 10 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | READ | 12 | 1 |
| Table 5050 — Contact | READ | 13 | 0 |
| Table 5054 — Contact Business Relation | READ | 29 | 0 |
| Table 5079 — Marketing Setup | READ | 2 | 0 |
| Table 5600 — Fixed Asset | READ | 10 | 0 |
| Table 5601 — FA Ledger Entry | READ | 14 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5604 — FA Posting Type Setup | READ | 4 | 0 |
| Table 5606 — FA Posting Group | READ | 4 | 0 |
| Table 5611 — Depreciation Book | READ | 12 | 0 |
| Table 5612 — FA Depreciation Book | READ | 9 | 0 |
| Table 5617 — FA Register | READ | 1 | 0 |
| Table 5625 — Maintenance Ledger Entry | READ | 9 | 0 |
| Table 5717 — Item Cross Reference | READ | 6 | 0 |
| Table 5790 — Shipping Agent Services | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 9 | 0 |
| Table 5823 — G/L - Item Ledger Relation | READ | 3 | 0 |
| Table 5900 — Service Header | READ | 5 | 0 |
| Table 5940 — Service Item | READ | 3 | 0 |
| Table 5965 — Service Contract Header | READ | 8 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7012 — Purchase Price | READ | 6 | 0 |
| Table 7014 — Purchase Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 800 — Online Map Setup | READ | 2 | 0 |
| Table 824 — DO Payment Connection Details | READ | 4 | 0 |
| Table 825 — DO Payment Connection Setup | READ | 6 | 0 |
| Table 826 — DO Payment Setup | READ | 3 | 0 |
| Table 827 — DO Payment Credit Card | READ | 3 | 0 |
| Table 828 — DO Payment Credit Card Number | READ | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | READ | 20 | 0 |
| Table 871 — Social Listening Search Topic | READ | 2 | 0 |
| Table 91 — User Setup | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 3 | 0 |
| Table 93 — Vendor Posting Group | READ | 3 | 0 |
| Table 97 — Comment Line | READ | 13 | 0 |
| Table 98 — General Ledger Setup | READ | 32 | 0 |
| Table 99 — Item Vendor | READ | 1 | 0 |
| Table 1003 — Job Planning Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 4 | 0 |
| Table 15 — G/L Account | REF | 11 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 5 | 0 |
| Table 167 — Job | REF | 9 | 0 |
| Table 18 — Customer | REF | 7 | 0 |
| Table 210 — Job Journal Line | REF | 1 | 0 |
| Table 23 — Vendor | REF | 8 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 4 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5600 — Fixed Asset | REF | 7 | 0 |
| Table 5628 — Insurance | REF | 2 | 0 |
| Table 5714 — Responsibility Center | REF | 1 | 0 |
| Table 5723 — Product Group | REF | 1 | 1 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 1 | 0 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 99000754 — Work Center | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 3 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 2 | 0 |
| Table 15 — G/L Account | RELATION | 85 | 0 |
| Table 167 — Job | RELATION | 3 | 1 |
| Table 17 — G/L Entry | RELATION | 3 | 0 |
| Table 18 — Customer | RELATION | 34 | 1 |
| Table 2000000006 — Company | RELATION | 1 | 0 |
| Table 2000000120 — User | RELATION | 10 | 0 |
| Table 21 — Cust. Ledger Entry | RELATION | 6 | 0 |
| Table 220 — Business Unit | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 2 | 0 |
| Table 224 — Order Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 9 | 0 |
| Table 23 — Vendor | RELATION | 27 | 0 |
| Table 230 — Source Code | RELATION | 9 | 0 |
| Table 231 — Reason Code | RELATION | 9 | 0 |
| Table 25 — Vendor Ledger Entry | RELATION | 4 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 8 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 6 | 0 |
| Table 254 — VAT Entry | RELATION | 5 | 0 |
| Table 270 — Bank Account | RELATION | 10 | 1 |
| Table 271 — Bank Account Ledger Entry | RELATION | 4 | 0 |
| Table 274 — Bank Acc. Reconciliation Line | RELATION | 4 | 0 |
| Table 277 — Bank Account Posting Group | RELATION | 1 | 0 |
| Table 286 — Territory | RELATION | 2 | 0 |
| Table 287 — Customer Bank Account | RELATION | 2 | 0 |
| Table 288 — Vendor Bank Account | RELATION | 2 | 0 |
| Table 289 — Payment Method | RELATION | 4 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 4 | 0 |
| Table 308 — No. Series | RELATION | 7 | 0 |
| Table 318 — Tax Area | RELATION | 5 | 0 |
| Table 320 — Tax Jurisdiction | RELATION | 5 | 0 |
| Table 321 — Tax Group | RELATION | 5 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 9 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 6 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 24 | 0 |
| Table 349 — Dimension Value | RELATION | 24 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | RELATION | 1 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | RELATION | 1 | 0 |
| Table 4 — Currency | RELATION | 17 | 0 |
| Table 413 — IC Partner | RELATION | 6 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 6 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 2 | 0 |
| Table 5050 — Contact | RELATION | 2 | 0 |
| Table 560 — VAT Clause | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 7 | 0 |
| Table 5601 — FA Ledger Entry | RELATION | 1 | 0 |
| Table 5625 — Maintenance Ledger Entry | RELATION | 1 | 0 |
| Table 5626 — Maintenance | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 2 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 1 | 0 |
| Table 5957 — Service Zone | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 7600 — Base Calendar | RELATION | 2 | 0 |
| Table 8 — Language | RELATION | 3 | 0 |
| Table 92 — Customer Posting Group | RELATION | 3 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 2 | 0 |
| Table 210 — Job Journal Line | SOURCE | 1 | 0 |
| Table 5601 — FA Ledger Entry | SOURCE | 1 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 3 | 0 |
| Table 1001 — Job Task | VAR | 11 | 0 |
| Table 1003 — Job Planning Line | VAR | 16 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 1052 — Reminder Terms Translation | VAR | 1 | 0 |
| Table 1053 — Line Fee Note on Report Hist. | VAR | 2 | 0 |
| Table 1101 — Cost Journal Line | VAR | 1 | 0 |
| Table 1103 — Cost Type | VAR | 5 | 0 |
| Table 1105 — Cost Register | VAR | 1 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 4 | 0 |
| Table 1109 — Cost Budget Entry | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 1111 — Cost Budget Register | VAR | 2 | 0 |
| Table 1112 — Cost Center | VAR | 9 | 0 |
| Table 1113 — Cost Object | VAR | 9 | 0 |
| Table 112 — Sales Invoice Header | VAR | 3 | 1 |
| Table 114 — Sales Cr.Memo Header | VAR | 2 | 1 |
| Table 122 — Purch. Inv. Header | VAR | 3 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 130 — Incoming Document | VAR | 3 | 0 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 19 | 0 |
| Table 167 — Job | VAR | 11 | 0 |
| Table 169 — Job Ledger Entry | VAR | 7 | 0 |
| Table 17 — G/L Entry | VAR | 33 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 179 — Reversal Entry | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 28 | 0 |
| Table 2000000006 — Company | VAR | 1 | 0 |
| Table 203 — Res. Ledger Entry | VAR | 2 | 0 |
| Table 207 — Res. Journal Line | VAR | 1 | 0 |
| Table 208 — Job Posting Group | VAR | 1 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 62 | 0 |
| Table 210 — Job Journal Line | VAR | 20 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 224 — Order Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 19 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 241 — Job Register | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 5 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 53 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 252 — General Posting Setup | VAR | 2 | 0 |
| Table 253 — G/L Entry - VAT Entry Link | VAR | 3 | 0 |
| Table 254 — VAT Entry | VAR | 25 | 0 |
| Table 27 — Item | VAR | 5 | 0 |
| Table 270 — Bank Account | VAR | 3 | 0 |
| Table 271 — Bank Account Ledger Entry | VAR | 4 | 0 |
| Table 272 — Check Ledger Entry | VAR | 4 | 0 |
| Table 277 — Bank Account Posting Group | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 288 — Vendor Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 4 | 0 |
| Table 292 — Reminder Terms | VAR | 2 | 0 |
| Table 293 — Reminder Level | VAR | 4 | 0 |
| Table 3 — Payment Terms | VAR | 1 | 0 |
| Table 300 — Reminder/Fin. Charge Entry | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 4 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 4 | 0 |
| Table 318 — Tax Area | VAR | 1 | 0 |
| Table 319 — Tax Area Line | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 1 | 0 |
| Table 320 — Tax Jurisdiction | VAR | 9 | 0 |
| Table 322 — Tax Detail | VAR | 5 | 0 |
| Table 325 — VAT Posting Setup | VAR | 18 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 13 | 0 |
| Table 337 — Reservation Entry | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 17 | 0 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 4 | 0 |
| Table 36 — Sales Header | VAR | 18 | 0 |
| Table 37 — Sales Line | VAR | 14 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 14 | 0 |
| Table 38 — Purchase Header | VAR | 5 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 14 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 3 | 0 |
| Table 382 — CV Ledger Entry Buffer | VAR | 70 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 39 | 0 |
| Table 39 — Purchase Line | VAR | 5 | 0 |
| Table 4 — Currency | VAR | 27 | 0 |
| Table 410 — IC G/L Account | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 4 | 0 |
| Table 414 — IC Outbox Transaction | VAR | 1 | 0 |
| Table 418 — IC Inbox Transaction | VAR | 1 | 0 |
| Table 45 — G/L Register | VAR | 5 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 460 — Purchase Prepayment % | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 5 | 0 |
| Table 49 — Invoice Post. Buffer | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 6 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | VAR | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 7 | 0 |
| Table 5054 — Contact Business Relation | VAR | 7 | 0 |
| Table 5079 — Marketing Setup | VAR | 2 | 0 |
| Table 5600 — Fixed Asset | VAR | 9 | 0 |
| Table 5601 — FA Ledger Entry | VAR | 27 | 0 |
| Table 5603 — FA Setup | VAR | 2 | 0 |
| Table 5604 — FA Posting Type Setup | VAR | 1 | 0 |
| Table 5605 — FA Journal Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 4 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 10 | 0 |
| Table 5617 — FA Register | VAR | 2 | 0 |
| Table 5621 — FA Journal Line | VAR | 16 | 0 |
| Table 5625 — Maintenance Ledger Entry | VAR | 14 | 0 |
| Table 5635 — Insurance Journal Line | VAR | 3 | 0 |
| Table 5637 — FA G/L Posting Buffer | VAR | 5 | 0 |
| Table 5717 — Item Cross Reference | VAR | 2 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5823 — G/L - Item Ledger Relation | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5965 — Service Contract Header | VAR | 1 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7012 — Purchase Price | VAR | 2 | 0 |
| Table 7014 — Purchase Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 1 | 0 |
| Table 8 — Language | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 2 | 0 |
| Table 81 — Gen. Journal Line | VAR | 144 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 824 — DO Payment Connection Details | VAR | 2 | 0 |
| Table 825 — DO Payment Connection Setup | VAR | 6 | 0 |
| Table 826 — DO Payment Setup | VAR | 3 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 3 | 0 |
| Table 828 — DO Payment Credit Card Number | VAR | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | VAR | 38 | 0 |
| Table 83 — Item Journal Line | VAR | 3 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 7 | 0 |
| Table 93 — Vendor Posting Group | VAR | 7 | 0 |
| Table 97 — Comment Line | VAR | 4 | 0 |
| Table 98 — General Ledger Setup | VAR | 25 | 0 |
| Table 99 — Item Vendor | VAR | 1 | 0 |
| Table 1003 — Job Planning Line | WRITE | 4 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 6 | 0 |
| Table 1053 — Line Fee Note on Report Hist. | WRITE | 1 | 0 |
| Table 1103 — Cost Type | WRITE | 6 | 0 |
| Table 1111 — Cost Budget Register | WRITE | 2 | 0 |
| Table 1112 — Cost Center | WRITE | 3 | 0 |
| Table 1113 — Cost Object | WRITE | 3 | 0 |
| Table 15 — G/L Account | WRITE | 2 | 0 |
| Table 169 — Job Ledger Entry | WRITE | 2 | 0 |
| Table 17 — G/L Entry | WRITE | 2 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 21 — Cust. Ledger Entry | WRITE | 14 | 0 |
| Table 210 — Job Journal Line | WRITE | 1 | 0 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 224 — Order Address | WRITE | 1 | 0 |
| Table 241 — Job Register | WRITE | 2 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 14 | 0 |
| Table 253 — G/L Entry - VAT Entry Link | WRITE | 1 | 0 |
| Table 254 — VAT Entry | WRITE | 5 | 0 |
| Table 271 — Bank Account Ledger Entry | WRITE | 1 | 0 |
| Table 272 — Check Ledger Entry | WRITE | 2 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 288 — Vendor Bank Account | WRITE | 1 | 0 |
| Table 322 — Tax Detail | WRITE | 1 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 36 — Sales Header | WRITE | 3 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | WRITE | 2 | 0 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | WRITE | 2 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | WRITE | 4 | 0 |
| Table 413 — IC Partner | WRITE | 4 | 0 |
| Table 45 — G/L Register | WRITE | 2 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 460 — Purchase Prepayment % | WRITE | 1 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 3 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | WRITE | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | WRITE | 1 | 1 |
| Table 5601 — FA Ledger Entry | WRITE | 6 | 0 |
| Table 5612 — FA Depreciation Book | WRITE | 1 | 0 |
| Table 5617 — FA Register | WRITE | 2 | 0 |
| Table 5625 — Maintenance Ledger Entry | WRITE | 3 | 0 |
| Table 5637 — FA G/L Posting Buffer | WRITE | 1 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 2 | 0 |
| Table 5802 — Value Entry | WRITE | 1 | 0 |
| Table 5940 — Service Item | WRITE | 2 | 0 |
| Table 5965 — Service Contract Header | WRITE | 2 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 7012 — Purchase Price | WRITE | 2 | 0 |
| Table 7014 — Purchase Line Discount | WRITE | 1 | 0 |
| Table 824 — DO Payment Connection Details | WRITE | 2 | 0 |
| Table 825 — DO Payment Connection Setup | WRITE | 2 | 0 |
| Table 829 — DO Payment Trans. Log Entry | WRITE | 13 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 2 | 0 |
| Table 97 — Comment Line | WRITE | 4 | 0 |
| Table 99 — Item Vendor | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 11.RunCheck | STANDARD_UNCHANGED | Codeunit 408.CheckDimIDComb | MODIFIED_STANDARD |
| Codeunit 11.RunCheck | STANDARD_UNCHANGED | Codeunit 408.CheckDimValuePosting | CHANGED |
| Codeunit 11.RunCheck | STANDARD_UNCHANGED | Codeunit 408.GetDimCombErr | MODIFIED_STANDARD |
| Codeunit 11.RunCheck | STANDARD_UNCHANGED | Codeunit 408.GetDimValuePostingErr | MODIFIED_STANDARD |
| Codeunit 11.RunCheck | STANDARD_UNCHANGED | Codeunit 408.TypeToTableID1 | MODIFIED_STANDARD |
| Codeunit 11.RunCheck | STANDARD_UNCHANGED | Table 18.CheckBlockedCustOnJnls | MODIFIED_STANDARD |
| Codeunit 11.RunCheck | STANDARD_UNCHANGED | Table 23.CheckBlockedVendOnJnls | MODIFIED_STANDARD |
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
| Codeunit 12.CalcApplication | MODIFIED_STANDARD | Table 383.InitDtldCVLedgEntryBuf | STANDARD_UNCHANGED |
| Codeunit 12.CalcCurrencyApplnRounding | MODIFIED_STANDARD | Table 383.InitDtldCVLedgEntryBuf | STANDARD_UNCHANGED |
| Codeunit 12.CalcCurrencyUnrealizedGainLoss | MODIFIED_STANDARD | Table 380.GetUnrealizedGainLossAmount | STANDARD_UNCHANGED |
| Codeunit 12.CalcPmtDisc | MODIFIED_STANDARD | Codeunit 426.CheckCalcPmtDisc | STANDARD_UNCHANGED |
| Codeunit 12.CalcPmtDisc | MODIFIED_STANDARD | Table 383.InitDtldCVLedgEntryBuf | STANDARD_UNCHANGED |
| Codeunit 12.CalcPmtDiscIfAdjVAT | MODIFIED_STANDARD | Table 383.CopyFromCVLedgEntryBuf | STANDARD_UNCHANGED |
| Codeunit 12.CalcPmtDiscIfAdjVAT | MODIFIED_STANDARD | Table 383.CopyPostingGroupsFromVATEntry | STANDARD_UNCHANGED |
| Codeunit 12.CalcPmtDiscIfAdjVAT | MODIFIED_STANDARD | Table 383.InsertDtldCVLedgEntry | STANDARD_UNCHANGED |
| Codeunit 12.CalcPmtDiscTolerance | MODIFIED_STANDARD | Table 383.InitDtldCVLedgEntryBuf | STANDARD_UNCHANGED |
| Codeunit 12.CalcPmtTolerance | MODIFIED_STANDARD | Table 383.InitDtldCVLedgEntryBuf | STANDARD_UNCHANGED |
| Codeunit 12.CalcPmtTolerancePossible | MODIFIED_STANDARD | Codeunit 426.CalcMaxPmtTolerance | STANDARD_UNCHANGED |
| Codeunit 12.CalcVATAmountFromVATEntry | MODIFIED_STANDARD | Table 4.VATRoundingDirection | STANDARD_UNCHANGED |
| Codeunit 12.CaptureOrRefundCreditCardPmnt | MODIFIED_STANDARD | Codeunit 825.CaptureGenJnlLine | STANDARD_UNCHANGED |
| Codeunit 12.CaptureOrRefundCreditCardPmnt | MODIFIED_STANDARD | Codeunit 825.CheckGenJnlLine | STANDARD_UNCHANGED |
| Codeunit 12.CaptureOrRefundCreditCardPmnt | MODIFIED_STANDARD | Codeunit 825.RefundGenJnlLine | STANDARD_UNCHANGED |
| Codeunit 12.CheckDimValueForDisposal | MODIFIED_STANDARD | Codeunit 408.CheckDimValuePosting | CHANGED |
| Codeunit 12.CheckGLAccDimError | MODIFIED_STANDARD | Codeunit 408.CheckDimValuePosting | CHANGED |
| Codeunit 12.Code | MODIFIED_STANDARD | Codeunit 11.RunCheck | STANDARD_UNCHANGED |
| Codeunit 12.Code | MODIFIED_STANDARD | Codeunit 11.SetOverDimErr | STANDARD_UNCHANGED |
| Codeunit 12.CreateGLEntry | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CreateGLEntryBalAcc | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CreateGLEntryForTotalAmounts | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CreateGLEntryFromVATEntry | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CreateGLEntryGainLoss | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CreateGLEntryVAT | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CreateGLEntryVATCollectAdj | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.CustPostApplyCustLedgEntry | MODIFIED_STANDARD | Codeunit 11.RunCheck | STANDARD_UNCHANGED |
| Codeunit 12.CustPostApplyCustLedgEntry | MODIFIED_STANDARD | Codeunit 12.ApplyCustLedgEntry | CHANGED |
| Codeunit 12.CustUnrealizedVAT | MODIFIED_STANDARD | Table 320.GetSalesAccount | STANDARD_UNCHANGED |
| Codeunit 12.CustUnrealizedVAT | MODIFIED_STANDARD | Table 325.GetSalesAccount | STANDARD_UNCHANGED |
| Codeunit 12.FindAmtForAppln | MODIFIED_STANDARD | Codeunit 426.CheckCalcPmtDisc | STANDARD_UNCHANGED |
| Codeunit 12.FinishPosting | MODIFIED_STANDARD | Codeunit 1105.GetGLEntries | STANDARD_UNCHANGED |
| Codeunit 12.Fn_CalcAddCurrFactor | ADDED | Codeunit 12.CalcLCYToAddCurr | MODIFIED_STANDARD |
| Codeunit 12.GetApplnRoundPrecision | CHANGED | Codeunit 12.Code | MODIFIED_STANDARD |
| Codeunit 12.GetDtldCustLedgEntryAccNo | MODIFIED_STANDARD | Table 252.GetSalesPmtDiscountAccount | STANDARD_UNCHANGED |
| Codeunit 12.GetDtldCustLedgEntryAccNo | MODIFIED_STANDARD | Table 252.GetSalesPmtToleranceAccount | STANDARD_UNCHANGED |
| Codeunit 12.GetDtldCustLedgEntryAccNo | MODIFIED_STANDARD | Table 4.GetGainLossAccount | STANDARD_UNCHANGED |
| Codeunit 12.GetDtldVendLedgEntryAccNo | MODIFIED_STANDARD | Table 252.GetPurchPmtDiscountAccount | STANDARD_UNCHANGED |
| Codeunit 12.GetDtldVendLedgEntryAccNo | MODIFIED_STANDARD | Table 252.GetPurchPmtToleranceAccount | STANDARD_UNCHANGED |
| Codeunit 12.GetDtldVendLedgEntryAccNo | MODIFIED_STANDARD | Table 4.GetGainLossAccount | STANDARD_UNCHANGED |
| Codeunit 12.GetDtldVendLedgEntryAccNo | MODIFIED_STANDARD | Table 93.GetApplRoundingAccount | STANDARD_UNCHANGED |
| Codeunit 12.GetDtldVendLedgEntryAccNo | MODIFIED_STANDARD | Table 93.GetPmtDiscountAccount | STANDARD_UNCHANGED |
| Codeunit 12.GetDtldVendLedgEntryAccNo | MODIFIED_STANDARD | Table 93.GetPmtToleranceAccount | STANDARD_UNCHANGED |
| Codeunit 12.GetDtldVendLedgEntryAccNo | MODIFIED_STANDARD | Table 93.GetRoundingAccount | STANDARD_UNCHANGED |
| Codeunit 12.HandleAddCurrResidualGLEntry | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.HandleAddCurrResidualGLEntry | MODIFIED_STANDARD | Table 17.CopyFromGenJnlLine | CHANGED |
| Codeunit 12.InitAmounts | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 12.InitGLEntry | MODIFIED_STANDARD | Table 17.CopyFromGenJnlLine | CHANGED |
| Codeunit 12.InitVAT | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Codeunit 12.InitVAT | MODIFIED_STANDARD | Codeunit 398.ReverseCalculateTax | STANDARD_UNCHANGED |
| Codeunit 12.InitVAT | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 12.InitVAT | MODIFIED_STANDARD | Table 4.VATRoundingDirection | STANDARD_UNCHANGED |
| Codeunit 12.InsertGLEntry | CHANGED | Codeunit 12.HandleAddCurrResidualGLEntry | MODIFIED_STANDARD |
| Codeunit 12.InsertGLEntry | CHANGED | Codeunit 12.TransferCommentLine | ADDED |
| Codeunit 12.InsertGLEntry | CHANGED | Codeunit 12.UpdateCheckAmounts | MODIFIED_STANDARD |
| Codeunit 12.InsertPmtDiscVATForGLEntry | MODIFIED_STANDARD | Table 320.GetPurchAccount | STANDARD_UNCHANGED |
| Codeunit 12.InsertPmtDiscVATForGLEntry | MODIFIED_STANDARD | Table 320.GetRevChargeAccount | STANDARD_UNCHANGED |
| Codeunit 12.InsertPmtDiscVATForGLEntry | MODIFIED_STANDARD | Table 320.GetSalesAccount | STANDARD_UNCHANGED |
| Codeunit 12.InsertPmtDiscVATForGLEntry | MODIFIED_STANDARD | Table 325.GetPurchAccount | STANDARD_UNCHANGED |
| Codeunit 12.InsertPmtDiscVATForGLEntry | MODIFIED_STANDARD | Table 325.GetRevChargeAccount | STANDARD_UNCHANGED |
| Codeunit 12.InsertPmtDiscVATForGLEntry | MODIFIED_STANDARD | Table 325.GetSalesAccount | STANDARD_UNCHANGED |
| Codeunit 12.InsertPmtDiscVATForGLEntry | MODIFIED_STANDARD | Table 383.CopyFromCVLedgEntryBuf | STANDARD_UNCHANGED |
| Codeunit 12.InsertPmtDiscVATForGLEntry | MODIFIED_STANDARD | Table 383.InsertDtldCVLedgEntry | STANDARD_UNCHANGED |
| Codeunit 12.InsertSummarizedVAT | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.InsertVAT | CHANGED | Codeunit 12.Code | MODIFIED_STANDARD |
| Codeunit 12.InsertVAT | CHANGED | Codeunit 12.CreateGLEntry | MODIFIED_STANDARD |
| Codeunit 12.InsertVAT | CHANGED | Codeunit 12.InitGLEntryVAT | MODIFIED_STANDARD |
| Codeunit 12.InsertVAT | CHANGED | Codeunit 12.IsNotPayment | MODIFIED_STANDARD |
| Codeunit 12.InsertVAT | CHANGED | Table 253.InsertLink | STANDARD_UNCHANGED |
| Codeunit 12.InsertVAT | CHANGED | Table 254.CopyFromGenJnlLine | MODIFIED_STANDARD |
| Codeunit 12.InsertVAT | CHANGED | Table 320.GetPurchAccount | STANDARD_UNCHANGED |
| Codeunit 12.InsertVAT | CHANGED | Table 320.GetRevChargeAccount | STANDARD_UNCHANGED |
| Codeunit 12.InsertVAT | CHANGED | Table 320.GetSalesAccount | STANDARD_UNCHANGED |
| Codeunit 12.InsertVAT | CHANGED | Table 325.GetPurchAccount | STANDARD_UNCHANGED |
| Codeunit 12.InsertVAT | CHANGED | Table 325.GetRevChargeAccount | STANDARD_UNCHANGED |
| Codeunit 12.InsertVAT | CHANGED | Table 325.GetSalesAccount | STANDARD_UNCHANGED |
| Codeunit 12.InsertVAT | CHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Codeunit 12.InsertVAT | CHANGED | Table 330.ExchangeRate | MODIFIED_STANDARD |
| Codeunit 12.InsertVATEntriesFromTemp | MODIFIED_STANDARD | Table 253.InsertLink | STANDARD_UNCHANGED |
| Codeunit 12.PostApply | MODIFIED_STANDARD | Codeunit 12.GetApplnRoundPrecision | CHANGED |
| Codeunit 12.PostApply | MODIFIED_STANDARD | Codeunit 426.CalcRemainingPmtDisc | STANDARD_UNCHANGED |
| Codeunit 12.PostBankAcc | CHANGED | Codeunit 12.CreateGLEntryBalAcc | MODIFIED_STANDARD |
| Codeunit 12.PostBankAcc | CHANGED | Codeunit 12.InitCheckLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostBankAcc | CHANGED | Table 271.UpdateDebitCredit | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 11.CheckSalesDocNoIsNotUsed | STANDARD_UNCHANGED |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.CalcPmtDiscPossible | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.CalcPmtTolerancePossible | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.CheckSalesExtDocNo | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.IsNotPayment | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.IsTempGLEntryBufEmpty | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.PostDtldCustLedgEntries | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Codeunit 12.UpdateDOPaymentTransactEntry | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Table 1053.Save | STANDARD_UNCHANGED |
| Codeunit 12.PostCust | CHANGED | Table 18.CheckBlockedCustOnJnls | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Table 379.SetZeroTransNo | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Table 382.CopyFromCustLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Table 382.CopyToCustLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostCust | CHANGED | Table 92.GetReceivablesAccount | MODIFIED_STANDARD |
| Codeunit 12.PostDtldCustLedgEntries | MODIFIED_STANDARD | Codeunit 12.InsertDtldCustLedgEntry | CHANGED |
| Codeunit 12.PostDtldCustVATAdjustment | MODIFIED_STANDARD | Table 320.GetPurchAccount | STANDARD_UNCHANGED |
| Codeunit 12.PostDtldCustVATAdjustment | MODIFIED_STANDARD | Table 325.GetSalesAccount | STANDARD_UNCHANGED |
| Codeunit 12.PostDtldVendLedgEntries | MODIFIED_STANDARD | Table 93.GetPayablesAccount | STANDARD_UNCHANGED |
| Codeunit 12.PostDtldVendVATAdjustment | MODIFIED_STANDARD | Table 320.GetPurchAccount | STANDARD_UNCHANGED |
| Codeunit 12.PostDtldVendVATAdjustment | MODIFIED_STANDARD | Table 320.GetRevChargeAccount | STANDARD_UNCHANGED |
| Codeunit 12.PostDtldVendVATAdjustment | MODIFIED_STANDARD | Table 325.GetPurchAccount | STANDARD_UNCHANGED |
| Codeunit 12.PostDtldVendVATAdjustment | MODIFIED_STANDARD | Table 325.GetRevChargeAccount | STANDARD_UNCHANGED |
| Codeunit 12.PostFixedAsset | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.PostFixedAsset | MODIFIED_STANDARD | Codeunit 12.PostVAT | CHANGED |
| Codeunit 12.PostFixedAsset | MODIFIED_STANDARD | Codeunit 5607.AdjustGLEntry | STANDARD_UNCHANGED |
| Codeunit 12.PostFixedAsset | MODIFIED_STANDARD | Codeunit 5632.FindFirstGLAcc | STANDARD_UNCHANGED |
| Codeunit 12.PostFixedAsset | MODIFIED_STANDARD | Codeunit 5632.GenJnlPostLine | STANDARD_UNCHANGED |
| Codeunit 12.PostFixedAsset | MODIFIED_STANDARD | Codeunit 5632.GetNextGLAcc | STANDARD_UNCHANGED |
| Codeunit 12.PostFixedAsset | MODIFIED_STANDARD | Codeunit 5632.UpdateRegNo | STANDARD_UNCHANGED |
| Codeunit 12.PostGLAcc | MODIFIED_STANDARD | Codeunit 12.InsertGLEntry | CHANGED |
| Codeunit 12.PostGLAcc | MODIFIED_STANDARD | Codeunit 12.PostVAT | CHANGED |
| Codeunit 12.PostGenJnlLine | MODIFIED_STANDARD | Codeunit 12.PostBankAcc | CHANGED |
| Codeunit 12.PostGenJnlLine | MODIFIED_STANDARD | Codeunit 12.PostCust | CHANGED |
| Codeunit 12.PostGenJnlLine | MODIFIED_STANDARD | Codeunit 12.PostVend | CHANGED |
| Codeunit 12.PostJob | MODIFIED_STANDARD | Codeunit 1001.PostGenJnlLine | STANDARD_UNCHANGED |
| Codeunit 12.PostUnapply | MODIFIED_STANDARD | Table 253.InsertLink | STANDARD_UNCHANGED |
| Codeunit 12.PostUnapply | MODIFIED_STANDARD | Table 325.GetPurchAccount | STANDARD_UNCHANGED |
| Codeunit 12.PostUnapply | MODIFIED_STANDARD | Table 325.GetRevChargeAccount | STANDARD_UNCHANGED |
| Codeunit 12.PostUnapply | MODIFIED_STANDARD | Table 325.GetSalesAccount | STANDARD_UNCHANGED |
| Codeunit 12.PostUnrealVATByUnapply | MODIFIED_STANDARD | Table 325.GetPurchAccount | STANDARD_UNCHANGED |
| Codeunit 12.PostUnrealVATByUnapply | MODIFIED_STANDARD | Table 325.GetSalesAccount | STANDARD_UNCHANGED |
| Codeunit 12.PostVAT | CHANGED | Codeunit 12.CalcLCYToAddCurr | MODIFIED_STANDARD |
| Codeunit 12.PostVAT | CHANGED | Codeunit 12.Fn_CalcAddCurrFactor | ADDED |
| Codeunit 12.PostVAT | CHANGED | Codeunit 12.InsertSummarizedVAT | MODIFIED_STANDARD |
| Codeunit 12.PostVAT | CHANGED | Codeunit 398.GetSalesTaxLine | STANDARD_UNCHANGED |
| Codeunit 12.PostVAT | CHANGED | Codeunit 398.InitSalesTaxLines | STANDARD_UNCHANGED |
| Codeunit 12.PostVend | CHANGED | Codeunit 11.CheckPurchDocNoIsNotUsed | STANDARD_UNCHANGED |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.ApplyVendLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.CalcPmtDiscPossible | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.CalcPmtTolerancePossible | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.CheckPurchExtDocNo | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.InitVendLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.IsNotPayment | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.IsTempGLEntryBufEmpty | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Codeunit 12.PostDtldVendLedgEntries | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Table 23.CheckBlockedVendOnJnls | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Table 380.SetZeroTransNo | STANDARD_UNCHANGED |
| Codeunit 12.PostVend | CHANGED | Table 382.CopyFromVendLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Table 382.CopyToVendLedgEntry | MODIFIED_STANDARD |
| Codeunit 12.PostVend | CHANGED | Table 93.GetPayablesAccount | STANDARD_UNCHANGED |
| Codeunit 12.PrepareTempCustLedgEntry | MODIFIED_STANDARD | Codeunit 225.CheckAgainstApplnCurrency | STANDARD_UNCHANGED |
| Codeunit 12.PrepareTempCustLedgEntry | MODIFIED_STANDARD | Codeunit 426.CheckCalcPmtDiscCVCust | STANDARD_UNCHANGED |
| Codeunit 12.PrepareTempVendLedgEntry | MODIFIED_STANDARD | Codeunit 225.CheckAgainstApplnCurrency | STANDARD_UNCHANGED |
| Codeunit 12.PrepareTempVendLedgEntry | MODIFIED_STANDARD | Codeunit 426.CheckCalcPmtDiscCVVend | STANDARD_UNCHANGED |
| Codeunit 12.UnapplyCustLedgEntry | MODIFIED_STANDARD | Table 383.CopyPostingGroupsFromVATEntry | STANDARD_UNCHANGED |
| Codeunit 12.UnapplyCustLedgEntry | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 12.UnapplyVendLedgEntry | MODIFIED_STANDARD | Table 380.SetZeroTransNo | STANDARD_UNCHANGED |
| Codeunit 12.UnapplyVendLedgEntry | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 12.UnapplyVendLedgEntry | MODIFIED_STANDARD | Table 93.GetPayablesAccount | STANDARD_UNCHANGED |
| Codeunit 12.UpdateDOPaymentTransactEntry | MODIFIED_STANDARD | Codeunit 825.UpdateTransactEntryAfterPost | STANDARD_UNCHANGED |
| Codeunit 12.VendPostApplyVendLedgEntry | MODIFIED_STANDARD | Codeunit 11.RunCheck | STANDARD_UNCHANGED |
| Codeunit 12.VendPostApplyVendLedgEntry | MODIFIED_STANDARD | Table 380.SetZeroTransNo | STANDARD_UNCHANGED |
| Codeunit 12.VendPostApplyVendLedgEntry | MODIFIED_STANDARD | Table 93.GetPayablesAccount | STANDARD_UNCHANGED |
| Codeunit 12.VendUnrealizedVAT | MODIFIED_STANDARD | Table 320.GetPurchAccount | STANDARD_UNCHANGED |
| Codeunit 12.VendUnrealizedVAT | MODIFIED_STANDARD | Table 320.GetRevChargeAccount | STANDARD_UNCHANGED |
| Codeunit 12.VendUnrealizedVAT | MODIFIED_STANDARD | Table 325.GetPurchAccount | STANDARD_UNCHANGED |
| Codeunit 12.VendUnrealizedVAT | MODIFIED_STANDARD | Table 325.GetRevChargeAccount | STANDARD_UNCHANGED |
| Codeunit 408.CheckDimValuePosting | CHANGED | Codeunit 408.CheckBlockedDimAndValues | MODIFIED_STANDARD |
| Codeunit 408.CheckDimValuePosting | CHANGED | Table 377.TranslateObject | STANDARD_UNCHANGED |
| Codeunit 426.CheckCalcPmtDiscCVCust | STANDARD_UNCHANGED | Table 382.CopyFromCustLedgEntry | MODIFIED_STANDARD |
| Codeunit 426.CheckCalcPmtDiscCVVend | STANDARD_UNCHANGED | Table 382.CopyFromVendLedgEntry | MODIFIED_STANDARD |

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

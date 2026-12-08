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
  - Evidence: `Codeunit12.txt:4523` — `EXIT(Decimal1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4524` — `EXIT(Decimal2);`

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
  - Evidence: `Codeunit12.txt:4516` — `EXIT(Decimal1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4517` — `EXIT(Decimal2);`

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
  - Evidence: `Codeunit12.txt:2340` — `EXIT;`
- **exit** — IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND
         NOT
         ((Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") AND
          GenJnlLine."Allow Application")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2348` — `EXIT;`
- **exit** — IF (NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2357` — `EXIT;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2361-2364` — `REPEAT
        TempOldCustLedgEntry.CALCFIELDS(
          Amount,"Amount (LCY)","Remaining Amount","Remaining Amt. (LCY)",
          "Original Amount","Original Amt. (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2382` — `OldCustLedgEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2398` — `TempOldCustLedgEntry.DELETE;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (TempOldCustLedgEntry.GETFILTER(Positive) <> '') THEN → IF (TempOldCustLedgEntry.NEXT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2408` — `TempOldCustLedgEntry.SETRANGE(Positive);`
- **record_lookup** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (TempOldCustLedgEntry.GETFILTER(Positive) <> '') THEN → IF (TempOldCustLedgEntry.NEXT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2409` — `TempOldCustLedgEntry.FIND('-');`
- **record_calculation** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (TempOldCustLedgEntry.GETFILTER(Positive) <> '') THEN → IF (TempOldCustLedgEntry.NEXT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2410` — `TempOldCustLedgEntry.CALCFIELDS("Remaining Amount");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2420` — `DtldCVLedgEntryBuf.SETCURRENTKEY("CV Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2421` — `DtldCVLedgEntryBuf.SETRANGE("CV Ledger Entry No.",NewCVLedgEntryBuf."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2422-2424` — `DtldCVLedgEntryBuf.SETRANGE(
        "Entry Type",
        DtldCVLedgEntryBuf."Entry Type"::Application);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2425` — `DtldCVLedgEntryBuf.CALCSUMS("Amount (LCY)",Amount);`
- **record_calculation** — IF (GLSetup."Unrealized VAT" OR
         (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Prepayment)) THEN → IF (IsNotPayment(NewCVLedgEntryBuf."Document Type") AND
           (NewRemainingAmtBeforeAppln - NewCVLedgEntryBuf."Remaining Amount" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2447` — `UnrealizedCustLedgEntry.CALCFIELDS("Amount (LCY)","Original Amt. (LCY)");`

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
  - Evidence: `Codeunit12.txt:2858` — `EXIT;`
- **exit** — IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND
         NOT
         ((Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") AND
          GenJnlLine."Allow Application")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2866` — `EXIT;`
- **exit** — IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2875` — `EXIT;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2879-2882` — `REPEAT
        TempOldVendLedgEntry.CALCFIELDS(
          Amount,"Amount (LCY)","Remaining Amount","Remaining Amt. (LCY)",
          "Original Amount","Original Amt. (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2896` — `OldVendLedgEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2912` — `TempOldVendLedgEntry.DELETE;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (TempOldVendLedgEntry.GETFILTER(Positive) <> '') THEN → IF (TempOldVendLedgEntry.NEXT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2922` — `TempOldVendLedgEntry.SETRANGE(Positive);`
- **record_lookup** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (TempOldVendLedgEntry.GETFILTER(Positive) <> '') THEN → IF (TempOldVendLedgEntry.NEXT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2923` — `TempOldVendLedgEntry.FIND('-');`
- **record_calculation** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (TempOldVendLedgEntry.GETFILTER(Positive) <> '') THEN → IF (TempOldVendLedgEntry.NEXT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2924` — `TempOldVendLedgEntry.CALCFIELDS("Remaining Amount");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2934` — `DtldCVLedgEntryBuf.SETCURRENTKEY("CV Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2935` — `DtldCVLedgEntryBuf.SETRANGE("CV Ledger Entry No.",NewCVLedgEntryBuf."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2936-2938` — `DtldCVLedgEntryBuf.SETRANGE(
        "Entry Type",
        DtldCVLedgEntryBuf."Entry Type"::Application);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2939` — `DtldCVLedgEntryBuf.CALCSUMS("Amount (LCY)",Amount);`
- **record_calculation** — IF (GLSetup."Unrealized VAT" OR
         (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Prepayment)) THEN → IF (IsNotPayment(NewCVLedgEntryBuf."Document Type") AND
           (NewRemainingAmtBeforeAppln - NewCVLedgEntryBuf."Remaining Amount" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2958` — `UnrealizedVendLedgEntry.CALCFIELDS("Amount (LCY)","Original Amt. (LCY)");`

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
  - Evidence: `Codeunit12.txt:4038` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4040` — `AddCurrency.GET(AddCurrencyCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4041` — `AddCurrency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4043-4047` — `EXIT(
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
  - Evidence: `Codeunit12.txt:2240` — `EXIT;`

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
  - Evidence: `Codeunit12.txt:2199` — `EXIT;`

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
  - Evidence: `Codeunit12.txt:2069` — `EXIT;`
- **exit** — IF ((ApplnRounding = 0) OR (ABS(ApplnRounding) > ApplnRoundingPrecision)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2075` — `EXIT;`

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
  - Evidence: `Codeunit12.txt:2180` — `EXIT;`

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
  - Evidence: `Codeunit12.txt:2150` — `EXIT;`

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
  - Evidence: `Codeunit12.txt:4359` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4361` — `EXIT(ExchangeAmtLCYToFCY2(AmountLCY));`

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
  - Evidence: `Codeunit12.txt:1669` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1682` — `VATEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1683` — `VATEntry2.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1684` — `VATEntry2.SETRANGE("Transaction No.",OldCVLedgEntryBuf."Transaction No.");`
- **record_filter** — IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1686` — `VATEntry2.SETRANGE("Entry No.",0,FirstNewVATEntryNo - 1);`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1690-1691` — `REPEAT
          VATPostingSetup.GET(VATEntry2."VAT Bus. Posting Group",VATEntry2."VAT Prod. Posting Group");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN → IF (VATEntry2."VAT Calculation Type" =
             VATEntry2."VAT Calculation Type"::"Sales Tax") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1695` — `TaxJurisdiction.GET(VATEntry2."Tax Jurisdiction Code");`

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
  - Evidence: `Codeunit12.txt:1785` — `EXIT;`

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
  - Evidence: `Codeunit12.txt:1827` — `VATEntry.RESET;`
- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1828` — `VATEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1829` — `VATEntry.SETRANGE("Transaction No.",VATEntry2."Transaction No.");`
- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1830` — `VATEntry.SETRANGE("Sales Tax Connection No.",VATEntry2."Sales Tax Connection No.");`
- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1832-1834` — `REPEAT
              IF VATEntry.Base < 0 THEN
                VATEntry.SETFILTER(Base,'>%1',VATEntry.Base)`
- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1836` — `VATEntry.SETFILTER(Base,'<%1',VATEntry.Base);`
- **record_lookup** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1837` — `UNTIL NOT VATEntry.FINDLAST;`
- **record_filter** — CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1838` — `VATEntry.RESET;`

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
  - Evidence: `Codeunit12.txt:1578` — `EXIT;`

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
  - Evidence: `Codeunit12.txt:4648` — `EXIT;`
- **exit** — IF (AccountNo = BalAccountNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4651` — `EXIT;`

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
  - Evidence: `Codeunit12.txt:4481` — `EXIT(DOPaymentMgt.CaptureGenJnlLine(GenJnlLine));`
- **exit** — CASE ("Document Type") = "Document Type"::Refund (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4483` — `EXIT(DOPaymentMgt.RefundGenJnlLine(GenJnlLine));`
- **error** — CASE ("Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4485` — `ERROR(IncorrectDocTypeErr,"Document Type");`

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
  - Evidence: `Codeunit12.txt:4615` — `ERROR(DimMgt.GetDimValuePostingErr);`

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
  - Evidence: `Codeunit12.txt:4633` — `EXIT;`
- **error** — IF (GenJnlLine."Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4636-4640` — `ERROR(
          DimensionUsedErr,
          GenJnlLine.TABLECAPTION,GenJnlLine."Journal Template Name",
          GenJnlLine."Journal Batch Name",GenJnlLine."Line No.",
          DimMgt.GetDimValuePostingErr);`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4642` — `ERROR(DimMgt.GetDimValuePostingErr);`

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
  - Evidence: `Codeunit12.txt:4414` — `EXIT(NonAddCurrCodeOccured);`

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
  - Evidence: `Codeunit12.txt:4587` — `PurchSetup.GET;`
- **exit** — IF (NOT (PurchSetup."Ext. Doc. No. Mandatory" OR (GenJnlLine."External Document No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4589` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4591` — `GenJnlLine.TESTFIELD("External Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4592` — `OldVendLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4593` — `OldVendLedgEntry.SETRANGE("External Document No.",GenJnlLine."External Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4594` — `OldVendLedgEntry.SETRANGE("Document Type",GenJnlLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4595` — `OldVendLedgEntry.SETRANGE("Vendor No.",GenJnlLine."Account No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4596` — `OldVendLedgEntry.SETRANGE(Reversed,FALSE);`
- **error** — IF (NOT OldVendLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4598-4600` — `ERROR(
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
  - Evidence: `Codeunit12.txt:4568` — `SalesSetup.GET;`
- **exit** — IF (NOT SalesSetup."Ext. Doc. No. Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4570` — `EXIT;`
- **record_validation** — IF (GenJnlLine."Document Type" IN
         [GenJnlLine."Document Type"::Invoice,
          GenJnlLine."Document Type"::"Credit Memo",
          GenJnlLine."Document Type"::Payment,
          GenJnlLine."Document Type"::Refund,
          GenJnlLine."Document Type"::" "]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4579` — `GenJnlLine.TESTFIELD("External Document No.");`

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
  - Evidence: `Codeunit12.txt:126` — `EXIT;`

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
  - Evidence: `Codeunit12.txt:1228` — `TempGLEntryBuf.DELETEALL;`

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
  - Evidence: `Codeunit12.txt:2476` — `Cust.GET(CustLedgEntry."Customer No.");`
- **record_validation** — IF ("Posting Group" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2480` — `Cust.TESTFIELD("Customer Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2483` — `CustPostingGr.GET("Posting Group");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2490-2492` — `CustLedgEntry.CALCFIELDS(
          Amount,"Amount (LCY)","Remaining Amount","Remaining Amt. (LCY)",
          "Original Amount","Original Amt. (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2496` — `CustLedgEntry.MODIFY;`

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
  - Evidence: `Codeunit12.txt:2763` — `VATEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2764` — `VATEntry2.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2765` — `VATEntry2.SETRANGE("Transaction No.",CustLedgEntry2."Transaction No.");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2767-2768` — `REPEAT
          VATPostingSetup.GET(VATEntry2."VAT Bus. Posting Group",VATEntry2."VAT Prod. Posting Group");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2780-2781` — `REPEAT
          VATPostingSetup.GET(VATEntry2."VAT Bus. Posting Group",VATEntry2."VAT Prod. Posting Group");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN → IF (VATPart > 0) THEN → CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2806` — `TaxJurisdiction.GET(VATEntry2."Tax Jurisdiction Code");`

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
  - Evidence: `Codeunit12.txt:4399-4402` — `EXIT(
          ROUND(
            CurrExchRate.ExchangeAmtLCYToFCYOnlyFactor(Amount,CurrencyFactor),
            AddCurrency."Amount Rounding Precision"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4403-4407` — `EXIT(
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
  - Evidence: `Codeunit12.txt:1248` — `GlobalGLEntry.INSERT;`
- **record_write** — IF (TempGLEntryBuf.FINDSET) THEN → IF (GLReg."To Entry No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1254` — `GLReg.INSERT;`
- **record_write** — IF (TempGLEntryBuf.FINDSET) THEN → IF (GLReg."To Entry No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1257` — `GLReg.MODIFY;`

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
  - Evidence: `Codeunit12.txt:4879` — `EXIT(0);`
- **exit** — IF (Numerator <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4882` — `EXIT(Numerator / Denominator)`
- **exit** — IF (Numerator <> 0) ELSE → IF (GLSetup."Additional Reporting Currency" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4887` — `EXIT(0);`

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
  - Evidence: `Codeunit12.txt:4714` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4715` — `EXIT(3);`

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
  - Evidence: `Codeunit12.txt:4871` — `EXIT(ABSMax(NewCVLedgEntryBuf."Remaining Amount",-OldCVLedgEntryBuf."Amount to Apply"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4872` — `EXIT(ABSMin(NewCVLedgEntryBuf."Remaining Amount",-OldCVLedgEntryBuf."Amount to Apply"));`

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
  - Evidence: `Codeunit12.txt:4539` — `EXIT(0);`
- **exit** — IF (ApplnCurrency.GET(CurrencyCode) AND (ApplnCurrency."Appln. Rounding Precision" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4543` — `EXIT(ApplnCurrency."Appln. Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4545` — `EXIT(GLSetup."Appln. Rounding Precision");`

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
  - Evidence: `Codeunit12.txt:4668` — `Currency.GET(CurrencyCode);`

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
  - Evidence: `Codeunit12.txt:4369` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4371` — `AddCurrency.GET(AddCurrencyCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4372` — `AddCurrency.TESTFIELD("Amount Rounding Precision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4373` — `AddCurrency.TESTFIELD("Residual Gains Account");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4374` — `AddCurrency.TESTFIELD("Residual Losses Account");`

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
  - Evidence: `Codeunit12.txt:2685` — `EXIT(Currency.GetGainLossAccount(DtldCVLedgEntryBuf));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2688` — `EXIT(CustPostingGr.GetPmtDiscountAccount(AmountCondition));`
- **record_lookup** — CASE ("Entry Type") = "Entry Type"::"Payment Discount (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2692` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2693` — `EXIT(GenPostingSetup.GetSalesPmtDiscountAccount(AmountCondition AND VATAmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Appln. Rounding" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2696` — `EXIT(CustPostingGr.GetApplRoundingAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Correction of Remaining Amount" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2698` — `EXIT(CustPostingGr.GetRoundingAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2702` — `EXIT(CustPostingGr.GetPmtToleranceAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2704` — `EXIT(CustPostingGr.GetPmtDiscountAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2709` — `EXIT(CustPostingGr.GetPmtToleranceAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2711` — `EXIT(CustPostingGr.GetPmtDiscountAccount(AmountCondition));`
- **record_lookup** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2716` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance (VAT Excl.)" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2719` — `EXIT(GenPostingSetup.GetSalesPmtToleranceAccount(AmountCondition AND VATAmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance (VAT Excl.)" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2721` — `EXIT(GenPostingSetup.GetSalesPmtDiscountAccount(AmountCondition AND VATAmountCondition));`
- **record_lookup** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2726` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance (VAT Excl.)" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2729` — `EXIT(GenPostingSetup.GetSalesPmtToleranceAccount(AmountCondition AND VATAmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance (VAT Excl.)" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2731` — `EXIT(GenPostingSetup.GetSalesPmtDiscountAccount(AmountCondition AND VATAmountCondition));`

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
  - Evidence: `Codeunit12.txt:3195` — `EXIT(Currency.GetGainLossAccount(DtldCVLedgEntryBuf));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3198` — `EXIT(VendPostingGr.GetPmtDiscountAccount(AmountCondition));`
- **record_lookup** — CASE ("Entry Type") = "Entry Type"::"Payment Discount (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3201` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3202` — `EXIT(GenPostingSetup.GetPurchPmtDiscountAccount(AmountCondition AND VATAmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Appln. Rounding" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3205` — `EXIT(VendPostingGr.GetApplRoundingAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Correction of Remaining Amount" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3207` — `EXIT(VendPostingGr.GetRoundingAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3211` — `EXIT(VendPostingGr.GetPmtToleranceAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3213` — `EXIT(VendPostingGr.GetPmtDiscountAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3218` — `EXIT(VendPostingGr.GetPmtToleranceAccount(AmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3220` — `EXIT(VendPostingGr.GetPmtDiscountAccount(AmountCondition));`
- **record_lookup** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3224` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance (VAT Excl.)" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3227` — `EXIT(GenPostingSetup.GetPurchPmtToleranceAccount(AmountCondition AND VATAmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Tolerance (VAT Excl.)" → CASE (GLSetup."Payment Tolerance Posting") = GLSetup."Payment Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3229` — `EXIT(GenPostingSetup.GetPurchPmtDiscountAccount(AmountCondition AND VATAmountCondition));`
- **record_lookup** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3234` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance (VAT Excl.)" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Tolerance Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3237` — `EXIT(GenPostingSetup.GetPurchPmtToleranceAccount(AmountCondition AND VATAmountCondition));`
- **exit** — CASE ("Entry Type") = "Entry Type"::"Payment Discount Tolerance (VAT Excl.)" → CASE (GLSetup."Pmt. Disc. Tolerance Posting") = GLSetup."Pmt. Disc. Tolerance Posting"::"Payment Discount Accounts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3239` — `EXIT(GenPostingSetup.GetPurchPmtDiscountAccount(AmountCondition AND VATAmountCondition));`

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
  - Evidence: `Codeunit12.txt:4551` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4553` — `GLSetup.GET;`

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
  - Evidence: `Codeunit12.txt:4720` — `EXIT(NextEntryNo);`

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
  - Evidence: `Codeunit12.txt:4725` — `EXIT(NextTransactionNo);`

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
  - Evidence: `Codeunit12.txt:4730` — `EXIT(NextVATEntryNo);`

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
  - Evidence: `Codeunit12.txt:4301` — `EXIT(AddCurrAmount);`
- **exit** — IF ((AddCurrencyCode <> '') AND
         (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4303` — `EXIT(ExchangeAmtLCYToFCY2(Amount));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4305` — `EXIT(OldAddCurrAmount);`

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
  - Evidence: `Codeunit12.txt:4314` — `EXIT;`
- **record_lookup** — IF ((GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND
         (TotalAmount = 0) AND (TotalAddCurrAmount <> 0) AND
         CheckNonAddCurrCodeOccurred(GenJnlLine."Source Currency Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4345` — `GLAcc.GET(GLEntry."G/L Account No.");`
- **record_validation** — IF ((GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND
         (TotalAmount = 0) AND (TotalAddCurrAmount <> 0) AND
         CheckNonAddCurrCodeOccurred(GenJnlLine."Source Currency Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4346` — `GLAcc.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF ((GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND
         (TotalAmount = 0) AND (TotalAddCurrAmount <> 0) AND
         CheckNonAddCurrCodeOccurred(GenJnlLine."Source Currency Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4347` — `GLAcc.TESTFIELD("Account Type",GLAcc."Account Type"::Posting);`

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
  - Evidence: `Codeunit12.txt:210` — `Currency.GET("Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:211` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:229` — `EXIT(Currency."Amount Rounding Precision");`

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
  - Evidence: `Codeunit12.txt:1350` — `GLAcc.GET(GLAccNo);`
- **record_validation** — IF (GLAccNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1351` — `GLAcc.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF (GLAccNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1352` — `GLAcc.TESTFIELD("Account Type",GLAcc."Account Type"::Posting);`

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
  - Evidence: `Codeunit12.txt:248-250` — `WITH GenJnlLine DO
        IF "Gen. Posting Type" <> 0 THEN BEGIN // None
          VATPostingSetup.GET("VAT Bus. Posting Group","VAT Prod. Posting Group");`
- **record_validation** — CASE ("VAT Posting") = "VAT Posting"::"Automatic VAT Entry" → CASE ("VAT Calculation Type") = "VAT Calculation Type"::"Full VAT" → CASE ("Gen. Posting Type") = "Gen. Posting Type"::Sale (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:314` — `VATPostingSetup.TESTFIELD("Sales VAT Account");`
- **record_validation** — CASE ("VAT Posting") = "VAT Posting"::"Automatic VAT Entry" → CASE ("VAT Calculation Type") = "VAT Calculation Type"::"Full VAT" → CASE ("Gen. Posting Type") = "Gen. Posting Type"::Purchase (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:319` — `VATPostingSetup.TESTFIELD("Purchase VAT Account");`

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
  - Evidence: `Codeunit12.txt:1419` — `TempGLEntryBuf.INSERT;`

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
  - Evidence: `Codeunit12.txt:1921` — `TempVATEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1922` — `TempVATEntry.SETRANGE("Entry No.",VATEntryModifier,VATEntryModifier + 999999);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1970` — `TempVATEntry.INSERT;`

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
  - Evidence: `Codeunit12.txt:733` — `TempGLEntryVAT.DELETEALL;`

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
  - Evidence: `Codeunit12.txt:543` — `TaxJurisdiction.GET(TaxDetail."Tax Jurisdiction Code");`
- **record_write** — IF ("Gen. Posting Type" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:651` — `VATEntry.INSERT;`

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
  - Evidence: `Codeunit12.txt:4444` — `TempVATEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4445` — `TempVATEntry.SETRANGE("Gen. Bus. Posting Group",GLEntry."Gen. Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4446` — `TempVATEntry.SETRANGE("Gen. Prod. Posting Group",GLEntry."Gen. Prod. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4447` — `TempVATEntry.SETRANGE("VAT Bus. Posting Group",GLEntry."VAT Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4448` — `TempVATEntry.SETRANGE("VAT Prod. Posting Group",GLEntry."VAT Prod. Posting Group");`
- **record_filter** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Payment Discount (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4451` — `TempVATEntry.SETRANGE("Entry No.",0,999999);`
- **record_filter** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Payment Discount Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4453` — `TempVATEntry.SETRANGE("Entry No.",1000000,1999999);`
- **record_filter** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Payment Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4455` — `TempVATEntry.SETRANGE("Entry No.",2000000,2999999)`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4461` — `VATEntry.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4469` — `TempVATEntry.DELETEALL;`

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
  - Evidence: `Codeunit12.txt:4740-4743` — `EXIT(DocumentType IN [DocumentType::Invoice,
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
  - Evidence: `Codeunit12.txt:4748` — `EXIT(TempGLEntryBuf.ISEMPTY);`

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
  - Evidence: `Codeunit12.txt:4755-4757` — `EXIT(EntryType IN [DtldCVLedgEntryBuf."Entry Type"::"Payment Discount (VAT Adjustment)",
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
  - Evidence: `Codeunit12.txt:4764-4766` — `EXIT(EntryType IN [DtldCVLedgEntryBuf."Entry Type"::"Payment Discount (VAT Excl.)",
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
  - Evidence: `Codeunit12.txt:944-945` — `WITH GenJnlLine DO BEGIN
        BankAcc.GET("Account No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:946` — `BankAcc.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF ("Currency Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:948` — `BankAcc.TESTFIELD("Currency Code",'')`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:953` — `BankAcc.TESTFIELD("Bank Acc. Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:954` — `BankAccPostingGr.GET(BankAcc."Bank Acc. Posting Group");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:971` — `BankAccLedgEntry.INSERT;`
- **error** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → IF (BankAcc."Currency Code" <> "Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:983` — `ERROR(BankPaymentTypeMustNotBeFilledErr);`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Computer Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:989` — `CheckLedgEntry.RESET;`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Computer Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:991` — `CheckLedgEntry.SETCURRENTKEY("Bank Account No.","Entry Status","Document No.");`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Computer Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:992` — `CheckLedgEntry.SETRANGE("Bank Account No.","Account No.");`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Computer Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:993` — `CheckLedgEntry.SETRANGE("Entry Status",CheckLedgEntry."Entry Status"::Printed);`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Computer Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:995` — `CheckLedgEntry.SETRANGE("Document No.","Document No.");`
- **record_write** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Computer Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1001` — `CheckLedgEntry2.MODIFY;`
- **error** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" → IF ("Document No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1007` — `ERROR(DocNoMustBeEnteredErr,"Bank Payment Type");`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1008` — `CheckLedgEntry.RESET;`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1017` — `CheckLedgEntry.SETRANGE("Bank Account No.","Account No.");`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1018-1022` — `CheckLedgEntry.SETFILTER(
                  "Entry Status",'%1|%2|%3',
                  CheckLedgEntry."Entry Status"::Printed,
                  CheckLedgEntry."Entry Status"::Posted,
                  CheckLedgEntry."Entry Status"::"Financially Voided");`
- **record_filter** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1024` — `CheckLedgEntry.SETRANGE("Document No.","Document No.");`
- **error** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" → IF (CheckLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1026` — `ERROR(CheckAlreadyExistsErr,"Document No.");`
- **record_write** — IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) THEN → CASE ("Bank Payment Type") = "Bank Payment Type"::"Manual Check" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1035` — `CheckLedgEntry.INSERT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1041` — `BankAccPostingGr.TESTFIELD("G/L Bank Account No.");`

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
  - Evidence: `Codeunit12.txt:791-792` — `WITH GenJnlLine DO BEGIN
        Cust.GET("Account No.");`
- **record_validation** — IF ("Posting Group" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:796` — `Cust.TESTFIELD("Customer Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:799` — `CustPostingGr.GET("Posting Group");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:812` — `TempDtldCVLedgEntryBuf.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:845` — `CustLedgEntry.INSERT;`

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
  - Evidence: `Codeunit12.txt:4705` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4708` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit12.txt:2599` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2606` — `DtldCVLedgEntryBuf.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2632` — `DtldLedgEntryInserted := NOT DtldCVLedgEntryBuf.ISEMPTY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2633` — `DtldCVLedgEntryBuf.DELETEALL;`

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
  - Evidence: `Codeunit12.txt:2652` — `EXIT;`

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
  - Evidence: `Codeunit12.txt:3316-3317` — `WITH DtldCVLedgEntryBuf DO BEGIN
        VATEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3318` — `VATEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3319` — `VATEntry.SETRANGE("Transaction No.",OriginalTransactionNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3320` — `VATEntry.SETRANGE("VAT Bus. Posting Group","VAT Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3321` — `VATEntry.SETRANGE("VAT Prod. Posting Group","VAT Prod. Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3322` — `VATEntry.FINDFIRST;`
- **record_lookup** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
          VATPostingSetup."VAT Calculation Type"::"Full VAT" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3328` — `VATPostingSetup.GET("VAT Bus. Posting Group","VAT Prod. Posting Group");`
- **record_validation** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
          VATPostingSetup."VAT Calculation Type"::"Full VAT" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3329` — `VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");`
- **record_lookup** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3338` — `TaxJurisdiction.GET("Tax Jurisdiction Code");`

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
  - Evidence: `Codeunit12.txt:3109` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3116` — `DtldCVLedgEntryBuf.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3142` — `DtldLedgEntryInserted := NOT DtldCVLedgEntryBuf.ISEMPTY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3143` — `DtldCVLedgEntryBuf.DELETEALL;`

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
  - Evidence: `Codeunit12.txt:3162` — `EXIT;`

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
  - Evidence: `Codeunit12.txt:3351-3352` — `WITH DtldCVLedgEntryBuf DO BEGIN
        VATEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3353` — `VATEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3354` — `VATEntry.SETRANGE("Transaction No.",OriginalTransactionNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3355` — `VATEntry.SETRANGE("VAT Bus. Posting Group","VAT Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3356` — `VATEntry.SETRANGE("VAT Prod. Posting Group","VAT Prod. Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3357` — `VATEntry.FINDFIRST;`
- **record_lookup** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
          VATPostingSetup."VAT Calculation Type"::"Full VAT" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3363` — `VATPostingSetup.GET("VAT Bus. Posting Group","VAT Prod. Posting Group");`
- **record_validation** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
          VATPostingSetup."VAT Calculation Type"::"Full VAT" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3364` — `VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");`
- **record_lookup** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3370` — `VATPostingSetup.GET("VAT Bus. Posting Group","VAT Prod. Posting Group");`
- **record_validation** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3371` — `VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");`
- **record_lookup** — CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3379` — `TaxJurisdiction.GET("Tax Jurisdiction Code");`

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
  - Evidence: `Codeunit12.txt:1111` — `FAGLPostBuf.INSERT;`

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
  - Evidence: `Codeunit12.txt:745-746` — `WITH GenJnlLine DO BEGIN
        GLAcc.GET("Account No.");`
- **record_validation** — IF (NOT "System-Created Entry") THEN → IF ("Posting Date" = NORMALDATE("Posting Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:753` — `GLAcc.TESTFIELD("Direct Posting",TRUE);`
- **error** — IF (GLAcc."Omit Default Descr. in Jnl.") THEN → IF (DELCHR(Description,'=',' ') = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:756-760` — `ERROR(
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
  - Evidence: `Codeunit12.txt:1131-1133` — `WITH GenJnlLine DO BEGIN
        IF "Account No." <> ICPartner.Code THEN
          ICPartner.GET("Account No.");`
- **record_validation** — IF (("Document Type" = "Document Type"::"Credit Memo") XOR (Amount > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1135` — `ICPartner.TESTFIELD("Receivables Account");`
- **record_validation** — IF (("Document Type" = "Document Type"::"Credit Memo") XOR (Amount > 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1138` — `ICPartner.TESTFIELD("Payables Account");`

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
  - Evidence: `Codeunit12.txt:3971` — `VATEntry.SETCURRENTKEY(Type,"Bill-to/Pay-to No.","Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3972` — `VATEntry.SETRANGE(Type,VATEntryType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3973` — `VATEntry.SETRANGE("Bill-to/Pay-to No.",BilltoPaytoNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3974` — `VATEntry.SETRANGE("Transaction No.",TransactionNo);`
- **record_lookup** — IF (VATEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3976` — `VATPostingSetup.GET(VATEntry."VAT Bus. Posting Group",VATEntry."VAT Prod. Posting Group");`
- **record_lookup** — IF (VATEntry.FINDSET) THEN → IF (VATEntry."Unrealized VAT Entry No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3985` — `VATPostingSetup.GET(VATEntry."VAT Bus. Posting Group",VATEntry."VAT Prod. Posting Group");`
- **record_validation** — IF (VATEntry.FINDSET) THEN → IF (VATEntry."Unrealized VAT Entry No." <> 0) THEN → IF (VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) ELSE → IF (VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4001` — `VATEntry.TESTFIELD("Tax Jurisdiction Code");`
- **record_lookup** — IF (VATEntry.FINDSET) THEN → IF (VATEntry."Unrealized VAT Entry No." <> 0) THEN → IF (VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) ELSE → IF (VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4002` — `TaxJurisdiction.GET(VATEntry."Tax Jurisdiction Code");`
- **record_write** — IF (VATEntry.FINDSET) THEN → IF (VATEntry."Unrealized VAT Entry No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4007` — `VATEntry2.INSERT;`
- **record_write** — IF (VATEntry.FINDSET) THEN → IF (VATEntry."Unrealized VAT Entry No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4010` — `TempVATEntry.DELETE;`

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
  - Evidence: `Codeunit12.txt:3546` — `VATEntry.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3557` — `VATEntry2.MODIFY;`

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
  - Evidence: `Codeunit12.txt:871-872` — `WITH GenJnlLine DO BEGIN
        Vend.GET("Account No.");`
- **record_validation** — IF ("Posting Group" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:876` — `Vend.TESTFIELD("Vendor Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:879` — `VendPostingGr.GET("Posting Group");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:892` — `TempDtldCVLedgEntryBuf.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:925` — `VendLedgEntry.INSERT;`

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
  - Evidence: `Codeunit12.txt:2520` — `OldCustLedgEntry.RESET;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2521` — `OldCustLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2522` — `OldCustLedgEntry.SETRANGE("Document No.",GenJnlLine."Applies-to Doc. No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2523` — `OldCustLedgEntry.SETRANGE("Document Type",GenJnlLine."Applies-to Doc. Type");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2524` — `OldCustLedgEntry.SETRANGE("Customer No.",NewCVLedgEntryBuf."CV No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2525` — `OldCustLedgEntry.SETRANGE(Open,TRUE);`
- **record_lookup** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2527` — `OldCustLedgEntry.FINDFIRST;`
- **record_validation** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2528` — `OldCustLedgEntry.TESTFIELD(Positive,NOT NewCVLedgEntryBuf.Positive);`
- **record_write** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2534` — `TempOldCustLedgEntry.INSERT;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2537` — `OldCustLedgEntry.RESET;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2538` — `OldCustLedgEntry.SETCURRENTKEY("Customer No.","Applies-to ID",Open,Positive,"Due Date");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2539` — `TempOldCustLedgEntry.SETCURRENTKEY("Customer No.","Applies-to ID",Open,Positive,"Due Date");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2540` — `OldCustLedgEntry.SETRANGE("Customer No.",NewCVLedgEntryBuf."CV No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2541` — `OldCustLedgEntry.SETRANGE("Applies-to ID",GenJnlLine."Applies-to ID");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2542` — `OldCustLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2543` — `OldCustLedgEntry.SETFILTER("Entry No.",'<>%1',NewCVLedgEntryBuf."Entry No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2545` — `OldCustLedgEntry.SETFILTER("Amount to Apply",'<>%1',0);`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2548` — `OldCustLedgEntry.SETFILTER("Posting Date",'..%1',GenJnlLine."Posting Date");`
- **record_lookup** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2551` — `SalesSetup.GET;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2553` — `OldCustLedgEntry.SETRANGE("Currency Code",NewCVLedgEntryBuf."Currency Code");`
- **record_write** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2562` — `TempOldCustLedgEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2566` — `TempOldCustLedgEntry.SETRANGE(Positive,NewCVLedgEntryBuf."Remaining Amount" > 0);`
- **record_filter** — IF (TempOldCustLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2570` — `TempOldCustLedgEntry.SETRANGE(Positive);`
- **record_lookup** — IF (TempOldCustLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2571` — `TempOldCustLedgEntry.FIND('-');`
- **record_calculation** — IF (TempOldCustLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2572-2573` — `REPEAT
            TempOldCustLedgEntry.CALCFIELDS("Remaining Amount");`
- **record_filter** — IF (TempOldCustLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2580` — `TempOldCustLedgEntry.SETRANGE(Positive,RemainingAmount < 0);`
- **record_filter** — IF (TempOldCustLedgEntry.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2582` — `TempOldCustLedgEntry.SETRANGE(Positive);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2584` — `EXIT(TempOldCustLedgEntry.FIND('-'));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2584` — `EXIT(TempOldCustLedgEntry.FIND('-'));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2586` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit12.txt:3032` — `OldVendLedgEntry.RESET;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3033` — `OldVendLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3034` — `OldVendLedgEntry.SETRANGE("Document No.",GenJnlLine."Applies-to Doc. No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3035` — `OldVendLedgEntry.SETRANGE("Document Type",GenJnlLine."Applies-to Doc. Type");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3036` — `OldVendLedgEntry.SETRANGE("Vendor No.",NewCVLedgEntryBuf."CV No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3037` — `OldVendLedgEntry.SETRANGE(Open,TRUE);`
- **record_lookup** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3038` — `OldVendLedgEntry.FINDFIRST;`
- **record_validation** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3039` — `OldVendLedgEntry.TESTFIELD(Positive,NOT NewCVLedgEntryBuf.Positive);`
- **record_write** — IF (GenJnlLine."Applies-to Doc. No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3045` — `TempOldVendLedgEntry.INSERT;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3048` — `OldVendLedgEntry.RESET;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3049` — `OldVendLedgEntry.SETCURRENTKEY("Vendor No.","Applies-to ID",Open,Positive,"Due Date");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3050` — `TempOldVendLedgEntry.SETCURRENTKEY("Vendor No.","Applies-to ID",Open,Positive,"Due Date");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3051` — `OldVendLedgEntry.SETRANGE("Vendor No.",NewCVLedgEntryBuf."CV No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3052` — `OldVendLedgEntry.SETRANGE("Applies-to ID",GenJnlLine."Applies-to ID");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3053` — `OldVendLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3054` — `OldVendLedgEntry.SETFILTER("Entry No.",'<>%1',NewCVLedgEntryBuf."Entry No.");`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3056` — `OldVendLedgEntry.SETFILTER("Amount to Apply",'<>%1',0);`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3059` — `OldVendLedgEntry.SETFILTER("Posting Date",'..%1',GenJnlLine."Posting Date");`
- **record_lookup** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3062` — `PurchSetup.GET;`
- **record_filter** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE → IF (PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3064` — `OldVendLedgEntry.SETRANGE("Currency Code",NewCVLedgEntryBuf."Currency Code");`
- **record_write** — IF (GenJnlLine."Applies-to Doc. No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3073` — `TempOldVendLedgEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3077` — `TempOldVendLedgEntry.SETRANGE(Positive,NewCVLedgEntryBuf."Remaining Amount" > 0);`
- **record_filter** — IF (TempOldVendLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3081` — `TempOldVendLedgEntry.SETRANGE(Positive);`
- **record_lookup** — IF (TempOldVendLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3082` — `TempOldVendLedgEntry.FIND('-');`
- **record_calculation** — IF (TempOldVendLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3083-3084` — `REPEAT
            TempOldVendLedgEntry.CALCFIELDS("Remaining Amount");`
- **record_filter** — IF (TempOldVendLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3091` — `TempOldVendLedgEntry.SETRANGE(Positive,RemainingAmount < 0);`
- **record_filter** — IF (TempOldVendLedgEntry.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3093` — `TempOldVendLedgEntry.SETRANGE(Positive);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3094` — `EXIT(TempOldVendLedgEntry.FIND('-'));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3094` — `EXIT(TempOldVendLedgEntry.FIND('-'));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3096` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit12.txt:4158` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4160` — `TempVATEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4161` — `TempVATEntry.SETRANGE("Entry No.",0,999999);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4162` — `TempVATEntry.SETRANGE("Gen. Bus. Posting Group",DtldCVLedgEntryBuf."Gen. Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4163` — `TempVATEntry.SETRANGE("Gen. Prod. Posting Group",DtldCVLedgEntryBuf."Gen. Prod. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4164` — `TempVATEntry.SETRANGE("VAT Bus. Posting Group",DtldCVLedgEntryBuf."VAT Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4165` — `TempVATEntry.SETRANGE("VAT Prod. Posting Group",DtldCVLedgEntryBuf."VAT Prod. Posting Group");`
- **record_filter** — IF (i > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4181` — `TempVATEntry.RESET;`
- **record_filter** — IF (i > 0) THEN → IF (i > 1) THEN → IF (EntryNoBegin[i - 1] < TempVATEntry."Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4184` — `TempVATEntry.SETRANGE("Entry No.",EntryNoBegin[i - 1],TempVATEntry."Entry No.")`
- **record_filter** — IF (i > 0) THEN → IF (i > 1) THEN → IF (EntryNoBegin[i - 1] < TempVATEntry."Entry No.") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4186` — `TempVATEntry.SETRANGE("Entry No.",TempVATEntry."Entry No.",EntryNoBegin[i - 1]);`
- **record_filter** — IF (i > 0) THEN → IF (i > 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4188` — `TempVATEntry.SETRANGE("Entry No.",TempVATEntry."Entry No.");`
- **record_lookup** — IF (i > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4189` — `TempVATEntry.FINDSET;`
- **record_write** — IF (i > 0) THEN → CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Payment Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4194` — `TempVATEntry.RENAME(TempVATEntry."Entry No." + 2000000);`
- **record_write** — IF (i > 0) THEN → CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Payment Discount Tolerance (VAT Excl.)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4196` — `TempVATEntry.RENAME(TempVATEntry."Entry No." + 1000000);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4204` — `TempVATEntry.SETRANGE("Entry No.",0,999999);`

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
  - Evidence: `Codeunit12.txt:108` — `EXIT(GLEntryNo);`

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
  - Evidence: `Codeunit12.txt:118` — `EXIT(GLEntryNo);`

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
  - Evidence: `Codeunit12.txt:1176` — `AccountingPeriod.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1177` — `AccountingPeriod.SETCURRENTKEY(Closed);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1178` — `AccountingPeriod.SETRANGE(Closed,FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1179` — `AccountingPeriod.FINDFIRST;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1209` — `TempGLEntryBuf.DELETEALL;`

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
  - Evidence: `Codeunit12.txt:714` — `TempGLEntryVAT.MODIFY;`
- **record_write** — IF (NOT InsertedTempVAT OR NOT SummarizeGLEntries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:722` — `TempGLEntryVAT.INSERT;`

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
  - Evidence: `Codeunit12.txt:4430` — `EXIT(TotalVATAmount);`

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
  - Evidence: `Codeunit12.txt:4897-4898` — `WITH GenJnlLine DO BEGIN
        lRec_GenJnlLine_Comment.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4899` — `lRec_GenJnlLine_Comment.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4900` — `lRec_GenJnlLine_Comment.SETRANGE("Journal Batch Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4901` — `lRec_GenJnlLine_Comment.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4902` — `lRec_GenJnlLine_Comment.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4903` — `lRec_GenJnlLine_Comment.SETRANGE("Document Line No.","Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4916` — `lRec_GLEntry_Comment.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4918` — `lRec_GenJnlLine_Comment.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4919` — `lRec_GenJnlLine_Comment.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4920` — `lRec_GenJnlLine_Comment.SETRANGE("Journal Batch Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4921` — `lRec_GenJnlLine_Comment.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4922` — `lRec_GenJnlLine_Comment.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4923` — `lRec_GenJnlLine_Comment.SETRANGE("Document Line No.","Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4924` — `lRec_GenJnlLine_Comment.DELETEALL;`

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
  - Evidence: `Codeunit12.txt:3650` — `Cust.GET(DtldCustLedgEntry."Customer No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3652` — `CustPostingGr.GET(GenJnlLine."Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3659` — `DtldCustLedgEntry.TESTFIELD("Entry Type",DtldCustLedgEntry."Entry Type"::Application);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3661` — `DtldCustLedgEntry2.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3662` — `DtldCustLedgEntry2.FINDLAST;`
- **record_filter** — IF (DtldCustLedgEntry."Transaction No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3665` — `DtldCustLedgEntry2.SETCURRENTKEY("Application No.","Customer No.","Entry Type");`
- **record_filter** — IF (DtldCustLedgEntry."Transaction No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3666` — `DtldCustLedgEntry2.SETRANGE("Application No.",DtldCustLedgEntry."Application No.");`
- **record_filter** — IF (DtldCustLedgEntry."Transaction No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3668` — `DtldCustLedgEntry2.SETCURRENTKEY("Transaction No.","Customer No.","Entry Type");`
- **record_filter** — IF (DtldCustLedgEntry."Transaction No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3669` — `DtldCustLedgEntry2.SETRANGE("Transaction No.",DtldCustLedgEntry."Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3671` — `DtldCustLedgEntry2.SETRANGE("Customer No.",DtldCustLedgEntry."Customer No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3672` — `DtldCustLedgEntry2.SETFILTER("Entry Type",'>%1',DtldCustLedgEntry."Entry Type"::"Initial Entry");`
- **record_lookup** — IF (DtldCustLedgEntry."Transaction No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3675` — `DtldCustLedgEntry2.FINDSET;`
- **record_validation** — IF (DtldCustLedgEntry."Transaction No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3676-3677` — `REPEAT
          DtldCustLedgEntry2.TESTFIELD(Unapplied,FALSE);`
- **record_lookup** — IF (DtldCustLedgEntry."Transaction No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3686` — `DtldCustLedgEntry2.FINDSET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3696` — `DtldCustLedgEntry2.FINDSET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3697` — `TempInvPostBuf.DELETEALL;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3698-3699` — `REPEAT
        DtldCustLedgEntry2.TESTFIELD(Unapplied,FALSE);`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3708` — `TempVATEntry2.SETRANGE("VAT Bus. Posting Group",DtldCustLedgEntry2."VAT Bus. Posting Group");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3709` — `TempVATEntry2.SETRANGE("VAT Prod. Posting Group",DtldCustLedgEntry2."VAT Prod. Posting Group");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3710` — `TempVATEntry2.SETRANGE("Gen. Prod. Posting Group",DtldCustLedgEntry2."Gen. Prod. Posting Group");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3712` — `TempVATEntry2.RESET;`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3721` — `VATEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3722` — `VATEntry.SETRANGE("Transaction No.",DtldCustLedgEntry2."Transaction No.");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3723` — `VATEntry.SETRANGE("VAT Bus. Posting Group",DtldCustLedgEntry2."VAT Bus. Posting Group");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3724` — `VATEntry.SETRANGE("VAT Prod. Posting Group",DtldCustLedgEntry2."VAT Prod. Posting Group");`
- **record_filter** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3725` — `VATEntry.SETRANGE("Gen. Prod. Posting Group",DtldCustLedgEntry2."Gen. Prod. Posting Group");`
- **record_write** — IF ((DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3734` — `TempVATEntry2.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3755` — `DtldCustLedgEntry2.MODIFY;`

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
  - Evidence: `Codeunit12.txt:3797` — `Vend.GET(DtldVendLedgEntry."Vendor No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3799` — `VendPostingGr.GET(GenJnlLine."Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3806` — `DtldVendLedgEntry.TESTFIELD("Entry Type",DtldVendLedgEntry."Entry Type"::Application);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3808` — `DtldVendLedgEntry2.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3809` — `DtldVendLedgEntry2.FINDLAST;`
- **record_filter** — IF (DtldVendLedgEntry."Transaction No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3812` — `DtldVendLedgEntry2.SETCURRENTKEY("Application No.","Vendor No.","Entry Type");`
- **record_filter** — IF (DtldVendLedgEntry."Transaction No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3813` — `DtldVendLedgEntry2.SETRANGE("Application No.",DtldVendLedgEntry."Application No.");`
- **record_filter** — IF (DtldVendLedgEntry."Transaction No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3815` — `DtldVendLedgEntry2.SETCURRENTKEY("Transaction No.","Vendor No.","Entry Type");`
- **record_filter** — IF (DtldVendLedgEntry."Transaction No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3816` — `DtldVendLedgEntry2.SETRANGE("Transaction No.",DtldVendLedgEntry."Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3818` — `DtldVendLedgEntry2.SETRANGE("Vendor No.",DtldVendLedgEntry."Vendor No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3819` — `DtldVendLedgEntry2.SETFILTER("Entry Type",'>%1',DtldVendLedgEntry."Entry Type"::"Initial Entry");`
- **record_lookup** — IF (DtldVendLedgEntry."Transaction No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3822` — `DtldVendLedgEntry2.FINDSET;`
- **record_validation** — IF (DtldVendLedgEntry."Transaction No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3823-3824` — `REPEAT
          DtldVendLedgEntry2.TESTFIELD(Unapplied,FALSE);`
- **record_lookup** — IF (DtldVendLedgEntry."Transaction No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3833` — `DtldVendLedgEntry2.FINDSET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3842` — `DtldVendLedgEntry2.FINDSET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3843` — `TempInvPostBuf.DELETEALL;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3844-3845` — `REPEAT
        DtldVendLedgEntry2.TESTFIELD(Unapplied,FALSE);`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3854` — `TempVATEntry2.SETRANGE("VAT Bus. Posting Group",DtldVendLedgEntry2."VAT Bus. Posting Group");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3855` — `TempVATEntry2.SETRANGE("VAT Prod. Posting Group",DtldVendLedgEntry2."VAT Prod. Posting Group");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3856` — `TempVATEntry2.SETRANGE("Gen. Prod. Posting Group",DtldVendLedgEntry2."Gen. Prod. Posting Group");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3858` — `TempVATEntry2.RESET;`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3867` — `VATEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3868` — `VATEntry.SETRANGE("Transaction No.",DtldVendLedgEntry2."Transaction No.");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3869` — `VATEntry.SETRANGE("VAT Bus. Posting Group",DtldVendLedgEntry2."VAT Bus. Posting Group");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3870` — `VATEntry.SETRANGE("VAT Prod. Posting Group",DtldVendLedgEntry2."VAT Prod. Posting Group");`
- **record_filter** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN → IF (NOT TempVATEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3871` — `VATEntry.SETRANGE("Gen. Prod. Posting Group",DtldVendLedgEntry2."Gen. Prod. Posting Group");`
- **record_write** — IF ((DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3880` — `TempVATEntry2.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3901` — `DtldVendLedgEntry2.MODIFY;`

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
  - Evidence: `Codeunit12.txt:4273-4275` — `WITH CVLedgEntryBuf DO BEGIN
        IF CustLedgEntry.GET("Closed by Entry No.") THEN BEGIN
          CVLedgEntryBuf2.TRANSFERFIELDS(CustLedgEntry);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4278` — `CustLedgEntry.SETCURRENTKEY("Closed by Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4279` — `CustLedgEntry.SETRANGE("Closed by Entry No.","Entry No.");`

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
  - Evidence: `Codeunit12.txt:4222` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4224` — `CustLedgEntry.GET(DtldCustLedgEntry."Cust. Ledger Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4240` — `CustLedgEntry.MODIFY;`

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
  - Evidence: `Codeunit12.txt:4495-4497` — `WITH GenJnlLine DO BEGIN
        IF CustLedgEntryNo = 0 THEN
          EXIT;`
- **error** — IF (CrCardTransactionEntryNo <> 0) THEN → CASE ("Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4506` — `ERROR(IncorrectDocTypeErr,"Document Type");`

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
  - Evidence: `Codeunit12.txt:4248` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4250` — `VendLedgEntry.GET(DtldVendLedgEntry."Vendor Ledger Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4265` — `VendLedgEntry.MODIFY;`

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
  - Evidence: `Codeunit12.txt:2987` — `Vend.GET(VendLedgEntry."Vendor No.");`
- **record_validation** — IF ("Posting Group" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2991` — `Vend.TESTFIELD("Vendor Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:2994` — `VendPostingGr.GET("Posting Group");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3001-3003` — `VendLedgEntry.CALCFIELDS(
          Amount,"Amount (LCY)","Remaining Amount","Remaining Amt. (LCY)",
          "Original Amount","Original Amt. (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3008` — `VendLedgEntry.MODIFY(TRUE);`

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
  - Evidence: `Codeunit12.txt:3412` — `VATEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3413` — `VATEntry2.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3414` — `VATEntry2.SETRANGE("Transaction No.",VendLedgEntry2."Transaction No.");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3417-3418` — `REPEAT
          VATPostingSetup.GET(VATEntry2."VAT Bus. Posting Group",VATEntry2."VAT Prod. Posting Group");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3430-3431` — `REPEAT
          VATPostingSetup.GET(VATEntry2."VAT Bus. Posting Group",VATEntry2."VAT Prod. Posting Group");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN → IF (VATPart > 0) THEN → CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" → IF ((VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3462` — `TaxJurisdiction.GET(VATEntry2."Tax Jurisdiction Code");`
- **record_lookup** — IF (VATEntry2.FINDSET) THEN → IF (VATPart > 0) THEN → CASE (VATEntry2."VAT Calculation Type") = VATEntry2."VAT Calculation Type"::"Sales Tax" → IF ((VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:3468` — `TaxJurisdiction.GET(VATEntry2."Tax Jurisdiction Code");`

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
  - Evidence: `Codeunit1001.txt:244` — `EXIT;`
- **exit** — IF (GenJnlLine."Job No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1001.txt:246` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1001.txt:247` — `SourceCodeSetup.GET;`
- **exit** — IF (GenJnlLine."Source Code" = SourceCodeSetup."Job G/L WIP") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1001.txt:249` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1001.txt:250` — `GenJnlLine.TESTFIELD("Job Task No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1001.txt:251` — `GenJnlLine.TESTFIELD("Job Quantity");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1001.txt:254` — `Job.GET(GenJnlLine."Job No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1001.txt:255` — `GenJnlLine.TESTFIELD("Job Currency Code",Job."Currency Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1001.txt:256` — `JT.GET(GenJnlLine."Job No.",GenJnlLine."Job Task No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1001.txt:257` — `JT.TESTFIELD("Job Task Type",JT."Job Task Type"::Posting);`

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
  - Evidence: `Codeunit11.txt:431` — `OldVendLedgEntry.SETRANGE("Document No.",DocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:432` — `OldVendLedgEntry.SETRANGE("Document Type",DocType);`
- **error** — IF (OldVendLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:434` — `ERROR(PurchDocAlreadyExistsErr,OldVendLedgEntry."Document Type",DocNo);`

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
  - Evidence: `Codeunit11.txt:421` — `OldCustLedgEntry.SETRANGE("Document No.",DocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:422` — `OldCustLedgEntry.SETRANGE("Document Type",DocType);`
- **error** — IF (OldCustLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:424` — `ERROR(SalesDocAlreadyExistsErr,OldCustLedgEntry."Document Type",DocNo);`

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
  - Evidence: `Codeunit11.txt:59-61` — `WITH GenJnlLine DO BEGIN
        IF EmptyLine THEN
          EXIT;`
- **record_lookup** — IF ("Posting Date" <> NORMALDATE("Posting Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:73` — `AccountingPeriod.GET(NORMALDATE("Posting Date") + 1);`
- **record_validation** — IF ("Posting Date" <> NORMALDATE("Posting Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:74` — `AccountingPeriod.TESTFIELD("New Fiscal Year",TRUE);`
- **record_validation** — IF ("Posting Date" <> NORMALDATE("Posting Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:75` — `AccountingPeriod.TESTFIELD("Date Locked",TRUE);`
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
  - Evidence: `Codeunit11.txt:101-103` — `ERROR(
            Text002,
            FIELDCAPTION("Account Type"),FIELDCAPTION("Bal. Account Type"));`
- **error** — IF (("Recurring Method" IN
            ["Recurring Method"::"B  Balance","Recurring Method"::"RB Reversing Balance"]) AND
           ("Currency Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:127-129` — `ERROR(
            Text004,
            FIELDCAPTION("Currency Code"),FIELDCAPTION("Recurring Method"),"Recurring Method");`
- **error** — IF ("Account No." <> '') THEN → CASE ("Account Type") = "Account Type"::"G/L Account" → IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND
                   ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")) THEN → IF ("VAT Amount" + "VAT Base Amount" <> Amount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:143-145` — `ERROR(
                      Text005,FIELDCAPTION("VAT Amount"),FIELDCAPTION("VAT Base Amount"),
                      FIELDCAPTION(Amount));`
- **error** — IF ("Account No." <> '') THEN → CASE ("Account Type") = "Account Type"::"G/L Account" → IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND
                   ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")) THEN → IF ("Currency Code" <> '') THEN → IF ("VAT Amount (LCY)" + "VAT Base Amount (LCY)" <> "Amount (LCY)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:148-150` — `ERROR(
                        Text005,FIELDCAPTION("VAT Amount (LCY)"),
                        FIELDCAPTION("VAT Base Amount (LCY)"),FIELDCAPTION("Amount (LCY)"));`
- **error** — IF ("Account No." <> '') THEN → CASE ("Account Type") = "Account Type"::Customer,"Account Type"::Vendor → IF ((("Account Type" = "Account Type"::Customer) AND
                    ("Bal. Gen. Posting Type" = "Bal. Gen. Posting Type"::Purchase)) OR
                   (("Account Type" = "Account Type"::Vendor) AND
                    ("Bal. Gen. Posting Type" = "Bal. Gen. Posting Type"::Sale))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:166-170` — `ERROR(
                    STRSUBSTNO(
                      Text010,
                      FIELDCAPTION("Account Type"),"Account Type",
                      FIELDCAPTION("Bal. Gen. Posting Type"),"Bal. Gen. Posting Type"));`
- **record_lookup** — IF ("Account No." <> '') THEN → CASE ("Account Type") = "Account Type"::"IC Partner" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:207` — `ICPartner.GET("Account No.");`
- **error** — IF ("Bal. Account No." <> '') THEN → CASE ("Bal. Account Type") = "Bal. Account Type"::"G/L Account" → IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND
                   ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")) THEN → IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:227-229` — `ERROR(
                      Text006,FIELDCAPTION("Bal. VAT Amount"),FIELDCAPTION("Bal. VAT Base Amount"),
                      FIELDCAPTION(Amount));`
- **error** — IF ("Bal. Account No." <> '') THEN → CASE ("Bal. Account Type") = "Bal. Account Type"::"G/L Account" → IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND
                   ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")) THEN → IF ("Currency Code" <> '') THEN → IF ("Bal. VAT Amount (LCY)" + "Bal. VAT Base Amount (LCY)" <> -"Amount (LCY)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:232-234` — `ERROR(
                        Text006,FIELDCAPTION("Bal. VAT Amount (LCY)"),
                        FIELDCAPTION("Bal. VAT Base Amount (LCY)"),FIELDCAPTION("Amount (LCY)"));`
- **error** — IF ("Bal. Account No." <> '') THEN → CASE ("Bal. Account Type") = "Bal. Account Type"::Customer,"Bal. Account Type"::Vendor → IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND
                    ("Gen. Posting Type" = "Gen. Posting Type"::Purchase)) OR
                   (("Bal. Account Type" = "Bal. Account Type"::Vendor) AND
                    ("Gen. Posting Type" = "Gen. Posting Type"::Sale))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:250-254` — `ERROR(
                    STRSUBSTNO(
                      Text010,
                      FIELDCAPTION("Bal. Account Type"),"Bal. Account Type",
                      FIELDCAPTION("Gen. Posting Type"),"Gen. Posting Type"));`
- **record_lookup** — IF ("Bal. Account No." <> '') THEN → CASE ("Bal. Account Type") = "Bal. Account Type"::"IC Partner" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:301` — `ICPartner.GET("Bal. Account No.");`
- **record_validation** — IF ("IC Partner G/L Acc. No." <> '') THEN → IF (ICGLAcount.GET("IC Partner G/L Acc. No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:310` — `ICGLAcount.TESTFIELD(Blocked,FALSE);`
- **object_run** — IF (("Account Type" = "Account Type"::"Fixed Asset") OR
           ("Bal. Account Type" = "Bal. Account Type"::"Fixed Asset")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:339` — `CODEUNIT.RUN(CODEUNIT::"FA Jnl.-Check Line",GenJnlLine);`
- **exit** — IF (OverrideDimErr) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:349` — `EXIT;`
- **error** — IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:352-355` — `ERROR(
            Text011,
            TABLECAPTION,"Journal Template Name","Journal Batch Name","Line No.",
            DimMgt.GetDimCombErr);`
- **error** — IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) THEN → IF ("Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:369-372` — `ERROR(
              Text012,
              TABLECAPTION,"Journal Template Name","Journal Batch Name","Line No.",
              DimMgt.GetDimValuePostingErr)`
- **error** — IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) THEN → IF ("Line No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:374` — `ERROR(DimMgt.GetDimValuePostingErr);`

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
  - Evidence: `Codeunit1105.txt:77` — `SourceCodeSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:78` — `SourceCodeSetup.TESTFIELD("G/L Entry to CA");`
- **exit** — IF (NOT BatchRun) THEN → IF (NOT CostAccSetup."Auto Transfer from G/L") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:82` — `EXIT;`
- **record_write** — IF (NOT BatchRun) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:83` — `TempCostJnlLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:88` — `CostRegister.SETCURRENTKEY(Source);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:89` — `CostRegister.SETRANGE(Source,CostRegister.Source::"Transfer from G/L");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:98` — `GLEntry.SETRANGE("Entry No.",FirstGLEntryNo,LastGLEntryNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:99` — `GLEntry.SETFILTER("Posting Date",'%1..',CostAccSetup."Starting Date for G/L Transfer");`
- **record_filter** — IF (NOT SkipGLEntry(GLEntry)) THEN → CASE (TRUE) = GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),
              GetCostObjectCode(GLEntry."Dimension Set ID",CostObjectCode) → IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:129` — `TempCostJnlLine.RESET;`
- **record_filter** — IF (NOT SkipGLEntry(GLEntry)) THEN → CASE (TRUE) = GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),
              GetCostObjectCode(GLEntry."Dimension Set ID",CostObjectCode) → IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:130` — `TempCostJnlLine.SETRANGE("Cost Type No.",CostType."No.");`
- **record_filter** — IF (NOT SkipGLEntry(GLEntry)) THEN → CASE (TRUE) = GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),
              GetCostObjectCode(GLEntry."Dimension Set ID",CostObjectCode) → IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) THEN → IF (CostCenterCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:132` — `TempCostJnlLine.SETRANGE("Cost Center Code",CostCenterCode)`
- **record_filter** — IF (NOT SkipGLEntry(GLEntry)) THEN → CASE (TRUE) = GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),
              GetCostObjectCode(GLEntry."Dimension Set ID",CostObjectCode) → IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) THEN → IF (CostCenterCode <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:134` — `TempCostJnlLine.SETRANGE("Cost Object Code",CostObjectCode);`
- **record_filter** — IF (NOT SkipGLEntry(GLEntry)) THEN → CASE (TRUE) = GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),
              GetCostObjectCode(GLEntry."Dimension Set ID",CostObjectCode) → IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:135` — `TempCostJnlLine.SETRANGE("Posting Date",PostingDate);`
- **error** — IF (NoOfJnlLines = 0) THEN → IF (BatchRun) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:155` — `ERROR(Text005);`
- **exit** — IF (NoOfJnlLines = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:157` — `EXIT;`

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
  - Evidence: `Codeunit225.txt:252` — `EXIT(TRUE);`
- **record_lookup** — CASE (AccType) = AccType::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:257` — `SalesSetup.GET;`
- **error** — CASE (AccType) = AccType::Customer → CASE (CurrencyAppln) = CurrencyAppln::No → IF (ApplnCurrencyCode <> CompareCurrencyCode) THEN → IF (Message) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:264` — `ERROR(Text006)`
- **exit** — CASE (AccType) = AccType::Customer → CASE (CurrencyAppln) = CurrencyAppln::No → IF (ApplnCurrencyCode <> CompareCurrencyCode) THEN → IF (Message) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:266` — `EXIT(FALSE);`
- **record_lookup** — CASE (AccType) = AccType::Customer → CASE (CurrencyAppln) = CurrencyAppln::EMU (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:270` — `GLSetup.GET;`
- **error** — CASE (AccType) = AccType::Customer → CASE (CurrencyAppln) = CurrencyAppln::EMU → IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") THEN → IF (Message) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:277` — `ERROR(Text007)`
- **exit** — CASE (AccType) = AccType::Customer → CASE (CurrencyAppln) = CurrencyAppln::EMU → IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") THEN → IF (Message) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:279` — `EXIT(FALSE);`
- **record_lookup** — CASE (AccType) = AccType::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:285` — `PurchSetup.GET;`
- **error** — CASE (AccType) = AccType::Vendor → CASE (CurrencyAppln) = CurrencyAppln::No → IF (ApplnCurrencyCode <> CompareCurrencyCode) THEN → IF (Message) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:292` — `ERROR(Text006)`
- **exit** — CASE (AccType) = AccType::Vendor → CASE (CurrencyAppln) = CurrencyAppln::No → IF (ApplnCurrencyCode <> CompareCurrencyCode) THEN → IF (Message) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:294` — `EXIT(FALSE);`
- **record_lookup** — CASE (AccType) = AccType::Vendor → CASE (CurrencyAppln) = CurrencyAppln::EMU (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:298` — `GLSetup.GET;`
- **error** — CASE (AccType) = AccType::Vendor → CASE (CurrencyAppln) = CurrencyAppln::EMU → IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") THEN → IF (Message) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:305` — `ERROR(Text007)`
- **exit** — CASE (AccType) = AccType::Vendor → CASE (CurrencyAppln) = CurrencyAppln::EMU → IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") THEN → IF (Message) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:307` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit225.txt:313` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit398.txt:46` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:55` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:56` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:66` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:67` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:69` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:71` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:73` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:75` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:76` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:94` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:111-114` — `ERROR(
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
  - Evidence: `Codeunit398.txt:446` — `ERROR(Text003);`
- **exit** — IF (FirstLine) THEN → IF (NOT TMPTaxDetail.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:451` — `EXIT(FALSE);`
- **exit** — IF (FirstLine) ELSE → IF (TMPTaxDetail.NEXT = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:458` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:477` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit398.txt:332` — `TMPTaxDetail.DELETEALL;`
- **exit** — IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:337` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:339` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:340` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:350` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:351` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:353` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:355` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:357` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:359` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:360` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_write** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:384` — `TMPTaxDetail.INSERT;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:387` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **record_write** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:406` — `TMPTaxDetail.INSERT;`
- **record_write** — IF (TaxAreaLine.FIND('+')) THEN → IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) THEN → IF (TMPTaxDetail.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:417` — `TMPTaxDetail.MODIFY;`
- **error** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:422-425` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`
- **error** — IF (TaxAmount <> DesiredTaxAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:429-434` — `ERROR(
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
  - Evidence: `Codeunit398.txt:140` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:149` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:150` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:164` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:165` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:167` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:169` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:171` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:173` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:174` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:266` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:286-289` — `ERROR(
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
  - Evidence: `Codeunit408.txt:286` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:287` — `DefaultDim.SETFILTER("Value Posting",'<>%1',DefaultDim."Value Posting"::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:288` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:289` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:291-293` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:295-296` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:298-299` — `REPEAT
                DimSetEntry.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:319` — `EXIT(FALSE);`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:323` — `DimVal.SETRANGE(DimVal."Dimension Code",DefaultDim."Dimension Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:325` — `DimVal.SETFILTER(DimVal.Code,DefaultDim."Prohibit Dimension Value Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:327` — `DimVal.SETRANGE(DimVal.Code,DimSetEntry."Dimension Value Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN → IF (DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:332` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') THEN → IF (NOT DimSetEntry.FINDFIRST OR
                           (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:362` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') ELSE → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:379` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"No Code" → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:399` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:407` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:408` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:1011` — `EXIT(DimValuePostingErr);`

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
  - Evidence: `Codeunit408.txt:661` — `EXIT(DATABASE::"G/L Account");`
- **exit** — CASE (Type) = Type::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:663` — `EXIT(DATABASE::Customer);`
- **exit** — CASE (Type) = Type::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:665` — `EXIT(DATABASE::Vendor);`
- **exit** — CASE (Type) = Type::"Bank Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:667` — `EXIT(DATABASE::"Bank Account");`
- **exit** — CASE (Type) = Type::"Fixed Asset" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:669` — `EXIT(DATABASE::"Fixed Asset");`
- **exit** — CASE (Type) = Type::"IC Partner" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:671` — `EXIT(DATABASE::"IC Partner");`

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
  - Evidence: `Codeunit408.txt:1805` — `CustLedgEntry.GET(DtldCustLedgEntry."Cust. Ledger Entry No.");`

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
  - Evidence: `Codeunit408.txt:1815` — `VendLedgEntry.GET(DtldVendLedgEntry."Vendor Ledger Entry No.");`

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
  - Evidence: `Codeunit426.txt:1707` — `GLSetup.GET;`
- **record_lookup** — IF (CurrencyCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1713` — `Currency.GET(CurrencyCode);`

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
  - Evidence: `Codeunit426.txt:1756` — `EXIT(TRUE);`
- **exit** — IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,
                                                 NewCVLedgEntryBuf."Document Type"::Payment]) AND
          (((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::"Credit Memo") AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date")) OR
           ((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::Invoice) AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date"))))) THEN → IF (CheckFilter) THEN → IF (CheckAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1758` — `EXIT(FALSE);`
- **exit** — IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,
                                                 NewCVLedgEntryBuf."Document Type"::Payment]) AND
          (((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::"Credit Memo") AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date")) OR
           ((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::Invoice) AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date"))))) THEN → IF (CheckFilter) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1761` — `EXIT(OldCVLedgEntryBuf2.GETFILTER(Positive) <> '');`
- **exit** — IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,
                                                 NewCVLedgEntryBuf."Document Type"::Payment]) AND
          (((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::"Credit Memo") AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date")) OR
           ((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::Invoice) AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date"))))) THEN → IF (CheckAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1764-1765` — `EXIT((ABS(NewCVLedgEntryBuf."Remaining Amount") + ApplnRoundingPrecision >=
                ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible")));`
- **exit** — IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,
                                                 NewCVLedgEntryBuf."Document Type"::Payment]) AND
          (((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::"Credit Memo") AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date")) OR
           ((OldCVLedgEntryBuf2."Document Type" = OldCVLedgEntryBuf2."Document Type"::Invoice) AND
            (OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible" <> 0) AND
            (NewCVLedgEntryBuf."Posting Date" <= OldCVLedgEntryBuf2."Pmt. Discount Date"))))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1767` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1769` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit426.txt:1778-1780` — `EXIT(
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
  - Evidence: `Codeunit426.txt:1816-1818` — `EXIT(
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
  - Evidence: `Codeunit5632.txt:466` — `EXIT(FAInsertLedgEntry.FindFirstGLAcc(FAGLPostBuf));`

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
  - Evidence: `Codeunit5632.txt:85-87` — `WITH GenJnlLine DO BEGIN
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
  - Evidence: `Codeunit5632.txt:471` — `EXIT(FAInsertLedgEntry.GetNextGLAcc(FAGLPostBuf));`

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
  - Evidence: `Codeunit5632.txt:535` — `FAReg.MODIFY;`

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
  - Evidence: `Codeunit825.txt:172` — `GenJnlLine.TESTFIELD("Credit Card No.");`
- **error** — IF (NOT IsValidBalancingAccountNo(GenJnlLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:174` — `ERROR(Text011,GenJnlLine."Bal. Account No.");`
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
  - Evidence: `Codeunit825.txt:192` — `EXIT(DOPaymentTransLogEntry."Entry No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:196` — `DOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:210` — `EXIT(CaptureTransLogEntryNo);`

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
  - Evidence: `Codeunit825.txt:279` — `GenJnlLine.TESTFIELD("Credit Card No.");`
- **error** — IF (NOT IsValidBalancingAccountNo(GenJnlLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:281` — `ERROR(Text011,GenJnlLine."Bal. Account No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:283` — `GenJnlLine.TESTFIELD(Amount);`
- **exit** — IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(
           RefundDOPaymentTransLogEntry."Document Type"::Refund,
           GenJnlLine."Document No.",
           RefundDOPaymentTransLogEntry)) THEN → IF (VerifDocAgainstAlreadPostdTran(
             GenJnlLine."Document Type",
             GenJnlLine."Currency Code",
             AmountToRefund,
             GenJnlLine."Credit Card No.",
             RefundDOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:298` — `EXIT(RefundDOPaymentTransLogEntry."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:300` — `CustLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:301` — `CustLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:302` — `CustLedgEntry.SETRANGE("Document No.",GenJnlLine."Applies-to Doc. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:303` — `CustLedgEntry.SETRANGE("Document Type",GenJnlLine."Applies-to Doc. Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:304` — `CustLedgEntry.SETRANGE("Customer No.",GenJnlLine."Account No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:305` — `CustLedgEntry.SETRANGE(Open,TRUE);`
- **exit** — IF (NOT CustLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:307` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:309` — `CaptureDOPaymentTransLogEntry.SETCURRENTKEY("Cust. Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:310` — `CaptureDOPaymentTransLogEntry.SETRANGE("Cust. Ledger Entry No.",CustLedgEntry."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:311` — `CaptureDOPaymentTransLogEntry.SETRANGE("Transaction Type",CaptureDOPaymentTransLogEntry."Transaction Type"::Capture);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:312` — `CaptureDOPaymentTransLogEntry.SETRANGE("Transaction Result",CaptureDOPaymentTransLogEntry."Transaction Result"::Success);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:313-317` — `CaptureDOPaymentTransLogEntry.SETFILTER(
        "Transaction Status",
        '%1|%2',
        CaptureDOPaymentTransLogEntry."Transaction Status"::" ",
        CaptureDOPaymentTransLogEntry."Transaction Status"::Refunded);`
- **error** — IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") THEN → IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:321` — `ERROR(Text005,GenJnlLine.FIELDCAPTION("Applies-to Doc. No."),GenJnlLine.TABLECAPTION,GenJnlLine."Line No.");`
- **record_validation** — IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") THEN → IF (FindCurrencyCode(GenJnlLine."Currency Code") <> CaptureDOPaymentTransLogEntry."Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:324` — `GenJnlLine.TESTFIELD("Currency Code",RefundDOPaymentTransLogEntry."Currency Code");`
- **error** — IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") THEN → IF (AmountToRefund > RemainingCapturedAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:328` — `ERROR(Text010,RemainingCapturedAmount,CaptureDOPaymentTransLogEntry."Transaction Type");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:350` — `EXIT(RefundTransLogEntryNo);`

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
  - Evidence: `Codeunit825.txt:465` — `DOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:466` — `CustLedgEntry.GET(RelatedCustLedgerEntryNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:477` — `DOPaymentTransLogEntry.MODIFY;`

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
  - Evidence: `Table1053.txt:127` — `EXIT;`
- **exit** — IF (NOT ReminderTerms.GET(Customer."Reminder Terms Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table1053.txt:130` — `EXIT;`
- **exit** — IF (NOT ReminderTerms."Post Add. Fee per Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table1053.txt:133` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table1053.txt:135` — `ReminderLevel.SETRANGE("Reminder Terms Code",ReminderTerms.Code);`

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
  - Evidence: `Table21.txt:419` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table21.txt:420` — `EXIT("Original Currency Factor");`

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
  - Evidence: `Table25.txt:408` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table25.txt:409` — `EXIT("Original Currency Factor");`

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
  - Evidence: `Table252.txt:260` — `EXIT("Purch. Pmt. Disc. Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table252.txt:263` — `EXIT("Purch. Pmt. Disc. Credit Acc.");`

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
  - Evidence: `Table252.txt:270` — `EXIT("Purch. Pmt. Tol. Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table252.txt:273` — `EXIT("Purch. Pmt. Tol. Credit Acc.");`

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
  - Evidence: `Table252.txt:240` — `EXIT("Sales Pmt. Disc. Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table252.txt:243` — `EXIT("Sales Pmt. Disc. Credit Acc.");`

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
  - Evidence: `Table252.txt:250` — `EXIT("Sales Pmt. Tol. Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table252.txt:253` — `EXIT("Sales Pmt. Tol. Credit Acc.");`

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
  - Evidence: `Table253.txt:38` — `GLEntryVatEntryLink.INSERT;`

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
  - Evidence: `Table254.txt:304` — `EXIT(0);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → IF (ABS(Paid) = ABS(Full)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:307` — `EXIT(1);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::Percentage → IF (ABS(Full) = ABS(Paid) - ABS(SettledAmount)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:313` — `EXIT(1);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::Percentage (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:314` — `EXIT(ABS(SettledAmount) / (ABS(Full) - (ABS(Paid) - ABS(SettledAmount))));`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::First → IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:319` — `EXIT(1);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::First → IF (ABS(Paid) < ABS(TotalUnrealVATAmountFirst)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:321` — `EXIT(ABS(SettledAmount) / ABS(TotalUnrealVATAmountFirst));`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::First (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:322` — `EXIT(1);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::"First (Fully Paid)" → IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:327` — `EXIT(1);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::"First (Fully Paid)" → IF (ABS(Paid) < ABS(TotalUnrealVATAmountFirst)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:329` — `EXIT(0);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::"First (Fully Paid)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:330` — `EXIT(1);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::"Last (Fully Paid)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:333` — `EXIT(0);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::Last → IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:337` — `EXIT(0);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::Last → IF (ABS(Paid) > ABS(Full) - ABS(TotalUnrealVATAmountLast)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:339` — `EXIT((ABS(Paid) - (ABS(Full) - ABS(TotalUnrealVATAmountLast))) / ABS(TotalUnrealVATAmountLast));`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) THEN → CASE (UnrealizedVatType) = UnrealizedVatType::Last (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:340` — `EXIT(0);`
- **exit** — IF ((Type <> 0) AND
         (Amount = 0) AND
         (Base = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:344` — `EXIT(0);`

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
  - Evidence: `Table320.txt:93` — `EXIT("Unreal. Tax Acc. (Purchases)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table320.txt:96` — `EXIT("Tax Account (Purchases)");`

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
  - Evidence: `Table320.txt:103` — `EXIT("Unreal. Rev. Charge (Purch.)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table320.txt:106` — `EXIT("Reverse Charge (Purchases)");`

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
  - Evidence: `Table320.txt:83` — `EXIT("Unreal. Tax Acc. (Sales)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table320.txt:86` — `EXIT("Tax Account (Sales)");`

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
  - Evidence: `Table325.txt:222` — `EXIT("Purch. VAT Unreal. Account");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table325.txt:225` — `EXIT("Purchase VAT Account");`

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
  - Evidence: `Table325.txt:232` — `EXIT("Reverse Chrg. VAT Unreal. Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table325.txt:235` — `EXIT("Reverse Chrg. VAT Acc.");`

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
  - Evidence: `Table325.txt:212` — `EXIT("Sales VAT Unreal. Account");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table325.txt:215` — `EXIT("Sales VAT Account");`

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
  - Evidence: `Table330.txt:306` — `EXIT(Amount);`
- **record_lookup** — IF (ToCurrencyCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:313` — `ToCurrency.GET(ToCurrencyCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:318` — `EXIT(Amount);`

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
  - Evidence: `Table330.txt:184` — `EXIT(Amount);`
- **exit** — IF ("Relational Currency Code" = '') ELSE → CASE (FixExchangeRateAmt) = "Fix Exchange Rate Amount"::Both → CASE ("Fix Exchange Rate Amount") = "Fix Exchange Rate Amount"::Both (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:238` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:245` — `EXIT(Amount);`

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
  - Evidence: `Table330.txt:137` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:178` — `EXIT(Amount);`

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
  - Evidence: `Table330.txt:286` — `EXIT(Amount);`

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
  - Evidence: `Table330.txt:251` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:280` — `EXIT(CurrencyFactor);`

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
  - Evidence: `Table379.txt:196` — `EXIT("Amount (LCY)");`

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
  - Evidence: `Table379.txt:172` — `DtldCustLedgEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table379.txt:173` — `DtldCustLedgEntry.SETRANGE("Transaction No.",TransactionNo);`
- **record_write** — IF (DtldCustLedgEntry.FINDSET(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table379.txt:179` — `DtldCustLedgEntry.MODIFY;`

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
  - Evidence: `Table380.txt:184` — `EXIT("Amount (LCY)");`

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
  - Evidence: `Table380.txt:160` — `DtldVendLedgEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table380.txt:161` — `DtldVendLedgEntry.SETRANGE("Transaction No.",TransactionNo);`
- **record_write** — IF (DtldVendLedgEntry.FINDSET(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table380.txt:167` — `DtldVendLedgEntry.MODIFY;`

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
  - Evidence: `Table382.txt:325` — `EXIT;`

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
  - Evidence: `Table383.txt:144` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:146` — `DtldCVLedgEntryBuf.TESTFIELD("Entry Type" );`
- **record_filter** — IF (NextDtldBufferEntryNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table383.txt:152` — `DtldCVLedgEntryBuf.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:159` — `DtldCVLedgEntryBuf.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:160` — `DtldCVLedgEntryBuf.SETRANGE("CV Ledger Entry No.",CVLedgEntryBuf."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:161` — `DtldCVLedgEntryBuf.SETRANGE("Entry Type",NewDtldCVLedgEntryBuf."Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:162` — `DtldCVLedgEntryBuf.SETRANGE("Posting Date",NewDtldCVLedgEntryBuf."Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:163` — `DtldCVLedgEntryBuf.SETRANGE("Document Type",NewDtldCVLedgEntryBuf."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:164` — `DtldCVLedgEntryBuf.SETRANGE("Document No.",NewDtldCVLedgEntryBuf."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:165` — `DtldCVLedgEntryBuf.SETRANGE("CV No.",NewDtldCVLedgEntryBuf."CV No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:166` — `DtldCVLedgEntryBuf.SETRANGE("Gen. Posting Type",NewDtldCVLedgEntryBuf."Gen. Posting Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:167-168` — `DtldCVLedgEntryBuf.SETRANGE(
        "Gen. Bus. Posting Group",NewDtldCVLedgEntryBuf."Gen. Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:169-170` — `DtldCVLedgEntryBuf.SETRANGE(
        "Gen. Prod. Posting Group",NewDtldCVLedgEntryBuf."Gen. Prod. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:171-172` — `DtldCVLedgEntryBuf.SETRANGE(
        "VAT Bus. Posting Group",NewDtldCVLedgEntryBuf."VAT Bus. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:173-174` — `DtldCVLedgEntryBuf.SETRANGE(
        "VAT Prod. Posting Group",NewDtldCVLedgEntryBuf."VAT Prod. Posting Group");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:175` — `DtldCVLedgEntryBuf.SETRANGE("Tax Area Code",NewDtldCVLedgEntryBuf."Tax Area Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:176` — `DtldCVLedgEntryBuf.SETRANGE("Tax Liable",NewDtldCVLedgEntryBuf."Tax Liable");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:177` — `DtldCVLedgEntryBuf.SETRANGE("Tax Group Code",NewDtldCVLedgEntryBuf."Tax Group Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:178` — `DtldCVLedgEntryBuf.SETRANGE("Use Tax",NewDtldCVLedgEntryBuf."Use Tax");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:179-180` — `DtldCVLedgEntryBuf.SETRANGE(
        "Tax Jurisdiction Code",NewDtldCVLedgEntryBuf."Tax Jurisdiction Code");`
- **record_write** — IF (DtldCVLedgEntryBuf.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table383.txt:191` — `DtldCVLedgEntryBuf.MODIFY;`
- **record_write** — IF (DtldCVLedgEntryBuf.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table383.txt:196` — `DtldCVLedgEntryBuf.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table383.txt:208` — `DtldCVLedgEntryBuf.RESET;`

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
  - Evidence: `Table4.txt:385` — `EXIT("Unrealized Losses Acc.");`
- **exit** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Unrealized Gain" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:390` — `EXIT("Unrealized Gains Acc.");`
- **exit** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Realized Loss" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:395` — `EXIT("Realized Losses Acc.");`
- **exit** — CASE (DtldCVLedgEntryBuf."Entry Type") = DtldCVLedgEntryBuf."Entry Type"::"Realized Gain" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:400` — `EXIT("Realized Gains Acc.");`
- **error** — CASE (DtldCVLedgEntryBuf."Entry Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:403` — `ERROR(IncorrectEntryTypeErr,DtldCVLedgEntryBuf."Entry Type");`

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
  - Evidence: `Table4.txt:324` — `GLSetup.GET;`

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
  - Evidence: `Table4.txt:353` — `EXIT('=');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Up (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:355` — `EXIT('>');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Down (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:357` — `EXIT('<');`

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
  - Evidence: `Table92.txt:153` — `EXIT("Debit Curr. Appln. Rndg. Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table92.txt:156` — `EXIT("Credit Curr. Appln. Rndg. Acc.");`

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
  - Evidence: `Table92.txt:123` — `EXIT("Payment Disc. Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table92.txt:126` — `EXIT("Payment Disc. Credit Acc.");`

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
  - Evidence: `Table92.txt:133` — `EXIT("Payment Tolerance Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table92.txt:136` — `EXIT("Payment Tolerance Credit Acc.");`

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
  - Evidence: `Table92.txt:116` — `EXIT("Receivables Account");`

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
  - Evidence: `Table92.txt:143` — `EXIT("Debit Rounding Account");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table92.txt:146` — `EXIT("Credit Rounding Account");`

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
  - Evidence: `Table93.txt:128` — `EXIT("Debit Curr. Appln. Rndg. Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table93.txt:131` — `EXIT("Credit Curr. Appln. Rndg. Acc.");`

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
  - Evidence: `Table93.txt:91` — `EXIT("Payables Account");`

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
  - Evidence: `Table93.txt:98` — `EXIT("Payment Disc. Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table93.txt:101` — `EXIT("Payment Disc. Credit Acc.");`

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
  - Evidence: `Table93.txt:108` — `EXIT("Payment Tolerance Debit Acc.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table93.txt:111` — `EXIT("Payment Tolerance Credit Acc.");`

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
  - Evidence: `Table93.txt:118` — `EXIT("Debit Rounding Account");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table93.txt:121` — `EXIT("Credit Rounding Account");`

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
  - Evidence: `Codeunit1004.txt:304` — `JobTask.GET(GenJnlLine."Job No.",GenJnlLine."Job Task No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1004.txt:322` — `Job.GET(JobJnlLine."Job No.");`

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
  - Evidence: `Codeunit1012.txt:69` — `EXIT(JobLedgEntryNo);`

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
  - Evidence: `Codeunit11.txt:390` — `GLSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:397` — `EXIT((PostingDate < AllowPostingFrom) OR (PostingDate > AllowPostingTo));`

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
  - Evidence: `Codeunit1100.txt:636` — `EXIT;`
- **exit** — IF (NOT CostAccSetup."Check G/L Postings") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1100.txt:638` — `EXIT;`
- **error** — IF (CostCenterCode <> '') THEN → IF (NOT CostCenter.GET(CostCenterCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1100.txt:645` — `ERROR(Text013,CostCenter.TABLECAPTION,CostCenterCode);`
- **error** — IF (CostCenterCode <> '') THEN → IF (CostCenter.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1100.txt:647` — `ERROR(Text014,CostCenter.TABLECAPTION,CostCenterCode);`
- **error** — IF (CostCenterCode <> '') THEN → IF (NOT (CostCenter."Line Type" IN [CostCenter."Line Type"::"Cost Center",CostCenter."Line Type"::"Begin-Total"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1100.txt:649` — `ERROR(Text015,CostCenter.TABLECAPTION,CostCenterCode);`
- **error** — IF (CostObjectCode <> '') THEN → IF (NOT CostObject.GET(CostObjectCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1100.txt:654` — `ERROR(Text013,CostObject.TABLECAPTION,CostObjectCode);`
- **error** — IF (CostObjectCode <> '') THEN → IF (CostObject.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1100.txt:656` — `ERROR(Text014,CostObject.TABLECAPTION,CostObjectCode);`
- **error** — IF (CostObjectCode <> '') THEN → IF (NOT (CostObject."Line Type" IN [CostObject."Line Type"::"Cost Object",CostObject."Line Type"::"Begin-Total"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1100.txt:658` — `ERROR(Text015,CostObject.TABLECAPTION,CostObjectCode);`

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
  - Evidence: `Codeunit1105.txt:235` — `CostAccSetup.GET;`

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
  - Evidence: `Codeunit1105.txt:280` — `EXIT(CostCenterCode <> '');`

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
  - Evidence: `Codeunit1105.txt:286` — `EXIT(CostObjectCode <> '');`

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
  - Evidence: `Codeunit1105.txt:167` — `SourceCodeSetup.GET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:186` — `TempCostJnlLine.INSERT;`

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
  - Evidence: `Codeunit1105.txt:204` — `TempCostJnlLine.MODIFY;`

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
  - Evidence: `Codeunit1105.txt:217` — `TempCostJnlLine.RESET;`
- **record_lookup** — IF (TempCostJnlLine.COUNT > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:220` — `JournalLineCount := 10000 * 100000 DIV TempCostJnlLine.COUNT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:221` — `TempCostJnlLine.SETCURRENTKEY("G/L Entry No.");`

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
  - Evidence: `Codeunit1105.txt:252` — `GLAcc.GET(GLEntry."G/L Account No.");`
- **exit** — CASE (TRUE) = GLEntry.Amount = 0,
        IsBalanceSheetAccount(GLAcc),
        NOT IsLinkedToCostType(GLAcc),
        NOT IsNormalDate(GLEntry."Posting Date") (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1105.txt:258` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:1120` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1121` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1122` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1129` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1132` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:260` — `TempDimBuf1.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:261` — `TempDimBuf1.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:262` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:263` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:271` — `TempDimBuf1.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:274` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:275` — `EXIT(CheckDimComb);`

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
  - Evidence: `Codeunit408.txt:551` — `EXIT(DimCombErr);`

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
  - Evidence: `Codeunit5600.txt:267` — `EXIT(FAInsertGLAcc.FindFirstGLAcc(FAGLPostBuf));`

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
  - Evidence: `Codeunit5600.txt:272` — `EXIT(FAInsertGLAcc.GetNextGLAcc(FAGLPostBuf));`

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
  - Evidence: `Codeunit5632.txt:124` — `DeprBook.GET(DeprBookCode);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5632.txt:125` — `FA.GET(FANo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5632.txt:126` — `FA.TESTFIELD(Blocked,FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5632.txt:127` — `FA.TESTFIELD(Inactive,FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5632.txt:128` — `FADeprBook.GET(FANo,DeprBookCode);`
- **record_validation** — IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5632.txt:132` — `FADeprBook.TESTFIELD("FA Posting Group");`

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
  - Evidence: `Codeunit5632.txt:159` — `DeprBook.GET(DeprBookCode);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5632.txt:160` — `FA.GET(FANo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5632.txt:161` — `FADeprBook.GET(FANo,DeprBookCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5632.txt:165-167` — `WITH MaintenanceLedgEntry DO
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
  - Evidence: `Codeunit5640.txt:40` — `DeprBook.GET("Depreciation Book Code");`
- **exit** — IF (("Duplicate in Depreciation Book" = '') AND
           (NOT "Use Duplication List")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5640.txt:46` — `EXIT;`
- **record_lookup** — IF ("Duplicate in Depreciation Book" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5640.txt:49` — `DeprBook.GET("Duplicate in Depreciation Book");`
- **exit** — IF ("Duplicate in Depreciation Book" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5640.txt:51` — `EXIT;`
- **record_lookup** — IF ("Use Duplication List") THEN → IF (DeprBook.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5640.txt:55-58` — `REPEAT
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
  - Evidence: `Codeunit825.txt:44` — `GenJnlLine.TESTFIELD("Credit Card No.");`
- **error** — IF (NOT IsValidBalancingAccountNo(GenJnlLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:46` — `ERROR(Text011,GenJnlLine."Bal. Account No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:69` — `EXIT(DOPaymentTransLogEntryNo);`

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
  - Evidence: `Codeunit825.txt:666` — `EXIT(CaptureDOPaymentTransLogEntry.Amount - Amount);`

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
  - Evidence: `Codeunit825.txt:520` — `DOPaymentCreditCard.GET(CreditCardNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:521` — `DOPaymentCreditCard.TESTFIELD("Card Holder Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:522` — `DOPaymentCreditCard.TESTFIELD("Expiry Date");`
- **error** — IF (IntValue1 > IntValue2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:528` — `ERROR(Text006,CreditCardNo,DOPaymentCreditCard.FIELDCAPTION("No."));`
- **error** — IF (IntValue1 = IntValue2) THEN → IF (IntValue1 > IntValue2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:534` — `ERROR(Text006,CreditCardNo,DOPaymentCreditCard.FIELDCAPTION("No."));`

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
  - Evidence: `Codeunit825.txt:883` — `DOPaymentTransLogEntry.GET(TransLogEntryNo);`
- **record_write** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:886` — `DOPaymentTransLogEntry.MODIFY;`
- **record_write** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) THEN → IF (DOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Failed) THEN → IF (AuthDOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:891` — `AuthDOPaymentTransLogEntry.MODIFY;`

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
  - Evidence: `Codeunit825.txt:901` — `DOPaymentTransLogEntry.GET(TransLogEntryNo);`
- **record_write** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:903` — `DOPaymentTransLogEntry.MODIFY;`
- **record_lookup** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) THEN → IF (AuthDOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Failed) THEN → IF (DOPaymentTransLogEntryNo > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:907` — `AuthDOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo);`
- **record_write** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) THEN → IF (AuthDOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Failed) THEN → IF (DOPaymentTransLogEntryNo > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:909` — `AuthDOPaymentTransLogEntry.MODIFY;`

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
  - Evidence: `Codeunit825.txt:848` — `GLSetup.GET;`
- **record_validation** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:849` — `GLSetup.TESTFIELD("LCY Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:852` — `EXIT(CurrencyCode);`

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
  - Evidence: `Codeunit825.txt:861` — `EXIT;`
- **exit** — IF (DocumentType = DocumentType::Refund) THEN → IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Refund) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:865` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:867` — `CustLedgerEntry2.SETRANGE("Document No.",CustLedgerEntry."Document No.");`
- **record_filter** — IF (DocumentType = DocumentType::Payment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:869` — `CustLedgerEntry2.SETRANGE("Document Type",CustLedgerEntry."Document Type"::Payment)`
- **record_filter** — IF (DocumentType = DocumentType::Payment) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:871` — `CustLedgerEntry2.SETRANGE("Document Type",CustLedgerEntry."Document Type"::Refund);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:872` — `CustLedgerEntry2.SETRANGE("Posting Date",CustLedgerEntry."Posting Date");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:873` — `CustLedgerEntry2.FINDLAST;`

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
  - Evidence: `Codeunit825.txt:832` — `COMMIT;`
- **error** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) THEN → IF (DOPaymentTransLogEntry.Amount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:835-839` — `ERROR(
            Text002,
            DOPaymentTransLogEntry."Transaction Type",
            DOPaymentTransLogEntry.Amount,
            DOPaymentTransLogEntry."Transaction Description");`
- **error** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:841` — `ERROR(Text003,DOPaymentTransLogEntry."Transaction Type",DOPaymentTransLogEntry."Transaction Description");`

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
  - Evidence: `Codeunit825.txt:817` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:819` — `DOPaymentConnectionSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:820` — `DOPaymentConnectionSetup.TESTFIELD(Active);`
- **message** — IF (NOT TestMessageShown AND DOPaymentConnectionSetup."Run in Test Mode") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:823` — `MESSAGE(Text007);`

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
  - Evidence: `Codeunit825.txt:501` — `EXIT(FALSE);`
- **exit** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:508` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:511` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit825.txt:764-769` — `ERROR(
          Text009,
          DOPaymentTransLogEntry."Transaction Type",
          DocumentType,
          DOPaymentTransLogEntry.FIELDCAPTION("Currency Code"),
          DOPaymentTransLogEntry."Currency Code");`
- **error** — IF (DOPaymentTransLogEntry.Amount <> AmountToVerify) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:772-777` — `ERROR(
          Text009,
          DOPaymentTransLogEntry."Transaction Type",
          DocumentType,
          DOPaymentTransLogEntry.FIELDCAPTION(Amount),
          DOPaymentTransLogEntry.Amount);`
- **error** — IF (DOPaymentTransLogEntry."Credit Card No." <> CreditCardNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:780-785` — `ERROR(
          Text009,
          DOPaymentTransLogEntry."Transaction Type",
          DocumentType,
          DOPaymentTransLogEntry.FIELDCAPTION("Credit Card No."),
          DOPaymentTransLogEntry."Credit Card No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:787` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit826.txt:59-66` — `EXIT(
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
  - Evidence: `Codeunit826.txt:71-78` — `EXIT(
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
  - Evidence: `Codeunit829.txt:123` — `EXIT(FALSE);`
- **error** — IF (Amount <> PaidAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit829.txt:126` — `ERROR(Text005,Amount,CurrencyCode,DocumentNo,FORMAT(DT2DATE("Transaction Date-Time"),0,4));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit829.txt:128` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit829.txt:104` — `EXIT(FINDFIRST);`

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
  - Evidence: `Table1053.txt:105` — `ReminderTermsTranslation.SETRANGE("Reminder Terms Code",ReminderLevel."Reminder Terms Code");`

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
  - Evidence: `Table18.txt:1489` — `ERROR(Text006,Action,Cust2."No.",Cust2.Blocked);`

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
  - Evidence: `Table23.txt:1120` — `ERROR(Text007,Action,Vend2."No.",Vend2.Blocked);`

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
  - Evidence: `Table254.txt:353` — `TaxJurisdiction.GET("Tax Jurisdiction Code");`
- **record_lookup** — IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table254.txt:356` — `VatPostingSetup.GET("VAT Bus. Posting Group","VAT Prod. Posting Group");`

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
  - Evidence: `Table330.txt:340` — `EXIT(Amount);`
- **exit** — IF (ToCurrencyCode = '') THEN → IF (CurrencyExchRate3[1]."Relational Currency Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:344-346` — `EXIT(
            (Amount / CurrencyExchRate3[1]."Exchange Rate Amount") *
            CurrencyExchRate3[1]."Relational Exch. Rate Amount");`
- **exit** — IF (ToCurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:352-354` — `EXIT(
          (Amount / CurrencyExchRate3[3]."Exchange Rate Amount") *
          CurrencyExchRate3[3]."Relational Exch. Rate Amount");`
- **exit** — IF (FromCurrencyCode = '') THEN → IF (CurrencyExchRate3[2]."Relational Currency Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:359-361` — `EXIT(
            (Amount / CurrencyExchRate3[2]."Relational Exch. Rate Amount") *
            CurrencyExchRate3[2]."Exchange Rate Amount");`
- **exit** — IF (FromCurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:367-369` — `EXIT(
          (Amount / CurrencyExchRate3[3]."Relational Exch. Rate Amount") *
          CurrencyExchRate3[3]."Exchange Rate Amount");`
- **exit** — IF (CurrencyExchRate3[1]."Currency Code" = CurrencyExchRate3[2]."Relational Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:374-376` — `EXIT(
          (Amount / CurrencyExchRate3[2]."Relational Exch. Rate Amount") *
          CurrencyExchRate3[2]."Exchange Rate Amount");`
- **exit** — IF (CurrencyExchRate3[1]."Relational Currency Code" = CurrencyExchRate3[2]."Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:378-380` — `EXIT(
          (Amount / CurrencyExchRate3[1]."Exchange Rate Amount") *
          CurrencyExchRate3[1]."Relational Exch. Rate Amount");`
- **exit** — IF (CurrencyExchRate3[1]."Relational Currency Code" = CurrencyExchRate3[2]."Relational Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:386-388` — `EXIT(
          (Amount / CurrencyExchRate3[2]."Relational Exch. Rate Amount") *
          CurrencyExchRate3[2]."Exchange Rate Amount");`
- **exit** — IF ((CurrencyExchRate3[1]."Relational Currency Code" = '') AND
         (CurrencyExchRate3[2]."Relational Currency Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:400-402` — `EXIT(
          (Amount / CurrencyExchRate3[2]."Relational Exch. Rate Amount") *
          CurrencyExchRate3[2]."Exchange Rate Amount");`
- **exit** — IF ((CurrencyExchRate3[1]."Relational Currency Code" <> '') AND
         (CurrencyExchRate3[2]."Relational Currency Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:414-416` — `EXIT(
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
  - Evidence: `Table377.txt:56` — `EXIT(Object."Object Caption");`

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
  - Evidence: `Table413.txt:181` — `ERROR(Text004,AccountType,AccountNo);`

---

## 4. Condition-to-data lineage

### Codeunit 12.ABSMax

IF condition: ABS(Decimal1) > ABS(Decimal2)
- Source: Codeunit12.txt:4522
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Decimal1, Decimal2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.ABSMin

IF condition: ABS(Decimal1) < ABS(Decimal2)
- Source: Codeunit12.txt:4515
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Decimal1, Decimal2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.ApplyCustLedgEntry

IF condition: NewCVLedgEntryBuf."Amount to Apply" = 0
- Source: Codeunit12.txt:2339
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCVLedgEntryBuf."Amount to Apply"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT          ((Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") AND           GenJnlLine."Allow Application")
- Source: Codeunit12.txt:2343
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
- Source: Codeunit12.txt:2356
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True
    - ApplyingDate := GenJnlLine."Posting Date" (source line 2354)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine, NewCVLedgEntryBuf, TempOldCustLedgEntry, Cust
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True
    - ApplyingDate := GenJnlLine."Posting Date" (source line 2354)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine, NewCVLedgEntryBuf, TempOldCustLedgEntry, Cust
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False
    - ApplyingDate := GenJnlLine."Posting Date" (source line 2354)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine, NewCVLedgEntryBuf, TempOldCustLedgEntry, Cust
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OldCVLedgEntryBuf.Open
- Source: Codeunit12.txt:2372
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
- Source: Codeunit12.txt:2384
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
- Source: Codeunit12.txt:2387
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
- Source: Codeunit12.txt:2401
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
- Source: Codeunit12.txt:2404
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
- Source: Codeunit12.txt:2405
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
- Source: Codeunit12.txt:2414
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
- Source: Codeunit12.txt:2435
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
- Source: Codeunit12.txt:2438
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
- Source: Codeunit12.txt:2441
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
- Source: Codeunit12.txt:2857
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCVLedgEntryBuf."Amount to Apply"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT          ((Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") AND           GenJnlLine."Allow Application")
- Source: Codeunit12.txt:2861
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
- Source: Codeunit12.txt:2874
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True
    - ApplyingDate := GenJnlLine."Posting Date" (source line 2872)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine, NewCVLedgEntryBuf, TempOldVendLedgEntry, Vend
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True
    - ApplyingDate := GenJnlLine."Posting Date" (source line 2872)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine, NewCVLedgEntryBuf, TempOldVendLedgEntry, Vend
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False
    - ApplyingDate := GenJnlLine."Posting Date" (source line 2872)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine, NewCVLedgEntryBuf, TempOldVendLedgEntry, Vend
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntry.Prepayment)
- Source: Codeunit12.txt:2898
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unrealized VAT [Field 48, Boolean]
  - GLSetup -> Table 98 (General Ledger Setup).Prepayment Unrealized VAT [Field 151, Boolean]
  - TempOldVendLedgEntry -> Table 25 (Vendor Ledger Entry).Prepayment [Field 90, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True
    - TempOldVendLedgEntry.Prepayment := Prepayment (source line 2891)
      - Upstream Prepayment has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT"
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True
    - TempOldVendLedgEntry.Prepayment := Prepayment (source line 2891)
      - Upstream Prepayment has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT"
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True
    - TempOldVendLedgEntry.Prepayment := Prepayment (source line 2891)
      - Upstream Prepayment has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Unrealized VAT", GLSetup."Prepayment Unrealized VAT"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsNotPayment(TempOldVendLedgEntry."Document Type")
- Source: Codeunit12.txt:2901
- Table field references:
  - TempOldVendLedgEntry -> Table 25 (Vendor Ledger Entry).Document Type [Field 5, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True
    - TempOldVendLedgEntry."Document Type" := "Document Type" (source line 2891)
  - Incoming path 2: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = False -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = True -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True
    - TempOldVendLedgEntry."Document Type" := "Document Type" (source line 2891)
  - Incoming path 3: IF (NewCVLedgEntryBuf."Amount to Apply" = 0) = True -> IF ((GenJnlLine."Applies-to Doc. No." = '') AND (GenJnlLine."Applies-to ID" = '') AND          NOT     …) = False -> IF (NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate)) = True -> IF (GLSetup."Unrealized VAT" OR            (GLSetup."Prepayment Unrealized VAT" AND TempOldVendLedgEntr…) = True
    - TempOldVendLedgEntry."Document Type" := "Document Type" (source line 2891)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Applies-to Doc. No." <> ''
- Source: Codeunit12.txt:2915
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
- Source: Codeunit12.txt:2918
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
- Source: Codeunit12.txt:2919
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
- Source: Codeunit12.txt:2928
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
- Source: Codeunit12.txt:2949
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
- Source: Codeunit12.txt:2952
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
- Source: Codeunit12.txt:4037
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcAmtLCYAdjustment

IF condition: CVLedgEntryBuf."Currency Code" = ''
- Source: Codeunit12.txt:2239
- Table field references:
  - CVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CVLedgEntryBuf."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AdjustedAmountLCY <> CVLedgEntryBuf."Remaining Amt. (LCY)"
- Source: Codeunit12.txt:2245
- Table field references:
  - CVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amt. (LCY) [Field 16, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CVLedgEntryBuf."Currency Code" = '') = True
    - AdjustedAmountLCY := ROUND(CVLedgEntryBuf."Remaining Amount" / CVLedgEntryBuf."Adjusted Currency Factor") (source line 2242)
      - Upstream CVLedgEntryBuf."Remaining Amount" has no tracked assignment on this path
      - Upstream CVLedgEntryBuf."Adjusted Currency Factor" has no tracked assignment on this path
    - Unresolved incoming values: CVLedgEntryBuf."Remaining Amt. (LCY)"
  - Incoming path 2: IF (CVLedgEntryBuf."Currency Code" = '') = False
    - AdjustedAmountLCY := ROUND(CVLedgEntryBuf."Remaining Amount" / CVLedgEntryBuf."Adjusted Currency Factor") (source line 2242)
      - Upstream CVLedgEntryBuf."Remaining Amount" has no tracked assignment on this path
      - Upstream CVLedgEntryBuf."Adjusted Currency Factor" has no tracked assignment on this path
    - Unresolved incoming values: CVLedgEntryBuf."Remaining Amt. (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcApplication

IF condition: AppliedAmount = 0
- Source: Codeunit12.txt:2198
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AppliedAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OldCVLedgEntryBuf.Open
- Source: Codeunit12.txt:2208
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Open [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AppliedAmount = 0) = True
    - OldCVLedgEntryBuf.Open := OldCVLedgEntryBuf."Remaining Amount" <> 0 (source line 2207)
      - Upstream OldCVLedgEntryBuf."Remaining Amount" has no tracked assignment on this path
  - Incoming path 2: IF (AppliedAmount = 0) = False
    - OldCVLedgEntryBuf.Open := OldCVLedgEntryBuf."Remaining Amount" <> 0 (source line 2207)
      - Upstream OldCVLedgEntryBuf."Remaining Amount" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NewCVLedgEntryBuf.Open AND NOT AllApplied
- Source: Codeunit12.txt:2225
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
- Source: Codeunit12.txt:2065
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
- Source: Codeunit12.txt:2074
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((NewCVLedgEntryBuf."Document Type" <> NewCVLedgEntryBuf."Document Type"::Payment) AND           (N…) = True
    - Unresolved incoming values: ApplnRounding, ApplnRoundingPrecision
  - Incoming path 2: IF (((NewCVLedgEntryBuf."Document Type" <> NewCVLedgEntryBuf."Document Type"::Payment) AND           (N…) = False
    - Unresolved incoming values: ApplnRounding, ApplnRoundingPrecision
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcCurrencyRealizedGainLoss

IF condition: CVLedgEntryBuf."Currency Code" = ''
- Source: Codeunit12.txt:2179
- Table field references:
  - CVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CVLedgEntryBuf."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RealizedGainLossLCY <> 0
- Source: Codeunit12.txt:2185
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CVLedgEntryBuf."Currency Code" = '') = True
    - RealizedGainLossLCY := AppliedAmountLCY - ROUND(AppliedAmount / CVLedgEntryBuf."Original Currency Factor") (source line 2183)
      - Upstream AppliedAmountLCY has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - Incoming path 2: IF (CVLedgEntryBuf."Currency Code" = '') = False
    - RealizedGainLossLCY := AppliedAmountLCY - ROUND(AppliedAmount / CVLedgEntryBuf."Original Currency Factor") (source line 2183)
      - Upstream AppliedAmountLCY has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RealizedGainLossLCY < 0
- Source: Codeunit12.txt:2186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CVLedgEntryBuf."Currency Code" = '') = True -> IF (RealizedGainLossLCY <> 0) = True
    - RealizedGainLossLCY := AppliedAmountLCY - ROUND(AppliedAmount / CVLedgEntryBuf."Original Currency Factor") (source line 2183)
      - Upstream AppliedAmountLCY has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - Incoming path 2: IF (CVLedgEntryBuf."Currency Code" = '') = False -> IF (RealizedGainLossLCY <> 0) = True
    - RealizedGainLossLCY := AppliedAmountLCY - ROUND(AppliedAmount / CVLedgEntryBuf."Original Currency Factor") (source line 2183)
      - Upstream AppliedAmountLCY has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcCurrencyUnrealizedGainLoss

IF condition: (CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)
- Source: Codeunit12.txt:2149
- Table field references:
  - CVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CVLedgEntryBuf."Currency Code", RemainingAmountBeforeAppln
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer
- Source: Codeunit12.txt:2153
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
- Source: Codeunit12.txt:2164
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = True -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True
    - UnRealizedGainLossLCY := ROUND(             DtldCustLedgEntry.GetUnrealizedGainLossAmount(CVLedgEntryBuf."Entry No.") *             ABS(AppliedAmount / RemainingAmountBeforeAppln)) (source line 2154)
      - Upstream CVLedgEntryBuf."Entry No." has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - Incoming path 2: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True
    - UnRealizedGainLossLCY := ROUND(             DtldCustLedgEntry.GetUnrealizedGainLossAmount(CVLedgEntryBuf."Entry No.") *             ABS(AppliedAmount / RemainingAmountBeforeAppln)) (source line 2154)
      - Upstream CVLedgEntryBuf."Entry No." has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - Incoming path 3: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = True -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False
    - UnRealizedGainLossLCY := ROUND(             DtldVendLedgEntry.GetUnrealizedGainLossAmount(CVLedgEntryBuf."Entry No.") *             ABS(AppliedAmount / RemainingAmountBeforeAppln)) (source line 2159)
      - Upstream CVLedgEntryBuf."Entry No." has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UnRealizedGainLossLCY < 0
- Source: Codeunit12.txt:2165
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = True -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True -> IF (UnRealizedGainLossLCY <> 0) = True
    - UnRealizedGainLossLCY := ROUND(             DtldCustLedgEntry.GetUnrealizedGainLossAmount(CVLedgEntryBuf."Entry No.") *             ABS(AppliedAmount / RemainingAmountBeforeAppln)) (source line 2154)
      - Upstream CVLedgEntryBuf."Entry No." has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - Incoming path 2: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True -> IF (UnRealizedGainLossLCY <> 0) = True
    - UnRealizedGainLossLCY := ROUND(             DtldCustLedgEntry.GetUnrealizedGainLossAmount(CVLedgEntryBuf."Entry No.") *             ABS(AppliedAmount / RemainingAmountBeforeAppln)) (source line 2154)
      - Upstream CVLedgEntryBuf."Entry No." has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - Incoming path 3: IF ((CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0)) = True -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (UnRealizedGainLossLCY <> 0) = True
    - UnRealizedGainLossLCY := ROUND(             DtldVendLedgEntry.GetUnrealizedGainLossAmount(CVLedgEntryBuf."Entry No.") *             ABS(AppliedAmount / RemainingAmountBeforeAppln)) (source line 2159)
      - Upstream CVLedgEntryBuf."Entry No." has no tracked assignment on this path
      - Upstream AppliedAmount has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcLCYToAddCurr

IF condition: AddCurrencyCode = ''
- Source: Codeunit12.txt:4358
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtDisc

IF condition: (PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,TRUE,TRUE) AND           ((OldCVLedgEntryBuf2."Amount to Apply" = 0) OR PaymentExceedsLiability) OR           (PaymentToleranceMgt.CheckCalcP…
- Source: Codeunit12.txt:1618
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ToleratedPaymentExceedsLiability := ABS(NewCVLedgEntryBuf."Remaining Amount" + PmtTolAmtToBeApplied) >= MinimalPossibleLiability (source line 1616)
      - Upstream NewCVLedgEntryBuf."Remaining Amount" has no tracked assignment on this path
      - Upstream PmtTolAmtToBeApplied has no tracked assignment on this path
    - Unresolved incoming values: NewCVLedgEntryBuf, OldCVLedgEntryBuf2, ApplnRoundingPrecision, OldCVLedgEntryBuf2."Amount to Apply", PaymentExceedsLiability
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) AND (AddCurrencyCode <> '')
- Source: Codeunit12.txt:1631
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,T…) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND            (PmtDiscLCY <> 0)
- Source: Codeunit12.txt:1636
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Excl. VAT [Field 28, Boolean]
  - GLSetup -> Table 98 (General Ledger Setup).Adjust for Payment Disc. [Field 49, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,T…) = True -> IF ((NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) AND (AddCurrencyCode <> '')) = True
    - PmtDiscLCY := ROUND(             (NewCVLedgEntryBuf."Original Amount" + PmtDisc) / NewCVLedgEntryBuf."Original Currency Factor") -           NewCVLedgEntryBuf."Original Amt. (LCY)" (source line 1624)
      - Upstream NewCVLedgEntryBuf."Original Amount" has no tracked assignment on this path
      - Upstream PmtDisc has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc."
  - Incoming path 2: IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,T…) = True -> IF ((NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) AND (AddCurrencyCode <> '')) = False
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc.", PmtDiscLCY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtDiscIfAdjVAT

IF condition: OldCVLedgEntryBuf."Original Amt. (LCY)" = 0
- Source: Codeunit12.txt:1668
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Original Amt. (LCY) [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldCVLedgEntryBuf."Original Amt. (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")
- Source: Codeunit12.txt:1671
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True
    - Unresolved incoming values: AddCurrencyCode, OldCVLedgEntryBuf."Currency Code"
  - Incoming path 2: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = False
    - Unresolved incoming values: AddCurrencyCode, OldCVLedgEntryBuf."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OriginalAmountAddCurr <> 0
- Source: Codeunit12.txt:1678
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True
    - OriginalAmountAddCurr := OldCVLedgEntryBuf.Amount (source line 1672)
      - Upstream OldCVLedgEntryBuf.Amount has no tracked assignment on this path
  - Incoming path 2: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = False -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True
    - OriginalAmountAddCurr := OldCVLedgEntryBuf.Amount (source line 1672)
      - Upstream OldCVLedgEntryBuf.Amount has no tracked assignment on this path
  - Incoming path 3: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = False
    - OriginalAmountAddCurr := CalcLCYToAddCurr(OldCVLedgEntryBuf."Original Amt. (LCY)") (source line 1674)
      - Upstream OldCVLedgEntryBuf."Original Amt. (LCY)" has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldCVLedgEntryBuf."Transaction No." = NextTransactionNo
- Source: Codeunit12.txt:1685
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
- Source: Codeunit12.txt:1687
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
- Source: Codeunit12.txt:1692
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
- Source: Codeunit12.txt:1699
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).Adjust for Payment Discount [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True
    - VATPostingSetup."Adjust for Payment Discount" := TaxJurisdiction."Adjust for Payment Discount" (source line 1696)
      - Upstream TaxJurisdiction."Adjust for Payment Discount" has no tracked assignment on this path
  - Incoming path 2: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = False -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True
    - VATPostingSetup."Adjust for Payment Discount" := TaxJurisdiction."Adjust for Payment Discount" (source line 1696)
      - Upstream TaxJurisdiction."Adjust for Payment Discount" has no tracked assignment on this path
  - Incoming path 3: IF (OldCVLedgEntryBuf."Original Amt. (LCY)" = 0) = True -> IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = False -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True
    - VATPostingSetup."Adjust for Payment Discount" := TaxJurisdiction."Adjust for Payment Discount" (source line 1696)
      - Upstream TaxJurisdiction."Adjust for Payment Discount" has no tracked assignment on this path
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastConnectionNo <> VATEntry2."Sales Tax Connection No."
- Source: Codeunit12.txt:1700
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Sales Tax Connection No. [Field 37, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True
    - LastConnectionNo := 0 (source line 1689)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - Incoming path 2: IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = True -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True
    - LastConnectionNo := 0 (source line 1689)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - Incoming path 3: IF ((AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code")) = False -> IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True
    - LastConnectionNo := 0 (source line 1689)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastConnectionNo <> 0
- Source: Codeunit12.txt:1701
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - LastConnectionNo := 0 (source line 1689)
  - Incoming path 2: IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - LastConnectionNo := 0 (source line 1689)
  - Incoming path 3: IF (OriginalAmountAddCurr <> 0) = True -> IF (OldCVLedgEntryBuf."Transaction No." = NextTransactionNo) = True -> IF (VATEntry2.FINDSET) = True -> IF (VATEntry2."VAT Calculation Type" =              VATEntry2."VAT Calculation Type"::"Sales Tax") = True -> IF (VATPostingSetup."Adjust for Payment Discount") = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - LastConnectionNo := 0 (source line 1689)
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: EntryType
- Source: Codeunit12.txt:1725
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PmtDiscAddCurr2 <> 0) AND (PmtDiscLCY2 = 0)
- Source: Codeunit12.txt:1749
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
- Source: Codeunit12.txt:1756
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
- Source: Codeunit12.txt:1769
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
- Source: Codeunit12.txt:1784
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Accepted Pmt. Disc. Tolerance [Field 82, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode
- Source: Codeunit12.txt:1795
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance") = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", AddCurrencyCode
  - Incoming path 2: IF (NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance") = False
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND (PmtDiscTolLCY <> 0)
- Source: Codeunit12.txt:1800
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Excl. VAT [Field 28, Boolean]
  - GLSetup -> Table 98 (General Ledger Setup).Adjust for Payment Disc. [Field 49, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance") = True -> IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) = True
    - PmtDiscTolLCY := ROUND(           (NewCVLedgEntryBuf."Original Amount" + PmtDiscTol) / NewCVLedgEntryBuf."Original Currency Factor") -         NewCVLedgEntryBuf."Original Amt. (LCY)" (source line 1788)
      - Upstream NewCVLedgEntryBuf."Original Amount" has no tracked assignment on this path
      - Upstream PmtDiscTol has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc."
  - Incoming path 2: IF (NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance") = False -> IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) = True
    - PmtDiscTolLCY := ROUND(           (NewCVLedgEntryBuf."Original Amount" + PmtDiscTol) / NewCVLedgEntryBuf."Original Currency Factor") -         NewCVLedgEntryBuf."Original Amt. (LCY)" (source line 1788)
      - Upstream NewCVLedgEntryBuf."Original Amount" has no tracked assignment on this path
      - Upstream PmtDiscTol has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc."
  - Incoming path 3: IF (NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance") = True -> IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) = False
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc.", PmtDiscTolLCY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtDiscVATAmounts

CASE condition: VATEntry2."VAT Calculation Type"
- Source: Codeunit12.txt:1850
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR              (VATEntry2."Additional-Currency Amount" + VATEntry2."Add.-Currency Unrealized Amt." <> 0)
- Source: Codeunit12.txt:1853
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
- Source: Codeunit12.txt:1856
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Option member: VAT Calculation Type::Full VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Normal VAT",         VATEnt… -> IF ((VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR              (VATEntry2."Additional-Curr…) = True
    - Unresolved incoming values: VATBase, VATEntry2."VAT Calculation Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATBaseAddCurr = 0) AND                (VATEntry2."VAT Calculation Type" <> VATEntry2."VAT Calculation Type"::"Full VAT")
- Source: Codeunit12.txt:1867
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
- Source: Codeunit12.txt:1886
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Type [Field 7, Option]
  - VATEntry2 -> Table 254 (VAT Entry).Use Tax [Field 32, Boolean]
- Option member: Type::Purchase - resolved; allowed values: [, Purchase, Sale, Settlement]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax")
    - Unresolved incoming values: VATEntry2.Type, VATEntry2."Use Tax"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR                (VATEntry2."Additional-Currency Amount" + VATEntry2."Add.-Currency Unrealized Amt." <> 0)
- Source: Codeunit12.txt:1891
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
- Source: Codeunit12.txt:1894
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax") -> IF ((VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") = False -> IF ((VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR                (VATEntry2."Additional-Cu…) = True
    - Unresolved incoming values: VATBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATBaseAddCurr = 0
- Source: Codeunit12.txt:1904
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax") -> IF ((VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") = False -> IF ((VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR                (VATEntry2."Additional-Cu…) = True -> IF (VATBase = 0) = True
    - Unresolved incoming values: VATBaseAddCurr
  - Incoming path 2: CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax") -> IF ((VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") = False -> IF ((VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR                (VATEntry2."Additional-Cu…) = True -> IF (VATBase = 0) = False
    - Unresolved incoming values: VATBaseAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtDiscVATBases

CASE condition: VATEntry2."VAT Calculation Type"
- Source: Codeunit12.txt:1814
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtTolerance

IF condition: OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0
- Source: Codeunit12.txt:1577
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Accepted Payment Tolerance [Field 81, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldCVLedgEntryBuf2."Accepted Payment Tolerance"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode
- Source: Codeunit12.txt:1590
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0) = True
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", AddCurrencyCode
  - Incoming path 2: IF (OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0) = False
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code", AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND (PmtTolLCY <> 0)
- Source: Codeunit12.txt:1595
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Excl. VAT [Field 28, Boolean]
  - GLSetup -> Table 98 (General Ledger Setup).Adjust for Payment Disc. [Field 49, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0) = True -> IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) = True
    - PmtTolLCY := ROUND(           (NewCVLedgEntryBuf."Original Amount" + PmtTol) / NewCVLedgEntryBuf."Original Currency Factor") -         NewCVLedgEntryBuf."Original Amt. (LCY)" (source line 1582)
      - Upstream NewCVLedgEntryBuf."Original Amount" has no tracked assignment on this path
      - Upstream PmtTol has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc."
  - Incoming path 2: IF (OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0) = False -> IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) = True
    - PmtTolLCY := ROUND(           (NewCVLedgEntryBuf."Original Amount" + PmtTol) / NewCVLedgEntryBuf."Original Currency Factor") -         NewCVLedgEntryBuf."Original Amt. (LCY)" (source line 1582)
      - Upstream NewCVLedgEntryBuf."Original Amount" has no tracked assignment on this path
      - Upstream PmtTol has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc."
  - Incoming path 3: IF (OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0) = True -> IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) = False
    - Unresolved incoming values: GLSetup."Pmt. Disc. Excl. VAT", GLSetup."Adjust for Payment Disc.", PmtTolLCY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalcPmtTolerancePossible

CASE condition: "Account Type"
- Source: Codeunit12.txt:1560
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CalculateCurrentBalance

IF condition: (AccountNo <> '') AND (BalAccountNo <> '')
- Source: Codeunit12.txt:4647
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountNo, BalAccountNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountNo = BalAccountNo
- Source: Codeunit12.txt:4650
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AccountNo <> '') AND (BalAccountNo <> '')) = True
    - Unresolved incoming values: AccountNo, BalAccountNo
  - Incoming path 2: IF ((AccountNo <> '') AND (BalAccountNo <> '')) = False
    - Unresolved incoming values: AccountNo, BalAccountNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT InclVATAmount
- Source: Codeunit12.txt:4653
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
- Source: Codeunit12.txt:4656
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
- Source: Codeunit12.txt:4479
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CheckDimValueForDisposal

IF condition: ((GenJnlLine.Amount = 0) OR (GenJnlLine."Amount (LCY)" = 0)) AND          (GenJnlLine."FA Posting Type" = GenJnlLine."FA Posting Type"::Disposal)
- Source: Codeunit12.txt:4609
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Amount [Field 13, Decimal]
  - GenJnlLine.Amount (LCY) FA Posting Type: unresolved (field_not_found)
  - GenJnlLine -> Table 81 (Gen. Journal Line).FA Posting Type [Field 5601, Option]
- Option member: FA Posting Type::Disposal - resolved; allowed values: [, Acquisition Cost, Depreciation, Write-Down, Appreciation, Custom 1, Custom 2, Disposal, Maintenance]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.Amount, GenJnlLine."Amount (LCY)", GenJnlLine."FA Posting Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID")
- Source: Codeunit12.txt:4614
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((GenJnlLine.Amount = 0) OR (GenJnlLine."Amount (LCY)" = 0)) AND          (GenJnlLine."FA Posting T…) = True
    - Unresolved incoming values: TableID, AccNo, GenJnlLine."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CheckGLAccDimError

IF condition: DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID")
- Source: Codeunit12.txt:4632
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableID, AccNo, GenJnlLine."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Line No." <> 0
- Source: Codeunit12.txt:4635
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
- Source: Codeunit12.txt:1283
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CheckCurrentBalance, CurrentBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CheckPurchExtDocNo

IF condition: NOT (PurchSetup."Ext. Doc. No. Mandatory" OR (GenJnlLine."External Document No." <> ''))
- Source: Codeunit12.txt:4588
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Ext. Doc. No. Mandatory [Field 8, Boolean]
  - GenJnlLine -> Table 81 (Gen. Journal Line).External Document No. [Field 77, Code100]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Ext. Doc. No. Mandatory", GenJnlLine."External Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OldVendLedgEntry.ISEMPTY
- Source: Codeunit12.txt:4597
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (PurchSetup."Ext. Doc. No. Mandatory" OR (GenJnlLine."External Document No." <> ''))) = True
    - Unresolved incoming values: OldVendLedgEntry.ISEMPTY
  - Incoming path 2: IF (NOT (PurchSetup."Ext. Doc. No. Mandatory" OR (GenJnlLine."External Document No." <> ''))) = False
    - Unresolved incoming values: OldVendLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CheckSalesExtDocNo

IF condition: NOT SalesSetup."Ext. Doc. No. Mandatory"
- Source: Codeunit12.txt:4569
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Ext. Doc. No. Mandatory [Field 8, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Ext. Doc. No. Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Document Type" IN          [GenJnlLine."Document Type"::Invoice,           GenJnlLine."Document Type"::"Credit Memo",           GenJnlLine."Document Type"::Payment,           GenJnlLine."Document Type"::Refund,           GenJnl…
- Source: Codeunit12.txt:4572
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
- Source: Codeunit12.txt:129
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CheckLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OverrideDimErr
- Source: Codeunit12.txt:130
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True
    - Unresolved incoming values: OverrideDimErr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bill-to/Pay-to No." = ''
- Source: Codeunit12.txt:137
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = False
  - Incoming path 3: IF (CheckLine) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit12.txt:138
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Date" = 0D
- Source: Codeunit12.txt:144
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor])
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor])
  - Incoming path 3: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Due Date" = 0D
- Source: Codeunit12.txt:146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True
  - Incoming path 3: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextEntryNo = 0
- Source: Codeunit12.txt:153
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
- Source: Codeunit12.txt:158
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True
  - Incoming path 2: IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True
  - Incoming path 3: IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Account No." <> '') AND              (NOT "System-Created Entry") AND              ("Account Type" IN               ["Account Type"::Customer,                "Account Type"::Vendor,                "Account Type"::"Fixed Asset"])
- Source: Codeunit12.txt:159
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF ("Account No." <> '') = True
  - Incoming path 2: IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF ("Account No." <> '') = True
  - Incoming path 3: IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF ("Account No." <> '') = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." <> ''
- Source: Codeunit12.txt:170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CreateGLEntriesForTotalAmounts

IF condition: FINDSET
- Source: Codeunit12.txt:4823
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLEntryInserted AND LedgEntryInserted
- Source: Codeunit12.txt:4833
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - GLEntryInserted := TRUE (source line 4828)
    - Unresolved incoming values: LedgEntryInserted
  - Incoming path 2: IF (FINDSET) = False
    - GLEntryInserted := TRUE (source line 4828)
    - Unresolved incoming values: LedgEntryInserted
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CreateGLEntriesForTotalAmountsUnapply

IF condition: FINDSET
- Source: Codeunit12.txt:4802
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CreateGLEntry

IF condition: UseAmountAddCurr
- Source: Codeunit12.txt:1431
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseAmountAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CustPostApplyCustLedgEntry

IF condition: NextEntryNo = 0
- Source: Codeunit12.txt:2471
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NextEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Group" = ''
- Source: Codeunit12.txt:2479
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextEntryNo = 0) = True
  - Incoming path 2: IF (NextEntryNo = 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldLedgEntryInserted
- Source: Codeunit12.txt:2503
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
- Source: Codeunit12.txt:2504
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
- Source: Codeunit12.txt:2766
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VATEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,VATPostingSetup."Unrealized VAT Type"::"Last (Fully Paid)"]
- Source: Codeunit12.txt:2769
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
- Source: Codeunit12.txt:2773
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
- Source: Codeunit12.txt:2778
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
- Source: Codeunit12.txt:2782
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Sales Tax Connection No. [Field 37, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True
    - LastConnectionNo := 0 (source line 2779)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - Incoming path 2: IF (VATEntry2.FINDSET) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True
    - LastConnectionNo := 0 (source line 2779)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - Incoming path 3: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True
    - LastConnectionNo := 0 (source line 2779)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPart > 0
- Source: Codeunit12.txt:2795
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / CustLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               CustLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 2787)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream CustLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - Incoming path 2: IF (VATEntry2.FINDSET) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / CustLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               CustLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 2787)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream CustLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - Incoming path 3: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / CustLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               CustLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 2787)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream CustLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATEntry2."VAT Calculation Type"
- Source: Codeunit12.txt:2796
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPart = 1
- Source: Codeunit12.txt:2812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (VATPart > 0) = True -> CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Normal VAT",               …
    - Unresolved incoming values: VATPart
  - Incoming path 2: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (VATPart > 0) = True -> CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax")
    - Unresolved incoming values: VATPart
  - Incoming path 3: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True -> IF (VATPart > 0) = True -> CASE VATEntry2."VAT Calculation Type" unmatched
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / CustLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               CustLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 2787)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream CustLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.ExchangeAccounts

IF condition: ("Currency Code" <> '') AND NOT "System-Created Entry"
- Source: Codeunit12.txt:1337
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.ExchangeAmtLCYToFCY2

IF condition: UseCurrFactorOnly
- Source: Codeunit12.txt:4398
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseCurrFactorOnly
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.FindAmtForAppln

IF condition: OldCVLedgEntryBuf2.GETFILTER(Positive) <> ''
- Source: Codeunit12.txt:2084
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldCVLedgEntryBuf2."Amount to Apply" <> 0
- Source: Codeunit12.txt:2085
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True
    - Unresolved incoming values: OldCVLedgEntryBuf2."Amount to Apply"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,FALSE,FALSE) AND               (ABS(OldCVLedgEntryBuf2."Amount to Apply") >=                ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCV…
- Source: Codeunit12.txt:2086
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Pmt. Disc. Possible [Field 77, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True
    - Unresolved incoming values: NewCVLedgEntryBuf, OldCVLedgEntryBuf2, ApplnRoundingPrecision, OldCVLedgEntryBuf2."Amount to Apply", OldCVLedgEntryBuf2."Remaining Amount", OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldCVLedgEntryBuf2."Amount to Apply" <> 0
- Source: Codeunit12.txt:2096
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Amount to Apply [Field 84, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = False
    - Unresolved incoming values: OldCVLedgEntryBuf2."Amount to Apply"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,FALSE,FALSE) AND               (ABS(OldCVLedgEntryBuf2."Amount to Apply") >=                ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCV…
- Source: Codeunit12.txt:2097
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
- Source: Codeunit12.txt:2115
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
- Source: Codeunit12.txt:2121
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
- Source: Codeunit12.txt:2126
- Table field references:
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True -> IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,F…) = True -> IF ((ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingP…) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = False
    - AppliedAmount := AppliedAmount - (OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") (source line 2119)
      - Depends on AppliedAmount assigned AppliedAmount - (OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") at line 2119
      - Upstream OldCVLedgEntryBuf2."Remaining Amount" has no tracked assignment on this path
    - Unresolved incoming values: OldCVLedgEntryBuf2."Remaining Amount"
  - Incoming path 2: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = True -> IF ((PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,F…) = False -> IF ((ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingP…) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = False
    - AppliedAmount := AppliedAmount - (OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") (source line 2119)
      - Depends on AppliedAmount assigned AppliedAmount - (OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") at line 2119
      - Upstream OldCVLedgEntryBuf2."Remaining Amount" has no tracked assignment on this path
    - Unresolved incoming values: OldCVLedgEntryBuf2."Remaining Amount"
  - Incoming path 3: IF (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') = True -> IF (OldCVLedgEntryBuf2."Amount to Apply" <> 0) = False -> IF ((ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") < ApplnRoundingP…) = True -> IF (NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code") = False
    - AppliedAmount := AppliedAmount - (OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") (source line 2119)
      - Depends on AppliedAmount assigned AppliedAmount - (OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Amount to Apply") at line 2119
      - Upstream OldCVLedgEntryBuf2."Remaining Amount" has no tracked assignment on this path
    - Unresolved incoming values: OldCVLedgEntryBuf2."Remaining Amount"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewCVLedgEntryBuf."Currency Code" <> ''
- Source: Codeunit12.txt:2134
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
- Source: Codeunit12.txt:1239
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGLEntryBuf.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrencyCode = ''
- Source: Codeunit12.txt:1242
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempGLEntryBuf.FINDSET) = True
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLReg."To Entry No." = 0
- Source: Codeunit12.txt:1252
- Table field references:
  - GLReg -> Table 45 (G/L Register).To Entry No. [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = True
    - Unresolved incoming values: GLReg."To Entry No."
  - Incoming path 2: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = False
    - Unresolved incoming values: GLReg."To Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostAccSetup.GET
- Source: Codeunit12.txt:1264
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
- Source: Codeunit12.txt:1265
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
- Source: Codeunit12.txt:4878
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Denominator
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Numerator <> 0
- Source: Codeunit12.txt:4881
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Denominator = 0) = True
    - Unresolved incoming values: Numerator
  - Incoming path 2: IF (Denominator = 0) = False
    - Unresolved incoming values: Numerator
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Additional Reporting Currency" <> ''
- Source: Codeunit12.txt:4884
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
- Source: Codeunit12.txt:4713
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amount, AmountACY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetAppliedAmountFromBuffers

IF condition: ((NewCVLedgEntryBuf."Document Type" = NewCVLedgEntryBuf."Document Type"::Payment) AND           (OldCVLedgEntryBuf."Document Type" = OldCVLedgEntryBuf."Document Type"::"Credit Memo")) OR          ((NewCVLedgEntryBuf."Document Type" = NewCV…
- Source: Codeunit12.txt:4865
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
- Source: Codeunit12.txt:4532
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Currency Code [Field 11, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCVLedgEntryBuf."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode = ''
- Source: Codeunit12.txt:4538
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Currency Code" <> '') = True
    - CurrencyCode := NewCVLedgEntryBuf."Currency Code" (source line 4533)
      - Upstream NewCVLedgEntryBuf."Currency Code" has no tracked assignment on this path
  - Incoming path 2: IF (NewCVLedgEntryBuf."Currency Code" <> '') = False
    - CurrencyCode := OldCVLedgEntryBuf."Currency Code" (source line 4535)
      - Upstream OldCVLedgEntryBuf."Currency Code" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplnCurrency.GET(CurrencyCode) AND (ApplnCurrency."Appln. Rounding Precision" <> 0)
- Source: Codeunit12.txt:4542
- Table field references:
  - ApplnCurrency -> Table 4 (Currency).Appln. Rounding Precision [Field 44, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCVLedgEntryBuf."Currency Code" <> '') = True -> IF (CurrencyCode = '') = True
    - Unresolved incoming values: CurrencyCode, ApplnCurrency."Appln. Rounding Precision"
  - Incoming path 2: IF (NewCVLedgEntryBuf."Currency Code" <> '') = False -> IF (CurrencyCode = '') = True
    - Unresolved incoming values: CurrencyCode, ApplnCurrency."Appln. Rounding Precision"
  - Incoming path 3: IF (NewCVLedgEntryBuf."Currency Code" <> '') = True -> IF (CurrencyCode = '') = False
    - CurrencyCode := NewCVLedgEntryBuf."Currency Code" (source line 4533)
      - Upstream NewCVLedgEntryBuf."Currency Code" has no tracked assignment on this path
    - Unresolved incoming values: ApplnCurrency."Appln. Rounding Precision"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetCurrency

IF condition: Currency.Code <> CurrencyCode
- Source: Codeunit12.txt:4664
- Table field references:
  - Currency -> Table 4 (Currency).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Currency.Code, CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode = ''
- Source: Codeunit12.txt:4665
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Currency.Code <> CurrencyCode) = True
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetCurrencyExchRate

IF condition: AddCurrencyCode = ''
- Source: Codeunit12.txt:4368
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Reversing Entry"
- Source: Codeunit12.txt:4377
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Reversing Entry [Field 108, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddCurrencyCode = '') = True
    - Unresolved incoming values: GenJnlLine."Reversing Entry"
  - Incoming path 2: IF (AddCurrencyCode = '') = False
    - Unresolved incoming values: GenJnlLine."Reversing Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NewCurrencyDate <> CurrencyDate) OR          UseCurrFactorOnly
- Source: Codeunit12.txt:4379
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddCurrencyCode = '') = True -> IF (GenJnlLine."Reversing Entry") = True
    - NewCurrencyDate := NewCurrencyDate - 1 (source line 4378)
      - Depends on NewCurrencyDate assigned NewCurrencyDate - 1 at line 4378
    - Unresolved incoming values: CurrencyDate, UseCurrFactorOnly
  - Incoming path 2: IF (AddCurrencyCode = '') = False -> IF (GenJnlLine."Reversing Entry") = True
    - NewCurrencyDate := NewCurrencyDate - 1 (source line 4378)
      - Depends on NewCurrencyDate assigned NewCurrencyDate - 1 at line 4378
    - Unresolved incoming values: CurrencyDate, UseCurrFactorOnly
  - Incoming path 3: IF (AddCurrencyCode = '') = True -> IF (GenJnlLine."Reversing Entry") = False
    - NewCurrencyDate := GenJnlLine."Posting Date" (source line 4376)
      - Upstream GenJnlLine."Posting Date" has no tracked assignment on this path
    - Unresolved incoming values: CurrencyDate, UseCurrFactorOnly
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."FA Add.-Currency Factor" <> 0) AND          (GenJnlLine."FA Add.-Currency Factor" <> CurrencyFactor)
- Source: Codeunit12.txt:4387
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).FA Add.-Currency Factor [Field 98, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddCurrencyCode = '') = True -> IF (GenJnlLine."Reversing Entry") = True -> IF ((NewCurrencyDate <> CurrencyDate) OR          UseCurrFactorOnly) = True
    - CurrencyFactor := CurrExchRate.ExchangeRate(CurrencyDate,AddCurrencyCode) (source line 4384)
      - Upstream CurrencyDate has no tracked assignment on this path
      - Upstream AddCurrencyCode has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."FA Add.-Currency Factor"
  - Incoming path 2: IF (AddCurrencyCode = '') = False -> IF (GenJnlLine."Reversing Entry") = True -> IF ((NewCurrencyDate <> CurrencyDate) OR          UseCurrFactorOnly) = True
    - CurrencyFactor := CurrExchRate.ExchangeRate(CurrencyDate,AddCurrencyCode) (source line 4384)
      - Upstream CurrencyDate has no tracked assignment on this path
      - Upstream AddCurrencyCode has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."FA Add.-Currency Factor"
  - Incoming path 3: IF (AddCurrencyCode = '') = True -> IF (GenJnlLine."Reversing Entry") = False -> IF ((NewCurrencyDate <> CurrencyDate) OR          UseCurrFactorOnly) = True
    - CurrencyFactor := CurrExchRate.ExchangeRate(CurrencyDate,AddCurrencyCode) (source line 4384)
      - Upstream CurrencyDate has no tracked assignment on this path
      - Upstream AddCurrencyCode has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."FA Add.-Currency Factor"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetDtldCustLedgEntryAccNo

CASE condition: "Entry Type"
- Source: Codeunit12.txt:2673
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Pmt. Disc. Tolerance Posting"
- Source: Codeunit12.txt:2700
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Tolerance Posting [Field 92, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Payment Tolerance Posting"
- Source: Codeunit12.txt:2707
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Payment Tolerance Posting [Field 99, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Payment Tolerance Posting"
- Source: Codeunit12.txt:2717
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Payment Tolerance Posting [Field 99, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Pmt. Disc. Tolerance Posting"
- Source: Codeunit12.txt:2727
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Tolerance Posting [Field 92, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Unapply
- Source: Codeunit12.txt:2737
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Entry Type" IN ("Entry Type"::"Payment Discount (VAT Adjustment)",           "Entry Type"::"Paymen…
    - Unresolved incoming values: Unapply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetDtldVendLedgEntryAccNo

CASE condition: "Entry Type"
- Source: Codeunit12.txt:3183
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Pmt. Disc. Tolerance Posting"
- Source: Codeunit12.txt:3209
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Tolerance Posting [Field 92, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Payment Tolerance Posting"
- Source: Codeunit12.txt:3216
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Payment Tolerance Posting [Field 99, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Payment Tolerance Posting"
- Source: Codeunit12.txt:3225
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Payment Tolerance Posting [Field 99, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GLSetup."Pmt. Disc. Tolerance Posting"
- Source: Codeunit12.txt:3235
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Pmt. Disc. Tolerance Posting [Field 92, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Unapply
- Source: Codeunit12.txt:3245
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Entry Type" IN ("Entry Type"::"Payment Discount (VAT Adjustment)",           "Entry Type"::"Paymen…
    - Unresolved incoming values: Unapply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GetGLSetup

IF condition: GLSetupRead
- Source: Codeunit12.txt:4550
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.GLCalcAddCurrency

IF condition: (AddCurrencyCode <> '') AND          (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None)
- Source: Codeunit12.txt:4297
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Additional-Currency Posting [Field 95, Option]
- Option member: Additional-Currency Posting::None - resolved; allowed values: None, Amount Only, Additional-Currency Amount Only
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AddCurrencyCode, GenJnlLine."Additional-Currency Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Source Currency Code" = AddCurrencyCode) AND UseAddCurrAmount
- Source: Codeunit12.txt:4300
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Source Currency Code [Field 99, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AddCurrencyCode <> '') AND          (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additi…) = True
    - Unresolved incoming values: GenJnlLine."Source Currency Code", AddCurrencyCode, UseAddCurrAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.HandleAddCurrResidualGLEntry

IF condition: AddCurrencyCode = ''
- Source: Codeunit12.txt:4313
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND          (TotalAmount = 0) AND (TotalAddCurrAmount <> 0) AND          CheckNonAddCurrCodeOccurred(GenJnlLine."Source Currency Code")
- Source: Codeunit12.txt:4319
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Additional-Currency Posting [Field 95, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Source Currency Code [Field 99, Code10]
- Option member: Additional-Currency Posting::None - resolved; allowed values: None, Amount Only, Additional-Currency Amount Only
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddCurrencyCode = '') = True
    - TotalAmount := TotalAmount + Amount (source line 4317)
      - Depends on TotalAmount assigned TotalAmount + Amount at line 4317
      - Upstream Amount has no tracked assignment on this path
    - TotalAddCurrAmount := TotalAddCurrAmount + AmountAddCurr (source line 4316)
      - Depends on TotalAddCurrAmount assigned TotalAddCurrAmount + AmountAddCurr at line 4316
      - Upstream AmountAddCurr has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Additional-Currency Posting", GenJnlLine."Source Currency Code"
  - Incoming path 2: IF (AddCurrencyCode = '') = False
    - TotalAmount := TotalAmount + Amount (source line 4317)
      - Depends on TotalAmount assigned TotalAmount + Amount at line 4317
      - Upstream Amount has no tracked assignment on this path
    - TotalAddCurrAmount := TotalAddCurrAmount + AmountAddCurr (source line 4316)
      - Depends on TotalAddCurrAmount assigned TotalAddCurrAmount + AmountAddCurr at line 4316
      - Upstream AmountAddCurr has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Additional-Currency Posting", GenJnlLine."Source Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAddCurrAmount < 0
- Source: Codeunit12.txt:4338
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddCurrencyCode = '') = True -> IF ((GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND    …) = True
    - Unresolved incoming values: TotalAddCurrAmount
  - Incoming path 2: IF (AddCurrencyCode = '') = False -> IF ((GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND    …) = True
    - Unresolved incoming values: TotalAddCurrAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.HandleDtldAdjustment

IF condition: NOT PostDtldAdjustment(            GenJnlLine,GLEntry,AdjAmount,            TotalAmountLCY,TotalAmountAddCurr,GLAccNo,            GetAdjAmountOffset(TotalAmountLCY,TotalAmountAddCurr))
- Source: Codeunit12.txt:4683
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine, GLEntry, AdjAmount, TotalAmountLCY, TotalAmountAddCurr, GLAccNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InitAmounts

IF condition: NOT "System-Created Entry"
- Source: Codeunit12.txt:212
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Additional-Currency Posting" = "Additional-Currency Posting"::None
- Source: Codeunit12.txt:219
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True
  - Incoming path 2: IF (NOT "System-Created Entry") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Amount <> ROUND(Amount,Currency."Amount Rounding Precision")
- Source: Codeunit12.txt:220
- Table field references:
  - Currency -> Table 4 (Currency).Amount Rounding Precision [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True
    - Unresolved incoming values: Amount, Currency."Amount Rounding Precision"
  - Incoming path 2: IF (NOT "System-Created Entry") = False -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True
    - Unresolved incoming values: Amount, Currency."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Amount (LCY)" <> ROUND("Amount (LCY)")
- Source: Codeunit12.txt:224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True -> IF (Amount <> ROUND(Amount,Currency."Amount Rounding Precision")) = True
  - Incoming path 2: IF (NOT "System-Created Entry") = False -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True -> IF (Amount <> ROUND(Amount,Currency."Amount Rounding Precision")) = True
  - Incoming path 3: IF (NOT "System-Created Entry") = True -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True -> IF (Amount <> ROUND(Amount,Currency."Amount Rounding Precision")) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InitBankAccLedgEntry

IF condition: GenJnlLine."Transaction Information" <> ''
- Source: Codeunit12.txt:2259
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Transaction Information [Field 1222, Text100]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Transaction Information"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InitCustLedgEntry

IF condition: GenJnlLine."Transaction Information" <> ''
- Source: Codeunit12.txt:2276
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Transaction Information [Field 1222, Text100]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Transaction Information"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InitGLEntry

IF condition: GLAccNo <> ''
- Source: Codeunit12.txt:1349
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLAccNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT             ((GLAccNo = GenJnlLine."Account No.") AND              (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L Account")) OR             ((GLAccNo = GenJnlLine."Bal. Account No.") AND              (GenJnlLine."Bal. Ac…
- Source: Codeunit12.txt:1355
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
- Source: Codeunit12.txt:1380
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseAmtAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InitVAT

CASE condition: "VAT Posting"
- Source: Codeunit12.txt:252
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Codeunit12.txt:256
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Difference" <> 0
- Source: Codeunit12.txt:258
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: Codeunit12.txt:262
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT") -> IF ("VAT Difference" <> 0) = True
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: Codeunit12.txt:272
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT") -> IF ("VAT Difference" <> 0) = False
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Gen. Posting Type"
- Source: Codeunit12.txt:282
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Difference" <> 0
- Source: Codeunit12.txt:284
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Reverse Charge VAT") -> CASE "Gen. Posting Type" IN ("Gen. Posting Type"::Purchase)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: Codeunit12.txt:286
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Reverse Charge VAT") -> CASE "Gen. Posting Type" IN ("Gen. Posting Type"::Purchase) -> IF ("VAT Difference" <> 0) = True
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: Codeunit12.txt:295
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Reverse Charge VAT") -> CASE "Gen. Posting Type" IN ("Gen. Posting Type"::Purchase) -> IF ("VAT Difference" <> 0) = False
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Gen. Posting Type"
- Source: Codeunit12.txt:311
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: Codeunit12.txt:326
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Full VAT") -> CASE "Gen. Posting Type" IN ("Gen. Posting Type"::Sale)
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 2: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Full VAT") -> CASE "Gen. Posting Type" IN ("Gen. Posting Type"::Purchase)
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 3: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Full VAT") -> CASE "Gen. Posting Type" unmatched
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND                          "Use Tax"
- Source: Codeunit12.txt:333
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: Codeunit12.txt:351
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF (("Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND                          "Use Tax") = True
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 2: CASE "VAT Posting" IN ("VAT Posting"::"Automatic VAT Entry") -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF (("Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND                          "Use Tax") = False
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Gen. Posting Type" <> "Gen. Posting Type"::Settlement
- Source: Codeunit12.txt:359
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Manual VAT Entry")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Currency Code" = AddCurrencyCode
- Source: Codeunit12.txt:362
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "VAT Posting" IN ("VAT Posting"::"Manual VAT Entry") -> IF ("Gen. Posting Type" <> "Gen. Posting Type"::Settlement) = True
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InsertGLEntry

IF condition: Amount <> ROUND(Amount)
- Source: Codeunit12.txt:1406
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAddCurrResiduals
- Source: Codeunit12.txt:1423
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Amount <> ROUND(Amount)) = True
    - Unresolved incoming values: CalcAddCurrResiduals
  - Incoming path 2: IF (Amount <> ROUND(Amount)) = False
    - Unresolved incoming values: CalcAddCurrResiduals
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InsertPmtDiscVATForGLEntry

CASE condition: EntryType
- Source: Codeunit12.txt:1977
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATEntry2.Type
- Source: Codeunit12.txt:2000
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Type [Field 7, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATEntry2."VAT Calculation Type"
- Source: Codeunit12.txt:2002
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry2."Use Tax"
- Source: Codeunit12.txt:2020
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Use Tax [Field 32, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryType unmatched -> CASE VATEntry2.Type IN (VATEntry2.Type::Purchase) -> CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax")
    - Unresolved incoming values: VATEntry2."Use Tax"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATEntry2."VAT Calculation Type"
- Source: Codeunit12.txt:2034
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InsertPmtDiscVATForVATEntry

IF condition: TempVATEntry.FINDLAST
- Source: Codeunit12.txt:1923
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempVATEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry2."Tax on Tax"
- Source: Codeunit12.txt:1951
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Tax on Tax [Field 36, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempVATEntry.FINDLAST) = True
    - Unresolved incoming values: VATEntry2."Tax on Tax"
  - Incoming path 2: IF (TempVATEntry.FINDLAST) = False
    - Unresolved incoming values: VATEntry2."Tax on Tax"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrencyCode = ''
- Source: Codeunit12.txt:1964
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
- Source: Codeunit12.txt:729
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGLEntryVAT.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InsertVAT

IF condition: VATEntry.Type = VATEntry.Type::Sale
- Source: Codeunit12.txt:516
- Table field references:
  - VATEntry -> Table 254 (VAT Entry).Type [Field 7, Option]
- Option member: Type::Sale - resolved; allowed values: [, Purchase, Sale, Settlement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VATEntry.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_SalesPostedInvoice.GET(VATEntry."Document No.")
- Source: Codeunit12.txt:517
- Table field references:
  - VATEntry -> Table 254 (VAT Entry).Document No. [Field 5, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True
    - Unresolved incoming values: VATEntry."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")
- Source: Codeunit12.txt:521
- Table field references:
  - VATEntry -> Table 254 (VAT Entry).Document No. [Field 5, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False
    - Unresolved incoming values: VATEntry."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Difference" = 0
- Source: Codeunit12.txt:529
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = True
  - Incoming path 2: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = True
  - Incoming path 3: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: Codeunit12.txt:532
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = False
  - Incoming path 2: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = False
  - Incoming path 3: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = False -> IF ("VAT Difference" = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: Codeunit12.txt:541
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True
  - Incoming path 2: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True
  - Incoming path 3: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = False -> IF ("VAT Difference" = 0) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Tax Jurisdiction Code" <> ''
- Source: Codeunit12.txt:542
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
- Source: Codeunit12.txt:544
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (TaxDetail."Tax Jurisdiction Code" <> '') = True
  - Incoming path 2: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = True -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (TaxDetail."Tax Jurisdiction Code" <> '') = True
  - Incoming path 3: IF (VATEntry.Type = VATEntry.Type::Sale) = True -> IF (lRec_SalesPostedInvoice.GET(VATEntry."Document No.")) = False -> IF (lRec_SalesPostedCrMemo.GET(VATEntry."Document No.")) = False -> IF ("VAT Difference" = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (TaxDetail."Tax Jurisdiction Code" <> '') = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrencyCode <> ''
- Source: Codeunit12.txt:552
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
- Source: Codeunit12.txt:553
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
- Source: Codeunit12.txt:583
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
- Source: Codeunit12.txt:589
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Posting"
- Source: Codeunit12.txt:590
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Gen. Posting Type" = "Gen. Posting Type"::Settlement
- Source: Codeunit12.txt:600
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE "VAT Posting" IN ("VAT Posting"::"Manual VAT Entry")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UnrealizedVAT
- Source: Codeunit12.txt:613
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE 
    - UnrealizedVAT := Prepayment (source line 586)
      - Upstream Prepayment has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE 
    - UnrealizedVAT := Prepayment (source line 586)
      - Upstream Prepayment has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE 
    - UnrealizedVAT := Prepayment (source line 586)
      - Upstream Prepayment has no tracked assignment on this path
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrencyCode = ''
- Source: Codeunit12.txt:629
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
- Source: Codeunit12.txt:635
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE  -> IF (UnrealizedVAT) = True -> CASE  -> IF (AddCurrencyCode = '') = False
    - UnrealizedVAT := Prepayment (source line 586)
      - Upstream Prepayment has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE  -> IF (UnrealizedVAT) = True -> CASE  -> IF (AddCurrencyCode = '') = False
    - UnrealizedVAT := Prepayment (source line 586)
      - Upstream Prepayment has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF ("Gen. Posting Type" <> 0) = True -> CASE  -> IF (UnrealizedVAT) = True -> CASE  -> IF (AddCurrencyCode = '') = False
    - UnrealizedVAT := Prepayment (source line 586)
      - Upstream Prepayment has no tracked assignment on this path
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GLEntryVATAmount <> 0) OR            ((SrcCurrGLEntryVATAmt <> 0) AND (SrcCurrCode = AddCurrencyCode))
- Source: Codeunit12.txt:657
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
- Source: Codeunit12.txt:660
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATPostingSetup."VAT Calculation Type"
- Source: Codeunit12.txt:662
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).VAT Calculation Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Tax"
- Source: Codeunit12.txt:675
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Gen. Posting Type" <> 0) = False -> CASE  -> IF ((GLEntryVATAmount <> 0) OR            ((SrcCurrGLEntryVATAmt <> 0) AND (SrcCurrCode = AddCurrencyCo…) = True -> CASE "Gen. Posting Type" IN ("Gen. Posting Type"::Purchase) -> CASE VATPostingSetup."VAT Calculation Type" IN (VATPostingSetup."VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATPostingSetup."VAT Calculation Type"
- Source: Codeunit12.txt:685
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).VAT Calculation Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InsertVATEntriesFromTemp

CASE condition: DtldCVLedgEntryBuf."Entry Type"
- Source: Codeunit12.txt:4449
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Entry Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATEntry.FINDSET
- Source: Codeunit12.txt:4457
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
- Source: Codeunit12.txt:4463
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
- Source: Codeunit12.txt:3580
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BlockPaymentTolerance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT BlockPaymentTolerance
- Source: Codeunit12.txt:3589
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT BlockPaymentTolerance) = True
    - Unresolved incoming values: BlockPaymentTolerance
  - Incoming path 2: IF (NOT BlockPaymentTolerance) = False
    - Unresolved incoming values: BlockPaymentTolerance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostBankAcc

IF condition: "Currency Code" = ''
- Source: Codeunit12.txt:947
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc."Currency Code" <> ''
- Source: Codeunit12.txt:950
- Table field references:
  - BankAcc -> Table 270 (Bank Account).Currency Code [Field 22, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Currency Code" = '') = False
    - Unresolved incoming values: BankAcc."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc."Currency Code" <> ''
- Source: Codeunit12.txt:962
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
- Source: Codeunit12.txt:978
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Currency Code" = '') = True -> IF (BankAcc."Currency Code" <> '') = True
  - Incoming path 2: IF ("Currency Code" = '') = False -> IF (BankAcc."Currency Code" <> '') = True -> IF (BankAcc."Currency Code" <> '') = True
  - Incoming path 3: IF ("Currency Code" = '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF (BankAcc."Currency Code" <> '') = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc."Currency Code" <> "Currency Code"
- Source: Codeunit12.txt:982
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
- Source: Codeunit12.txt:984
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckLedgEntry.FINDSET
- Source: Codeunit12.txt:996
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Currency Code" = '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Computer Check")
    - Unresolved incoming values: CheckLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." = ''
- Source: Codeunit12.txt:1006
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Currency Code" = '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextCheckEntryNo = 0
- Source: Codeunit12.txt:1009
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BankAcc."Currency Code" <> '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = True
    - Unresolved incoming values: NextCheckEntryNo
  - Incoming path 2: IF (BankAcc."Currency Code" <> '') = False -> IF (BankAcc."Currency Code" <> '') = False -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = False
    - Unresolved incoming values: NextCheckEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckLedgEntry.FINDLAST
- Source: Codeunit12.txt:1011
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BankAcc."Currency Code" <> '') = False -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = True -> IF (NextCheckEntryNo = 0) = True
    - Unresolved incoming values: CheckLedgEntry.FINDLAST
  - Incoming path 2: IF (BankAcc."Currency Code" <> '') = False -> IF ((("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check P…) = True -> IF (BankAcc."Currency Code" <> "Currency Code") = False -> CASE "Bank Payment Type" IN ("Bank Payment Type"::"Manual Check") -> IF ("Document No." = '') = False -> IF (NextCheckEntryNo = 0) = True
    - Unresolved incoming values: CheckLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckLedgEntry.FINDFIRST
- Source: Codeunit12.txt:1025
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
- Source: Codeunit12.txt:1031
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
- Source: Codeunit12.txt:795
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Cust."Block Payment Tolerance"
- Source: Codeunit12.txt:807
- Table field references:
  - Cust -> Table 18 (Customer).Block Payment Tolerance [Field 116, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True
    - Unresolved incoming values: Cust."Block Payment Tolerance"
  - Incoming path 2: IF ("Posting Group" = '') = False
    - Unresolved incoming values: Cust."Block Payment Tolerance"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: Codeunit12.txt:823
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = True
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Cust."Block Payment Tolerance") = True
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Recurring Method" = 0
- Source: Codeunit12.txt:831
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Cust."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsNotPayment("Document Type")
- Source: Codeunit12.txt:832
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Cust."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Cust."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldLedgEntryInserted
- Source: Codeunit12.txt:853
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
- Source: Codeunit12.txt:854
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
- Source: Codeunit12.txt:4693
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Bal. Account No.", AdjAmount, ArrayIndex, TotalAmountLCY, TotalAmountAddCurr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostDtldCustLedgEntries

IF condition: GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer
- Source: Codeunit12.txt:2598
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::Customer - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCustLedgEntry.FINDLAST
- Source: Codeunit12.txt:2601
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = True
    - Unresolved incoming values: DtldCustLedgEntry.FINDLAST
  - Incoming path 2: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer) = False
    - Unresolved incoming values: DtldCustLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCVLedgEntryBuf.FINDSET
- Source: Codeunit12.txt:2607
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
- Source: Codeunit12.txt:2608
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
- Source: Codeunit12.txt:2621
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
- Source: Codeunit12.txt:2649
- Table field references:
  - DtldCVLedgEntryBuf.Amount (LCY) Additional-Currency Amount: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCVLedgEntryBuf."Amount (LCY)", AddCurrencyCode, DtldCVLedgEntryBuf."Additional-Currency Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostDtldCustVATAdjustment

CASE condition: VATPostingSetup."VAT Calculation Type"
- Source: Codeunit12.txt:3324
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).VAT Calculation Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostDtldCVLedgEntry

IF condition: NOT Unapply
- Source: Codeunit12.txt:3267
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unapply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Unapply
- Source: Codeunit12.txt:3275
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Unapply) = True
    - Unresolved incoming values: Unapply
  - Incoming path 2: IF (NOT Unapply) = False
    - Unresolved incoming values: Unapply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Unapply
- Source: Codeunit12.txt:3293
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
- Source: Codeunit12.txt:3299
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
- Source: Codeunit12.txt:3108
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::Vendor - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldVendLedgEntry.FINDLAST
- Source: Codeunit12.txt:3111
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = True
    - Unresolved incoming values: DtldVendLedgEntry.FINDLAST
  - Incoming path 2: IF (GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor) = False
    - Unresolved incoming values: DtldVendLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCVLedgEntryBuf.FINDSET
- Source: Codeunit12.txt:3117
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
- Source: Codeunit12.txt:3118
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
- Source: Codeunit12.txt:3131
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
- Source: Codeunit12.txt:3159
- Table field references:
  - DtldCVLedgEntryBuf.Amount (LCY) Additional-Currency Amount: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCVLedgEntryBuf."Amount (LCY)", AddCurrencyCode, DtldCVLedgEntryBuf."Additional-Currency Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostDtldVendVATAdjustment

CASE condition: VATPostingSetup."VAT Calculation Type"
- Source: Codeunit12.txt:3359
- Table field references:
  - VATPostingSetup -> Table 325 (VAT Posting Setup).VAT Calculation Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Tax"
- Source: Codeunit12.txt:3380
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE VATPostingSetup."VAT Calculation Type" IN (VATPostingSetup."VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostFixedAsset

IF condition: "Original General Journal Line"
- Source: Codeunit12.txt:1087
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Net Disposal"
- Source: Codeunit12.txt:1100
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Original General Journal Line") = True
  - Incoming path 2: IF ("Original General Journal Line") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Automatic Entry" AND NOT "Net Disposal"
- Source: Codeunit12.txt:1104
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Original General Journal Line") = True -> IF ("Net Disposal") = True
  - Incoming path 2: IF ("Original General Journal Line") = False -> IF ("Net Disposal") = True
  - Incoming path 3: IF ("Original General Journal Line") = True -> IF ("Net Disposal") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NetDisposalNo > 1
- Source: Codeunit12.txt:1106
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
- Source: Codeunit12.txt:1108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Original General Journal Line") = True -> IF ("Net Disposal") = True -> IF ("Automatic Entry" AND NOT "Net Disposal") = True -> IF (NetDisposalNo > 1) = True
  - Incoming path 2: IF ("Original General Journal Line") = False -> IF ("Net Disposal") = True -> IF ("Automatic Entry" AND NOT "Net Disposal") = True -> IF (NetDisposalNo > 1) = True
  - Incoming path 3: IF ("Original General Journal Line") = True -> IF ("Net Disposal") = False -> IF ("Automatic Entry" AND NOT "Net Disposal") = True -> IF (NetDisposalNo > 1) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostGLAcc

IF condition: NOT "System-Created Entry"
- Source: Codeunit12.txt:751
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Date" = NORMALDATE("Posting Date")
- Source: Codeunit12.txt:752
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc."Omit Default Descr. in Jnl."
- Source: Codeunit12.txt:754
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
- Source: Codeunit12.txt:755
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True -> IF ("Posting Date" = NORMALDATE("Posting Date")) = True -> IF (GLAcc."Omit Default Descr. in Jnl.") = True
    - Unresolved incoming values: Description
  - Incoming path 2: IF (NOT "System-Created Entry") = True -> IF ("Posting Date" = NORMALDATE("Posting Date")) = False -> IF (GLAcc."Omit Default Descr. in Jnl.") = True
    - Unresolved incoming values: Description
  - Incoming path 3: IF (NOT "System-Created Entry") = False -> IF (GLAcc."Omit Default Descr. in Jnl.") = True
    - Unresolved incoming values: Description
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Additional-Currency Posting" =            "Additional-Currency Posting"::"Additional-Currency Amount Only"
- Source: Codeunit12.txt:765
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True -> IF ("Posting Date" = NORMALDATE("Posting Date")) = True -> IF (GLAcc."Omit Default Descr. in Jnl.") = True -> IF (DELCHR(Description,'=',' ') = '') = True
  - Incoming path 2: IF (NOT "System-Created Entry") = True -> IF ("Posting Date" = NORMALDATE("Posting Date")) = False -> IF (GLAcc."Omit Default Descr. in Jnl.") = True -> IF (DELCHR(Description,'=',' ') = '') = True
  - Incoming path 3: IF (NOT "System-Created Entry") = False -> IF (GLAcc."Omit Default Descr. in Jnl.") = True -> IF (DELCHR(Description,'=',' ') = '') = True
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostICPartner

IF condition: ("Document Type" = "Document Type"::"Credit Memo") XOR (Amount > 0)
- Source: Codeunit12.txt:1134
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostJob

IF condition: JobLine
- Source: Codeunit12.txt:1152
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostUnapply

IF condition: VATEntry.FINDSET
- Source: Codeunit12.txt:3975
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VATEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND            (VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")
- Source: Codeunit12.txt:3977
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
- Source: Codeunit12.txt:3984
- Table field references:
  - VATEntry -> Table 254 (VAT Entry).Unrealized VAT Entry No. [Field 38, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = True
    - Unresolved incoming values: VATEntry."Unrealized VAT Entry No."
  - Incoming path 2: IF (VATEntry.FINDSET) = True -> IF (VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND   …) = False
    - Unresolved incoming values: VATEntry."Unrealized VAT Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."VAT Calculation Type" IN                  [VATPostingSetup."VAT Calculation Type"::"Normal VAT",                   VATPostingSetup."VAT Calculation Type"::"Full VAT"]
- Source: Codeunit12.txt:3986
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
- Source: Codeunit12.txt:3992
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
- Source: Codeunit12.txt:4008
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
- Source: Codeunit12.txt:4014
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
- Source: Codeunit12.txt:4019
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostUnrealizedVAT

IF condition: CheckUnrealizedCust
- Source: Codeunit12.txt:1271
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CheckUnrealizedCust
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckUnrealizedVend
- Source: Codeunit12.txt:1275
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckUnrealizedCust) = True
    - Unresolved incoming values: CheckUnrealizedVend
  - Incoming path 2: IF (CheckUnrealizedCust) = False
    - Unresolved incoming values: CheckUnrealizedVend
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostUnrealVATByUnapply

CASE condition: VATEntry.Type
- Source: Codeunit12.txt:3921
- Table field references:
  - VATEntry -> Table 254 (VAT Entry).Type [Field 7, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.PostVAT

IF condition: "Gen. Posting Type" = "Gen. Posting Type"::Settlement
- Source: Codeunit12.txt:398
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND                  ("Gen. Posting Type" = "Gen. Posting Type"::Settlement)
- Source: Codeunit12.txt:424
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Gen. Posting Type" = "Gen. Posting Type"::Settlement) = True
  - Incoming path 2: IF ("Gen. Posting Type" = "Gen. Posting Type"::Settlement) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetailFound
- Source: Codeunit12.txt:451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Gen. Posting Type" = "Gen. Posting Type"::Settlement) = True -> IF (("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND                  ("Gen. Posting Type" = "Ge…) = False
    - Unresolved incoming values: TaxDetailFound
  - Incoming path 2: IF ("Gen. Posting Type" = "Gen. Posting Type"::Settlement) = False -> IF (("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND                  ("Gen. Posting Type" = "Ge…) = False
    - Unresolved incoming values: TaxDetailFound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetailFound
- Source: Codeunit12.txt:472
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
- Source: Codeunit12.txt:875
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Vend."Block Payment Tolerance"
- Source: Codeunit12.txt:887
- Table field references:
  - Vend -> Table 23 (Vendor).Block Payment Tolerance [Field 116, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True
    - Unresolved incoming values: Vend."Block Payment Tolerance"
  - Incoming path 2: IF ("Posting Group" = '') = False
    - Unresolved incoming values: Vend."Block Payment Tolerance"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: Codeunit12.txt:903
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = True
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Vend."Block Payment Tolerance") = True
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Recurring Method" = 0
- Source: Codeunit12.txt:911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsNotPayment("Document Type")
- Source: Codeunit12.txt:912
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldLedgEntryInserted
- Source: Codeunit12.txt:930
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True
    - DtldLedgEntryInserted := PostDtldVendLedgEntries(GenJnlLine,TempDtldCVLedgEntryBuf,VendPostingGr,TRUE) (source line 928)
      - Upstream GenJnlLine has no tracked assignment on this path
      - Upstream TempDtldCVLedgEntryBuf has no tracked assignment on this path
  - Incoming path 2: IF ("Posting Group" = '') = False -> IF (NOT Vend."Block Payment Tolerance") = True -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True
    - DtldLedgEntryInserted := PostDtldVendLedgEntries(GenJnlLine,TempDtldCVLedgEntryBuf,VendPostingGr,TRUE) (source line 928)
      - Upstream GenJnlLine has no tracked assignment on this path
      - Upstream TempDtldCVLedgEntryBuf has no tracked assignment on this path
  - Incoming path 3: IF ("Posting Group" = '') = True -> IF (NOT Vend."Block Payment Tolerance") = False -> IF ("Currency Code" <> '') = True -> IF ("Recurring Method" = 0) = True -> IF (IsNotPayment("Document Type")) = True
    - DtldLedgEntryInserted := PostDtldVendLedgEntries(GenJnlLine,TempDtldCVLedgEntryBuf,VendPostingGr,TRUE) (source line 928)
      - Upstream GenJnlLine has no tracked assignment on this path
      - Upstream TempDtldCVLedgEntryBuf has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTempGLEntryBufEmpty
- Source: Codeunit12.txt:931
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
- Source: Codeunit12.txt:2518
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to Doc. No. [Field 36, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldCustLedgEntry."Posting Date" > ApplyingDate
- Source: Codeunit12.txt:2529
- Table field references:
  - OldCustLedgEntry -> Table 21 (Cust. Ledger Entry).Posting Date [Field 4, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = True
    - Unresolved incoming values: OldCustLedgEntry."Posting Date", ApplyingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")
- Source: Codeunit12.txt:2544
- Table field references:
  - Cust -> Table 18 (Customer).Application Method [Field 80, Option]
- Option member: Application Method::Apply to Oldest - unverified; allowed values: Manual, Apply to Oldes
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = False
    - Unresolved incoming values: Cust."Application Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust."Application Method" = Cust."Application Method"::"Apply to Oldest"
- Source: Codeunit12.txt:2547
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
- Source: Codeunit12.txt:2552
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
- Source: Codeunit12.txt:2554
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = True -> IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") = True -> IF (SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None) = True
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = False -> IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") = True -> IF (SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None) = True
  - Incoming path 3: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = True -> IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") = False -> IF (SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempOldCustLedgEntry.FIND('-')
- Source: Codeunit12.txt:2568
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (OldCustLedgEntry."Posting Date" > ApplyingDate) = True
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (OldCustLedgEntry."Posting Date" > ApplyingDate) = False
  - Incoming path 3: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest")) = True -> IF (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") = True -> IF (SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None) = True -> IF (OldCustLedgEntry.FINDSET(FALSE,FALSE)) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PaymentToleranceMgt.CheckCalcPmtDiscCVCust(NewCVLedgEntryBuf,TempOldCustLedgEntry,0,FALSE,FALSE)
- Source: Codeunit12.txt:2576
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
- Source: Codeunit12.txt:3030
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to Doc. No. [Field 36, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Applies-to Doc. No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldVendLedgEntry."Posting Date" > ApplyingDate
- Source: Codeunit12.txt:3040
- Table field references:
  - OldVendLedgEntry -> Table 25 (Vendor Ledger Entry).Posting Date [Field 4, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = True
    - Unresolved incoming values: OldVendLedgEntry."Posting Date", ApplyingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")
- Source: Codeunit12.txt:3055
- Table field references:
  - Vend -> Table 23 (Vendor).Application Method [Field 80, Option]
- Option member: Application Method::Apply to Oldest - unverified; allowed values: Manual, Apply to Oldes
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = False
    - Unresolved incoming values: Vend."Application Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend."Application Method" = Vend."Application Method"::"Apply to Oldest"
- Source: Codeunit12.txt:3058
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
- Source: Codeunit12.txt:3063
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
- Source: Codeunit12.txt:3065
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = True -> IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") = True -> IF (PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None) = True
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = False -> IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") = True -> IF (PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None) = True
  - Incoming path 3: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = True -> IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") = False -> IF (PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempOldVendLedgEntry.FIND('-')
- Source: Codeunit12.txt:3079
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (OldVendLedgEntry."Posting Date" > ApplyingDate) = True
  - Incoming path 2: IF (GenJnlLine."Applies-to Doc. No." <> '') = True -> IF (OldVendLedgEntry."Posting Date" > ApplyingDate) = False
  - Incoming path 3: IF (GenJnlLine."Applies-to Doc. No." <> '') = False -> IF (NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest")) = True -> IF (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") = True -> IF (PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None) = True -> IF (OldVendLedgEntry.FINDSET(FALSE,FALSE)) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PaymentToleranceMgt.CheckCalcPmtDiscCVVend(NewCVLedgEntryBuf,TempOldVendLedgEntry,0,FALSE,FALSE)
- Source: Codeunit12.txt:3087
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
- Source: Codeunit12.txt:4153
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Entry Type [Field 3, Option]
- Option member: Entry Type::Payment Discount (VAT Excl.) - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Option member: Entry Type::Payment Tolerance (VAT Excl.) - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Option member: Entry Type::Payment Discount Tolerance (VAT Excl.) - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCVLedgEntryBuf."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATEntry.FINDSET
- Source: Codeunit12.txt:4166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True
    - Unresolved incoming values: TempVATEntry.FINDSET
  - Incoming path 2: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = False
    - Unresolved incoming values: TempVATEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i > 0
- Source: Codeunit12.txt:4180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = True
    - i := 0 (source line 4178)
  - Incoming path 2: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = False -> IF (TempVATEntry.FINDSET) = True
    - i := 0 (source line 4178)
  - Incoming path 3: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = False
    - i := 0 (source line 4178)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i > 1
- Source: Codeunit12.txt:4182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = True -> IF (i > 0) = True
    - i := 0 (source line 4178)
  - Incoming path 2: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = False -> IF (TempVATEntry.FINDSET) = True -> IF (i > 0) = True
    - i := 0 (source line 4178)
  - Incoming path 3: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = False -> IF (i > 0) = True
    - i := 0 (source line 4178)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryNoBegin[i - 1] < TempVATEntry."Entry No."
- Source: Codeunit12.txt:4183
- Table field references:
  - TempVATEntry -> Table 254 (VAT Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = True -> IF (i > 0) = True -> IF (i > 1) = True
    - i := 0 (source line 4178)
    - Unresolved incoming values: EntryNoBegin, TempVATEntry."Entry No."
  - Incoming path 2: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = False -> IF (TempVATEntry.FINDSET) = True -> IF (i > 0) = True -> IF (i > 1) = True
    - i := 0 (source line 4178)
    - Unresolved incoming values: EntryNoBegin, TempVATEntry."Entry No."
  - Incoming path 3: IF (NOT (DtldCVLedgEntryBuf."Entry Type" IN               [DtldCVLedgEntryBuf."Entry Type"::"Payment Di…) = True -> IF (TempVATEntry.FINDSET) = False -> IF (i > 0) = True -> IF (i > 1) = True
    - i := 0 (source line 4178)
    - Unresolved incoming values: EntryNoBegin, TempVATEntry."Entry No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DtldCVLedgEntryBuf."Entry Type"
- Source: Codeunit12.txt:4192
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Entry Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryNoBegin[3] > 0
- Source: Codeunit12.txt:4209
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
- Source: Codeunit12.txt:1165
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GlobalGLEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GenJnlTemplate.GET("Journal Template Name")
- Source: Codeunit12.txt:1184
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalGLEntry.FINDLAST) = True
  - Incoming path 2: IF (GlobalGLEntry.FINDLAST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry.FINDLAST
- Source: Codeunit12.txt:1188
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
- Source: Codeunit12.txt:1196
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
- Source: Codeunit12.txt:705
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SummarizeGLEntries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGLEntryVAT.FINDSET
- Source: Codeunit12.txt:706
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SummarizeGLEntries) = True
    - Unresolved incoming values: TempGLEntryVAT.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT InsertedTempVAT OR NOT SummarizeGLEntries
- Source: Codeunit12.txt:718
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
- Source: Codeunit12.txt:4425
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.TransferCommentLine

IF condition: lRec_GenJnlLine_Comment.FINDSET
- Source: Codeunit12.txt:4904
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_GenJnlLine_Comment.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UnapplyCustLedgEntry

IF condition: GenJnlLine."Document Date" = 0D
- Source: Codeunit12.txt:3640
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document Date [Field 76, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Document Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextEntryNo = 0
- Source: Codeunit12.txt:3643
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False
    - Unresolved incoming values: NextEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCustLedgEntry."Transaction No." = 0
- Source: Codeunit12.txt:3664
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
- Source: Codeunit12.txt:3673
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
- Source: Codeunit12.txt:3678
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
- Source: Codeunit12.txt:3707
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
- Source: Codeunit12.txt:3711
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
- Source: Codeunit12.txt:3713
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
- Source: Codeunit12.txt:3726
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
- Source: Codeunit12.txt:3743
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
- Source: Codeunit12.txt:3762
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
- Source: Codeunit12.txt:3787
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document Date [Field 76, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Document Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextEntryNo = 0
- Source: Codeunit12.txt:3790
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Document Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - Incoming path 2: IF (GenJnlLine."Document Date" = 0D) = False
    - Unresolved incoming values: NextEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldVendLedgEntry."Transaction No." = 0
- Source: Codeunit12.txt:3811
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
- Source: Codeunit12.txt:3820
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
- Source: Codeunit12.txt:3825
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
- Source: Codeunit12.txt:3853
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
- Source: Codeunit12.txt:3857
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
- Source: Codeunit12.txt:3859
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
- Source: Codeunit12.txt:3872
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
- Source: Codeunit12.txt:3889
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
- Source: Codeunit12.txt:3908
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
- Source: Codeunit12.txt:4280
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CustLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UpdateCheckAmounts

IF condition: PostingDate = NORMALDATE(PostingDate)
- Source: Codeunit12.txt:1495
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrencyCode <> ''
- Source: Codeunit12.txt:1507
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate = NORMALDATE(PostingDate)) = True
    - Unresolved incoming values: AddCurrencyCode
  - Incoming path 2: IF (PostingDate = NORMALDATE(PostingDate)) = False
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostingDate = NORMALDATE(PostingDate)
- Source: Codeunit12.txt:1508
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostingDate = NORMALDATE(PostingDate)) = True -> IF (AddCurrencyCode <> '') = True
    - Unresolved incoming values: PostingDate
  - Incoming path 2: IF (PostingDate = NORMALDATE(PostingDate)) = False -> IF (AddCurrencyCode <> '') = True
    - Unresolved incoming values: PostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UpdateCustLedgEntry

IF condition: DtldCustLedgEntry."Entry Type" <> DtldCustLedgEntry."Entry Type"::Application
- Source: Codeunit12.txt:4221
- Table field references:
  - DtldCustLedgEntry -> Table 379 (Detailed Cust. Ledg. Entry).Entry Type [Field 3, Option]
- Option member: Entry Type::Application - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCustLedgEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CustLedgEntry.Open
- Source: Codeunit12.txt:4228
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
- Source: Codeunit12.txt:4499
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CrCardTransactionEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Document Type"
- Source: Codeunit12.txt:4500
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UpdateGLEntryNo

IF condition: SavedEntryNo <> 0
- Source: Codeunit12.txt:4771
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SavedEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UpdateTotalAmounts

IF condition: FINDFIRST
- Source: Codeunit12.txt:4782
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.UpdateVendLedgEntry

IF condition: DtldVendLedgEntry."Entry Type" <> DtldVendLedgEntry."Entry Type"::Application
- Source: Codeunit12.txt:4247
- Table field references:
  - DtldVendLedgEntry -> Table 380 (Detailed Vendor Ledg. Entry).Entry Type [Field 3, Option]
- Option member: Entry Type::Application - resolved; allowed values: , Initial Entry, Application, Unrealized Loss, Unrealized Gain, Realized Loss, Realized Gain, Payment Discount, Payment Discount (VAT Excl.), Payment Discount (VAT Adjustment), Appln. Rounding, Correction of Remaining Amount, Payment Tolerance, Payment Discount Tolerance, Payment Tolerance (VAT Excl.), Payment Tolerance (VAT Adjustment), Payment Discount Tolerance (VAT Excl.), Payment Discount Tolerance (VAT Adjustment)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldVendLedgEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VendLedgEntry.Open
- Source: Codeunit12.txt:4254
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
- Source: Codeunit12.txt:2982
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NextEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Group" = ''
- Source: Codeunit12.txt:2990
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextEntryNo = 0) = True
  - Incoming path 2: IF (NextEntryNo = 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldLedgEntryInserted
- Source: Codeunit12.txt:3015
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
- Source: Codeunit12.txt:3016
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
- Source: Codeunit12.txt:3416
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VATEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,VATPostingSetup."Unrealized VAT Type"::"Last (Fully Paid)"]
- Source: Codeunit12.txt:3419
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
- Source: Codeunit12.txt:3423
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
- Source: Codeunit12.txt:3428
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
- Source: Codeunit12.txt:3432
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Sales Tax Connection No. [Field 37, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True
    - LastConnectionNo := 0 (source line 3429)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - Incoming path 2: IF (VATEntry2.FINDSET) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True
    - LastConnectionNo := 0 (source line 3429)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - Incoming path 3: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True
    - LastConnectionNo := 0 (source line 3429)
    - Unresolved incoming values: VATEntry2."Sales Tax Connection No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPart > 0
- Source: Codeunit12.txt:3445
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / VendLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               VendLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 3437)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream VendLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - Incoming path 2: IF (VATEntry2.FINDSET) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / VendLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               VendLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 3437)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream VendLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - Incoming path 3: IF (VATEntry2.FINDSET) = True -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = True -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = True
    - VATPart := VATEntry2.GetUnRealizedVATPart(               ROUND(SettledAmount / VendLedgEntry2.GetOriginalCurrencyFactor),               PaidAmount,               VendLedgEntry2."Original Amt. (LCY)",               TotalUnrealVATAmountFirst,          … (source line 3437)
      - Upstream SettledAmount has no tracked assignment on this path
      - Upstream VendLedgEntry2.GetOriginalCurrencyFactor has no tracked assignment on this path
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: VATEntry2."VAT Calculation Type"
- Source: Codeunit12.txt:3446
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).VAT Calculation Type [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax"
- Source: Codeunit12.txt:3461
- Table field references:
  - VATEntry2 -> Table 254 (VAT Entry).Type [Field 7, Option]
  - VATEntry2 -> Table 254 (VAT Entry).Use Tax [Field 32, Boolean]
- Option member: Type::Purchase - resolved; allowed values: [, Purchase, Sale, Settlement]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::Last,…) = False -> IF (VATPostingSetup."Unrealized VAT Type" IN              [VATPostingSetup."Unrealized VAT Type"::First…) = False -> IF (VATEntry2.FINDSET) = True -> IF (LastConnectionNo <> VATEntry2."Sales Tax Connection No.") = False -> IF (VATPart > 0) = True -> CASE VATEntry2."VAT Calculation Type" IN (VATEntry2."VAT Calculation Type"::"Sales Tax")
    - Unresolved incoming values: VATEntry2.Type, VATEntry2."Use Tax"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPart = 1
- Source: Codeunit12.txt:3474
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
- Source: Codeunit12.txt:3497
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
- Source: Codeunit1001.txt:243
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).System-Created Entry [Field 30, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."System-Created Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Job No." = ''
- Source: Codeunit1001.txt:245
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Job No. [Field 42, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."System-Created Entry") = True
    - Unresolved incoming values: GenJnlLine."Job No."
  - Incoming path 2: IF (GenJnlLine."System-Created Entry") = False
    - Unresolved incoming values: GenJnlLine."Job No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Source Code" = SourceCodeSetup."Job G/L WIP"
- Source: Codeunit1001.txt:248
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
- Source: Codeunit11.txt:433
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldVendLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.CheckSalesDocNoIsNotUsed

IF condition: OldCustLedgEntry.FINDFIRST
- Source: Codeunit11.txt:423
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldCustLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.RunCheck

IF condition: NOT GenJnlTemplateFound
- Source: Codeunit11.txt:62
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlTemplateFound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate.GET("Journal Template Name")
- Source: Codeunit11.txt:63
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Date" <> NORMALDATE("Posting Date")
- Source: Codeunit11.txt:68
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Account Type"::"G/L Account")
- Source: Codeunit11.txt:69
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DateNotAllowed("Posting Date")
- Source: Codeunit11.txt:78
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Date" <> 0D
- Source: Codeunit11.txt:81
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type"::"G/L Account") OR               ("Bal. Account Type" <> "Bal. Account Type"::"G/L Account"))
- Source: Codeunit11.txt:82
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account Type" IN             ["Account Type"::Customer,              "Account Type"::Vendor,              "Account Type"::"Fixed Asset",              "Account Type"::"IC Partner"]) AND            ("Bal. Account Type" IN             ["Bal…
- Source: Codeunit11.txt:90
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True
  - Incoming path 2: IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." = ''
- Source: Codeunit11.txt:105
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True -> IF (("Account Type" IN             ["Account Type"::Customer,              "Account Type"::Vendor,     …) = True
  - Incoming path 2: IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True -> IF (("Account Type" IN             ["Account Type"::Customer,              "Account Type"::Vendor,     …) = True
  - Incoming path 3: IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True -> IF (("Account Type" IN             ["Account Type"::Customer,              "Account Type"::Vendor,     …) = True
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account No." <> '') AND            NOT "System-Created Entry" AND            NOT "Allow Zero-Amount Posting" AND            ("Account Type" <> "Account Type"::"Fixed Asset")
- Source: Codeunit11.txt:108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Amount * "Amount (LCY)" < 0
- Source: Codeunit11.txt:115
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
- Source: Codeunit11.txt:118
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Amount * "Amount (LCY)" < 0) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Recurring Method" IN             ["Recurring Method"::"B  Balance","Recurring Method"::"RB Reversing Balance"]) AND            ("Currency Code" <> '')
- Source: Codeunit11.txt:123
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> IF (("Account Type" = "Account Type"::"G/L Account") AND            ("Bal. Account Type" = "Bal. Accoun…) = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account No." <> ''
- Source: Codeunit11.txt:131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Recurring Method" IN             ["Recurring Method"::"B  Balance","Recurring Method"::"RB Revers…) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Account Type"
- Source: Codeunit11.txt:132
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT Bus. Posting Group" <> '') OR ("VAT Prod. Posting Group" <> '')
- Source: Codeunit11.txt:135
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")
- Source: Codeunit11.txt:139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Amount" + "VAT Base Amount" <> Amount
- Source: Codeunit11.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True
    - Unresolved incoming values: Amount
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = False -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: Codeunit11.txt:146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = False -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = True
  - Incoming path 3: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Amount (LCY)" + "VAT Base Amount (LCY)" <> "Amount (LCY)"
- Source: Codeunit11.txt:147
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = True -> IF ("Currency Code" <> '') = True
  - Incoming path 2: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = False -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = True -> IF ("Currency Code" <> '') = True
  - Incoming path 3: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = False -> IF ("Currency Code" <> '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "Bal. Gen. Posting Type"::Purchase)) OR                    (("Account Type" = "Account Type"::Vendor) AND                     ("Bal. Gen. Post…
- Source: Codeunit11.txt:161
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)
- Source: Codeunit11.txt:172
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True
    - Unresolved incoming values: Amount
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Type" = "Account Type"::Customer
- Source: Codeunit11.txt:176
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True
  - Incoming path 3: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET("Account No.")
- Source: Codeunit11.txt:177
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = True
  - Incoming path 3: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False -> IF ("Account Type" = "Account Type"::Customer) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Cust."IC Partner Code" <> '') AND (GenJnlTemplate.Type = GenJnlTemplate.Type::Intercompany) AND                        ICPartner.GET(Cust."IC Partner Code")
- Source: Codeunit11.txt:179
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
- Source: Codeunit11.txt:185
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = False
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = False
  - Incoming path 3: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False -> IF ("Account Type" = "Account Type"::Customer) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Vendor."IC Partner Code" <> '') AND (GenJnlTemplate.Type = GenJnlTemplate.Type::Intercompany) AND                        ICPartner.GET(Vendor."IC Partner Code")
- Source: Codeunit11.txt:187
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
- Source: Codeunit11.txt:202
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"Bank Account")
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Journal Template Name" <> ''
- Source: Codeunit11.txt:209
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"IC Partner")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate.Type <> GenJnlTemplate.Type::Intercompany
- Source: Codeunit11.txt:210
- Table field references:
  - GenJnlTemplate -> Table 80 (Gen. Journal Template).Type [Field 9, Option]
- Option member: Type::Intercompany - resolved; allowed values: General, Sales, Purchases, Cash Receipts, Payments, Assets, Intercompany, Jobs
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"IC Partner") -> IF ("Journal Template Name" <> '') = True
    - Unresolved incoming values: GenJnlTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." <> ''
- Source: Codeunit11.txt:215
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 114 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Bal. Account Type"
- Source: Codeunit11.txt:216
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR                    ("Bal. VAT Bus. Posting Group" <> '') OR ("Bal. VAT Prod. Posting Group" <> '')
- Source: Codeunit11.txt:219
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")
- Source: Codeunit11.txt:223
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount
- Source: Codeunit11.txt:226
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True
    - Unresolved incoming values: Amount
  - Incoming path 2: IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = False -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: Codeunit11.txt:230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = True
  - Incoming path 2: CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = False -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = True
  - Incoming path 3: CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. VAT Amount (LCY)" + "Bal. VAT Base Amount (LCY)" <> -"Amount (LCY)"
- Source: Codeunit11.txt:231
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = True -> IF ("Currency Code" <> '') = True
  - Incoming path 2: IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = False -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = True -> IF ("Currency Code" <> '') = True
  - Incoming path 3: IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = False -> IF ("Currency Code" <> '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type" = "Gen. Posting Type"::Purchase)) OR                    (("Bal. Account Type" = "Bal. Account Type"::Vendor) AND                     ("Gen.…
- Source: Codeunit11.txt:245
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <> 0
- Source: Codeunit11.txt:256
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor) -> IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type"…) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor) -> IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type"…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Account Type" = "Bal. Account Type"::Customer) =                      ("Document Type" IN ["Document Type"::Payment,"Document Type"::"Credit Memo"])
- Source: Codeunit11.txt:257
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor) -> IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type"…) = True -> IF ("Document Type" <> 0) = True
  - Incoming path 2: IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor) -> IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type"…) = False -> IF ("Document Type" <> 0) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

- 23 additional IF/CASE nodes omitted for report size.

### Codeunit 1105.GetGLEntries

IF condition: NOT BatchRun
- Source: Codeunit1105.txt:80
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BatchRun
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CostAccSetup."Auto Transfer from G/L"
- Source: Codeunit1105.txt:81
- Table field references:
  - CostAccSetup -> Table 1108 (Cost Accounting Setup).Auto Transfer from G/L [Field 100, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT BatchRun) = True
    - Unresolved incoming values: CostAccSetup."Auto Transfer from G/L"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostRegister.FINDLAST
- Source: Codeunit1105.txt:90
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT BatchRun) = True -> IF (NOT CostAccSetup."Auto Transfer from G/L") = True
    - Unresolved incoming values: CostRegister.FINDLAST
  - Incoming path 2: IF (NOT BatchRun) = True -> IF (NOT CostAccSetup."Auto Transfer from G/L") = False
    - Unresolved incoming values: CostRegister.FINDLAST
  - Incoming path 3: IF (NOT BatchRun) = False
    - Unresolved incoming values: CostRegister.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLEntry.FINDLAST
- Source: Codeunit1105.txt:95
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
- Source: Codeunit1105.txt:101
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
- Source: Codeunit1105.txt:108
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
- Source: Codeunit1105.txt:109
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CostType."Combine Entries"
- Source: Codeunit1105.txt:113
- Table field references:
  - CostType -> Table 1103 (Cost Type).Combine Entries [Field 10, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostType."Combine Entries" <> CostType."Combine Entries"::None
- Source: Codeunit1105.txt:128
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
- Source: Codeunit1105.txt:131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLEntry.FINDLAST) = False -> IF (GLEntry.FINDSET) = False -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::None) -> IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) = True
    - CostCenterCode := '' (source line 105)
  - Incoming path 2: IF (GLEntry.FINDLAST) = False -> IF (GLEntry.FINDSET) = False -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::Month) -> IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) = True
    - Unresolved incoming values: CostCenterCode
  - Incoming path 3: IF (GLEntry.FINDLAST) = False -> IF (GLEntry.FINDSET) = False -> IF (NOT SkipGLEntry(GLEntry)) = True -> CASE TRUE IN (GetCostCenterCode(GLEntry."Dimension Set ID",CostCenterCode),               GetCostObjectC… -> CASE CostType."Combine Entries" IN (CostType."Combine Entries"::Day) -> IF (CostType."Combine Entries" <> CostType."Combine Entries"::None) = True
    - Unresolved incoming values: CostCenterCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempCostJnlLine.FINDFIRST
- Source: Codeunit1105.txt:136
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
- Source: Codeunit1105.txt:143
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
- Source: Codeunit1105.txt:152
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
- Source: Codeunit1105.txt:153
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
- Source: Codeunit225.txt:251
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApplnCurrencyCode, CompareCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccType
- Source: Codeunit225.txt:254
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CurrencyAppln
- Source: Codeunit225.txt:259
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplnCurrencyCode <> CompareCurrencyCode
- Source: Codeunit225.txt:262
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::No)
    - Unresolved incoming values: ApplnCurrencyCode, CompareCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Message
- Source: Codeunit225.txt:263
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::No) -> IF (ApplnCurrencyCode <> CompareCurrencyCode) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Currency.GET(ApplnCurrencyCode)
- Source: Codeunit225.txt:271
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU)
    - Unresolved incoming values: ApplnCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Currency2.GET(CompareCurrencyCode)
- Source: Codeunit225.txt:273
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True
    - Unresolved incoming values: CompareCurrencyCode
  - Incoming path 2: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = False
    - Unresolved incoming values: CompareCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency"
- Source: Codeunit225.txt:275
- Table field references:
  - Currency -> Table 4 (Currency).EMU Currency [Field 45, Boolean]
  - Currency2 -> Table 4 (Currency).EMU Currency [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True
    - Currency."EMU Currency" := GLSetup."EMU Currency" (source line 272)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
    - Currency2."EMU Currency" := GLSetup."EMU Currency" (source line 274)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
  - Incoming path 2: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = False -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True
    - Currency2."EMU Currency" := GLSetup."EMU Currency" (source line 274)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
    - Unresolved incoming values: Currency."EMU Currency"
  - Incoming path 3: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = False
    - Currency."EMU Currency" := GLSetup."EMU Currency" (source line 272)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
    - Unresolved incoming values: Currency2."EMU Currency"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Message
- Source: Codeunit225.txt:276
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True -> IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") = True
  - Incoming path 2: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = False -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True -> IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") = True
  - Incoming path 3: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Customer) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = False -> IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CurrencyAppln
- Source: Codeunit225.txt:287
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplnCurrencyCode <> CompareCurrencyCode
- Source: Codeunit225.txt:290
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::No)
    - Unresolved incoming values: ApplnCurrencyCode, CompareCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Message
- Source: Codeunit225.txt:291
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::No) -> IF (ApplnCurrencyCode <> CompareCurrencyCode) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Currency.GET(ApplnCurrencyCode)
- Source: Codeunit225.txt:299
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU)
    - Unresolved incoming values: ApplnCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Currency2.GET(CompareCurrencyCode)
- Source: Codeunit225.txt:301
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True
    - Unresolved incoming values: CompareCurrencyCode
  - Incoming path 2: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = False
    - Unresolved incoming values: CompareCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency"
- Source: Codeunit225.txt:303
- Table field references:
  - Currency -> Table 4 (Currency).EMU Currency [Field 45, Boolean]
  - Currency2 -> Table 4 (Currency).EMU Currency [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True
    - Currency."EMU Currency" := GLSetup."EMU Currency" (source line 300)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
    - Currency2."EMU Currency" := GLSetup."EMU Currency" (source line 302)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
  - Incoming path 2: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = False -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True
    - Currency2."EMU Currency" := GLSetup."EMU Currency" (source line 302)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
    - Unresolved incoming values: Currency."EMU Currency"
  - Incoming path 3: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = False
    - Currency."EMU Currency" := GLSetup."EMU Currency" (source line 300)
      - Upstream GLSetup."EMU Currency" has no tracked assignment on this path
    - Unresolved incoming values: Currency2."EMU Currency"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Message
- Source: Codeunit225.txt:304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True -> IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") = True
  - Incoming path 2: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = False -> IF (NOT Currency2.GET(CompareCurrencyCode)) = True -> IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") = True
  - Incoming path 3: IF (ApplnCurrencyCode = CompareCurrencyCode) = False -> CASE AccType IN (AccType::Vendor) -> CASE CurrencyAppln IN (CurrencyAppln::EMU) -> IF (NOT Currency.GET(ApplnCurrencyCode)) = True -> IF (NOT Currency2.GET(CompareCurrencyCode)) = False -> IF (NOT Currency."EMU Currency" OR NOT Currency2."EMU Currency") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.CalculateTax

IF condition: NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity = 0))
- Source: Codeunit398.txt:43
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Amount, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: Codeunit398.txt:48
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: Codeunit398.txt:57
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: Codeunit398.txt:68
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
- Source: Codeunit398.txt:72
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
- Source: Codeunit398.txt:77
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
- Source: Codeunit398.txt:79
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
- Source: Codeunit398.txt:83
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:95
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
- Source: Codeunit398.txt:96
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
- Source: Codeunit398.txt:110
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
- Source: Codeunit398.txt:445
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Initialised
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstLine
- Source: Codeunit398.txt:448
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Initialised) = True
    - Unresolved incoming values: FirstLine
  - Incoming path 2: IF (NOT Initialised) = False
    - Unresolved incoming values: FirstLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TMPTaxDetail.FIND('-')
- Source: Codeunit398.txt:449
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Initialised) = True -> IF (FirstLine) = True
  - Incoming path 2: IF (NOT Initialised) = False -> IF (FirstLine) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TMPTaxDetail.NEXT = 0
- Source: Codeunit398.txt:456
- Table field references:
  - TMPTaxDetail.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Initialised) = True -> IF (FirstLine) = False
    - Unresolved incoming values: TMPTaxDetail.NEXT
  - Incoming path 2: IF (NOT Initialised) = False -> IF (FirstLine) = False
    - Unresolved incoming values: TMPTaxDetail.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainingTaxDetails = 0
- Source: Codeunit398.txt:467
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
- Source: Codeunit398.txt:470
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
- Source: Codeunit398.txt:336
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TaxAreaCode, TaxGroupCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: Codeunit398.txt:341
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = True
  - Incoming path 2: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: Codeunit398.txt:352
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 2: IF ((TaxAreaCode = '') OR (TaxGroupCode = '')) = False -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Codeunit398.txt:356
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
- Source: Codeunit398.txt:361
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
- Source: Codeunit398.txt:363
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
- Source: Codeunit398.txt:367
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
- Source: Codeunit398.txt:368
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True
    - TaxBaseAmount := Amount + TaxAmount (source line 364)
      - Upstream Amount has no tracked assignment on this path
      - Depends on TaxAmount assigned 0 at line 328
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True
    - TaxBaseAmount := Amount + TaxAmount (source line 364)
      - Upstream Amount has no tracked assignment on this path
      - Depends on TaxAmount assigned 0 at line 328
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = False -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0…) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (TaxLiable) = True
    - TaxBaseAmount := Amount + TaxAmount (source line 364)
      - Upstream Amount has no tracked assignment on this path
      - Depends on TaxAmount assigned 0 at line 328
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST AND ((TaxDetail."Tax Below Maximum" <> 0) OR (TaxDetail."Tax Above Maximum" <> 0))
- Source: Codeunit398.txt:388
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
- Source: Codeunit398.txt:389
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
- Source: Codeunit398.txt:390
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
- Source: Codeunit398.txt:413
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - TaxAmount := ROUND(TaxAmount) (source line 411)
      - Depends on TaxAmount assigned ROUND(TaxAmount) at line 411
    - Unresolved incoming values: DesiredTaxAmount
  - Incoming path 2: CASE  -> CASE 
    - TaxAmount := ROUND(TaxAmount) (source line 411)
      - Depends on TaxAmount assigned ROUND(TaxAmount) at line 411
    - Unresolved incoming values: DesiredTaxAmount
  - Incoming path 3: CASE  -> CASE 
    - TaxAmount := ROUND(TaxAmount) (source line 411)
      - Depends on TaxAmount assigned ROUND(TaxAmount) at line 411
    - Unresolved incoming values: DesiredTaxAmount
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TMPTaxDetail.FIND('-')
- Source: Codeunit398.txt:414
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) = True
  - Incoming path 2: CASE  -> CASE  -> IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) = True
  - Incoming path 3: CASE  -> CASE  -> IF ((TaxAmount <> DesiredTaxAmount) AND (ABS(TaxAmount - DesiredTaxAmount) <= 0.01)) = True
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: Codeunit398.txt:421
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
- Source: Codeunit398.txt:428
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
- Source: Codeunit398.txt:137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Amount := TotalAmount (source line 135)
      - Upstream TotalAmount has no tracked assignment on this path
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: Codeunit398.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: Codeunit398.txt:155
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: Codeunit398.txt:166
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
- Source: Codeunit398.txt:170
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
- Source: Codeunit398.txt:175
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
- Source: Codeunit398.txt:180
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
- Source: Codeunit398.txt:188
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
- Source: Codeunit398.txt:196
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
- Source: Codeunit398.txt:205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:252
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
- Source: Codeunit398.txt:267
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
- Source: Codeunit398.txt:268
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
- Source: Codeunit398.txt:285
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
- Source: Codeunit398.txt:296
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
- Source: Codeunit398.txt:297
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
- Source: Codeunit398.txt:309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True -> IF (TotalAmount = 0) = True -> CASE  -> CASE 
    - Found := TRUE (source line 304)
  - Incoming path 2: CASE  -> CASE 
    - Found := TRUE (source line 304)
  - Incoming path 3: CASE  -> CASE 
    - Found := TRUE (source line 304)
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAmount = 0
- Source: Codeunit398.txt:310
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
- Source: Codeunit408.txt:285
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FINDSET
- Source: Codeunit408.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = True
    - Unresolved incoming values: DefaultDim.FINDSET
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False
    - Unresolved incoming values: DefaultDim.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DefaultDim."Value Posting"
- Source: Codeunit408.txt:300
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Value Posting [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')
- Source: Codeunit408.txt:303
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory")
    - Unresolved incoming values: DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:304
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Prohibit Dimension Value Code"<>''
- Source: Codeunit408.txt:322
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
- Source: Codeunit408.txt:324
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: Codeunit408.txt:328
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Dimension Value Code" <> ''
- Source: Codeunit408.txt:342
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code")
    - Unresolved incoming values: DefaultDim."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")
- Source: Codeunit408.txt:343
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True
    - Unresolved incoming values: DefaultDim."Dimension Value Code", DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:346
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True -> IF (NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSe…) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:365
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:366
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:385
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code")
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:386
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code") -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID1

CASE condition: Type
- Source: Codeunit408.txt:659
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGenJnlLineDimFromCustLedgEntry

IF condition: DtldCustLedgEntry."Cust. Ledger Entry No." <> 0
- Source: Codeunit408.txt:1804
- Table field references:
  - DtldCustLedgEntry -> Table 379 (Detailed Cust. Ledg. Entry).Cust. Ledger Entry No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCustLedgEntry."Cust. Ledger Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGenJnlLineDimFromVendLedgEntry

IF condition: DtldVendLedgEntry."Vendor Ledger Entry No." <> 0
- Source: Codeunit408.txt:1814
- Table field references:
  - DtldVendLedgEntry -> Table 380 (Detailed Vendor Ledg. Entry).Vendor Ledger Entry No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldVendLedgEntry."Vendor Ledger Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 426.CalcMaxPmtTolerance

IF condition: CurrencyCode = ''
- Source: Codeunit426.txt:1706
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentTolerancePct = 0)
- Source: Codeunit426.txt:1720
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - MaxPaymentToleranceAmount := GLSetup."Max. Payment Tolerance Amount" (source line 1708)
      - Upstream GLSetup."Max. Payment Tolerance Amount" has no tracked assignment on this path
    - PaymentTolerancePct := GLSetup."Payment Tolerance %" (source line 1709)
      - Upstream GLSetup."Payment Tolerance %" has no tracked assignment on this path
    - PaymentAmount := AmountLCY (source line 1711)
      - Upstream AmountLCY has no tracked assignment on this path
  - Incoming path 2: IF (CurrencyCode = '') = False
    - MaxPaymentToleranceAmount := Currency."Max. Payment Tolerance Amount" (source line 1714)
      - Upstream Currency."Max. Payment Tolerance Amount" has no tracked assignment on this path
    - PaymentTolerancePct := Currency."Payment Tolerance %" (source line 1715)
      - Upstream Currency."Payment Tolerance %" has no tracked assignment on this path
    - PaymentAmount := Amount (source line 1717)
      - Upstream Amount has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MaxPaymentToleranceAmount = 0) AND (PaymentTolerancePct > 0)
- Source: Codeunit426.txt:1723
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True
    - MaxPaymentToleranceAmount := GLSetup."Max. Payment Tolerance Amount" (source line 1708)
      - Upstream GLSetup."Max. Payment Tolerance Amount" has no tracked assignment on this path
    - PaymentTolerancePct := GLSetup."Payment Tolerance %" (source line 1709)
      - Upstream GLSetup."Payment Tolerance %" has no tracked assignment on this path
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True
    - MaxPaymentToleranceAmount := Currency."Max. Payment Tolerance Amount" (source line 1714)
      - Upstream Currency."Max. Payment Tolerance Amount" has no tracked assignment on this path
    - PaymentTolerancePct := Currency."Payment Tolerance %" (source line 1715)
      - Upstream Currency."Payment Tolerance %" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::"Credit Memo"
- Source: Codeunit426.txt:1727
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True -> IF ((MaxPaymentToleranceAmount = 0) AND (PaymentTolerancePct > 0)) = False
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True -> IF ((MaxPaymentToleranceAmount = 0) AND (PaymentTolerancePct > 0)) = False
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(MaxPaymentTolerance) > ABS(Amount)
- Source: Codeunit426.txt:1735
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True -> IF ((MaxPaymentToleranceAmount = 0) AND (PaymentTolerancePct > 0)) = True
    - MaxPaymentTolerance := ROUND(PaymentTolerancePct * PaymentAmount / 100,AmountRoundingPrecision) (source line 1724)
      - Upstream PaymentTolerancePct has no tracked assignment on this path
      - Upstream PaymentAmount has no tracked assignment on this path
    - Unresolved incoming values: Amount
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True -> IF ((MaxPaymentToleranceAmount = 0) AND (PaymentTolerancePct > 0)) = True
    - MaxPaymentTolerance := ROUND(PaymentTolerancePct * PaymentAmount / 100,AmountRoundingPrecision) (source line 1724)
      - Upstream PaymentTolerancePct has no tracked assignment on this path
      - Upstream PaymentAmount has no tracked assignment on this path
    - Unresolved incoming values: Amount
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF ((MaxPaymentToleranceAmount <           ABS(PaymentTolerancePct / 100 * PaymentAmount)) OR (PaymentT…) = True -> IF ((MaxPaymentToleranceAmount = 0) AND (PaymentTolerancePct > 0)) = False -> IF (DocumentType = DocumentType::"Credit Memo") = True
    - MaxPaymentTolerance := -MaxPaymentToleranceAmount * Sign (source line 1728)
      - Depends on MaxPaymentToleranceAmount assigned GLSetup."Max. Payment Tolerance Amount" at line 1708
      - Upstream Sign has no tracked assignment on this path
    - Unresolved incoming values: Amount
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 426.CalcRemainingPmtDisc

IF condition: ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")
- Source: Codeunit426.txt:1646
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Max. Payment Tolerance [Field 79, Decimal]
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCVLedgEntryBuf."Max. Payment Tolerance", NewCVLedgEntryBuf."Remaining Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",                                                   NewCVLedgEntryBuf."Document Type"::Invoice]) AND            (OldCVLedgEntryBuf."Document Type" IN …
- Source: Codeunit426.txt:1648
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
- Source: Codeunit426.txt:1658
- Table field references:
  - OldCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = True -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Remaining Amount"
  - Incoming path 2: IF (ABS(NewCVLedgEntryBuf."Max. Payment Tolerance") > ABS(NewCVLedgEntryBuf."Remaining Amount")) = False -> IF ((((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::"Credit Memo",         …) = True
    - Unresolved incoming values: OldCVLedgEntryBuf."Remaining Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code"
- Source: Codeunit426.txt:1672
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
- Source: Codeunit426.txt:1680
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
- Source: Codeunit426.txt:1683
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
- Source: Codeunit426.txt:1686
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
- Source: Codeunit426.txt:1691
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
- Source: Codeunit426.txt:1741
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
- Source: Codeunit426.txt:1750
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,                 …) = True
    - Unresolved incoming values: CheckFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAmount
- Source: Codeunit426.txt:1751
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,                 …) = True -> IF (CheckFilter) = True
    - Unresolved incoming values: CheckAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') OR                (ABS(NewCVLedgEntryBuf."Remaining Amount") + ApplnRoundingPrecision >=                 ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Remaining Pmt. Disc. Po…
- Source: Codeunit426.txt:1752
- Table field references:
  - NewCVLedgEntryBuf -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Amount [Field 14, Decimal]
  - OldCVLedgEntryBuf2 -> Table 382 (CV Ledger Entry Buffer).Remaining Pmt. Disc. Possible [Field 77, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((NewCVLedgEntryBuf."Document Type" IN [NewCVLedgEntryBuf."Document Type"::Refund,                 …) = True -> IF (CheckFilter) = True -> IF (CheckAmount) = True
    - Unresolved incoming values: Positive, NewCVLedgEntryBuf."Remaining Amount", ApplnRoundingPrecision, OldCVLedgEntryBuf2."Remaining Amount", OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAmount
- Source: Codeunit426.txt:1763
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
- Source: Codeunit5632.txt:88
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Journal Template Name" = ''
- Source: Codeunit5632.txt:90
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("FA Posting Date" = 0D) = True
  - Incoming path 2: IF ("FA Posting Date" = 0D) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "FA Posting Type" = "FA Posting Type"::Maintenance
- Source: Codeunit5632.txt:103
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("FA Posting Date" = 0D) = True -> IF ("Journal Template Name" = '') = True
  - Incoming path 2: IF ("FA Posting Date" = 0D) = False -> IF ("Journal Template Name" = '') = True
  - Incoming path 3: IF ("FA Posting Date" = 0D) = True -> IF ("Journal Template Name" = '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5632.UpdateRegNo

IF condition: FAReg.FINDLAST
- Source: Codeunit5632.txt:533
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FAReg.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CaptureGenJnlLine

IF condition: NOT IsValidBalancingAccountNo(GenJnlLine)
- Source: Codeunit825.txt:173
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindCapturedButNotFinishedEntr(            GenJnlLine."Account No.",            GenJnlLine."Applies-to Doc. No.",            AmountToCapture,            GenJnlLine."Currency Code",            GenJnlLine."Credit Card No…
- Source: Codeunit825.txt:177
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to Doc. No. [Field 36, Code20]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Currency Code [Field 12, Code10]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Credit Card No. [Field 827, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True
    - AmountToCapture := ABS(GenJnlLine.Amount) (source line 176)
      - Upstream GenJnlLine.Amount has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Account No.", GenJnlLine."Applies-to Doc. No.", GenJnlLine."Currency Code", GenJnlLine."Credit Card No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False
    - AmountToCapture := ABS(GenJnlLine.Amount) (source line 176)
      - Upstream GenJnlLine.Amount has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Account No.", GenJnlLine."Applies-to Doc. No.", GenJnlLine."Currency Code", GenJnlLine."Credit Card No.", DOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."Currency Code",              AmountToCapture,              GenJnlLine."Credit Card No.",              DOPaymentTransLogEntry)
- Source: Codeunit825.txt:185
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document Type [Field 6, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Currency Code [Field 12, Code10]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Credit Card No. [Field 827, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True -> IF (DOPaymentTransLogMgt.FindCapturedButNotFinishedEntr(            GenJnlLine."Account No.",          …) = True
    - AmountToCapture := ABS(GenJnlLine.Amount) (source line 176)
      - Upstream GenJnlLine.Amount has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Document Type", GenJnlLine."Currency Code", GenJnlLine."Credit Card No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False -> IF (DOPaymentTransLogMgt.FindCapturedButNotFinishedEntr(            GenJnlLine."Account No.",          …) = True
    - AmountToCapture := ABS(GenJnlLine.Amount) (source line 176)
      - Upstream GenJnlLine.Amount has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Document Type", GenJnlLine."Currency Code", GenJnlLine."Credit Card No.", DOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CheckGenJnlLine

IF condition: (("Document Type" <> "Document Type"::Payment) AND ("Document Type" <> "Document Type"::Refund)) OR            ("Document Type" = "Applies-to Doc. Type")
- Source: Codeunit825.txt:153
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.RefundGenJnlLine

IF condition: NOT IsValidBalancingAccountNo(GenJnlLine)
- Source: Codeunit825.txt:280
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document Type"::Refund,            GenJnlLine."Document No.",            RefundDOPaymentTransLogEntry)
- Source: Codeunit825.txt:286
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
- Source: Codeunit825.txt:291
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document Type [Field 6, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Currency Code [Field 12, Code10]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Credit Card No. [Field 827, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True
    - AmountToRefund := ABS(GenJnlLine.Amount) (source line 284)
      - Upstream GenJnlLine.Amount has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Document Type", GenJnlLine."Currency Code", GenJnlLine."Credit Card No.", RefundDOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True
    - AmountToRefund := ABS(GenJnlLine.Amount) (source line 284)
      - Upstream GenJnlLine.Amount has no tracked assignment on this path
    - Unresolved incoming values: GenJnlLine."Document Type", GenJnlLine."Currency Code", GenJnlLine."Credit Card No.", RefundDOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CustLedgEntry.FINDFIRST
- Source: Codeunit825.txt:306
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
- Source: Codeunit825.txt:319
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
- Source: Codeunit825.txt:320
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
- Source: Codeunit825.txt:323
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
- Source: Codeunit825.txt:327
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True -> IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) = True -> IF (FindCurrencyCode(GenJnlLine."Currency Code") <> CaptureDOPaymentTransLogEntry."Currency Code") = True
    - RemainingCapturedAmount := CalcRemainingCapturedAmount(CaptureDOPaymentTransLogEntry) (source line 326)
      - Upstream CaptureDOPaymentTransLogEntry has no tracked assignment on this path
    - Unresolved incoming values: AmountToRefund
  - Incoming path 2: IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = True -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True -> IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) = True -> IF (FindCurrencyCode(GenJnlLine."Currency Code") <> CaptureDOPaymentTransLogEntry."Currency Code") = True
    - RemainingCapturedAmount := CalcRemainingCapturedAmount(CaptureDOPaymentTransLogEntry) (source line 326)
      - Upstream CaptureDOPaymentTransLogEntry has no tracked assignment on this path
    - Unresolved incoming values: AmountToRefund
  - Incoming path 3: IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            RefundDOPaymentTransLogEntry."Document…) = True -> IF (VerifDocAgainstAlreadPostdTran(              GenJnlLine."Document Type",              GenJnlLine."C…) = False -> IF (NOT CustLedgEntry.FINDFIRST) = True -> IF (GenJnlLine."Applies-to Doc. Type" <> GenJnlLine."Applies-to Doc. Type"::"Credit Memo") = True -> IF (NOT CaptureDOPaymentTransLogEntry.FINDFIRST) = True -> IF (FindCurrencyCode(GenJnlLine."Currency Code") <> CaptureDOPaymentTransLogEntry."Currency Code") = True
    - RemainingCapturedAmount := CalcRemainingCapturedAmount(CaptureDOPaymentTransLogEntry) (source line 326)
      - Upstream CaptureDOPaymentTransLogEntry has no tracked assignment on this path
    - Unresolved incoming values: AmountToRefund
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Applies-to Doc. Type" = GenJnlLine."Applies-to Doc. Type"::"Credit Memo"
- Source: Codeunit825.txt:344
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
- Source: Codeunit825.txt:469
- Table field references:
  - CustLedgEntry -> Table 21 (Cust. Ledger Entry).Document Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1053.Save

IF condition: NOT Customer.GET(CustLedgerEntry."Customer No.")
- Source: Table1053.txt:126
- Table field references:
  - CustLedgerEntry -> Table 21 (Cust. Ledger Entry).Customer No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CustLedgerEntry."Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReminderTerms.GET(Customer."Reminder Terms Code")
- Source: Table1053.txt:129
- Table field references:
  - Customer -> Table 18 (Customer).Reminder Terms Code [Field 104, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Customer.GET(CustLedgerEntry."Customer No.")) = True
    - Unresolved incoming values: Customer."Reminder Terms Code"
  - Incoming path 2: IF (NOT Customer.GET(CustLedgerEntry."Customer No.")) = False
    - Unresolved incoming values: Customer."Reminder Terms Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReminderTerms."Post Add. Fee per Line"
- Source: Table1053.txt:132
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
- Source: Table1053.txt:136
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
- Source: Table17.txt:285
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::G/L Account - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"IC Partner") OR          (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Account Type"::"IC Partner")
- Source: Table17.txt:292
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
- Source: Table21.txt:418
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 25.GetOriginalCurrencyFactor

IF condition: "Original Currency Factor" = 0
- Source: Table25.txt:407
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 252.GetPurchPmtDiscountAccount

IF condition: Debit
- Source: Table252.txt:258
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 252.GetPurchPmtToleranceAccount

IF condition: Debit
- Source: Table252.txt:268
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 252.GetSalesPmtDiscountAccount

IF condition: Debit
- Source: Table252.txt:238
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 252.GetSalesPmtToleranceAccount

IF condition: Debit
- Source: Table252.txt:248
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 254.GetUnRealizedVATPart

IF condition: (Type <> 0) AND          (Amount = 0) AND          (Base = 0)
- Source: Table254.txt:295
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type, Amount, Base
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND             ("Remaining Unrealized Base" = 0))
- Source: Table254.txt:300
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True
    - UnrealizedVatType := GetUnrealizedVatType (source line 299)
      - Upstream GetUnrealizedVatType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(Paid) = ABS(Full)
- Source: Table254.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = True
    - Unresolved incoming values: Paid, Full
  - Incoming path 2: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False
    - Unresolved incoming values: Paid, Full
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: UnrealizedVatType
- Source: Table254.txt:309
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(Full) = ABS(Paid) - ABS(SettledAmount)
- Source: Table254.txt:312
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::Percentage)
    - Unresolved incoming values: Full, Paid, SettledAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT"
- Source: Table254.txt:318
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::First)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(Paid) < ABS(TotalUnrealVATAmountFirst)
- Source: Table254.txt:320
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::First) -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") = True
    - Unresolved incoming values: Paid, TotalUnrealVATAmountFirst
  - Incoming path 2: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::First) -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") = False
    - Unresolved incoming values: Paid, TotalUnrealVATAmountFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT"
- Source: Table254.txt:326
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::"First (Fully Paid)")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(Paid) < ABS(TotalUnrealVATAmountFirst)
- Source: Table254.txt:328
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::"First (Fully Paid)") -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") = True
    - Unresolved incoming values: Paid, TotalUnrealVATAmountFirst
  - Incoming path 2: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::"First (Fully Paid)") -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") = False
    - Unresolved incoming values: Paid, TotalUnrealVATAmountFirst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT"
- Source: Table254.txt:336
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::Last)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(Paid) > ABS(Full) - ABS(TotalUnrealVATAmountLast)
- Source: Table254.txt:338
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::Last) -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") = True
    - Unresolved incoming values: Paid, Full, TotalUnrealVATAmountLast
  - Incoming path 2: IF ((Type <> 0) AND          (Amount = 0) AND          (Base = 0)) = True -> IF ((UnrealizedVatType = UnrealizedVatType::" ") OR            (("Remaining Unrealized Amount" = 0) AND…) = False -> IF (ABS(Paid) = ABS(Full)) = False -> CASE UnrealizedVatType IN (UnrealizedVatType::Last) -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") = False
    - Unresolved incoming values: Paid, Full, TotalUnrealVATAmountLast
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 271.UpdateDebitCredit

IF condition: (Amount > 0) AND (NOT Correction) OR          (Amount < 0) AND Correction
- Source: Table271.txt:179
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amount, Correction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 320.GetPurchAccount

IF condition: Unrealized
- Source: Table320.txt:91
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unrealized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 320.GetRevChargeAccount

IF condition: Unrealized
- Source: Table320.txt:101
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unrealized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 320.GetSalesAccount

IF condition: Unrealized
- Source: Table320.txt:81
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unrealized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 325.GetPurchAccount

IF condition: Unrealized
- Source: Table325.txt:220
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unrealized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 325.GetRevChargeAccount

IF condition: Unrealized
- Source: Table325.txt:230
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unrealized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 325.GetSalesAccount

IF condition: Unrealized
- Source: Table325.txt:210
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Unrealized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmount

IF condition: (FromCurrencyCode = ToCurrencyCode) OR (Amount = 0)
- Source: Table330.txt:305
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromCurrencyCode, ToCurrencyCode, Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToCurrencyCode <> ''
- Source: Table330.txt:312
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromCurrencyCode = ToCurrencyCode) OR (Amount = 0)) = True
    - Unresolved incoming values: ToCurrencyCode
  - Incoming path 2: IF ((FromCurrencyCode = ToCurrencyCode) OR (Amount = 0)) = False
    - Unresolved incoming values: ToCurrencyCode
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

### Table 330.ExchangeAmtLCYToFCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:136
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:141
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: Table330.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ("Relational Currency Code" = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: Table330.txt:154
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: Table330.txt:164
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeRate

IF condition: CurrencyCode = ''
- Source: Table330.txt:250
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:269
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
- Source: Table379.txt:174
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 380.SetZeroTransNo

IF condition: DtldVendLedgEntry.FINDSET(TRUE)
- Source: Table380.txt:162
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 382.RecalculateAmounts

IF condition: ToCurrencyCode = FromCurrencyCode
- Source: Table382.txt:324
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToCurrencyCode, FromCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 383.InsertDtldCVLedgEntry

IF condition: (DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (DtldCVLedgEntryBuf."Additional-Currency Amount" = 0) AND          (NOT InsertZeroAmout)
- Source: Table383.txt:139
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Amount [Field 7, Decimal]
  - DtldCVLedgEntryBuf.Amount (LCY) Additional-Currency Amount: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCVLedgEntryBuf.Amount, DtldCVLedgEntryBuf."Amount (LCY)", DtldCVLedgEntryBuf."Additional-Currency Amount", InsertZeroAmout
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextDtldBufferEntryNo = 0
- Source: Table383.txt:151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = True
    - Unresolved incoming values: NextDtldBufferEntryNo
  - Incoming path 2: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = False
    - Unresolved incoming values: NextDtldBufferEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCVLedgEntryBuf.FINDLAST
- Source: Table383.txt:153
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = True -> IF (NextDtldBufferEntryNo = 0) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDLAST
  - Incoming path 2: IF ((DtldCVLedgEntryBuf.Amount = 0) AND          (DtldCVLedgEntryBuf."Amount (LCY)" = 0) AND          (…) = False -> IF (NextDtldBufferEntryNo = 0) = True
    - Unresolved incoming values: DtldCVLedgEntryBuf.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DtldCVLedgEntryBuf.FINDFIRST
- Source: Table383.txt:182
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
- Source: Table383.txt:204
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
- Source: Table4.txt:381
- Table field references:
  - DtldCVLedgEntryBuf -> Table 383 (Detailed CV Ledg. Entry Buffer).Entry Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.InitRoundingPrecision

IF condition: GLSetup."Amount Rounding Precision" <> 0
- Source: Table4.txt:325
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unit-Amount Rounding Precision" <> 0
- Source: Table4.txt:329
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
- Source: Table4.txt:351
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 92.GetApplRoundingAccount

IF condition: Debit
- Source: Table92.txt:151
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 92.GetPmtDiscountAccount

IF condition: Debit
- Source: Table92.txt:121
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 92.GetPmtToleranceAccount

IF condition: Debit
- Source: Table92.txt:131
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 92.GetRoundingAccount

IF condition: Debit
- Source: Table92.txt:141
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 93.GetApplRoundingAccount

IF condition: Debit
- Source: Table93.txt:126
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 93.GetPmtDiscountAccount

IF condition: Debit
- Source: Table93.txt:96
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 93.GetPmtToleranceAccount

IF condition: Debit
- Source: Table93.txt:106
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 93.GetRoundingAccount

IF condition: Debit
- Source: Table93.txt:116
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Debit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.CheckGenJnlLineDocType

CASE condition: "Document Type"
- Source: Codeunit11.txt:461
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Applies-to Doc. Type" = "Applies-to Doc. Type"::"Credit Memo") AND                      ("Applies-to Doc. No." <> '')
- Source: Codeunit11.txt:466
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Payment)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.DateNotAllowed

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: Codeunit11.txt:383
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: USERID <> ''
- Source: Codeunit11.txt:384
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(USERID)
- Source: Codeunit11.txt:385
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: Codeunit11.txt:389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True
    - AllowPostingFrom := UserSetup."Allow Posting From" (source line 386)
      - Upstream UserSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := UserSetup."Allow Posting To" (source line 387)
      - Upstream UserSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
  - Incoming path 3: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllowPostingTo = 0D
- Source: Codeunit11.txt:394
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 392)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 392)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 3: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 392)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1100.CheckValidCCAndCOInGLEntry

IF condition: NOT CostAccSetup.GET
- Source: Codeunit1100.txt:635
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CostAccSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CostAccSetup."Check G/L Postings"
- Source: Codeunit1100.txt:637
- Table field references:
  - CostAccSetup -> Table 1108 (Cost Accounting Setup).Check G/L Postings [Field 120, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CostAccSetup.GET) = True
    - Unresolved incoming values: CostAccSetup."Check G/L Postings"
  - Incoming path 2: IF (NOT CostAccSetup.GET) = False
    - Unresolved incoming values: CostAccSetup."Check G/L Postings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostCenterCode <> ''
- Source: Codeunit1100.txt:643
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
- Source: Codeunit1100.txt:644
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
- Source: Codeunit1100.txt:646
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
- Source: Codeunit1100.txt:648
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
- Source: Codeunit1100.txt:652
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
- Source: Codeunit1100.txt:653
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
- Source: Codeunit1100.txt:655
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
- Source: Codeunit1100.txt:657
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
- Source: Codeunit1105.txt:234
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GotCostAccSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1105.InsertCostJournalLine

IF condition: CostAccMgt.CostCenterExists(CostCenterCode)
- Source: Codeunit1105.txt:179
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CostCenterCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostAccMgt.CostObjectExists(CostObjectCode)
- Source: Codeunit1105.txt:181
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccMgt.CostCenterExists(CostCenterCode)) = True
    - Unresolved incoming values: CostObjectCode
  - Incoming path 2: IF (CostAccMgt.CostCenterExists(CostCenterCode)) = False
    - Unresolved incoming values: CostObjectCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1105.PostCostJournalLines

IF condition: TempCostJnlLine.COUNT > 0
- Source: Codeunit1105.txt:219
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempCostJnlLine.COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempCostJnlLine.FINDSET
- Source: Codeunit1105.txt:222
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempCostJnlLine.COUNT > 0) = True
    - Unresolved incoming values: TempCostJnlLine.FINDSET
  - Incoming path 2: IF (TempCostJnlLine.COUNT > 0) = False
    - Unresolved incoming values: TempCostJnlLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1105.SkipGLEntry

CASE condition: TRUE
- Source: Codeunit1105.txt:253
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckBlockedDimAndValues

IF condition: DimSetID = 0
- Source: Codeunit408.txt:1119
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:1123
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetID = 0) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetID = 0) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimIDComb

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:264
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGlobalDimFromDimSetID

IF condition: GLSetupShortcutDimCode[1] <> ''
- Source: Codeunit408.txt:159
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])
- Source: Codeunit408.txt:160
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[2] <> ''
- Source: Codeunit408.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = True
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = False
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (GLSetupShortcutDimCode[1] <> '') = False
    - Unresolved incoming values: GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[2])
- Source: Codeunit408.txt:163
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
- Source: Codeunit5604.txt:68
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5632.Code

IF condition: (FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)
- Source: Codeunit5632.txt:131
- Table field references:
  - FALedgEntry -> Table 5601 (FA Ledger Entry).FA Posting Group [Field 27, Code10]
  - FALedgEntry -> Table 5601 (FA Ledger Entry).G/L Entry No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FALedgEntry."FA Posting Group", FALedgEntry."G/L Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeprUntilDate
- Source: Codeunit5632.txt:135
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = True
    - Unresolved incoming values: DeprUntilDate
  - Incoming path 2: IF ((FALedgEntry."FA Posting Group" = '') AND (FALedgEntry."G/L Entry No." > 0)) = False
    - Unresolved incoming values: DeprUntilDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FAPostingType = FAPostingType::Disposal
- Source: Codeunit5632.txt:137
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
- Source: Codeunit5632.txt:140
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
- Source: Codeunit5632.txt:142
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
- Source: Codeunit5632.txt:149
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
- Source: Codeunit5632.txt:152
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
- Source: Codeunit5632.txt:163
- Table field references:
  - DeprBook -> Table 5611 (Depreciation Book).Allow Identical Document No. [Field 48, Boolean]
  - MaintenanceLedgEntry -> Table 5625 (Maintenance Ledger Entry).Journal Batch Name [Field 25, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DeprBook."Allow Identical Document No.", MaintenanceLedgEntry."Journal Batch Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostBudget
- Source: Codeunit5632.txt:170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DeprBook."Allow Identical Document No." AND (MaintenanceLedgEntry."Journal Batch Name" <> '')) = True
    - Unresolved incoming values: PostBudget
  - Incoming path 2: IF (NOT DeprBook."Allow Identical Document No." AND (MaintenanceLedgEntry."Journal Batch Name" <> '')) = False
    - Unresolved incoming values: PostBudget
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostBudget
- Source: Codeunit5632.txt:175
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
- Source: Codeunit5640.txt:41
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")
- Source: Codeunit5640.txt:43
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Insurance No." <> '') = True
  - Incoming path 2: IF ("Insurance No." <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Duplicate in Depreciation Book" <> ''
- Source: Codeunit5640.txt:48
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Insurance No." <> '') = True -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = True
  - Incoming path 2: IF ("Insurance No." <> '') = False -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = True
  - Incoming path 3: IF ("Insurance No." <> '') = True -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Duplication List"
- Source: Codeunit5640.txt:53
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Insurance No." <> '') = True -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = True -> IF ("Duplicate in Depreciation Book" <> '') = True
  - Incoming path 2: IF ("Insurance No." <> '') = False -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = True -> IF ("Duplicate in Depreciation Book" <> '') = True
  - Incoming path 3: IF ("Insurance No." <> '') = True -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = False -> IF ("Duplicate in Depreciation Book" <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeprBook.FIND('-')
- Source: Codeunit5640.txt:54
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Insurance No." <> '') = True -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = True -> IF ("Duplicate in Depreciation Book" <> '') = True -> IF ("Use Duplication List") = True
  - Incoming path 2: IF ("Insurance No." <> '') = False -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = True -> IF ("Duplicate in Depreciation Book" <> '') = True -> IF ("Use Duplication List") = True
  - Incoming path 3: IF ("Insurance No." <> '') = True -> IF (("Duplicate in Depreciation Book" = '') AND            (NOT "Use Duplication List")) = False -> IF ("Duplicate in Depreciation Book" <> '') = True -> IF ("Use Duplication List") = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5647.CopyFromGenJnlLine

IF condition: "Document Date" = 0D
- Source: Codeunit5647.txt:63
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.AuthorizeGenJnlLine

IF condition: NOT IsValidBalancingAccountNo(GenJnlLine)
- Source: Codeunit825.txt:45
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo)
- Source: Codeunit825.txt:67
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = True
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           GenJnlLine."Credit Card No.",           PaymentInfo,           DOPaymentTransLogEntry."Document Type"::Payment,           GenJnlLine."Document No.") (source line 59)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream GenJnlLine."Credit Card No." has no tracked assignment on this path
  - Incoming path 2: IF (NOT IsValidBalancingAccountNo(GenJnlLine)) = False
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           GenJnlLine."Credit Card No.",           PaymentInfo,           DOPaymentTransLogEntry."Document Type"::Payment,           GenJnlLine."Document No.") (source line 59)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream GenJnlLine."Credit Card No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CheckCreditCardData

IF condition: IntValue1 > IntValue2
- Source: Codeunit825.txt:527
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IntValue1, IntValue2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IntValue1 = IntValue2
- Source: Codeunit825.txt:530
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IntValue1 > IntValue2) = True
    - Unresolved incoming values: IntValue1, IntValue2
  - Incoming path 2: IF (IntValue1 > IntValue2) = False
    - Unresolved incoming values: IntValue1, IntValue2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IntValue1 > IntValue2
- Source: Codeunit825.txt:533
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IntValue1 > IntValue2) = True -> IF (IntValue1 = IntValue2) = True
    - Unresolved incoming values: IntValue1, IntValue2
  - Incoming path 2: IF (IntValue1 > IntValue2) = False -> IF (IntValue1 = IntValue2) = True
    - Unresolved incoming values: IntValue1, IntValue2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FinalizeTransLogAfterCapt

IF condition: DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success
- Source: Codeunit825.txt:882
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Success - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Failed
- Source: Codeunit825.txt:888
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Failed - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) = True
    - Unresolved incoming values: DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AuthDOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo)
- Source: Codeunit825.txt:889
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) = True -> IF (DOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Failed) = True
    - Unresolved incoming values: DOPaymentTransLogEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FinalizeTransLogAfterRefu

IF condition: DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success
- Source: Codeunit825.txt:900
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Success - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AuthDOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Failed
- Source: Codeunit825.txt:905
- Table field references:
  - AuthDOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Failed - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) = True
    - Unresolved incoming values: AuthDOPaymentTransLogEntry."Transaction Result", DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntryNo > 0
- Source: Codeunit825.txt:906
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Success) = True -> IF (AuthDOPaymentTransLogEntry."Transaction Result" <> DOPaymentTransLogEntry."Transaction Result"::Fai…) = True
    - Unresolved incoming values: DOPaymentTransLogEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FindCurrencyCode

IF condition: CurrencyCode = ''
- Source: Codeunit825.txt:847
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FindCustLedgEntryNoForPayment

IF condition: DocumentType = DocumentType::Payment
- Source: Codeunit825.txt:859
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Payment
- Source: Codeunit825.txt:860
- Table field references:
  - CustLedgerEntry -> Table 21 (Cust. Ledger Entry).Document Type [Field 5, Option]
- Option member: Document Type::Payment - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Payment) = True
    - Unresolved incoming values: CustLedgerEntry."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Refund
- Source: Codeunit825.txt:863
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Payment) = True -> IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Payment) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (DocumentType = DocumentType::Payment) = True -> IF (CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Payment) = False
    - Unresolved incoming values: DocumentType
  - Incoming path 3: IF (DocumentType = DocumentType::Payment) = False
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgerEntry."Document Type" = CustLedgerEntry."Document Type"::Refund
- Source: Codeunit825.txt:864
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
- Source: Codeunit825.txt:868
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
- Source: Codeunit825.txt:833
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Failed - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.Amount <> 0
- Source: Codeunit825.txt:834
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Amount [Field 9, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) = True
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.InitTransaction

IF condition: PaymentSetupLoaded
- Source: Codeunit825.txt:816
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PaymentSetupLoaded
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TestMessageShown AND DOPaymentConnectionSetup."Run in Test Mode"
- Source: Codeunit825.txt:822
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
- Source: Codeunit825.txt:500
- Table field references:
  - GenJournalLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
- Option member: Bal. Account Type::Bank Account - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJournalLine."Bal. Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Codeunit825.txt:507
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJournalLine."Bal. Account Type" <> GenJournalLine."Bal. Account Type"::"Bank Account") = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (GenJournalLine."Bal. Account Type" <> GenJournalLine."Bal. Account Type"::"Bank Account") = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.VerifDocAgainstAlreadPostdTran

IF condition: DOPaymentTransLogEntry."Currency Code" <> FindCurrencyCode(DocumentCurrencyCode)
- Source: Codeunit825.txt:763
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Currency Code [Field 13, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentTransLogEntry."Currency Code", DocumentCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.Amount <> AmountToVerify
- Source: Codeunit825.txt:771
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Amount [Field 9, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Currency Code" <> FindCurrencyCode(DocumentCurrencyCode)) = True
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount, AmountToVerify
  - Incoming path 2: IF (DOPaymentTransLogEntry."Currency Code" <> FindCurrencyCode(DocumentCurrencyCode)) = False
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount, AmountToVerify
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry."Credit Card No." <> CreditCardNo
- Source: Codeunit825.txt:779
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
- Source: Codeunit829.txt:122
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Amount <> PaidAmount
- Source: Codeunit829.txt:125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
    - Unresolved incoming values: Amount, PaidAmount
  - Incoming path 2: IF (NOT FINDFIRST) = False
    - Unresolved incoming values: Amount, PaidAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1053.InsertTransLineFeeNoteOnReport

IF condition: ReminderTerms."Note About Line Fee on Report" <> ''
- Source: Table1053.txt:95
- Table field references:
  - ReminderTerms -> Table 292 (Reminder Terms).Note About Line Fee on Report [Field 8, Text150]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReminderTerms."Note About Line Fee on Report"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReminderTermsTranslation.GET(ReminderTerms.Code,DefaultLanguageCode)
- Source: Table1053.txt:97
- Table field references:
  - ReminderTerms -> Table 292 (Reminder Terms).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReminderTerms."Note About Line Fee on Report" <> '') = True
    - DefaultLanguageCode := Language.GetUserLanguage (source line 96)
      - Upstream Language.GetUserLanguage has no tracked assignment on this path
    - Unresolved incoming values: ReminderTerms.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReminderTermsTranslation.FINDSET
- Source: Table1053.txt:106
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
- Source: Table18.txt:1485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 23.VendBlockedErrorMessage

IF condition: Transaction
- Source: Table23.txt:1116
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 254.GetUnrealizedVatType

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: Table254.txt:352
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtFCYToFCY

IF condition: FromCurrencyCode = ToCurrencyCode
- Source: Table330.txt:339
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromCurrencyCode, ToCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToCurrencyCode = ''
- Source: Table330.txt:341
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromCurrencyCode = ToCurrencyCode) = True
    - Unresolved incoming values: ToCurrencyCode
  - Incoming path 2: IF (FromCurrencyCode = ToCurrencyCode) = False
    - Unresolved incoming values: ToCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyExchRate3[1]."Relational Currency Code" = ''
- Source: Table330.txt:343
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromCurrencyCode = ToCurrencyCode) = True -> IF (ToCurrencyCode = '') = True
    - Unresolved incoming values: CurrencyExchRate3
  - Incoming path 2: IF (FromCurrencyCode = ToCurrencyCode) = False -> IF (ToCurrencyCode = '') = True
    - Unresolved incoming values: CurrencyExchRate3
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromCurrencyCode = ''
- Source: Table330.txt:356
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
- Source: Table330.txt:358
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
- Source: Table330.txt:373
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
- Source: Table330.txt:377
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
- Source: Table330.txt:382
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
- Source: Table330.txt:390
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
- Source: Table330.txt:404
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

### Table 377.TranslateObject

IF condition: Object.GET(ObjectType,ObjectID)
- Source: Table377.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ObjectType, ObjectID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 413.CheckICPartnerIndirect

IF condition: Blocked
- Source: Table413.txt:180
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

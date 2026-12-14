# NAV Business Process: Page 29

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 29`
- Maximum call depth: `5`
- Procedures discovered: `28`
- CALL edges: `28`
- Procedures with condition analysis: `28`
- Table metadata loaded: `75`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 28 |
| Call edges | 28 |
| Tables referenced | 74 |
| Unresolved call targets | 0 |
| Table usage INSERT | 3 |
| Table usage MODIFY | 3 |
| Table usage READ | 448 |
| Table usage REF | 139 |
| Table usage RELATION | 30 |
| Table usage SOURCE | 5 |
| Table usage VALIDATE | 1 |
| Table usage VAR | 193 |
| Table usage WRITE | 6 |
| Source effect commit | 1 |
| Source effect error | 9 |
| Source effect exit | 10 |
| Source effect message | 1 |
| Source effect object_run | 2 |
| Source effect record_calculation | 3 |
| Source effect record_filter | 43 |
| Source effect record_lookup | 13 |
| Source effect record_write | 10 |

## 3. Procedure call paths

### Codeunit 227.ApplyVendEntryFormEntry

- Depth: 1
- Call path: Page 29 → Codeunit 227.ApplyVendEntryFormEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 25 | READ | 5 |

**Source-level effects by branch**

- **error** — IF (NOT ApplyingVendLedgEntry.Open) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit227.txt:337` — `ERROR(CannotApplyClosedEntriesErr);`
- **record_calculation** — IF (ApplyingVendLedgEntry."Remaining Amount" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit227.txt:343` — `ApplyingVendLedgEntry.CALCFIELDS("Remaining Amount");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit227.txt:349` — `CODEUNIT.RUN(CODEUNIT::"Vend. Entry-Edit",ApplyingVendLedgEntry);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit227.txt:350` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit227.txt:352` — `VendLedgEntry.SETCURRENTKEY("Vendor No.",Open,Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit227.txt:353` — `VendLedgEntry.SETRANGE("Vendor No.",ApplyingVendLedgEntry."Vendor No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit227.txt:354` — `VendLedgEntry.SETRANGE(Open,TRUE);`

---

### Codeunit 227.UnApplyVendLedgEntry

- Depth: 1
- Call path: Page 29 → Codeunit 227.UnApplyVendLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 380 | READ | 1 |

**Source-level effects by branch**

- **error** — IF (ApplicationEntryNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit227.txt:197` — `ERROR(NoApplicationEntryErr,VendLedgEntryNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit227.txt:198` — `DtldVendLedgEntry.GET(ApplicationEntryNo);`

---

### Page 344.SetDoc

- Depth: 1
- Call path: Page 29 → Page 344.SetDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 130.HyperlinkToDocument

- Depth: 1
- Call path: Page 29 → Table 130.HyperlinkToDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **message** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table130.txt:465` — `MESSAGE(NoDocumentMsg);`
- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table130.txt:466` — `EXIT;`
- **error** — IF (GetURL = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table130.txt:469` — `ERROR(NoURLErr);`

---

### Table 179.AlreadyReversedEntry

- Depth: 1
- Call path: Page 29 → Table 179.AlreadyReversedEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:587` — `ERROR(Text011,Caption,EntryNo);`

---

### Table 179.ReverseTransaction

- Depth: 1
- Call path: Page 29 → Table 179.ReverseTransaction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 179.TestFieldError

- Depth: 1
- Call path: Page 29 → Table 179.TestFieldError
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:582` — `ERROR(Text004);`

---

### Codeunit 227.CheckReversal

- Depth: 2
- Call path: Page 29 → Codeunit 227.UnApplyVendLedgEntry → Codeunit 227.CheckReversal
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 25 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit227.txt:325` — `VendLedgEntry.GET(VendLedgEntryNo);`
- **error** — IF (VendLedgEntry.Reversed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit227.txt:327` — `ERROR(CannotUnapplyInReversalErr,VendLedgEntryNo);`

---

### Codeunit 227.FindLastApplEntry

- Depth: 2
- Call path: Page 29 → Codeunit 227.UnApplyVendLedgEntry → Codeunit 227.FindLastApplEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit227.txt:152` — `EXIT(ApplicationEntryNo);`

---

### Codeunit 227.UnApplyVendor

- Depth: 2
- Call path: Page 29 → Codeunit 227.UnApplyVendLedgEntry → Codeunit 227.UnApplyVendor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 233.SetAppliesToID

- Depth: 2
- Call path: Page 29 → Codeunit 227.ApplyVendEntryFormEntry → Page 233.SetAppliesToID
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 233.SetVendLedgEntry

- Depth: 2
- Call path: Page 29 → Codeunit 227.ApplyVendEntryFormEntry → Page 233.SetVendLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 130.GetURL

- Depth: 2
- Call path: Page 29 → Table 130.HyperlinkToDocument → Table 130.GetURL
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table130.txt:126` — `EXIT(URL1 + URL2 + URL3 + URL4);`

---

### Table 179.Caption

- Depth: 2
- Call path: Page 29 → Table 179.AlreadyReversedEntry → Table 179.Caption
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 17 | READ | 1 |
| Table 18 | READ | 1 |
| Table 21 | READ | 1 |
| Table 23 | READ | 1 |
| Table 25 | READ | 1 |
| Table 270 | READ | 1 |
| Table 271 | READ | 1 |
| Table 5600 | READ | 2 |
| Table 5601 | READ | 1 |
| Table 5625 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ("Entry Type" = "Entry Type"::"G/L Account") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:516` — `EXIT(STRSUBSTNO('%1 %2 %3',GLAcc.TABLECAPTION,GLAcc."No.",GLAcc.Name));`
- **exit** — IF ("Entry Type" = "Entry Type"::Customer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:521` — `EXIT(STRSUBSTNO('%1 %2 %3',Cust.TABLECAPTION,Cust."No.",Cust.Name));`
- **exit** — IF ("Entry Type" = "Entry Type"::Vendor) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:526` — `EXIT(STRSUBSTNO('%1 %2 %3',Vend.TABLECAPTION,Vend."No.",Vend.Name));`
- **exit** — IF ("Entry Type" = "Entry Type"::"Bank Account") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:531` — `EXIT(STRSUBSTNO('%1 %2 %3',BankAcc.TABLECAPTION,BankAcc."No.",BankAcc.Name));`
- **exit** — IF ("Entry Type" = "Entry Type"::"Fixed Asset") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:536` — `EXIT(STRSUBSTNO('%1 %2 %3',FA.TABLECAPTION,FA."No.",FA.Description));`
- **exit** — IF ("Entry Type" = "Entry Type"::Maintenance) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:541` — `EXIT(STRSUBSTNO('%1 %2 %3',FA.TABLECAPTION,FA."No.",FA.Description));`
- **exit** — IF ("Entry Type" = "Entry Type"::VAT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:544` — `EXIT(STRSUBSTNO('%1',VATEntry.TABLECAPTION));`

---

### Table 179.ReverseEntries

- Depth: 2
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:158` — `ReversalEntry.SETCURRENTKEY("Document No.","Posting Date","Entry Type","Entry No.");`
- **object_run** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:160` — `PAGE.RUNMODAL(PAGE::"Reverse Entries",ReversalEntry)`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:165` — `ReversalEntry.DELETEALL;`

---

### Codeunit 179.SetPrint

- Depth: 3
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries → Codeunit 179.SetPrint
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 624.SetDtldVendLedgEntry

- Depth: 3
- Call path: Page 29 → Codeunit 227.UnApplyVendLedgEntry → Codeunit 227.UnApplyVendor → Page 624.SetDtldVendLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 1 |
| Table 380 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page624.txt:148` — `DtldVendLedgEntry2.GET(EntryNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page624.txt:152` — `Vend.GET(DtldVendLedgEntry2."Vendor No.");`

---

### Table 179.InsertReversalEntry

- Depth: 3
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries → Table 179.InsertReversalEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:173` — `GLSetup.GET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:174` — `ReversalEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:178` — `TempRevertTransactionNo.INSERT;`

---

### Table 179.InsertFromBankAccLedgEntry

- Depth: 4
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries → Table 179.InsertReversalEntry → Table 179.InsertFromBankAccLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 270 | READ | 1 |
| Table 271 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:741` — `BankAcc.GET(BankAccLedgEntry."Bank Account No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:762` — `ReversalEntry.INSERT;`

---

### Table 179.InsertFromCustLedgEntry

- Depth: 4
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries → Table 179.InsertReversalEntry → Table 179.InsertFromCustLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 21 | READ | 3 |
| Table 379 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:632` — `DtldCustLedgEntry.SETCURRENTKEY("Transaction No.","Customer No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:633-634` — `DtldCustLedgEntry.SETFILTER(
        "Entry Type",'<>%1',DtldCustLedgEntry."Entry Type"::"Initial Entry");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:643` — `Cust.GET(CustLedgEntry."Customer No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:652-653` — `CustLedgEntry.CALCFIELDS(Amount,"Debit Amount","Credit Amount",
            "Amount (LCY)","Debit Amount (LCY)","Credit Amount (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:666` — `ReversalEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:668` — `DtldCustLedgEntry.SETRANGE("Transaction No.",CustLedgEntry."Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:669` — `DtldCustLedgEntry.SETRANGE("Customer No.",CustLedgEntry."Customer No.");`
- **error** — IF (NOT DtldCustLedgEntry.ISEMPTY) THEN → IF (RevType = RevType::Register) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:672` — `ERROR(Text012,Number);`

---

### Table 179.InsertFromFALedgEntry

- Depth: 4
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries → Table 179.InsertReversalEntry → Table 179.InsertFromFALedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5600 | READ | 1 |
| Table 5601 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:778` — `FA.GET(FALedgEntry."FA No.");`
- **record_write** — IF (FALedgEntry."FA Posting Type" <> FALedgEntry."FA Posting Type"::"Salvage Value") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:799` — `ReversalEntry.INSERT;`

---

### Table 179.InsertFromGLEntry

- Depth: 4
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries → Table 179.InsertReversalEntry → Table 179.InsertFromGLEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 17 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:870` — `TempRevertTransactionNo.FINDSET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:871-873` — `REPEAT
        IF RevType = RevType::Transaction THEN
          GLEntry.SETRANGE("Transaction No.",TempRevertTransactionNo.Number);`
- **error** — IF (NOT GLAcc.GET(GLEntry."G/L Account No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:883` — `ERROR(Text009,GLEntry.TABLECAPTION,GLAcc.TABLECAPTION);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:903` — `ReversalEntry.INSERT;`

---

### Table 179.InsertFromMaintenanceLedgEntry

- Depth: 4
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries → Table 179.InsertReversalEntry → Table 179.InsertFromMaintenanceLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5600 | READ | 1 |
| Table 5625 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:816` — `FA.GET(MaintenanceLedgEntry."FA No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:834` — `ReversalEntry.INSERT;`

---

### Table 179.InsertFromVATEntry

- Depth: 4
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries → Table 179.InsertReversalEntry → Table 179.InsertFromVATEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 254 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:840` — `TempRevertTransactionNo.FINDSET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:841-843` — `REPEAT
        IF RevType = RevType::Transaction THEN
          VATEntry.SETRANGE("Transaction No.",TempRevertTransactionNo.Number);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:861` — `ReversalEntry.INSERT;`

---

### Table 179.InsertFromVendLedgEntry

- Depth: 4
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries → Table 179.InsertReversalEntry → Table 179.InsertFromVendLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 1 |
| Table 25 | READ | 3 |
| Table 380 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:683` — `DtldVendLedgEntry.SETCURRENTKEY("Transaction No.","Vendor No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:684-685` — `DtldVendLedgEntry.SETFILTER(
        "Entry Type",'<>%1',DtldVendLedgEntry."Entry Type"::"Initial Entry");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:694` — `Vend.GET(VendLedgEntry."Vendor No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:703-704` — `VendLedgEntry.CALCFIELDS(Amount,"Debit Amount","Credit Amount",
            "Amount (LCY)","Debit Amount (LCY)","Credit Amount (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:717` — `ReversalEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:719` — `DtldVendLedgEntry.SETRANGE("Transaction No.",VendLedgEntry."Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:720` — `DtldVendLedgEntry.SETRANGE("Vendor No.",VendLedgEntry."Vendor No.");`
- **error** — IF (NOT DtldVendLedgEntry.ISEMPTY) THEN → IF (RevType = RevType::Register) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:723` — `ERROR(Text012,Number);`

---

### Table 179.SetReverseFilter

- Depth: 4
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries → Table 179.InsertReversalEntry → Table 179.SetReverseFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 24

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 17 | READ | 3 |
| Table 21 | READ | 3 |
| Table 25 | READ | 3 |
| Table 254 | READ | 3 |
| Table 271 | READ | 3 |
| Table 45 | READ | 1 |
| Table 5601 | READ | 4 |
| Table 5625 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:424` — `GLEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:425` — `CustLedgEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:426` — `VendLedgEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:427` — `BankAccLedgEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:428` — `FALedgEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:429` — `MaintenanceLedgEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:430` — `VATEntry.SETCURRENTKEY("Transaction No.");`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:431` — `GLEntry.SETRANGE("Transaction No.",Number);`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:432` — `CustLedgEntry.SETRANGE("Transaction No.",Number);`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:433` — `VendLedgEntry.SETRANGE("Transaction No.",Number);`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:434` — `BankAccLedgEntry.SETRANGE("Transaction No.",Number);`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:435` — `FALedgEntry.SETRANGE("Transaction No.",Number);`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:436` — `MaintenanceLedgEntry.SETRANGE("Transaction No.",Number);`
- **record_filter** — IF (RevType = RevType::Transaction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:437` — `VATEntry.SETRANGE("Transaction No.",Number);`
- **record_lookup** — IF (RevType = RevType::Transaction) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:439` — `GLReg.GET(Number);`
- **record_filter** — IF (RevType = RevType::Transaction) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:440` — `GLEntry.SETRANGE("Entry No.",GLReg."From Entry No.",GLReg."To Entry No.");`
- **record_filter** — IF (RevType = RevType::Transaction) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:441` — `CustLedgEntry.SETRANGE("Entry No.",GLReg."From Entry No.",GLReg."To Entry No.");`
- **record_filter** — IF (RevType = RevType::Transaction) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:442` — `VendLedgEntry.SETRANGE("Entry No.",GLReg."From Entry No.",GLReg."To Entry No.");`
- **record_filter** — IF (RevType = RevType::Transaction) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:443` — `BankAccLedgEntry.SETRANGE("Entry No.",GLReg."From Entry No.",GLReg."To Entry No.");`
- **record_filter** — IF (RevType = RevType::Transaction) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:444` — `FALedgEntry.SETCURRENTKEY("G/L Entry No.");`
- **record_filter** — IF (RevType = RevType::Transaction) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:445` — `FALedgEntry.SETRANGE("G/L Entry No.",GLReg."From Entry No.",GLReg."To Entry No.");`
- **record_filter** — IF (RevType = RevType::Transaction) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:446` — `MaintenanceLedgEntry.SETCURRENTKEY("G/L Entry No.");`
- **record_filter** — IF (RevType = RevType::Transaction) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:447` — `MaintenanceLedgEntry.SETRANGE("G/L Entry No.",GLReg."From Entry No.",GLReg."To Entry No.");`
- **record_filter** — IF (RevType = RevType::Transaction) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table179.txt:448` — `VATEntry.SETRANGE("Entry No.",GLReg."From VAT Entry No.",GLReg."To VAT Entry No.");`

---

### Table 179.InsertCustTempRevertTransNo

- Depth: 5
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries → Table 179.InsertReversalEntry → Table 179.InsertFromCustLedgEntry → Table 179.InsertCustTempRevertTransNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 379 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:912` — `DtldCustLedgEntry.SETCURRENTKEY("Cust. Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:913` — `DtldCustLedgEntry.SETRANGE("Cust. Ledger Entry No.",CustLedgEntryNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:914` — `DtldCustLedgEntry.SETRANGE(Unapplied,TRUE);`

---

### Table 179.InsertVendTempRevertTransNo

- Depth: 5
- Call path: Page 29 → Table 179.ReverseTransaction → Table 179.ReverseEntries → Table 179.InsertReversalEntry → Table 179.InsertFromVendLedgEntry → Table 179.InsertVendTempRevertTransNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 380 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:927` — `DtldVendLedgEntry.SETCURRENTKEY("Vendor Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:928` — `DtldVendLedgEntry.SETRANGE("Vendor Ledger Entry No.",VendLedgEntryNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table179.txt:929` — `DtldVendLedgEntry.SETRANGE(Unapplied,TRUE);`

---

## 4. Condition-to-data lineage

### Codeunit 227.ApplyVendEntryFormEntry

IF condition: NOT ApplyingVendLedgEntry.Open
- Source: Codeunit227.txt:336
- Table field references:
  - ApplyingVendLedgEntry -> Table 25 (Vendor Ledger Entry).Open [Field 36, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApplyingVendLedgEntry.Open
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendEntryApplID = ''
- Source: Codeunit227.txt:340
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApplyingVendLedgEntry.Open) = True
    - VendEntryApplID := USERID (source line 339)
      - Upstream USERID has no tracked assignment on this path
  - Incoming path 2: IF (NOT ApplyingVendLedgEntry.Open) = False
    - VendEntryApplID := USERID (source line 339)
      - Upstream USERID has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyingVendLedgEntry."Remaining Amount" = 0
- Source: Codeunit227.txt:342
- Table field references:
  - ApplyingVendLedgEntry -> Table 25 (Vendor Ledger Entry).Remaining Amount [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApplyingVendLedgEntry.Open) = True -> IF (VendEntryApplID = '') = True
    - Unresolved incoming values: ApplyingVendLedgEntry."Remaining Amount"
  - Incoming path 2: IF (NOT ApplyingVendLedgEntry.Open) = False -> IF (VendEntryApplID = '') = True
    - Unresolved incoming values: ApplyingVendLedgEntry."Remaining Amount"
  - Incoming path 3: IF (NOT ApplyingVendLedgEntry.Open) = True -> IF (VendEntryApplID = '') = False
    - Unresolved incoming values: ApplyingVendLedgEntry."Remaining Amount"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyingVendLedgEntry."Applies-to ID" = ''
- Source: Codeunit227.txt:346
- Table field references:
  - ApplyingVendLedgEntry -> Table 25 (Vendor Ledger Entry).Applies-to ID [Field 47, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApplyingVendLedgEntry.Open) = True -> IF (VendEntryApplID = '') = True -> IF (ApplyingVendLedgEntry."Remaining Amount" = 0) = True
    - Unresolved incoming values: ApplyingVendLedgEntry."Applies-to ID"
  - Incoming path 2: IF (NOT ApplyingVendLedgEntry.Open) = False -> IF (VendEntryApplID = '') = True -> IF (ApplyingVendLedgEntry."Remaining Amount" = 0) = True
    - Unresolved incoming values: ApplyingVendLedgEntry."Applies-to ID"
  - Incoming path 3: IF (NOT ApplyingVendLedgEntry.Open) = True -> IF (VendEntryApplID = '') = False -> IF (ApplyingVendLedgEntry."Remaining Amount" = 0) = True
    - Unresolved incoming values: ApplyingVendLedgEntry."Applies-to ID"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.FINDFIRST
- Source: Codeunit227.txt:355
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApplyingVendLedgEntry.Open) = True -> IF (VendEntryApplID = '') = True -> IF (ApplyingVendLedgEntry."Remaining Amount" = 0) = True -> IF (ApplyingVendLedgEntry."Applies-to ID" = '') = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 2: IF (NOT ApplyingVendLedgEntry.Open) = False -> IF (VendEntryApplID = '') = True -> IF (ApplyingVendLedgEntry."Remaining Amount" = 0) = True -> IF (ApplyingVendLedgEntry."Applies-to ID" = '') = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 3: IF (NOT ApplyingVendLedgEntry.Open) = True -> IF (VendEntryApplID = '') = False -> IF (ApplyingVendLedgEntry."Remaining Amount" = 0) = True -> IF (ApplyingVendLedgEntry."Applies-to ID" = '') = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyingVendLedgEntry."Applies-to ID" <> VendEntryApplID
- Source: Codeunit227.txt:359
- Table field references:
  - ApplyingVendLedgEntry -> Table 25 (Vendor Ledger Entry).Applies-to ID [Field 47, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApplyingVendLedgEntry.Open) = True -> IF (VendEntryApplID = '') = True -> IF (ApplyingVendLedgEntry."Remaining Amount" = 0) = True -> IF (ApplyingVendLedgEntry."Applies-to ID" = '') = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: ApplyingVendLedgEntry."Applies-to ID", VendEntryApplID
  - Incoming path 2: IF (NOT ApplyingVendLedgEntry.Open) = False -> IF (VendEntryApplID = '') = True -> IF (ApplyingVendLedgEntry."Remaining Amount" = 0) = True -> IF (ApplyingVendLedgEntry."Applies-to ID" = '') = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: ApplyingVendLedgEntry."Applies-to ID", VendEntryApplID
  - Incoming path 3: IF (NOT ApplyingVendLedgEntry.Open) = True -> IF (VendEntryApplID = '') = False -> IF (ApplyingVendLedgEntry."Remaining Amount" = 0) = True -> IF (ApplyingVendLedgEntry."Applies-to ID" = '') = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: ApplyingVendLedgEntry."Applies-to ID", VendEntryApplID
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 227.UnApplyVendLedgEntry

IF condition: ApplicationEntryNo = 0
- Source: Codeunit227.txt:196
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ApplicationEntryNo := FindLastApplEntry(VendLedgEntryNo) (source line 195)
      - Upstream VendLedgEntryNo has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 130.HyperlinkToDocument

IF condition: NOT FINDFIRST
- Source: Table130.txt:464
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetURL = ''
- Source: Table130.txt:468
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
    - Unresolved incoming values: GetURL
  - Incoming path 2: IF (NOT FINDFIRST) = False
    - Unresolved incoming values: GetURL
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 227.CheckReversal

IF condition: VendLedgEntry.Reversed
- Source: Codeunit227.txt:326
- Table field references:
  - VendLedgEntry -> Table 25 (Vendor Ledger Entry).Reversed [Field 87, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VendLedgEntry.Reversed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 227.FindLastApplEntry

IF condition: FIND('-')
- Source: Codeunit227.txt:146
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.Caption

IF condition: "Entry Type" = "Entry Type"::"G/L Account"
- Source: Table179.txt:513
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLEntry.GET("Entry No.")
- Source: Table179.txt:514
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::"G/L Account") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(GLEntry."G/L Account No.")
- Source: Table179.txt:515
- Table field references:
  - GLEntry -> Table 17 (G/L Entry).G/L Account No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True
    - Unresolved incoming values: GLEntry."G/L Account No."
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = False
    - Unresolved incoming values: GLEntry."G/L Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Customer
- Source: Table179.txt:518
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = False -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = False
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.GET("Entry No.")
- Source: Table179.txt:519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = False -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = False -> IF ("Entry Type" = "Entry Type"::Customer) = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(CustLedgEntry."Customer No.")
- Source: Table179.txt:520
- Table field references:
  - CustLedgEntry -> Table 21 (Cust. Ledger Entry).Customer No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True
    - Unresolved incoming values: CustLedgEntry."Customer No."
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = False -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True
    - Unresolved incoming values: CustLedgEntry."Customer No."
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = False -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True
    - Unresolved incoming values: CustLedgEntry."Customer No."
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Vendor
- Source: Table179.txt:523
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = False -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = False -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True
  - 22 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.GET("Entry No.")
- Source: Table179.txt:524
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True
  - Incoming path 2: IF (GLEntry.GET("Entry No.")) = False -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True
  - Incoming path 3: IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = False -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True
  - 22 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(VendLedgEntry."Vendor No.")
- Source: Table179.txt:525
- Table field references:
  - VendLedgEntry -> Table 25 (Vendor Ledger Entry).Vendor No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True
    - Unresolved incoming values: VendLedgEntry."Vendor No."
  - Incoming path 2: IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True
    - Unresolved incoming values: VendLedgEntry."Vendor No."
  - Incoming path 3: IF (GLAcc.GET(GLEntry."G/L Account No.")) = False -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True
    - Unresolved incoming values: VendLedgEntry."Vendor No."
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::"Bank Account"
- Source: Table179.txt:528
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True -> IF (Vend.GET(VendLedgEntry."Vendor No.")) = True
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True -> IF (Vend.GET(VendLedgEntry."Vendor No.")) = True
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True -> IF (Vend.GET(VendLedgEntry."Vendor No.")) = True
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAccLedgEntry.GET("Entry No.")
- Source: Table179.txt:529
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True -> IF (Vend.GET(VendLedgEntry."Vendor No.")) = True -> IF ("Entry Type" = "Entry Type"::"Bank Account") = True
  - Incoming path 2: IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True -> IF (Vend.GET(VendLedgEntry."Vendor No.")) = True -> IF ("Entry Type" = "Entry Type"::"Bank Account") = True
  - Incoming path 3: IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True -> IF (Vend.GET(VendLedgEntry."Vendor No.")) = True -> IF ("Entry Type" = "Entry Type"::"Bank Account") = True
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc.GET(BankAccLedgEntry."Bank Account No.")
- Source: Table179.txt:530
- Table field references:
  - BankAccLedgEntry -> Table 271 (Bank Account Ledger Entry).Bank Account No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> CASE 
    - Unresolved incoming values: BankAccLedgEntry."Bank Account No."
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> CASE 
    - Unresolved incoming values: BankAccLedgEntry."Bank Account No."
  - Incoming path 3: CASE 
    - Unresolved incoming values: BankAccLedgEntry."Bank Account No."
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::"Fixed Asset"
- Source: Table179.txt:533
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE 
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FALedgEntry.GET("Entry No.")
- Source: Table179.txt:534
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Entry Type" = "Entry Type"::"Fixed Asset") = True
  - Incoming path 2: CASE  -> CASE  -> IF ("Entry Type" = "Entry Type"::"Fixed Asset") = True
  - Incoming path 3: CASE  -> IF ("Entry Type" = "Entry Type"::"Fixed Asset") = True
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FA.GET(FALedgEntry."FA No.")
- Source: Table179.txt:535
- Table field references:
  - FALedgEntry -> Table 5601 (FA Ledger Entry).FA No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FALedgEntry."FA No."
  - Incoming path 2: CASE 
    - Unresolved incoming values: FALedgEntry."FA No."
  - Incoming path 3: CASE 
    - Unresolved incoming values: FALedgEntry."FA No."
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Maintenance
- Source: Table179.txt:538
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FA.GET(FALedgEntry."FA No.")) = True -> CASE  -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MaintenanceLedgEntry.GET("Entry No.")
- Source: Table179.txt:539
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FA.GET(FALedgEntry."FA No.")) = True -> CASE  -> CASE  -> IF ("Entry Type" = "Entry Type"::Maintenance) = True
  - Incoming path 2: CASE  -> IF ("Entry Type" = "Entry Type"::Maintenance) = True
  - Incoming path 3: CASE  -> IF ("Entry Type" = "Entry Type"::Maintenance) = True
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FA.GET(MaintenanceLedgEntry."FA No.")
- Source: Table179.txt:540
- Table field references:
  - MaintenanceLedgEntry -> Table 5625 (Maintenance Ledger Entry).FA No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MaintenanceLedgEntry."FA No."
  - Incoming path 2: CASE  -> IF ("Entry Type" = "Entry Type"::Maintenance) = True -> IF (MaintenanceLedgEntry.GET("Entry No.")) = True -> CASE 
    - Unresolved incoming values: MaintenanceLedgEntry."FA No."
  - Incoming path 3: CASE 
    - Unresolved incoming values: MaintenanceLedgEntry."FA No."
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::VAT
- Source: Table179.txt:543
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.ReverseEntries

IF condition: NOT HideDialog
- Source: Table179.txt:159
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.InsertReversalEntry

IF condition: ReversalEntry.FIND('-')
- Source: Table179.txt:188
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.InsertFromBankAccLedgEntry

IF condition: BankAccLedgEntry.FINDSET
- Source: Table179.txt:733
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BankAccLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RevType = RevType::Register
- Source: Table179.txt:736
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BankAccLedgEntry.FINDSET) = True
    - Unresolved incoming values: RevType
  - Incoming path 2: IF (BankAccLedgEntry.FINDSET) = False
    - Unresolved incoming values: RevType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.InsertFromCustLedgEntry

IF condition: CustLedgEntry.FINDSET
- Source: Table179.txt:635
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CustLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RevType = RevType::Register
- Source: Table179.txt:638
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CustLedgEntry.FINDSET) = True
    - Unresolved incoming values: RevType
  - Incoming path 2: IF (CustLedgEntry.FINDSET) = False
    - Unresolved incoming values: RevType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DtldCustLedgEntry.ISEMPTY
- Source: Table179.txt:670
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CustLedgEntry.FINDSET) = True -> IF (RevType = RevType::Register) = True
    - Unresolved incoming values: DtldCustLedgEntry.ISEMPTY
  - Incoming path 2: IF (CustLedgEntry.FINDSET) = False -> IF (RevType = RevType::Register) = True
    - Unresolved incoming values: DtldCustLedgEntry.ISEMPTY
  - Incoming path 3: IF (CustLedgEntry.FINDSET) = True -> IF (RevType = RevType::Register) = False
    - Unresolved incoming values: DtldCustLedgEntry.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RevType = RevType::Register
- Source: Table179.txt:671
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CustLedgEntry.FINDSET) = True -> IF (RevType = RevType::Register) = True -> IF (NOT DtldCustLedgEntry.ISEMPTY) = True
    - Unresolved incoming values: RevType
  - Incoming path 2: IF (CustLedgEntry.FINDSET) = False -> IF (RevType = RevType::Register) = True -> IF (NOT DtldCustLedgEntry.ISEMPTY) = True
    - Unresolved incoming values: RevType
  - Incoming path 3: IF (CustLedgEntry.FINDSET) = True -> IF (RevType = RevType::Register) = False -> IF (NOT DtldCustLedgEntry.ISEMPTY) = True
    - Unresolved incoming values: RevType
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.InsertFromFALedgEntry

IF condition: FALedgEntry.FINDSET
- Source: Table179.txt:770
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FALedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RevType = RevType::Register
- Source: Table179.txt:773
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FALedgEntry.FINDSET) = True
    - Unresolved incoming values: RevType
  - Incoming path 2: IF (FALedgEntry.FINDSET) = False
    - Unresolved incoming values: RevType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FALedgEntry."FA Posting Type" <> FALedgEntry."FA Posting Type"::"Salvage Value"
- Source: Table179.txt:796
- Table field references:
  - FALedgEntry -> Table 5601 (FA Ledger Entry).FA Posting Type [Field 13, Option]
- Option member: FA Posting Type::Salvage Value - resolved; allowed values: Acquisition Cost, Depreciation, Write-Down, Appreciation, Custom 1, Custom 2, Proceeds on Disposal, Salvage Value, Gain/Loss, Book Value on Disposal
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FALedgEntry.FINDSET) = True -> IF (RevType = RevType::Register) = True
    - Unresolved incoming values: FALedgEntry."FA Posting Type"
  - Incoming path 2: IF (FALedgEntry.FINDSET) = False -> IF (RevType = RevType::Register) = True
    - Unresolved incoming values: FALedgEntry."FA Posting Type"
  - Incoming path 3: IF (FALedgEntry.FINDSET) = True -> IF (RevType = RevType::Register) = False
    - Unresolved incoming values: FALedgEntry."FA Posting Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.InsertFromGLEntry

IF condition: GLEntry.FINDSET
- Source: Table179.txt:874
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RevType = RevType::Register
- Source: Table179.txt:877
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLEntry.FINDSET) = True
    - Unresolved incoming values: RevType
  - Incoming path 2: IF (GLEntry.FINDSET) = False
    - Unresolved incoming values: RevType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLAcc.GET(GLEntry."G/L Account No.")
- Source: Table179.txt:882
- Table field references:
  - GLEntry -> Table 17 (G/L Entry).G/L Account No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLEntry.FINDSET) = True -> IF (RevType = RevType::Register) = True
    - Unresolved incoming values: GLEntry."G/L Account No."
  - Incoming path 2: IF (GLEntry.FINDSET) = False -> IF (RevType = RevType::Register) = True
    - Unresolved incoming values: GLEntry."G/L Account No."
  - Incoming path 3: IF (GLEntry.FINDSET) = True -> IF (RevType = RevType::Register) = False
    - Unresolved incoming values: GLEntry."G/L Account No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.InsertFromMaintenanceLedgEntry

IF condition: MaintenanceLedgEntry.FINDSET
- Source: Table179.txt:808
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MaintenanceLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RevType = RevType::Register
- Source: Table179.txt:811
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MaintenanceLedgEntry.FINDSET) = True
    - Unresolved incoming values: RevType
  - Incoming path 2: IF (MaintenanceLedgEntry.FINDSET) = False
    - Unresolved incoming values: RevType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.InsertFromVATEntry

IF condition: VATEntry.FINDSET
- Source: Table179.txt:844
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VATEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RevType = RevType::Register
- Source: Table179.txt:847
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATEntry.FINDSET) = True
    - Unresolved incoming values: RevType
  - Incoming path 2: IF (VATEntry.FINDSET) = False
    - Unresolved incoming values: RevType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.InsertFromVendLedgEntry

IF condition: VendLedgEntry.FINDSET
- Source: Table179.txt:686
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VendLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RevType = RevType::Register
- Source: Table179.txt:689
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VendLedgEntry.FINDSET) = True
    - Unresolved incoming values: RevType
  - Incoming path 2: IF (VendLedgEntry.FINDSET) = False
    - Unresolved incoming values: RevType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DtldVendLedgEntry.ISEMPTY
- Source: Table179.txt:721
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VendLedgEntry.FINDSET) = True -> IF (RevType = RevType::Register) = True
    - Unresolved incoming values: DtldVendLedgEntry.ISEMPTY
  - Incoming path 2: IF (VendLedgEntry.FINDSET) = False -> IF (RevType = RevType::Register) = True
    - Unresolved incoming values: DtldVendLedgEntry.ISEMPTY
  - Incoming path 3: IF (VendLedgEntry.FINDSET) = True -> IF (RevType = RevType::Register) = False
    - Unresolved incoming values: DtldVendLedgEntry.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RevType = RevType::Register
- Source: Table179.txt:722
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VendLedgEntry.FINDSET) = True -> IF (RevType = RevType::Register) = True -> IF (NOT DtldVendLedgEntry.ISEMPTY) = True
    - Unresolved incoming values: RevType
  - Incoming path 2: IF (VendLedgEntry.FINDSET) = False -> IF (RevType = RevType::Register) = True -> IF (NOT DtldVendLedgEntry.ISEMPTY) = True
    - Unresolved incoming values: RevType
  - Incoming path 3: IF (VendLedgEntry.FINDSET) = True -> IF (RevType = RevType::Register) = False -> IF (NOT DtldVendLedgEntry.ISEMPTY) = True
    - Unresolved incoming values: RevType
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.SetReverseFilter

IF condition: RevType = RevType::Transaction
- Source: Table179.txt:423
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RevType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.InsertCustTempRevertTransNo

IF condition: DtldCustLedgEntry.FINDSET
- Source: Table179.txt:915
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCustLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempRevertTransactionNo.INSERT
- Source: Table179.txt:918
- Table field references:
  - TempRevertTransactionNo.INSERT: unresolved (table_metadata_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DtldCustLedgEntry.FINDSET) = True
    - Unresolved incoming values: TempRevertTransactionNo.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.InsertVendTempRevertTransNo

IF condition: DtldVendLedgEntry.FINDSET
- Source: Table179.txt:930
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldVendLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempRevertTransactionNo.INSERT
- Source: Table179.txt:933
- Table field references:
  - TempRevertTransactionNo.INSERT: unresolved (table_metadata_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DtldVendLedgEntry.FINDSET) = True
    - Unresolved incoming values: TempRevertTransactionNo.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 36 — Sales Header | INSERT | 1 | 0 |
| Table 38 — Purchase Header | INSERT | 1 | 0 |
| Table 81 — Gen. Journal Line | INSERT | 1 | 0 |
| Table 130 — Incoming Document | MODIFY | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 1 | 0 |
| Table 38 — Purchase Header | MODIFY | 1 | 0 |
| Table 1004 — Job WIP Entry | READ | 3 | 0 |
| Table 1005 — Job WIP G/L Entry | READ | 4 | 0 |
| Table 110 — Sales Shipment Header | READ | 8 | 0 |
| Table 1104 — Cost Entry | READ | 4 | 0 |
| Table 112 — Sales Invoice Header | READ | 8 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 8 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 4 | 0 |
| Table 122 — Purch. Inv. Header | READ | 4 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 4 | 0 |
| Table 130 — Incoming Document | READ | 4 | 0 |
| Table 1305 — Mini Pages Mapping | READ | 1 | 0 |
| Table 132 — Incoming Document Approver | READ | 1 | 0 |
| Table 15 — G/L Account | READ | 3 | 0 |
| Table 169 — Job Ledger Entry | READ | 4 | 0 |
| Table 17 — G/L Entry | READ | 14 | 0 |
| Table 179 — Reversal Entry | READ | 2 | 0 |
| Table 18 — Customer | READ | 4 | 0 |
| Table 2000000068 — Record Link | READ | 4 | 0 |
| Table 203 — Res. Ledger Entry | READ | 4 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 14 | 0 |
| Table 23 — Vendor | READ | 6 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 59 | 0 |
| Table 254 — VAT Entry | READ | 12 | 0 |
| Table 270 — Bank Account | READ | 3 | 0 |
| Table 271 — Bank Account Ledger Entry | READ | 12 | 0 |
| Table 272 — Check Ledger Entry | READ | 7 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | READ | 4 | 0 |
| Table 297 — Issued Reminder Header | READ | 4 | 0 |
| Table 300 — Reminder/Fin. Charge Entry | READ | 4 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | READ | 4 | 0 |
| Table 32 — Item Ledger Entry | READ | 4 | 0 |
| Table 36 — Sales Header | READ | 11 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 23 | 0 |
| Table 38 — Purchase Header | READ | 6 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | READ | 47 | 0 |
| Table 4 — Currency | READ | 2 | 0 |
| Table 45 — G/L Register | READ | 4 | 0 |
| Table 5405 — Production Order | READ | 3 | 0 |
| Table 5600 — Fixed Asset | READ | 6 | 0 |
| Table 5601 — FA Ledger Entry | READ | 13 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5625 — Maintenance Ledger Entry | READ | 13 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | READ | 4 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 3 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 3 | 0 |
| Table 5802 — Value Entry | READ | 4 | 0 |
| Table 5832 — Capacity Ledger Entry | READ | 4 | 0 |
| Table 5900 — Service Header | READ | 4 | 0 |
| Table 5907 — Service Ledger Entry | READ | 5 | 0 |
| Table 5908 — Warranty Ledger Entry | READ | 5 | 0 |
| Table 5990 — Service Shipment Header | READ | 7 | 0 |
| Table 5992 — Service Invoice Header | READ | 7 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 7 | 0 |
| Table 6650 — Return Shipment Header | READ | 4 | 0 |
| Table 6660 — Return Receipt Header | READ | 8 | 0 |
| Table 7312 — Warehouse Entry | READ | 4 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 5 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 5 | 0 |
| Table 81 — Gen. Journal Line | READ | 8 | 0 |
| Table 91 — User Setup | READ | 1 | 0 |
| Table 910 — Posted Assembly Header | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 4 | 0 |
| Table 1004 — Job WIP Entry | REF | 2 | 0 |
| Table 1005 — Job WIP G/L Entry | REF | 2 | 0 |
| Table 110 — Sales Shipment Header | REF | 5 | 0 |
| Table 1104 — Cost Entry | REF | 2 | 0 |
| Table 112 — Sales Invoice Header | REF | 5 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 5 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 4 | 0 |
| Table 122 — Purch. Inv. Header | REF | 4 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 4 | 0 |
| Table 130 — Incoming Document | REF | 2 | 0 |
| Table 169 — Job Ledger Entry | REF | 2 | 0 |
| Table 17 — G/L Entry | REF | 2 | 0 |
| Table 203 — Res. Ledger Entry | REF | 2 | 0 |
| Table 21 — Cust. Ledger Entry | REF | 4 | 0 |
| Table 25 — Vendor Ledger Entry | REF | 4 | 0 |
| Table 254 — VAT Entry | REF | 2 | 0 |
| Table 271 — Bank Account Ledger Entry | REF | 2 | 0 |
| Table 272 — Check Ledger Entry | REF | 2 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | REF | 2 | 0 |
| Table 297 — Issued Reminder Header | REF | 4 | 0 |
| Table 300 — Reminder/Fin. Charge Entry | REF | 2 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | REF | 4 | 0 |
| Table 32 — Item Ledger Entry | REF | 2 | 0 |
| Table 36 — Sales Header | REF | 3 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | REF | 3 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | REF | 3 | 0 |
| Table 5405 — Production Order | REF | 2 | 0 |
| Table 5601 — FA Ledger Entry | REF | 2 | 0 |
| Table 5625 — Maintenance Ledger Entry | REF | 2 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | REF | 2 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 3 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 3 | 0 |
| Table 5802 — Value Entry | REF | 2 | 0 |
| Table 5832 — Capacity Ledger Entry | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 3 | 0 |
| Table 5907 — Service Ledger Entry | REF | 3 | 0 |
| Table 5908 — Warranty Ledger Entry | REF | 3 | 0 |
| Table 5990 — Service Shipment Header | REF | 5 | 0 |
| Table 5992 — Service Invoice Header | REF | 5 | 0 |
| Table 5994 — Service Cr.Memo Header | REF | 5 | 0 |
| Table 6650 — Return Shipment Header | REF | 4 | 0 |
| Table 6660 — Return Receipt Header | REF | 5 | 0 |
| Table 7312 — Warehouse Entry | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 3 | 0 |
| Table 7323 — Posted Whse. Shipment Line | REF | 3 | 0 |
| Table 910 — Posted Assembly Header | REF | 2 | 0 |
| Table 15 — G/L Account | RELATION | 1 | 0 |
| Table 17 — G/L Entry | RELATION | 1 | 0 |
| Table 18 — Customer | RELATION | 5 | 0 |
| Table 2000000120 — User | RELATION | 3 | 0 |
| Table 21 — Cust. Ledger Entry | RELATION | 1 | 0 |
| Table 23 — Vendor | RELATION | 5 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 25 — Vendor Ledger Entry | RELATION | 1 | 0 |
| Table 254 — VAT Entry | RELATION | 1 | 0 |
| Table 270 — Bank Account | RELATION | 2 | 0 |
| Table 271 — Bank Account Ledger Entry | RELATION | 1 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 45 — G/L Register | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 2 | 0 |
| Table 5601 — FA Ledger Entry | RELATION | 1 | 0 |
| Table 5625 — Maintenance Ledger Entry | RELATION | 1 | 0 |
| Table 5626 — Maintenance | RELATION | 1 | 0 |
| Table 179 — Reversal Entry | SOURCE | 1 | 0 |
| Table 25 — Vendor Ledger Entry | SOURCE | 2 | 0 |
| Table 265 — Document Entry | SOURCE | 1 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | SOURCE | 1 | 0 |
| Table 80 — Gen. Journal Template | VALIDATE | 1 | 0 |
| Table 1004 — Job WIP Entry | VAR | 1 | 0 |
| Table 1005 — Job WIP G/L Entry | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 1104 — Cost Entry | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 1 | 0 |
| Table 130 — Incoming Document | VAR | 2 | 0 |
| Table 1305 — Mini Pages Mapping | VAR | 1 | 0 |
| Table 131 — Incoming Documents Setup | VAR | 1 | 0 |
| Table 132 — Incoming Document Approver | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 4 | 0 |
| Table 169 — Job Ledger Entry | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 6 | 0 |
| Table 179 — Reversal Entry | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 5 | 0 |
| Table 2000000068 — Record Link | VAR | 1 | 0 |
| Table 203 — Res. Ledger Entry | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 6 | 0 |
| Table 23 — Vendor | VAR | 7 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 23 | 0 |
| Table 254 — VAT Entry | VAR | 5 | 0 |
| Table 270 — Bank Account | VAR | 3 | 0 |
| Table 271 — Bank Account Ledger Entry | VAR | 5 | 0 |
| Table 272 — Check Ledger Entry | VAR | 2 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | VAR | 1 | 0 |
| Table 297 — Issued Reminder Header | VAR | 1 | 0 |
| Table 300 — Reminder/Fin. Charge Entry | VAR | 1 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 0 |
| Table 36 — Sales Header | VAR | 9 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 5 | 0 |
| Table 38 — Purchase Header | VAR | 6 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 16 | 0 |
| Table 39 — Purchase Line | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 45 — G/L Register | VAR | 3 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 5 | 0 |
| Table 5601 — FA Ledger Entry | VAR | 5 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 2 | 0 |
| Table 5617 — FA Register | VAR | 1 | 0 |
| Table 5625 — Maintenance Ledger Entry | VAR | 5 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 4 | 0 |
| Table 5907 — Service Ledger Entry | VAR | 1 | 0 |
| Table 5908 — Warranty Ledger Entry | VAR | 1 | 0 |
| Table 5990 — Service Shipment Header | VAR | 1 | 0 |
| Table 5992 — Service Invoice Header | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7312 — Warehouse Entry | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 9 | 0 |
| Table 87 — Date Compr. Register | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 130 — Incoming Document | WRITE | 1 | 0 |
| Table 36 — Sales Header | WRITE | 2 | 0 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 81 — Gen. Journal Line | WRITE | 1 | 0 |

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

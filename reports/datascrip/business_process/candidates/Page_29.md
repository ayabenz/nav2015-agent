# NAV Business Process: Page 29

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 29`
- Maximum call depth: `2`
- Procedures discovered: `15`
- CALL edges: `15`
- Procedures with condition analysis: `15`
- Table metadata loaded: `71`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 15 |
| Call edges | 15 |
| Tables referenced | 73 |
| Unresolved call targets | 0 |
| Table usage READ | 436 |
| Table usage REF | 139 |
| Table usage RELATION | 30 |
| Table usage SOURCE | 3 |
| Table usage VAR | 185 |
| Table usage WRITE | 6 |
| Source effect commit | 1 |
| Source effect error | 6 |
| Source effect exit | 10 |
| Source effect message | 1 |
| Source effect object_run | 2 |
| Source effect record_calculation | 1 |
| Source effect record_filter | 4 |
| Source effect record_lookup | 2 |
| Source effect record_write | 1 |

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
  - Evidence: `AllObjects.txt:337` — `ERROR(CannotApplyClosedEntriesErr);`
- **record_calculation** — IF (ApplyingVendLedgEntry."Remaining Amount" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:343` — `ApplyingVendLedgEntry.CALCFIELDS("Remaining Amount");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:349` — `CODEUNIT.RUN(CODEUNIT::"Vend. Entry-Edit",ApplyingVendLedgEntry);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:350` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:352` — `VendLedgEntry.SETCURRENTKEY("Vendor No.",Open,Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:353` — `VendLedgEntry.SETRANGE("Vendor No.",ApplyingVendLedgEntry."Vendor No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:354` — `VendLedgEntry.SETRANGE(Open,TRUE);`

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
  - Evidence: `AllObjects.txt:197` — `ERROR(NoApplicationEntryErr,VendLedgEntryNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198` — `DtldVendLedgEntry.GET(ApplicationEntryNo);`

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
  - Evidence: `AllObjects.txt:465` — `MESSAGE(NoDocumentMsg);`
- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:466` — `EXIT;`
- **error** — IF (GetURL = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:469` — `ERROR(NoURLErr);`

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
  - Evidence: `AllObjects.txt:587` — `ERROR(Text011,Caption,EntryNo);`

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
  - Evidence: `AllObjects.txt:582` — `ERROR(Text004);`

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
  - Evidence: `AllObjects.txt:325` — `VendLedgEntry.GET(VendLedgEntryNo);`
- **error** — IF (VendLedgEntry.Reversed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:327` — `ERROR(CannotUnapplyInReversalErr,VendLedgEntryNo);`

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
  - Evidence: `AllObjects.txt:152` — `EXIT(ApplicationEntryNo);`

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
  - Evidence: `AllObjects.txt:126` — `EXIT(URL1 + URL2 + URL3 + URL4);`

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
  - Evidence: `AllObjects.txt:516` — `EXIT(STRSUBSTNO('%1 %2 %3',GLAcc.TABLECAPTION,GLAcc."No.",GLAcc.Name));`
- **exit** — IF ("Entry Type" = "Entry Type"::Customer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:521` — `EXIT(STRSUBSTNO('%1 %2 %3',Cust.TABLECAPTION,Cust."No.",Cust.Name));`
- **exit** — IF ("Entry Type" = "Entry Type"::Vendor) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:526` — `EXIT(STRSUBSTNO('%1 %2 %3',Vend.TABLECAPTION,Vend."No.",Vend.Name));`
- **exit** — IF ("Entry Type" = "Entry Type"::"Bank Account") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:531` — `EXIT(STRSUBSTNO('%1 %2 %3',BankAcc.TABLECAPTION,BankAcc."No.",BankAcc.Name));`
- **exit** — IF ("Entry Type" = "Entry Type"::"Fixed Asset") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:536` — `EXIT(STRSUBSTNO('%1 %2 %3',FA.TABLECAPTION,FA."No.",FA.Description));`
- **exit** — IF ("Entry Type" = "Entry Type"::Maintenance) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:541` — `EXIT(STRSUBSTNO('%1 %2 %3',FA.TABLECAPTION,FA."No.",FA.Description));`
- **exit** — IF ("Entry Type" = "Entry Type"::VAT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:544` — `EXIT(STRSUBSTNO('%1',VATEntry.TABLECAPTION));`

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
  - Evidence: `AllObjects.txt:158` — `ReversalEntry.SETCURRENTKEY("Document No.","Posting Date","Entry Type","Entry No.");`
- **object_run** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:160` — `PAGE.RUNMODAL(PAGE::"Reverse Entries",ReversalEntry)`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:165` — `ReversalEntry.DELETEALL;`

---

## 4. Condition-to-data lineage

### Codeunit 227.ApplyVendEntryFormEntry

IF condition: NOT ApplyingVendLedgEntry.Open
- Source: AllObjects.txt:336
- Table field references:
  - ApplyingVendLedgEntry -> Table 25 (Vendor Ledger Entry).Open [Field 36, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApplyingVendLedgEntry.Open
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendEntryApplID = ''
- Source: AllObjects.txt:340
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApplyingVendLedgEntry.Open) = True
    - VendEntryApplID := USERID (source line 339)
      - Upstream USERID has no tracked assignment on this path
  - Incoming path 2: IF (NOT ApplyingVendLedgEntry.Open) = False
    - VendEntryApplID := USERID (source line 339)
      - Upstream USERID has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyingVendLedgEntry."Remaining Amount" = 0
- Source: AllObjects.txt:342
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
- Source: AllObjects.txt:346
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
- Source: AllObjects.txt:355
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
- Source: AllObjects.txt:359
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
- Source: AllObjects.txt:196
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ApplicationEntryNo := FindLastApplEntry(VendLedgEntryNo) (source line 195)
      - Upstream VendLedgEntryNo has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 130.HyperlinkToDocument

IF condition: NOT FINDFIRST
- Source: AllObjects.txt:464
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetURL = ''
- Source: AllObjects.txt:468
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
    - Unresolved incoming values: GetURL
  - Incoming path 2: IF (NOT FINDFIRST) = False
    - Unresolved incoming values: GetURL
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 227.CheckReversal

IF condition: VendLedgEntry.Reversed
- Source: AllObjects.txt:326
- Table field references:
  - VendLedgEntry -> Table 25 (Vendor Ledger Entry).Reversed [Field 87, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VendLedgEntry.Reversed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 227.FindLastApplEntry

IF condition: FIND('-')
- Source: AllObjects.txt:146
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.Caption

IF condition: "Entry Type" = "Entry Type"::"G/L Account"
- Source: AllObjects.txt:513
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLEntry.GET("Entry No.")
- Source: AllObjects.txt:514
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::"G/L Account") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(GLEntry."G/L Account No.")
- Source: AllObjects.txt:515
- Table field references:
  - GLEntry -> Table 17 (G/L Entry).G/L Account No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True
    - Unresolved incoming values: GLEntry."G/L Account No."
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = False
    - Unresolved incoming values: GLEntry."G/L Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Customer
- Source: AllObjects.txt:518
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = False -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = False
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.GET("Entry No.")
- Source: AllObjects.txt:519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = False -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = False -> IF ("Entry Type" = "Entry Type"::Customer) = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(CustLedgEntry."Customer No.")
- Source: AllObjects.txt:520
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
- Source: AllObjects.txt:523
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = False -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::"G/L Account") = True -> IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = False -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True
  - 22 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.GET("Entry No.")
- Source: AllObjects.txt:524
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True
  - Incoming path 2: IF (GLEntry.GET("Entry No.")) = False -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = True -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True
  - Incoming path 3: IF (GLEntry.GET("Entry No.")) = True -> IF (GLAcc.GET(GLEntry."G/L Account No.")) = False -> IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True
  - 22 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(VendLedgEntry."Vendor No.")
- Source: AllObjects.txt:525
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
- Source: AllObjects.txt:528
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True -> IF (Vend.GET(VendLedgEntry."Vendor No.")) = True
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True -> IF (Vend.GET(VendLedgEntry."Vendor No.")) = True
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::Customer) = True -> IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True -> IF (Vend.GET(VendLedgEntry."Vendor No.")) = True
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAccLedgEntry.GET("Entry No.")
- Source: AllObjects.txt:529
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True -> IF (Vend.GET(VendLedgEntry."Vendor No.")) = True -> IF ("Entry Type" = "Entry Type"::"Bank Account") = True
  - Incoming path 2: IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True -> IF (Vend.GET(VendLedgEntry."Vendor No.")) = True -> IF ("Entry Type" = "Entry Type"::"Bank Account") = True
  - Incoming path 3: IF (CustLedgEntry.GET("Entry No.")) = True -> IF (Cust.GET(CustLedgEntry."Customer No.")) = True -> IF ("Entry Type" = "Entry Type"::Vendor) = True -> IF (VendLedgEntry.GET("Entry No.")) = True -> IF (Vend.GET(VendLedgEntry."Vendor No.")) = True -> IF ("Entry Type" = "Entry Type"::"Bank Account") = True
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc.GET(BankAccLedgEntry."Bank Account No.")
- Source: AllObjects.txt:530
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
- Source: AllObjects.txt:533
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE 
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FALedgEntry.GET("Entry No.")
- Source: AllObjects.txt:534
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Entry Type" = "Entry Type"::"Fixed Asset") = True
  - Incoming path 2: CASE  -> CASE  -> IF ("Entry Type" = "Entry Type"::"Fixed Asset") = True
  - Incoming path 3: CASE  -> IF ("Entry Type" = "Entry Type"::"Fixed Asset") = True
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FA.GET(FALedgEntry."FA No.")
- Source: AllObjects.txt:535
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
- Source: AllObjects.txt:538
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FA.GET(FALedgEntry."FA No.")) = True -> CASE  -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MaintenanceLedgEntry.GET("Entry No.")
- Source: AllObjects.txt:539
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FA.GET(FALedgEntry."FA No.")) = True -> CASE  -> CASE  -> IF ("Entry Type" = "Entry Type"::Maintenance) = True
  - Incoming path 2: CASE  -> IF ("Entry Type" = "Entry Type"::Maintenance) = True
  - Incoming path 3: CASE  -> IF ("Entry Type" = "Entry Type"::Maintenance) = True
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FA.GET(MaintenanceLedgEntry."FA No.")
- Source: AllObjects.txt:540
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
- Source: AllObjects.txt:543
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 179.ReverseEntries

IF condition: NOT HideDialog
- Source: AllObjects.txt:159
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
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
| Table 23 — Vendor | READ | 5 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 58 | 0 |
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
| Table 380 — Detailed Vendor Ledg. Entry | READ | 39 | 0 |
| Table 4 — Currency | READ | 2 | 0 |
| Table 45 — G/L Register | READ | 2 | 0 |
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
| Table 25 — Vendor Ledger Entry | SOURCE | 2 | 0 |
| Table 265 — Document Entry | SOURCE | 1 | 0 |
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
| Table 179 — Reversal Entry | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 5 | 0 |
| Table 2000000068 — Record Link | VAR | 1 | 0 |
| Table 203 — Res. Ledger Entry | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 6 | 0 |
| Table 23 — Vendor | VAR | 6 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 21 | 0 |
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
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 14 | 0 |
| Table 39 — Purchase Line | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 45 — G/L Register | VAR | 2 | 0 |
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

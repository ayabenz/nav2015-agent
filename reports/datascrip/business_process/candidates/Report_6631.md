# NAV Business Process: Report 6631

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 6631`
- Maximum call depth: `2`
- Procedures discovered: `17`
- CALL edges: `23`
- Procedures with condition analysis: `17`
- Table metadata loaded: `124`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 17 |
| Call edges | 23 |
| Tables referenced | 123 |
| Unresolved call targets | 1 |
| Table usage READ | 628 |
| Table usage REF | 40 |
| Table usage RELATION | 2 |
| Table usage SOURCE | 4 |
| Table usage VAR | 475 |
| Table usage WRITE | 111 |
| Source effect error | 1 |
| Source effect exit | 10 |
| Source effect record_filter | 12 |
| Source effect record_lookup | 10 |
| Source effect record_validation | 10 |
| Source effect record_write | 15 |

## 3. Procedure call paths

### Report 6631.InitializeRequest

- Depth: 0
- Call path: Report 6631.InitializeRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 6631.InitLogInteraction

- Depth: 0
- Call path: Report 6631.InitLogInteraction
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.Company

- Depth: 1
- Call path: Report 6631 → Codeunit 365.Company
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.RespCenter

- Depth: 1
- Call path: Report 6631 → Codeunit 365.RespCenter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesHeaderBillTo

- Depth: 1
- Call path: Report 6631 → Codeunit 365.SalesHeaderBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesHeaderShipTo

- Depth: 1
- Call path: Report 6631 → Codeunit 365.SalesHeaderShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5051.FindInteractTmplCode

- Depth: 1
- Call path: Report 6631.InitLogInteraction → Codeunit 5051.FindInteractTmplCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5122 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2854102` — `EXIT(InteractTmplCode);`

---

### Codeunit 5051.LogDocument

- Depth: 1
- Call path: Report 6631 → Codeunit 5051.LogDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5050 | READ | 1 |
| Table 5064 | READ | 1 |
| Table 5103 | READ | 2 |
| Table 18 | REF | 1 |
| Table 23 | REF | 1 |
| Table 5050 | REF | 1 |
| Table 5077 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (InteractTmplCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853987` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853989` — `InteractTmpl.GET(InteractTmplCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853991` — `InteractTmplLanguage.SETRANGE("Interaction Template Code",InteractTmplCode);`
- **error** — IF (InteractTmplLanguage.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853993` — `ERROR(Text003,InteractTmplCode,InteractTmplLanguage."Language Code");`
- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2854014` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2854017-2854020` — `DATABASE::Contact:
          BEGIN
            IF NOT Cont.GET(AccountNo) THEN
              EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2854017-2854020` — `DATABASE::Contact:
          BEGIN
            IF NOT Cont.GET(AccountNo) THEN
              EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2854032` — `SegLine.VALIDATE("Contact No.",ContNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2854038` — `SegLine.INSERT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2854039` — `SegLine.VALIDATE("Interaction Template Code",InteractTmpl.Code);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2854042` — `SegLine.MODIFY;`

---

### Codeunit 80.GetSalesLines

- Depth: 1
- Call path: Report 6631 → Codeunit 80.GetSalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.ExchangeAmtFCYToLCY

- Depth: 1
- Call path: Report 6631 → Table 330.ExchangeAmtFCYToLCY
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

### Table 330.FindCurrency

- Depth: 1
- Call path: Report 6631 → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 8.GetLanguageID

- Depth: 1
- Call path: Report 6631 → Table 8.GetLanguageID
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (LanguageCode <> '') THEN → IF (GET(LanguageCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:727` — `EXIT("Windows Language ID");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:729` — `EXIT("Windows Language ID");`

---

### Codeunit 365.FormatAddr

- Depth: 2
- Call path: Report 6631 → Codeunit 365.Company → Codeunit 365.FormatAddr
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

### Codeunit 5051.LogInteraction

- Depth: 2
- Call path: Report 6631 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5065 | READ | 2 |
| Table 5072 | READ | 6 |
| Table 5079 | READ | 1 |
| Table 5123 | READ | 3 |
| Table 5065 | WRITE | 2 |
| Table 5072 | WRITE | 1 |
| Table 5123 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853886` — `CampaignEntry.SETCURRENTKEY("Campaign No.",Date,"Document Type");`
- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853887` — `CampaignEntry.SETRANGE("Document Type",SegLine."Document Type");`
- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853888` — `CampaignEntry.SETRANGE("Campaign No.",SegLine."Campaign No.");`
- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853889` — `CampaignEntry.SETRANGE("Segment No.",SegLine."Segment No.");`
- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN → IF (CampaignEntry.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853893` — `CampaignEntry.RESET;`
- **record_write** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN → IF (CampaignEntry.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853901` — `CampaignEntry.INSERT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853920` — `MarketingSetup.GET;`
- **record_filter** — IF (SegLine."Line No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853931` — `InteractLogEntry.RESET;`
- **record_write** — IF (SegLine."Line No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853942` — `InteractLogEntry.INSERT`
- **record_lookup** — IF (SegLine."Line No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853944` — `InteractLogEntry.GET(SegLine."Line No.");`
- **record_write** — IF (SegLine."Line No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853947` — `InteractLogEntry.MODIFY;`
- **record_filter** — IF (SegLine."Line No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853948` — `InterLogEntryCommentLine.SETRANGE("Entry No.",InteractLogEntry."Entry No.");`
- **record_write** — IF (SegLine."Line No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853949` — `InterLogEntryCommentLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853957` — `InterLogEntryCommentLine.INSERT;`
- **record_write** — IF (Deliver AND (SegLine."Correspondence Type" <> 0) AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853968` — `DeliverySorterTemp.INSERT;`

---

### Codeunit 80.CreatePrepaymentLines

- Depth: 2
- Call path: Report 6631 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 252 | READ | 1 |
| Table 37 | READ | 3 |
| Table 113 | REF | 1 |
| Table 37 | WRITE | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770377` — `EXIT;`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770423` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770424` — `GenPostingSetup.TESTFIELD("Sales Prepayments Account");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770426` — `GLAcc.GET(GenPostingSetup."Sales Prepayments Account");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770429` — `TempPrepmtSalesLine.SETRANGE("No.",GLAcc."No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770430` — `TempPrepmtSalesLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770431` — `TempLineFound := TempPrepmtSalesLine.FINDFIRST;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770438-2770439` — `TempPrepmtSalesLine.VALIDATE(
                  "Unit Price",TempPrepmtSalesLine."Unit Price" + "Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770440` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770444` — `TempPrepmtSalesLine.MODIFY;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE → IF (CompleteFunctionality) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770452` — `TempPrepmtSalesLine.VALIDATE(Type,TempPrepmtSalesLine.Type::"G/L Account")`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770455` — `TempPrepmtSalesLine.VALIDATE("No.",GenPostingSetup."Sales Prepayments Account");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770457` — `TempPrepmtSalesLine.VALIDATE(Quantity,-1);`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770461` — `TempPrepmtSalesLine.VALIDATE("Unit Price","Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770462` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770471` — `TempPrepmtSalesLine.INSERT;`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770484` — `TempPrepmtSalesLine.INSERT;`

---

### Codeunit 80.MergeSaleslines

- Depth: 2
- Call path: Report 6631 → Codeunit 80.GetSalesLines → Codeunit 80.MergeSaleslines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770808` — `MergedSalesline.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770817` — `MergedSalesline.INSERT;`

---

### Codeunit 80.SumSalesLines2

- Depth: 2
- Call path: Report 6631 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 37 | READ | 4 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768856` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768860` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768862` — `OldSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768863` — `OldSalesLine.SETRANGE("Document No.","No.");`
- **record_write** — IF (InsertSalesLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768904` — `NewSalesLine.INSERT;`

---

## 4. Condition-to-data lineage

### Codeunit 5051.FindInteractTmplCode

IF condition: InteractionTmplSetup.GET
- Source: AllObjects.txt:2854049
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InteractionTmplSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocumentType
- Source: AllObjects.txt:2854050
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5051.LogDocument

IF condition: InteractTmplCode = ''
- Source: AllObjects.txt:2853986
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InteractTmplCode := FindInteractTmplCode(DocumentType) (source line 2853985)
      - Upstream DocumentType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InteractTmplLanguage.FINDFIRST
- Source: AllObjects.txt:2853992
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True
    - Unresolved incoming values: InteractTmplLanguage.FINDFIRST
  - Incoming path 2: IF (InteractTmplCode = '') = False
    - Unresolved incoming values: InteractTmplLanguage.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Description = ''
- Source: AllObjects.txt:2853995
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True
    - Unresolved incoming values: Description
  - Incoming path 2: IF (InteractTmplCode = '') = False -> IF (InteractTmplLanguage.FINDFIRST) = True
    - Unresolved incoming values: Description
  - Incoming path 3: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = False
    - Unresolved incoming values: Description
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccountTableNo
- Source: AllObjects.txt:2853998
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FINDFIRST
- Source: AllObjects.txt:2854013
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer)
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo unmatched
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (InteractTmplCode = '') = False -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer)
    - Unresolved incoming values: FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalespersonCode = ''
- Source: AllObjects.txt:2854021
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer) -> IF (NOT FINDFIRST) = True
    - Unresolved incoming values: SalespersonCode
  - Incoming path 2: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo unmatched -> IF (NOT FINDFIRST) = True
    - Unresolved incoming values: SalespersonCode
  - Incoming path 3: IF (InteractTmplCode = '') = False -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer) -> IF (NOT FINDFIRST) = True
    - Unresolved incoming values: SalespersonCode
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CampaignNo <> ''
- Source: AllObjects.txt:2854040
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer) -> IF (NOT FINDFIRST) = True -> IF (SalespersonCode = '') = True
    - Unresolved incoming values: CampaignNo
  - Incoming path 2: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo unmatched -> IF (NOT FINDFIRST) = True -> IF (SalespersonCode = '') = True
    - Unresolved incoming values: CampaignNo
  - Incoming path 3: IF (InteractTmplCode = '') = False -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer) -> IF (NOT FINDFIRST) = True -> IF (SalespersonCode = '') = True
    - Unresolved incoming values: CampaignNo
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetSalesLines

IF condition: QtyType = QtyType::Invoicing
- Source: AllObjects.txt:2768801
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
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

### Table 8.GetLanguageID

IF condition: LanguageCode <> ''
- Source: AllObjects.txt:725
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LanguageCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GET(LanguageCode)
- Source: AllObjects.txt:726
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode <> '') = True
    - Unresolved incoming values: LanguageCode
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

### Codeunit 5051.LogInteraction

IF condition: NOT Postponed
- Source: AllObjects.txt:2853882
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Postponed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SegLine."Campaign No." <> '') AND (NOT Postponed)
- Source: AllObjects.txt:2853884
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Campaign No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True
    - Unresolved incoming values: SegLine."Campaign No.", Postponed
  - Incoming path 2: IF (NOT Postponed) = False
    - Unresolved incoming values: SegLine."Campaign No.", Postponed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CampaignEntry.FINDFIRST
- Source: AllObjects.txt:2853890
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True
    - Unresolved incoming values: CampaignEntry.FINDFIRST
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True
    - Unresolved incoming values: CampaignEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CampaignEntry.FINDLAST
- Source: AllObjects.txt:2853894
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False
    - Unresolved incoming values: CampaignEntry.FINDLAST
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False
    - Unresolved incoming values: CampaignEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AttachmentTemp.Attachment.HASVALUE
- Source: AllObjects.txt:2853906
- Table field references:
  - AttachmentTemp -> Table 5062 (Attachment).Attachment [Field 2, BLOB]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True
    - Unresolved incoming values: AttachmentTemp.Attachment
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True
    - Unresolved incoming values: AttachmentTemp.Attachment
  - Incoming path 3: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True
    - Unresolved incoming values: AttachmentTemp.Attachment
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")
- Source: AllObjects.txt:2853909
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Line No. [Field 2, Integer]
  - SegLine -> Table 5077 (Segment Line).Attachment No. [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True
    - Unresolved incoming values: SegLine."Line No.", SegLine."Attachment No."
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True
    - Unresolved incoming values: SegLine."Line No.", SegLine."Attachment No."
  - Incoming path 3: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True
    - Unresolved incoming values: SegLine."Line No.", SegLine."Attachment No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File"
- Source: AllObjects.txt:2853921
- Table field references:
  - MarketingSetup -> Table 5079 (Marketing Setup).Attachment Storage Type [Field 35, Option]
- Option member: Attachment Storage Type::Disk File - resolved; allowed values: Embedded, Disk File
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True
    - Unresolved incoming values: MarketingSetup."Attachment Storage Type"
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True
    - Unresolved incoming values: MarketingSetup."Attachment Storage Type"
  - Incoming path 3: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True
    - Unresolved incoming values: MarketingSetup."Attachment Storage Type"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Attachment."No." <> 0
- Source: AllObjects.txt:2853922
- Table field references:
  - Attachment -> Table 5062 (Attachment).No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True
    - Unresolved incoming values: Attachment."No."
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True
    - Unresolved incoming values: Attachment."No."
  - Incoming path 3: IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True
    - Unresolved incoming values: Attachment."No."
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FileName <> ''
- Source: AllObjects.txt:2853924
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True
    - FileName := Attachment.ConstDiskFileName (source line 2853923)
      - Upstream Attachment.ConstDiskFileName has no tracked assignment on this path
  - Incoming path 2: IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True
    - FileName := Attachment.ConstDiskFileName (source line 2853923)
      - Upstream Attachment.ConstDiskFileName has no tracked assignment on this path
  - Incoming path 3: IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True
    - FileName := Attachment.ConstDiskFileName (source line 2853923)
      - Upstream Attachment.ConstDiskFileName has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SegLine."Line No." = 0
- Source: AllObjects.txt:2853930
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Line No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True
    - Unresolved incoming values: SegLine."Line No."
  - Incoming path 2: IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True
    - Unresolved incoming values: SegLine."Line No."
  - Incoming path 3: IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True
    - Unresolved incoming values: SegLine."Line No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InteractLogEntry.FINDLAST
- Source: AllObjects.txt:2853933
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True -> IF (SegLine."Line No." = 0) = True
    - Unresolved incoming values: InteractLogEntry.FINDLAST
  - Incoming path 2: IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True -> IF (SegLine."Line No." = 0) = True
    - Unresolved incoming values: InteractLogEntry.FINDLAST
  - Incoming path 3: IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True -> IF (SegLine."Line No." = 0) = True
    - Unresolved incoming values: InteractLogEntry.FINDLAST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InterLogEntryCommentLineTmp.FINDSET
- Source: AllObjects.txt:2853952
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: InterLogEntryCommentLineTmp.FINDSET
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: InterLogEntryCommentLineTmp.FINDSET
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: InterLogEntryCommentLineTmp.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Deliver AND (SegLine."Correspondence Type" <> 0) AND (NOT Postponed)
- Source: AllObjects.txt:2853960
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Correspondence Type [Field 6, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (InterLogEntryCommentLineTmp.FINDSET) = True -> CASE 
    - Unresolved incoming values: Deliver, SegLine."Correspondence Type", Postponed
  - Incoming path 2: CASE  -> CASE  -> IF (InterLogEntryCommentLineTmp.FINDSET) = True -> CASE 
    - Unresolved incoming values: Deliver, SegLine."Correspondence Type", Postponed
  - Incoming path 3: CASE  -> CASE  -> IF (InterLogEntryCommentLineTmp.FINDSET) = True -> CASE 
    - Unresolved incoming values: Deliver, SegLine."Correspondence Type", Postponed
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CreatePrepaymentLines

IF condition: NOT FIND('+')
- Source: AllObjects.txt:2770376
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2770382
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" <> 100
- Source: AllObjects.txt:2770391
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2770392
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrePmtTestRun
- Source: AllObjects.txt:2770414
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched
    - Unresolved incoming values: PrePmtTestRun
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt Amt to Deduct" <> 0
- Source: AllObjects.txt:2770419
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: AllObjects.txt:2770420
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Compress Prepayment"
- Source: AllObjects.txt:2770428
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Compress Prepayment [Field 132, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - Incoming path 2: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempLineFound
- Source: AllObjects.txt:2770433
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 2770431)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 2770431)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 2770431)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" < TempPrepmtSalesLine."Prepayment %"
- Source: AllObjects.txt:2770442
- Table field references:
  - TempPrepmtSalesLine -> Table 37 (Sales Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompleteFunctionality
- Source: AllObjects.txt:2770451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempExtTextLine.FIND('-')
- Source: AllObjects.txt:2770476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.MergeSaleslines

IF condition: FIND('-')
- Source: AllObjects.txt:2770805
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2770814
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLines2

IF condition: OldSalesLine.FINDSET
- Source: AllObjects.txt:2768865
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldSalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: AllObjects.txt:2768869
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2768876
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineQty <> 0
- Source: AllObjects.txt:2768884
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General)
    - Unresolved incoming values: SalesLineQty
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing)
    - Unresolved incoming values: SalesLineQty
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesLineQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine.Amount <> 0) AND NOT RoundingLineInserted
- Source: AllObjects.txt:2768885
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine.Amount = 0
- Source: AllObjects.txt:2768886
- Table field references:
  - TotalSalesLine -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine."VAT %" <> SalesLine."VAT %"
- Source: AllObjects.txt:2768889
- Table field references:
  - TotalSalesLine.VAT % VAT %: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND CalcAdCostLCY
- Source: AllObjects.txt:2768893
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertSalesLine
- Source: AllObjects.txt:2768902
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - Incoming path 3: CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: AllObjects.txt:2768906
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: CASE 
    - Unresolved incoming values: RoundingLineInserted
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLineRetrieved AND SalesSetup."Invoice Rounding"
- Source: AllObjects.txt:2768911
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 2768910)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 2768910)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 3: CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 2768910)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 18 | 0 |
| Table 112 — Sales Invoice Header | READ | 5 | 1 |
| Table 113 — Sales Invoice Line | READ | 10 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 3 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 10 | 1 |
| Table 13 — Salesperson/Purchaser | READ | 2 | 0 |
| Table 14 — Location | READ | 1 | 0 |
| Table 15 — G/L Account | READ | 2 | 0 |
| Table 156 — Resource | READ | 1 | 1 |
| Table 17 — G/L Entry | READ | 13 | 1 |
| Table 18 — Customer | READ | 6 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 4 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 252 — General Posting Setup | READ | 2 | 0 |
| Table 27 — Item | READ | 6 | 1 |
| Table 308 — No. Series | READ | 2 | 1 |
| Table 309 — No. Series Line | READ | 8 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 6 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 26 | 1 |
| Table 325 — VAT Posting Setup | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 3 | 0 |
| Table 337 — Reservation Entry | READ | 16 | 0 |
| Table 36 — Sales Header | READ | 25 | 1 |
| Table 37 — Sales Line | READ | 209 | 1 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 4 | 0 |
| Table 4 — Currency | READ | 3 | 0 |
| Table 409 — SMTP Mail Setup | READ | 1 | 1 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 3 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 3 | 0 |
| Table 43 — Purch. Comment Line | READ | 4 | 0 |
| Table 44 — Sales Comment Line | READ | 7 | 0 |
| Table 454 — Approval Entry | READ | 5 | 0 |
| Table 480 — Dimension Set Entry | READ | 6 | 0 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 5050 — Contact | READ | 3 | 0 |
| Table 5051 — Contact Alt. Address | READ | 2 | 0 |
| Table 5062 — Attachment | READ | 1 | 0 |
| Table 5064 — Interaction Template | READ | 3 | 0 |
| Table 5065 — Interaction Log Entry | READ | 3 | 0 |
| Table 5071 — Campaign | READ | 1 | 0 |
| Table 5072 — Campaign Entry | READ | 12 | 0 |
| Table 5075 — Logged Segment | READ | 4 | 0 |
| Table 5076 — Segment Header | READ | 1 | 0 |
| Table 5077 — Segment Line | READ | 10 | 0 |
| Table 5079 — Marketing Setup | READ | 2 | 0 |
| Table 5092 — Opportunity | READ | 5 | 0 |
| Table 5093 — Opportunity Entry | READ | 4 | 0 |
| Table 5103 — Interaction Tmpl. Language | READ | 2 | 0 |
| Table 5122 — Interaction Template Setup | READ | 2 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | READ | 3 | 0 |
| Table 5201 — Alternative Address | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 5 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 1 |
| Table 5802 — Value Entry | READ | 10 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 27 | 0 |
| Table 5941 — Service Item Component | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 6507 — Item Entry Relation | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 13 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 14 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 14 | 0 |
| Table 79 — Company Information | READ | 8 | 0 |
| Table 9 — Country/Region | READ | 2 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 7 | 1 |
| Table 98 — General Ledger Setup | READ | 6 | 1 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 1 | 0 |
| Table 167 — Job | REF | 1 | 0 |
| Table 18 — Customer | REF | 3 | 0 |
| Table 23 — Vendor | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 17 | 0 |
| Table 39 — Purchase Line | REF | 2 | 0 |
| Table 5050 — Contact | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 1 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 36 — Sales Header | SOURCE | 2 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 0 |
| Table 44 — Sales Comment Line | SOURCE | 1 | 1 |
| Table 110 — Sales Shipment Header | VAR | 8 | 0 |
| Table 111 — Sales Shipment Line | VAR | 13 | 0 |
| Table 112 — Sales Invoice Header | VAR | 13 | 0 |
| Table 113 — Sales Invoice Line | VAR | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 10 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 4 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 1 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 2 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 2 | 0 |
| Table 156 — Resource | VAR | 1 | 1 |
| Table 17 — G/L Entry | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 5 | 0 |
| Table 207 — Res. Journal Line | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 5 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 3 | 0 |
| Table 270 — Bank Account | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 1 | 0 |
| Table 288 — Vendor Bank Account | VAR | 1 | 0 |
| Table 308 — No. Series | VAR | 1 | 1 |
| Table 309 — No. Series Line | VAR | 2 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 8 | 0 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 9 | 0 |
| Table 337 — Reservation Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 38 | 0 |
| Table 37 — Sales Line | VAR | 120 | 0 |
| Table 38 — Purchase Header | VAR | 4 | 0 |
| Table 39 — Purchase Line | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 2 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 1 | 1 |
| Table 410 — IC G/L Account | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 3 | 0 |
| Table 44 — Sales Comment Line | VAR | 3 | 0 |
| Table 454 — Approval Entry | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 2 | 0 |
| Table 49 — Invoice Post. Buffer | VAR | 1 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 2 | 1 |
| Table 5050 — Contact | VAR | 5 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 2 | 0 |
| Table 5054 — Contact Business Relation | VAR | 1 | 0 |
| Table 5062 — Attachment | VAR | 4 | 0 |
| Table 5064 — Interaction Template | VAR | 3 | 0 |
| Table 5065 — Interaction Log Entry | VAR | 4 | 0 |
| Table 5071 — Campaign | VAR | 1 | 0 |
| Table 5072 — Campaign Entry | VAR | 3 | 0 |
| Table 5075 — Logged Segment | VAR | 1 | 0 |
| Table 5076 — Segment Header | VAR | 2 | 0 |
| Table 5077 — Segment Line | VAR | 6 | 0 |
| Table 5079 — Marketing Setup | VAR | 2 | 0 |
| Table 5092 — Opportunity | VAR | 1 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5103 — Interaction Tmpl. Language | VAR | 1 | 0 |
| Table 5107 — Sales Header Archive | VAR | 2 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 3 | 0 |
| Table 5122 — Interaction Template Setup | VAR | 1 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | VAR | 2 | 0 |
| Table 5200 — Employee | VAR | 3 | 0 |
| Table 5201 — Alternative Address | VAR | 2 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 2 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 1 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 7 | 0 |
| Table 5900 — Service Header | VAR | 5 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 2 | 0 |
| Table 5990 — Service Shipment Header | VAR | 3 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 5 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 6 | 0 |
| Table 6661 — Return Receipt Line | VAR | 4 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 4 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 780 — Certificate of Supply | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 5 | 0 |
| Table 8 — Language | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 5 | 0 |
| Table 83 — Item Journal Line | VAR | 7 | 0 |
| Table 9 — Country/Region | VAR | 3 | 0 |
| Table 900 — Assembly Header | VAR | 7 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 3 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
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
| Table 36 — Sales Header | WRITE | 6 | 1 |
| Table 37 — Sales Line | WRITE | 19 | 1 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 1 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 1 | 0 |
| Table 44 — Sales Comment Line | WRITE | 3 | 0 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 5062 — Attachment | WRITE | 1 | 0 |
| Table 5065 — Interaction Log Entry | WRITE | 3 | 0 |
| Table 5072 — Campaign Entry | WRITE | 2 | 0 |
| Table 5075 — Logged Segment | WRITE | 1 | 0 |
| Table 5076 — Segment Header | WRITE | 2 | 0 |
| Table 5077 — Segment Line | WRITE | 4 | 0 |
| Table 5092 — Opportunity | WRITE | 1 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 1 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | WRITE | 2 | 0 |
| Table 5765 — Warehouse Request | WRITE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 4 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 3 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6660 — Return Receipt Header | WRITE | 2 | 0 |
| Table 6661 — Return Receipt Line | WRITE | 3 | 0 |
| Table 900 — Assembly Header | WRITE | 1 | 0 |
| Table 904 — Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | WRITE | 1 | 0 |

## 6. Unresolved call targets

- `Report 6631` → `Codeunit 313`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 365.Company | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.FormatAddr | CHANGED | Codeunit 365.Company | MODIFIED_STANDARD |
| Codeunit 365.RespCenter | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesHeaderBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesHeaderShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 80.GetSalesLines | MODIFIED_STANDARD | Codeunit 80.CreatePrepaymentLines | CHANGED |
| Report 6631.InitLogInteraction | MODIFIED_STANDARD | Codeunit 5051.FindInteractTmplCode | STANDARD_UNCHANGED |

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

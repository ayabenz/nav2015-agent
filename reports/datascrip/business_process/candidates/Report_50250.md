# NAV Business Process: Report 50250

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50250`
- Maximum call depth: `2`
- Procedures discovered: `13`
- CALL edges: `17`
- Procedures with condition analysis: `13`
- Table metadata loaded: `27`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 13 |
| Call edges | 17 |
| Tables referenced | 30 |
| Unresolved call targets | 1 |
| Table usage READ | 146 |
| Table usage REF | 6 |
| Table usage RELATION | 1 |
| Table usage SOURCE | 6 |
| Table usage VAR | 35 |
| Table usage WRITE | 6 |
| Source effect error | 1 |
| Source effect exit | 5 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Report 50250.GetCust

- Depth: 0
- Call path: Report 50250.GetCust
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT (CustNo = '')) THEN → IF (CustNo <> Cust."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2318454` — `Cust.GET(CustNo);`

---

### Codeunit 1.MakeDateTimeFilter

- Depth: 1
- Call path: Report 50250 → Codeunit 1.MakeDateTimeFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2743874` — `EXIT(TextManagement.MakeDateTimeFilter(DateTimeFilterText));`

---

### Codeunit 313.AmountToWords

- Depth: 1
- Call path: Report 50250 → Codeunit 313.AmountToWords
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 313.GetDPPAmount

- Depth: 1
- Call path: Report 50250 → Codeunit 313.GetDPPAmount
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788259` — `EXIT(ROUND(Amount * dppValue, 1, '<'));`

---

### Codeunit 50106.SetFirstPrint

- Depth: 1
- Call path: Report 50250 → Codeunit 50106.SetFirstPrint
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.CheckNoTextInd

- Depth: 1
- Call path: Report 50250 → Report 1401.CheckNoTextInd
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.FormatDateInd

- Depth: 1
- Call path: Report 50250 → Report 1401.FormatDateInd
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195830` — `EXIT(strTgl);`

---

### Report 1401.FormatNoTextCent

- Depth: 1
- Call path: Report 50250 → Report 1401.FormatNoTextCent
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.InitTextVariable

- Depth: 1
- Call path: Report 50250 → Report 1401.InitTextVariable
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 41.MakeDateTimeFilter

- Depth: 2
- Call path: Report 50250 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761292` — `EXIT(0);`

---

### Report 1401.AddToNoText

- Depth: 2
- Call path: Report 50250 → Report 1401.FormatNoTextCent → Report 1401.AddToNoText
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NoTextIndex > ARRAYLEN(NoText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195388` — `ERROR(Text029,AddText);`

---

### Report 1401.InitTextVariable2

- Depth: 2
- Call path: Report 50250 → Report 1401.CheckNoTextInd → Report 1401.InitTextVariable2
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.strReplace

- Depth: 2
- Call path: Report 50250 → Report 1401.FormatDateInd → Report 1401.strReplace
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1195849` — `EXIT (st)`

---

## 4. Condition-to-data lineage

### Report 50250.GetCust

IF condition: NOT (CustNo = '')
- Source: AllObjects.txt:2318452
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CustNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustNo <> Cust."No."
- Source: AllObjects.txt:2318453
- Table field references:
  - Cust -> Table 18 (Customer).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (CustNo = '')) = True
    - Unresolved incoming values: CustNo, Cust."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 313.AmountToWords

IF condition: InEnglish
- Source: AllObjects.txt:2788281
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InEnglish
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: AllObjects.txt:2788283
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InEnglish) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sen <> 0
- Source: AllObjects.txt:2788288
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InEnglish) = True -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: Sen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sen<>0
- Source: AllObjects.txt:2788296
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InEnglish) = True -> IF ("Currency Code" <> '') = False
    - Unresolved incoming values: Sen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: AllObjects.txt:2788301
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InEnglish) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sen <> 0
- Source: AllObjects.txt:2788306
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InEnglish) = False -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: Sen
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

### Codeunit 41.MakeDateTimeFilter

IF condition: Position > 1
- Source: AllObjects.txt:2761272
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Length <> 0
- Source: AllObjects.txt:2761278
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Position > 1) = True
    - Length := STRLEN(DateTimeFilterText) (source line 2761276)
      - Upstream DateTimeFilterText has no tracked assignment on this path
  - Incoming path 2: IF (Position > 1) = False
    - Unresolved incoming values: Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position > 1
- Source: AllObjects.txt:2761280
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Position > 1) = True -> IF (Length <> 0) = True
    - Unresolved incoming values: Position
  - Incoming path 2: IF (Position > 1) = False -> IF (Length <> 0) = True
    - Unresolved incoming values: Position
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 2 | 1 |
| Table 112 — Sales Invoice Header | READ | 1 | 1 |
| Table 13 — Salesperson/Purchaser | READ | 3 | 0 |
| Table 17 — G/L Entry | READ | 4 | 1 |
| Table 18 — Customer | READ | 2 | 1 |
| Table 21 — Cust. Ledger Entry | READ | 25 | 1 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 23 | 0 |
| Table 270 — Bank Account | READ | 5 | 0 |
| Table 3 — Payment Terms | READ | 4 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 4 | 1 |
| Table 4 — Currency | READ | 3 | 0 |
| Table 44 — Sales Comment Line | READ | 4 | 1 |
| Table 50 — Accounting Period | READ | 11 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 78 — Printer Selection | READ | 4 | 0 |
| Table 79 — Company Information | READ | 5 | 1 |
| Table 81 — Gen. Journal Line | READ | 40 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 98 — General Ledger Setup | READ | 2 | 0 |
| Table 9150 — My Customer | REF | 2 | 0 |
| Table 9151 — My Vendor | REF | 2 | 0 |
| Table 9152 — My Item | REF | 2 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 50043 — Bayangan Sales Invoice Header | SOURCE | 2 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | SOURCE | 1 | 1 |
| Table 81 — Gen. Journal Line | SOURCE | 2 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 1 |
| Table 112 — Sales Invoice Header | VAR | 1 | 1 |
| Table 13 — Salesperson/Purchaser | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 1 | 1 |
| Table 18 — Customer | VAR | 2 | 1 |
| Table 21 — Cust. Ledger Entry | VAR | 3 | 1 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 2 | 0 |
| Table 270 — Bank Account | VAR | 2 | 0 |
| Table 272 — Check Ledger Entry | VAR | 1 | 0 |
| Table 3 — Payment Terms | VAR | 2 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 1 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 2 | 0 |
| Table 44 — Sales Comment Line | VAR | 1 | 1 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 78 — Printer Selection | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 3 | 1 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 9650 — Custom Report Layout | VAR | 1 | 0 |
| Table 9651 — Report Layout Selection | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 1 | 1 |
| Table 270 — Bank Account | WRITE | 1 | 0 |
| Table 311 — Sales & Receivables Setup | WRITE | 1 | 1 |
| Table 81 — Gen. Journal Line | WRITE | 3 | 0 |

## 6. Unresolved call targets

- `Report 50250` → `Codeunit 50106`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 313.AmountToWords | ADDED | Report 1401.InitTextVariable | MODIFIED_STANDARD |
| Report 1401.FormatNoTextCent | ADDED | Report 1401.AddToNoText | CHANGED |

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

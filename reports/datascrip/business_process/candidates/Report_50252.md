# NAV Business Process: Report 50252

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50252`
- Maximum call depth: `5`
- Procedures discovered: `19`
- CALL edges: `26`
- Procedures with condition analysis: `19`
- Table metadata loaded: `32`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 19 |
| Call edges | 26 |
| Tables referenced | 30 |
| Unresolved call targets | 0 |
| Table usage INSERT | 1 |
| Table usage MODIFY | 5 |
| Table usage READ | 146 |
| Table usage REF | 6 |
| Table usage RELATION | 1 |
| Table usage SOURCE | 6 |
| Table usage VALIDATE | 5 |
| Table usage VAR | 35 |
| Table usage WRITE | 6 |
| Source effect error | 1 |
| Source effect exit | 24 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Report 50252.GetCust

- Depth: 0
- Call path: Report 50252.GetCust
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
  - Evidence: `Report50252.txt:634` — `Cust.GET(CustNo);`

---

### Codeunit 1.MakeDateTimeFilter

- Depth: 1
- Call path: Report 50252 → Codeunit 1.MakeDateTimeFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1.txt:108` — `EXIT(TextManagement.MakeDateTimeFilter(DateTimeFilterText));`

---

### Codeunit 313.AmountToWords

- Depth: 1
- Call path: Report 50252 → Codeunit 313.AmountToWords
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 313.GetDPPAmount

- Depth: 1
- Call path: Report 50252 → Codeunit 313.GetDPPAmount
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit313.txt:29` — `EXIT(ROUND(Amount * dppValue, 1, '<'));`

---

### Codeunit 50106.SetFirstPrint

- Depth: 1
- Call path: Report 50252 → Codeunit 50106.SetFirstPrint
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.FormatDateInd

- Depth: 1
- Call path: Report 50252 → Report 1401.FormatDateInd
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report1401.txt:1515` — `EXIT(strTgl);`

---

### Report 1401.FormatNoTextCent

- Depth: 1
- Call path: Report 50252 → Report 1401.FormatNoTextCent
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.InitTextVariable

- Depth: 1
- Call path: Report 50252 → Report 1401.InitTextVariable
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 41.MakeDateTimeFilter

- Depth: 2
- Call path: Report 50252 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:241` — `EXIT(0);`

---

### Report 1401.AddToNoText

- Depth: 2
- Call path: Report 50252 → Report 1401.FormatNoTextCent → Report 1401.AddToNoText
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NoTextIndex > ARRAYLEN(NoText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report1401.txt:1073` — `ERROR(Text029,AddText);`

---

### Report 1401.CheckNoTextInd

- Depth: 2
- Call path: Report 50252 → Codeunit 313.AmountToWords → Report 1401.CheckNoTextInd
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.strReplace

- Depth: 2
- Call path: Report 50252 → Report 1401.FormatDateInd → Report 1401.strReplace
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report1401.txt:1534` — `EXIT (st)`

---

### Codeunit 41.MakeDateTimeFilter2

- Depth: 3
- Call path: Report 50252 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Source-level effects by branch**

- **exit** — IF (StringPosition = 0) THEN → IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:257` — `EXIT;`
- **exit** — IF (StringPosition = 0) THEN → IF (Date1 = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:259` — `EXIT;`
- **exit** — IF (StringPosition = 0) THEN → IF (Time1 = 0T) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:262` — `EXIT;`
- **exit** — IF (StringPosition = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:265` — `EXIT;`
- **exit** — IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:268` — `EXIT;`
- **exit** — IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,StringPosition + 2),Date2,Time2)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:270` — `EXIT;`
- **exit** — IF ((Date1 = 0D) AND (Date2 = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:273` — `EXIT;`

---

### Codeunit 41.ReadCharacter

- Depth: 3
- Call path: Report 50252 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter → Codeunit 41.ReadCharacter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 41.ReadUntilCharacter

- Depth: 3
- Call path: Report 50252 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter → Codeunit 41.ReadUntilCharacter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 1401.InitTextVariable2

- Depth: 3
- Call path: Report 50252 → Codeunit 313.AmountToWords → Report 1401.CheckNoTextInd → Report 1401.InitTextVariable2
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 41.GetSeparateDateTime

- Depth: 4
- Call path: Report 50252 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter2 → Codeunit 41.GetSeparateDateTime
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (DateText = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:71` — `EXIT(TRUE);`
- **exit** — IF (NOT EVALUATE(Date,DateText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:75` — `EXIT(FALSE);`
- **exit** — IF (TimeText = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:78` — `EXIT(TRUE);`
- **exit** — IF (EVALUATE(Time,TimeText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:82` — `EXIT(TRUE);`

---

### Codeunit 41.MakeDateText

- Depth: 5
- Call path: Report 50252 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter2 → Codeunit 41.GetSeparateDateTime → Codeunit 41.MakeDateText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (NOT FindText(PartOfText,DateText,Position,Length)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:96` — `EXIT(0);`
- **exit** — CASE (PartOfText) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:103` — `EXIT(0);`
- **exit** — IF (Position > Length) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:109` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:111` — `EXIT(Position);`

---

### Codeunit 41.MakeTimeText

- Depth: 5
- Call path: Report 50252 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter2 → Codeunit 41.GetSeparateDateTime → Codeunit 41.MakeTimeText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (NOT FindText(PartOfText,TimeText,Position,Length)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:124` — `EXIT(0);`
- **exit** — IF (PartOfText <> COPYSTR(TimeText,1,STRLEN(PartOfText))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:126` — `EXIT(0);`
- **exit** — IF (Position <= Length) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:130` — `EXIT(Position);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:132` — `EXIT(0);`

---

## 4. Condition-to-data lineage

### Report 50252.GetCust

IF condition: NOT (CustNo = '')
- Source: Report50252.txt:632
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CustNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustNo <> Cust."No."
- Source: Report50252.txt:633
- Table field references:
  - Cust -> Table 18 (Customer).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (CustNo = '')) = True
    - Unresolved incoming values: CustNo, Cust."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 313.AmountToWords

IF condition: InEnglish
- Source: Codeunit313.txt:51
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InEnglish
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: Codeunit313.txt:53
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InEnglish) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sen <> 0
- Source: Codeunit313.txt:58
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InEnglish) = True -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: Sen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sen<>0
- Source: Codeunit313.txt:66
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InEnglish) = True -> IF ("Currency Code" <> '') = False
    - Unresolved incoming values: Sen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: Codeunit313.txt:71
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InEnglish) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sen <> 0
- Source: Codeunit313.txt:76
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InEnglish) = False -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: Sen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.FormatNoTextCent

IF condition: No < 1
- Source: Report1401.txt:1394
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Hundreds > 0
- Source: Report1401.txt:1403
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = False
    - Hundreds := Ones DIV 100 (source line 1400)
      - Depends on Ones assigned Ones MOD 10 at line 1402
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode =''
- Source: Report1401.txt:1405
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = False -> IF (Hundreds > 0) = True
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Tens >= 2
- Source: Report1401.txt:1410
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True
    - Unresolved incoming values: Tens
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False
    - Unresolved incoming values: Tens
  - Incoming path 3: IF (No < 1) = False -> IF (Hundreds > 0) = False
    - Tens := (Ones MOD 100) DIV 10 (source line 1401)
      - Depends on Ones assigned Ones MOD 10 at line 1402
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ones > 0
- Source: Report1401.txt:1412
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True
    - Unresolved incoming values: Ones
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = True
    - Unresolved incoming values: Ones
  - Incoming path 3: IF (No < 1) = False -> IF (Hundreds > 0) = False -> IF (Tens >= 2) = True
    - Unresolved incoming values: Ones
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Tens * 10 + Ones) > 0
- Source: Report1401.txt:1415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = False
    - Unresolved incoming values: Tens, Ones
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = False
    - Unresolved incoming values: Tens, Ones
  - Incoming path 3: IF (No < 1) = False -> IF (Hundreds > 0) = False -> IF (Tens >= 2) = False
    - Tens := (Ones MOD 100) DIV 10 (source line 1401)
      - Depends on Ones assigned Ones MOD 10 at line 1402
    - Ones := Ones MOD 10 (source line 1402)
      - Depends on Ones assigned Ones MOD 10 at line 1402
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrintExponent AND (Exponent > 1)
- Source: Report1401.txt:1417
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True -> IF (Ones > 0) = True
    - PrintExponent := TRUE (source line 1413)
    - Unresolved incoming values: Exponent
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = True -> IF (Ones > 0) = True
    - PrintExponent := TRUE (source line 1413)
    - Unresolved incoming values: Exponent
  - Incoming path 3: IF (No < 1) = False -> IF (Hundreds > 0) = False -> IF (Tens >= 2) = True -> IF (Ones > 0) = True
    - PrintExponent := TRUE (source line 1413)
    - Unresolved incoming values: Exponent
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: No <> 0
- Source: Report1401.txt:1423
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (No < 1) = True
    - Unresolved incoming values: No
  - Incoming path 2: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = True -> IF (Tens >= 2) = True -> IF (Ones > 0) = True -> IF (PrintExponent AND (Exponent > 1)) = True
    - No := No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) (source line 1419)
      - Depends on No assigned No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) at line 1419
      - Upstream Hundreds has no tracked assignment on this path
  - Incoming path 3: IF (No < 1) = False -> IF (Hundreds > 0) = True -> IF (CurrencyCode ='') = False -> IF (Tens >= 2) = True -> IF (Ones > 0) = True -> IF (PrintExponent AND (Exponent > 1)) = True
    - No := No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) (source line 1419)
      - Depends on No assigned No - (Hundreds * 100 + Tens * 10 + Ones) * POWER(1000,Exponent - 1) at line 1419
      - Upstream Hundreds has no tracked assignment on this path
  - 22 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateTimeFilter

IF condition: Position > 1
- Source: Codeunit41.txt:221
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Length <> 0
- Source: Codeunit41.txt:227
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Position > 1) = True
    - Length := STRLEN(DateTimeFilterText) (source line 225)
      - Upstream DateTimeFilterText has no tracked assignment on this path
  - Incoming path 2: IF (Position > 1) = False
    - Unresolved incoming values: Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position > 1
- Source: Codeunit41.txt:229
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Position > 1) = True -> IF (Length <> 0) = True
    - Unresolved incoming values: Position
  - Incoming path 2: IF (Position > 1) = False -> IF (Length <> 0) = True
    - Unresolved incoming values: Position
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.AddToNoText

IF condition: NoTextIndex > ARRAYLEN(NoText)
- Source: Report1401.txt:1072
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoTextIndex, NoText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SE = ' SE'
- Source: Report1401.txt:1080
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoTextIndex > ARRAYLEN(NoText)) = True
    - SE := COPYSTR(NoText[NoTextIndex],(STRLEN(NoText[NoTextIndex])) - 2,3) (source line 1079)
      - Upstream NoText has no tracked assignment on this path
      - Upstream NoTextIndex has no tracked assignment on this path
  - Incoming path 2: IF (NoTextIndex > ARRAYLEN(NoText)) = False
    - SE := COPYSTR(NoText[NoTextIndex],(STRLEN(NoText[NoTextIndex])) - 2,3) (source line 1079)
      - Upstream NoText has no tracked assignment on this path
      - Upstream NoTextIndex has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 1401.CheckNoTextInd

IF condition: xTerbilang = 'SE JUTA'
- Source: Report1401.txt:1456
- Assignment provenance: path_specific; symbolic only, not evaluated
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1455)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SE RIBU'
- Source: Report1401.txt:1457
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1455)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SE RATU'
- Source: Report1401.txt:1458
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1455)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SE MILI'
- Source: Report1401.txt:1459
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1455)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SE PULU'
- Source: Report1401.txt:1460
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = False -> IF (xTerbilang = 'SE MILI') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1455)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SATU RA'
- Source: Report1401.txt:1461
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = False -> IF (xTerbilang = 'SE MILI') = False -> IF (xTerbilang = 'SE PULU') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1455)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SATU RI'
- Source: Report1401.txt:1462
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = False -> IF (xTerbilang = 'SE MILI') = False -> IF (xTerbilang = 'SE PULU') = False -> IF (xTerbilang = 'SATU RA') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1455)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTerbilang = 'SATU PU'
- Source: Report1401.txt:1463
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = False -> IF (xTerbilang = 'SE MILI') = False -> IF (xTerbilang = 'SE PULU') = False -> IF (xTerbilang = 'SATU RA') = False -> IF (xTerbilang = 'SATU RI') = False
    - xTerbilang := COPYSTR(NoText[1],1,7) (source line 1455)
      - Upstream NoText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sen <> 0
- Source: Report1401.txt:1467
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
- Source: Report1401.txt:1478
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = True -> IF (Sen <> 0) = True
    - y := y + z (source line 1477)
      - Depends on y assigned y + z at line 1477
      - Upstream z has no tracked assignment on this path
  - Incoming path 2: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = True -> IF (Sen <> 0) = True
    - y := y + z (source line 1477)
      - Depends on y assigned y + z at line 1477
      - Upstream z has no tracked assignment on this path
  - Incoming path 3: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = True -> IF (Sen <> 0) = True
    - y := y + z (source line 1477)
      - Depends on y assigned y + z at line 1477
      - Upstream z has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: x = 'SATU RATUS'
- Source: Report1401.txt:1480
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (xTerbilang = 'SE JUTA') = True -> IF (Sen <> 0) = True -> IF (STRLEN(y) >= 10) = True
    - x := COPYSTR(y, STRLEN(y) - 9, 10) (source line 1479)
      - Upstream y has no tracked assignment on this path
  - Incoming path 2: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = True -> IF (Sen <> 0) = True -> IF (STRLEN(y) >= 10) = True
    - x := COPYSTR(y, STRLEN(y) - 9, 10) (source line 1479)
      - Upstream y has no tracked assignment on this path
  - Incoming path 3: IF (xTerbilang = 'SE JUTA') = False -> IF (xTerbilang = 'SE RIBU') = False -> IF (xTerbilang = 'SE RATU') = True -> IF (Sen <> 0) = True -> IF (STRLEN(y) >= 10) = True
    - x := COPYSTR(y, STRLEN(y) - 9, 10) (source line 1479)
      - Upstream y has no tracked assignment on this path
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateTimeFilter2

IF condition: StringPosition = 0
- Source: Codeunit41.txt:255
- Assignment provenance: path_specific; symbolic only, not evaluated
    - StringPosition := STRPOS(DateTimeFilterText,'..') (source line 254)
      - Upstream DateTimeFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)
- Source: Codeunit41.txt:256
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True
    - Unresolved incoming values: DateTimeFilterText, Date1, Time1
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date1 = 0D
- Source: Codeunit41.txt:258
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = True
    - Unresolved incoming values: Date1
  - Incoming path 2: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = False
    - Unresolved incoming values: Date1
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Time1 = 0T
- Source: Codeunit41.txt:260
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = True -> IF (Date1 = 0D) = True
    - Unresolved incoming values: Time1
  - Incoming path 2: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = False -> IF (Date1 = 0D) = True
    - Unresolved incoming values: Time1
  - Incoming path 3: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = True -> IF (Date1 = 0D) = False
    - Unresolved incoming values: Time1
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)
- Source: Codeunit41.txt:267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = True -> IF (Date1 = 0D) = True -> IF (Time1 = 0T) = True
    - DateTimeFilterText := FORMAT(CREATEDATETIME(Date1,Time1)) (source line 264)
      - Upstream Date1 has no tracked assignment on this path
      - Upstream Time1 has no tracked assignment on this path
    - Unresolved incoming values: StringPosition, Date1, Time1
  - Incoming path 2: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = False -> IF (Date1 = 0D) = True -> IF (Time1 = 0T) = True
    - DateTimeFilterText := FORMAT(CREATEDATETIME(Date1,Time1)) (source line 264)
      - Upstream Date1 has no tracked assignment on this path
      - Upstream Time1 has no tracked assignment on this path
    - Unresolved incoming values: StringPosition, Date1, Time1
  - Incoming path 3: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = True -> IF (Date1 = 0D) = False -> IF (Time1 = 0T) = True
    - DateTimeFilterText := FORMAT(CREATEDATETIME(Date1,Time1)) (source line 264)
      - Upstream Date1 has no tracked assignment on this path
      - Upstream Time1 has no tracked assignment on this path
    - Unresolved incoming values: StringPosition, Date1, Time1
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,StringPosition + 2),Date2,Time2)
- Source: Codeunit41.txt:269
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = True -> IF (Date1 = 0D) = True -> IF (Time1 = 0T) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) = True
    - DateTimeFilterText := FORMAT(CREATEDATETIME(Date1,Time1)) (source line 264)
      - Upstream Date1 has no tracked assignment on this path
      - Upstream Time1 has no tracked assignment on this path
    - Unresolved incoming values: StringPosition, Date2, Time2
  - Incoming path 2: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = False -> IF (Date1 = 0D) = True -> IF (Time1 = 0T) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) = True
    - DateTimeFilterText := FORMAT(CREATEDATETIME(Date1,Time1)) (source line 264)
      - Upstream Date1 has no tracked assignment on this path
      - Upstream Time1 has no tracked assignment on this path
    - Unresolved incoming values: StringPosition, Date2, Time2
  - Incoming path 3: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = True -> IF (Date1 = 0D) = False -> IF (Time1 = 0T) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) = True
    - DateTimeFilterText := FORMAT(CREATEDATETIME(Date1,Time1)) (source line 264)
      - Upstream Date1 has no tracked assignment on this path
      - Upstream Time1 has no tracked assignment on this path
    - Unresolved incoming values: StringPosition, Date2, Time2
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Date1 = 0D) AND (Date2 = 0D)
- Source: Codeunit41.txt:272
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = True -> IF (Date1 = 0D) = True -> IF (Time1 = 0T) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,StringPosition + 2),Date2,Time2)) = True
    - Unresolved incoming values: Date1, Date2
  - Incoming path 2: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = False -> IF (Date1 = 0D) = True -> IF (Time1 = 0T) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,StringPosition + 2),Date2,Time2)) = True
    - Unresolved incoming values: Date1, Date2
  - Incoming path 3: IF (StringPosition = 0) = True -> IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = True -> IF (Date1 = 0D) = False -> IF (Time1 = 0T) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,StringPosition + 2),Date2,Time2)) = True
    - Unresolved incoming values: Date1, Date2
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date1 <> 0D
- Source: Codeunit41.txt:275
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = True -> IF (Date1 = 0D) = True -> IF (Time1 = 0T) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,StringPosition + 2),Date2,Time2)) = True -> IF ((Date1 = 0D) AND (Date2 = 0D)) = True
    - Unresolved incoming values: Date1
  - Incoming path 2: IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = False -> IF (Date1 = 0D) = True -> IF (Time1 = 0T) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,StringPosition + 2),Date2,Time2)) = True -> IF ((Date1 = 0D) AND (Date2 = 0D)) = True
    - Unresolved incoming values: Date1
  - Incoming path 3: IF (NOT GetSeparateDateTime(DateTimeFilterText,Date1,Time1)) = True -> IF (Date1 = 0D) = False -> IF (Time1 = 0T) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,StringPosition + 2),Date2,Time2)) = True -> IF ((Date1 = 0D) AND (Date2 = 0D)) = True
    - Unresolved incoming values: Date1
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Time1 = 0T
- Source: Codeunit41.txt:276
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Date1 = 0D) = True -> IF (Time1 = 0T) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,StringPosition + 2),Date2,Time2)) = True -> IF ((Date1 = 0D) AND (Date2 = 0D)) = True -> IF (Date1 <> 0D) = True
    - Unresolved incoming values: Time1
  - Incoming path 2: IF (Date1 = 0D) = True -> IF (Time1 = 0T) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,StringPosition + 2),Date2,Time2)) = True -> IF ((Date1 = 0D) AND (Date2 = 0D)) = True -> IF (Date1 <> 0D) = True
    - Unresolved incoming values: Time1
  - Incoming path 3: IF (Date1 = 0D) = False -> IF (Time1 = 0T) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,1,StringPosition - 1),Date1,Time1)) = True -> IF (NOT GetSeparateDateTime(COPYSTR(DateTimeFilterText,StringPosition + 2),Date2,Time2)) = True -> IF ((Date1 = 0D) AND (Date2 = 0D)) = True -> IF (Date1 <> 0D) = True
    - Unresolved incoming values: Time1
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date2 <> 0D
- Source: Codeunit41.txt:280
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: Date2
  - Incoming path 2: IF (StringPosition = 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: Date2
  - Incoming path 3: CASE 
    - Unresolved incoming values: Date2
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Time2 = 0T
- Source: Codeunit41.txt:281
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> CASE  -> CASE  -> IF (Date2 <> 0D) = True
    - Unresolved incoming values: Time2
  - Incoming path 2: IF (StringPosition = 0) = True -> CASE  -> CASE  -> IF (Date2 <> 0D) = True
    - Unresolved incoming values: Time2
  - Incoming path 3: CASE  -> IF (Date2 <> 0D) = True
    - Unresolved incoming values: Time2
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.GetSeparateDateTime

IF condition: DateTimeText IN [NowText,'NOW']
- Source: Codeunit41.txt:60
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DateTimeText, NowText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DateText = ''
- Source: Codeunit41.txt:70
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateTimeText IN [NowText,'NOW']) = True
    - Unresolved incoming values: DateText
  - Incoming path 2: IF (DateTimeText IN [NowText,'NOW']) = False
    - Unresolved incoming values: DateText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MakeDateText(DateText) = 0
- Source: Codeunit41.txt:73
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateTimeText IN [NowText,'NOW']) = True -> IF (DateText = '') = True
    - Unresolved incoming values: DateText
  - Incoming path 2: IF (DateTimeText IN [NowText,'NOW']) = False -> IF (DateText = '') = True
    - Unresolved incoming values: DateText
  - Incoming path 3: IF (DateTimeText IN [NowText,'NOW']) = True -> IF (DateText = '') = False
    - Unresolved incoming values: DateText
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT EVALUATE(Date,DateText)
- Source: Codeunit41.txt:74
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateTimeText IN [NowText,'NOW']) = True -> IF (DateText = '') = True -> IF (MakeDateText(DateText) = 0) = True
    - Unresolved incoming values: Date, DateText
  - Incoming path 2: IF (DateTimeText IN [NowText,'NOW']) = False -> IF (DateText = '') = True -> IF (MakeDateText(DateText) = 0) = True
    - Unresolved incoming values: Date, DateText
  - Incoming path 3: IF (DateTimeText IN [NowText,'NOW']) = True -> IF (DateText = '') = False -> IF (MakeDateText(DateText) = 0) = True
    - Unresolved incoming values: Date, DateText
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TimeText = ''
- Source: Codeunit41.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateTimeText IN [NowText,'NOW']) = True -> IF (DateText = '') = True -> IF (MakeDateText(DateText) = 0) = True -> IF (NOT EVALUATE(Date,DateText)) = True
    - Unresolved incoming values: TimeText
  - Incoming path 2: IF (DateTimeText IN [NowText,'NOW']) = False -> IF (DateText = '') = True -> IF (MakeDateText(DateText) = 0) = True -> IF (NOT EVALUATE(Date,DateText)) = True
    - Unresolved incoming values: TimeText
  - Incoming path 3: IF (DateTimeText IN [NowText,'NOW']) = True -> IF (DateText = '') = False -> IF (MakeDateText(DateText) = 0) = True -> IF (NOT EVALUATE(Date,DateText)) = True
    - Unresolved incoming values: TimeText
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MakeTimeText(TimeText) = 0
- Source: Codeunit41.txt:80
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateTimeText IN [NowText,'NOW']) = True -> IF (DateText = '') = True -> IF (MakeDateText(DateText) = 0) = True -> IF (NOT EVALUATE(Date,DateText)) = True -> IF (TimeText = '') = True
    - Unresolved incoming values: TimeText
  - Incoming path 2: IF (DateTimeText IN [NowText,'NOW']) = False -> IF (DateText = '') = True -> IF (MakeDateText(DateText) = 0) = True -> IF (NOT EVALUATE(Date,DateText)) = True -> IF (TimeText = '') = True
    - Unresolved incoming values: TimeText
  - Incoming path 3: IF (DateTimeText IN [NowText,'NOW']) = True -> IF (DateText = '') = False -> IF (MakeDateText(DateText) = 0) = True -> IF (NOT EVALUATE(Date,DateText)) = True -> IF (TimeText = '') = True
    - Unresolved incoming values: TimeText
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EVALUATE(Time,TimeText)
- Source: Codeunit41.txt:81
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateTimeText IN [NowText,'NOW']) = True -> IF (DateText = '') = True -> IF (MakeDateText(DateText) = 0) = True -> IF (NOT EVALUATE(Date,DateText)) = True -> IF (TimeText = '') = True -> IF (MakeTimeText(TimeText) = 0) = True
    - Unresolved incoming values: Time, TimeText
  - Incoming path 2: IF (DateTimeText IN [NowText,'NOW']) = False -> IF (DateText = '') = True -> IF (MakeDateText(DateText) = 0) = True -> IF (NOT EVALUATE(Date,DateText)) = True -> IF (TimeText = '') = True -> IF (MakeTimeText(TimeText) = 0) = True
    - Unresolved incoming values: Time, TimeText
  - Incoming path 3: IF (DateTimeText IN [NowText,'NOW']) = True -> IF (DateText = '') = False -> IF (MakeDateText(DateText) = 0) = True -> IF (NOT EVALUATE(Date,DateText)) = True -> IF (TimeText = '') = True -> IF (MakeTimeText(TimeText) = 0) = True
    - Unresolved incoming values: Time, TimeText
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateText

IF condition: NOT FindText(PartOfText,DateText,Position,Length)
- Source: Codeunit41.txt:95
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PartOfText, DateText, Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PartOfText
- Source: Codeunit41.txt:97
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position > Length
- Source: Codeunit41.txt:107
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FindText(PartOfText,DateText,Position,Length)) = True -> CASE PartOfText IN (COPYSTR('TODAY',1,STRLEN(PartOfText)),COPYSTR(TodayText,1,STRLEN(PartOfText)))
    - Unresolved incoming values: Position, Length
  - Incoming path 2: IF (NOT FindText(PartOfText,DateText,Position,Length)) = True -> CASE PartOfText IN (COPYSTR('WORKDATE',1,STRLEN(PartOfText)),COPYSTR(WorkdateText,1,STRLEN(PartOfText)))
    - Unresolved incoming values: Position, Length
  - Incoming path 3: IF (NOT FindText(PartOfText,DateText,Position,Length)) = True -> CASE PartOfText unmatched
    - Unresolved incoming values: Position, Length
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeTimeText

IF condition: NOT FindText(PartOfText,TimeText,Position,Length)
- Source: Codeunit41.txt:123
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PartOfText, TimeText, Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PartOfText <> COPYSTR(TimeText,1,STRLEN(PartOfText))
- Source: Codeunit41.txt:125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FindText(PartOfText,TimeText,Position,Length)) = True
    - Unresolved incoming values: PartOfText, TimeText
  - Incoming path 2: IF (NOT FindText(PartOfText,TimeText,Position,Length)) = False
    - Unresolved incoming values: PartOfText, TimeText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position <= Length
- Source: Codeunit41.txt:129
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FindText(PartOfText,TimeText,Position,Length)) = True -> IF (PartOfText <> COPYSTR(TimeText,1,STRLEN(PartOfText))) = True
    - Unresolved incoming values: Position, Length
  - Incoming path 2: IF (NOT FindText(PartOfText,TimeText,Position,Length)) = False -> IF (PartOfText <> COPYSTR(TimeText,1,STRLEN(PartOfText))) = True
    - Unresolved incoming values: Position, Length
  - Incoming path 3: IF (NOT FindText(PartOfText,TimeText,Position,Length)) = True -> IF (PartOfText <> COPYSTR(TimeText,1,STRLEN(PartOfText))) = False
    - Unresolved incoming values: Position, Length
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 81 — Gen. Journal Line | INSERT | 1 | 0 |
| Table 112 — Sales Invoice Header | MODIFY | 1 | 1 |
| Table 270 — Bank Account | MODIFY | 1 | 0 |
| Table 311 — Sales & Receivables Setup | MODIFY | 1 | 1 |
| Table 81 — Gen. Journal Line | MODIFY | 2 | 0 |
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
| Table 21 — Cust. Ledger Entry | VALIDATE | 1 | 1 |
| Table 81 — Gen. Journal Line | VALIDATE | 4 | 0 |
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

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 313.AmountToWords | ADDED | Report 1401.InitTextVariable | MODIFIED_STANDARD |
| Report 1401.FormatNoTextCent | ADDED | Report 1401.AddToNoText | CHANGED |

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

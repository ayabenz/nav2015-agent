# NAV Business Process: Report 50182

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50182`
- Maximum call depth: `5`
- Procedures discovered: `8`
- CALL edges: `12`
- Procedures with condition analysis: `8`
- Table metadata loaded: `15`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 8 |
| Call edges | 12 |
| Tables referenced | 9 |
| Unresolved call targets | 0 |
| Table usage READ | 17 |
| Table usage REF | 6 |
| Table usage VAR | 6 |
| Source effect exit | 21 |

## 3. Procedure call paths

### Codeunit 1.MakeDateTimeFilter

- Depth: 1
- Call path: Report 50182 → Codeunit 1.MakeDateTimeFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1.txt:108` — `EXIT(TextManagement.MakeDateTimeFilter(DateTimeFilterText));`

---

### Codeunit 41.MakeDateTimeFilter

- Depth: 2
- Call path: Report 50182 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:241` — `EXIT(0);`

---

### Codeunit 41.MakeDateTimeFilter2

- Depth: 3
- Call path: Report 50182 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter2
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
- Call path: Report 50182 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter → Codeunit 41.ReadCharacter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 41.ReadUntilCharacter

- Depth: 3
- Call path: Report 50182 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter → Codeunit 41.ReadUntilCharacter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 41.GetSeparateDateTime

- Depth: 4
- Call path: Report 50182 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter2 → Codeunit 41.GetSeparateDateTime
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
- Call path: Report 50182 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter2 → Codeunit 41.GetSeparateDateTime → Codeunit 41.MakeDateText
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
- Call path: Report 50182 → Codeunit 1.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter → Codeunit 41.MakeDateTimeFilter2 → Codeunit 41.GetSeparateDateTime → Codeunit 41.MakeTimeText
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
| Table 50 — Accounting Period | READ | 11 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 78 — Printer Selection | READ | 4 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 9150 — My Customer | REF | 2 | 0 |
| Table 9151 — My Vendor | REF | 2 | 0 |
| Table 9152 — My Item | REF | 2 | 0 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 78 — Printer Selection | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 9650 — Custom Report Layout | VAR | 1 | 0 |
| Table 9651 — Report Layout Selection | VAR | 1 | 0 |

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

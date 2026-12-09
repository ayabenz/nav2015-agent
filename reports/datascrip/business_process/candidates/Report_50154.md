# NAV Business Process: Report 50154

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50154`
- Maximum call depth: `5`
- Procedures discovered: `12`
- CALL edges: `18`
- Procedures with condition analysis: `12`
- Table metadata loaded: `15`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 12 |
| Call edges | 18 |
| Tables referenced | 14 |
| Unresolved call targets | 0 |
| Table usage READ | 38 |
| Table usage REF | 6 |
| Table usage SOURCE | 4 |
| Table usage VAR | 10 |
| Source effect error | 1 |
| Source effect exit | 21 |
| Source effect record_filter | 17 |
| Source effect record_lookup | 4 |

## 3. Procedure call paths

### Report 50154.ExistTransactionItemResource

- Depth: 0
- Call path: Report 50154.ExistTransactionItemResource
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 156 | READ | 2 |
| Table 27 | READ | 2 |
| Table 50016 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50154.txt:557-559` — `WITH LSalesItem DO
      BEGIN
         LSalesItem.RESET;`
- **record_filter** — IF (PPostingDate <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50154.txt:561` — `LSalesItem.SETFILTER("Posting Date",PPostingDate);`
- **record_filter** — IF (PEliminasiJG) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50154.txt:565` — `LSalesItem.SETFILTER("Customer No.",'<>20296');`
- **record_filter** — IF (PItemResNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50154.txt:568` — `LSalesItem.SETFILTER("Item/Resource No.",PItemResNo);`
- **exit** — IF (PItemResNo <> '') THEN → IF (LSalesItem.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50154.txt:570` — `EXIT(TRUE)`
- **exit** — IF (PItemResNo <> '') THEN → IF (LSalesItem.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50154.txt:572` — `EXIT(FALSE);`
- **record_filter** — IF (PItemResNo <> '') ELSE → IF (LResource.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50154.txt:610-611` — `REPEAT
                     LSalesItem.SETFILTER("Item/Resource No.",LResource."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50154.txt:617` — `EXIT(LVb_Exist);`

---

### Report 50154.SetValueReport

- Depth: 0
- Call path: Report 50154.SetValueReport
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50016 | READ | 9 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50154.txt:486` — `LSalesItem.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50154.txt:487` — `LSalesItem.SETRANGE(Type,PType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50154.txt:488` — `LSalesItem.SETFILTER("Item Category Code",ItemCatCodeFilter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50154.txt:489` — `LSalesItem.SETFILTER("Product Group Code",ProdGroupCodeFilter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50154.txt:490` — `LSalesItem.SETFILTER("Item/Resource No.",PItemResNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50154.txt:491` — `LSalesItem.SETFILTER("Posting Date",DateFilter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50154.txt:492` — `LSalesItem.SETFILTER("Customer No.",CustomerNoFilter);`
- **record_filter** — IF (EliminasiJG) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50154.txt:496` — `LSalesItem.SETFILTER("Customer No.",'<>20296');`

---

### Codeunit 1.MakeDateFilter

- Depth: 1
- Call path: Report 50154 → Codeunit 1.MakeDateFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1.txt:113` — `EXIT(TextManagement.MakeDateFilter(DateFilterText));`

---

### Codeunit 41.MakeDateFilter

- Depth: 2
- Call path: Report 50154 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — IF (DateFilterText = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:300` — `EXIT(0);`
- **exit** — IF (StringPosition = 0) THEN → IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:305` — `EXIT(i);`
- **exit** — IF (StringPosition = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:311` — `EXIT(0);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:317` — `EXIT(i);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:326` — `EXIT(StringPosition + i - 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:331` — `EXIT(0);`

---

### Codeunit 41.MakeDateFilter2

- Depth: 3
- Call path: Report 50154 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:404` — `EXIT(Position);`

---

### Codeunit 41.ReadCharacter

- Depth: 3
- Call path: Report 50154 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.ReadCharacter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 41.FindDate

- Depth: 4
- Call path: Report 50154 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:543` — `EXIT(TRUE);`

---

### Codeunit 41.FindDates

- Depth: 4
- Call path: Report 50154 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindDates
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:559` — `EXIT(TRUE);`

---

### Codeunit 41.FindPeriod

- Depth: 4
- Call path: Report 50154 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — IF (FindYear) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:491` — `AccountingPeriod.SETRANGE("New Fiscal Year",TRUE)`
- **record_filter** — IF (FindYear) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:493` — `AccountingPeriod.SETRANGE("New Fiscal Year");`
- **record_lookup** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN → IF (FindYear) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:503` — `AccountingPeriod.FINDFIRST`
- **record_filter** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN → IF (FindYear) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:505` — `AccountingPeriod.SETRANGE("New Fiscal Year",TRUE);`
- **record_lookup** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN → IF (FindYear) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:507` — `AccountingPeriod.FIND('=<');`
- **record_filter** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN → IF (FindYear) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:508` — `AccountingPeriod.SETRANGE("New Fiscal Year");`
- **record_lookup** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:513` — `AccountingPeriod.FIND('=<');`
- **exit** — IF (Sign = '') ELSE → IF (NOT ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:517` — `EXIT(TRUE);`
- **record_lookup** — IF (Sign = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:521` — `AccountingPeriod.FIND('=<');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:532` — `EXIT(TRUE);`

---

### Codeunit 41.FindText

- Depth: 4
- Call path: Report 50154 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Position = Position2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:569` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:571` — `EXIT(TRUE);`

---

### Codeunit 41.ReadNumeral

- Depth: 5
- Call path: Report 50154 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindPeriod → Codeunit 41.ReadNumeral
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Position2 = Position) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:591` — `EXIT(FALSE);`
- **error** — IF ((Numeral < 1) OR (Numeral > 999)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:597` — `ERROR(NumeralOutOfRangeError);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:598` — `EXIT(TRUE);`

---

### Codeunit 41.ReadSymbol

- Depth: 5
- Call path: Report 50154 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindPeriod → Codeunit 41.ReadSymbol
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Token <> COPYSTR(Text,Position,STRLEN(Token))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:577` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:580` — `EXIT(TRUE);`

---

## 4. Condition-to-data lineage

### Report 50154.ExistTransactionItemResource

IF condition: PPostingDate <> ''
- Source: Report50154.txt:560
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PPostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PEliminasiJG
- Source: Report50154.txt:562
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PPostingDate <> '') = True
    - Unresolved incoming values: PEliminasiJG
  - Incoming path 2: IF (PPostingDate <> '') = False
    - Unresolved incoming values: PEliminasiJG
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PItemResNo <> ''
- Source: Report50154.txt:566
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PPostingDate <> '') = True -> IF (PEliminasiJG) = True
    - Unresolved incoming values: PItemResNo
  - Incoming path 2: IF (PPostingDate <> '') = False -> IF (PEliminasiJG) = True
    - Unresolved incoming values: PItemResNo
  - Incoming path 3: IF (PPostingDate <> '') = True -> IF (PEliminasiJG) = False
    - Unresolved incoming values: PItemResNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesItem.FINDFIRST
- Source: Report50154.txt:569
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PPostingDate <> '') = True -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = True
    - Unresolved incoming values: LSalesItem.FINDFIRST
  - Incoming path 2: IF (PPostingDate <> '') = False -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = True
    - Unresolved incoming values: LSalesItem.FINDFIRST
  - Incoming path 3: IF (PPostingDate <> '') = True -> IF (PEliminasiJG) = False -> IF (PItemResNo <> '') = True
    - Unresolved incoming values: LSalesItem.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PType
- Source: Report50154.txt:577
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GETFILTER("Global Dimension 1 Code") <> ''
- Source: Report50154.txt:603
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PPostingDate <> '') = True -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item)
  - Incoming path 2: IF (PPostingDate <> '') = True -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType unmatched
  - Incoming path 3: IF (PPostingDate <> '') = False -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PItemCategory <> ''
- Source: Report50154.txt:605
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PPostingDate <> '') = True -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item) -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True
    - Unresolved incoming values: PItemCategory
  - Incoming path 2: IF (PPostingDate <> '') = True -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType unmatched -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True
    - Unresolved incoming values: PItemCategory
  - Incoming path 3: IF (PPostingDate <> '') = False -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item) -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True
    - Unresolved incoming values: PItemCategory
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PProductGroup <> ''
- Source: Report50154.txt:607
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PPostingDate <> '') = True -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item) -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (PItemCategory <> '') = True
    - Unresolved incoming values: PProductGroup
  - Incoming path 2: IF (PPostingDate <> '') = True -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType unmatched -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (PItemCategory <> '') = True
    - Unresolved incoming values: PProductGroup
  - Incoming path 3: IF (PPostingDate <> '') = False -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item) -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (PItemCategory <> '') = True
    - Unresolved incoming values: PProductGroup
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResource.FIND('-')
- Source: Report50154.txt:609
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item) -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (PItemCategory <> '') = True -> IF (PProductGroup <> '') = True
  - Incoming path 2: IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType unmatched -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (PItemCategory <> '') = True -> IF (PProductGroup <> '') = True
  - Incoming path 3: IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item) -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (PItemCategory <> '') = True -> IF (PProductGroup <> '') = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesItem.FINDFIRST
- Source: Report50154.txt:612
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item) -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (PItemCategory <> '') = True -> IF (PProductGroup <> '') = True -> IF (LResource.FIND('-')) = True
    - Unresolved incoming values: LSalesItem.FINDFIRST
  - Incoming path 2: IF (PItemResNo <> '') = False -> CASE PType unmatched -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (PItemCategory <> '') = True -> IF (PProductGroup <> '') = True -> IF (LResource.FIND('-')) = True
    - Unresolved incoming values: LSalesItem.FINDFIRST
  - Incoming path 3: IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item) -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (PItemCategory <> '') = True -> IF (PProductGroup <> '') = True -> IF (LResource.FIND('-')) = True
    - Unresolved incoming values: LSalesItem.FINDFIRST
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50154.SetValueReport

IF condition: EliminasiJG
- Source: Report50154.txt:493
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EliminasiJG
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesItem.FINDFIRST
- Source: Report50154.txt:497
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EliminasiJG) = True
    - Unresolved incoming values: LSalesItem.FINDFIRST
  - Incoming path 2: IF (EliminasiJG) = False
    - Unresolved incoming values: LSalesItem.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PACY
- Source: Report50154.txt:504
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EliminasiJG) = True -> IF (LSalesItem.FINDFIRST) = True
    - Unresolved incoming values: PACY
  - Incoming path 2: IF (EliminasiJG) = False -> IF (LSalesItem.FINDFIRST) = True
    - Unresolved incoming values: PACY
  - Incoming path 3: IF (EliminasiJG) = True -> IF (LSalesItem.FINDFIRST) = False
    - Unresolved incoming values: PACY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateFilter

IF condition: DateFilterText = ''
- Source: Codeunit41.txt:299
- Assignment provenance: path_specific; symbolic only, not evaluated
    - DateFilterText := DELCHR(DateFilterText,'<>') (source line 298)
      - Depends on DateFilterText assigned DELCHR(DateFilterText,'<>') at line 298
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StringPosition = 0
- Source: Codeunit41.txt:302
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True
    - StringPosition := STRPOS(DateFilterText,'..') (source line 301)
      - Upstream DateFilterText has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False
    - StringPosition := STRPOS(DateFilterText,'..') (source line 301)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: Codeunit41.txt:304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 303)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 303)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Codeunit41.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False
    - Unresolved incoming values: OK
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date1 = Date2
- Source: Codeunit41.txt:307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True
    - Unresolved incoming values: Date1, Date2
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True
    - Unresolved incoming values: Date1, Date2
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True
    - Unresolved incoming values: Date1, Date2
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: Codeunit41.txt:316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 315)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 315)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 315)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Codeunit41.txt:318
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: Codeunit41.txt:325
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 324)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 324)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 324)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Codeunit41.txt:327
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateFilter2

IF condition: EVALUATE(DateFormula,DateFilterText)
- Source: Codeunit41.txt:342
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DateFormula, DateFilterText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position = 0
- Source: Codeunit41.txt:347
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = False
    - Position := STRPOS(DateFilterText,'+') (source line 346)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position > 0
- Source: Codeunit41.txt:350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True
    - Position := STRPOS(DateFilterText,'-') (source line 348)
      - Upstream DateFilterText has no tracked assignment on this path
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False
    - Position := STRPOS(DateFilterText,'+') (source line 346)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EVALUATE(DateFormula,RemainderOfText)
- Source: Codeunit41.txt:352
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True -> IF (Position > 0) = True
    - RemainderOfText := DELCHR(COPYSTR(DateFilterText,Position)) (source line 351)
      - Upstream DateFilterText has no tracked assignment on this path
      - Upstream Position has no tracked assignment on this path
    - Unresolved incoming values: DateFormula
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False -> IF (Position > 0) = True
    - RemainderOfText := DELCHR(COPYSTR(DateFilterText,Position)) (source line 351)
      - Upstream DateFilterText has no tracked assignment on this path
      - Upstream Position has no tracked assignment on this path
    - Unresolved incoming values: DateFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PartOfText <> ''
- Source: Codeunit41.txt:363
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = True
    - Unresolved incoming values: PartOfText
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True
    - Unresolved incoming values: PartOfText
  - Incoming path 3: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True
    - Unresolved incoming values: PartOfText
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PartOfText
- Source: Codeunit41.txt:364
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DateFilterText <> '') AND EVALUATE(Date1,DateFilterText)
- Source: Codeunit41.txt:387
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = False
    - Unresolved incoming values: DateFilterText, Date1
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True -> IF (PartOfText <> '') = False
    - Unresolved incoming values: DateFilterText, Date1
  - Incoming path 3: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True -> IF (PartOfText <> '') = False
    - Unresolved incoming values: DateFilterText, Date1
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainderOfText <> ''
- Source: Codeunit41.txt:392
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = False -> IF ((DateFilterText <> '') AND EVALUATE(Date1,DateFilterText)) = False
    - Unresolved incoming values: RemainderOfText
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True -> IF (PartOfText <> '') = False -> IF ((DateFilterText <> '') AND EVALUATE(Date1,DateFilterText)) = False
    - Unresolved incoming values: RemainderOfText
  - Incoming path 3: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True -> IF (PartOfText <> '') = False -> IF ((DateFilterText <> '') AND EVALUATE(Date1,DateFilterText)) = False
    - Unresolved incoming values: RemainderOfText
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK AND (RemainderOfText <> '')
- Source: Codeunit41.txt:400
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = True -> CASE PartOfText IN (COPYSTR('PERIOD',1,STRLEN(PartOfText)),COPYSTR(PeriodText,1,STRLEN(PartOfText)))
    - Unresolved incoming values: OK, RemainderOfText
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = True -> CASE PartOfText IN (COPYSTR('YEAR',1,STRLEN(PartOfText)),COPYSTR(YearText,1,STRLEN(PartOfText)))
    - Unresolved incoming values: OK, RemainderOfText
  - Incoming path 3: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = True -> CASE PartOfText IN (COPYSTR('TODAY',1,STRLEN(PartOfText)),COPYSTR(TodayText,1,STRLEN(PartOfText)))
    - Unresolved incoming values: OK, RemainderOfText
  - 95 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.FindDate

IF condition: Position > Length
- Source: Codeunit41.txt:541
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.FindDates

IF condition: Position > Length
- Source: Codeunit41.txt:557
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.FindPeriod

IF condition: FindYear
- Source: Codeunit41.txt:490
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FindYear
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadSymbol('+',DateFilterText,Position,Length)
- Source: Codeunit41.txt:495
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True
    - Unresolved incoming values: DateFilterText, Position, Length
  - Incoming path 2: IF (FindYear) = False
    - Unresolved incoming values: DateFilterText, Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadSymbol('-',DateFilterText,Position,Length)
- Source: Codeunit41.txt:498
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False
    - Unresolved incoming values: DateFilterText, Position, Length
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False
    - Unresolved incoming values: DateFilterText, Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sign = ''
- Source: Codeunit41.txt:500
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True
    - Sign := '+' (source line 496)
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True
    - Sign := '+' (source line 496)
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True
    - Sign := '-' (source line 499)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadNumeral(Numeral,DateFilterText,Position,Length)
- Source: Codeunit41.txt:501
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindYear
- Source: Codeunit41.txt:502
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: FindYear
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: FindYear
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: FindYear
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReadNumeral(Numeral,DateFilterText,Position,Length)
- Source: Codeunit41.txt:516
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sign = '-'
- Source: Codeunit41.txt:518
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False -> IF (NOT ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: Sign
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False -> IF (NOT ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: Sign
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False -> IF (NOT ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: Sign
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountingPeriod.NEXT = 0
- Source: Codeunit41.txt:525
- Table field references:
  - AccountingPeriod.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True
    - Unresolved incoming values: AccountingPeriod.NEXT
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True
    - Unresolved incoming values: AccountingPeriod.NEXT
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True
    - Unresolved incoming values: AccountingPeriod.NEXT
  - 39 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position > Length
- Source: Codeunit41.txt:530
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True -> IF (AccountingPeriod.NEXT = 0) = True
    - Unresolved incoming values: Position, Length
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True -> IF (AccountingPeriod.NEXT = 0) = True
    - Unresolved incoming values: Position, Length
  - Incoming path 3: IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True -> IF (AccountingPeriod.NEXT = 0) = True
    - Unresolved incoming values: Position, Length
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.FindText

IF condition: Position = Position2
- Source: Codeunit41.txt:568
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position, Position2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.ReadNumeral

IF condition: Position2 = Position
- Source: Codeunit41.txt:590
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position2, Position
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Numeral < 1) OR (Numeral > 999)
- Source: Codeunit41.txt:596
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Position2 = Position) = True
    - Unresolved incoming values: Numeral
  - Incoming path 2: IF (Position2 = Position) = False
    - Unresolved incoming values: Numeral
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.ReadSymbol

IF condition: Token <> COPYSTR(Text,Position,STRLEN(Token))
- Source: Codeunit41.txt:576
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Token, Text, Position
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 156 — Resource | READ | 2 | 1 |
| Table 27 — Item | READ | 2 | 1 |
| Table 50 — Accounting Period | READ | 11 | 0 |
| Table 50016 — Sales Item Customer Register | READ | 17 | 1 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 78 — Printer Selection | READ | 4 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 9150 — My Customer | REF | 2 | 0 |
| Table 9151 — My Vendor | REF | 2 | 0 |
| Table 9152 — My Item | REF | 2 | 0 |
| Table 156 — Resource | SOURCE | 1 | 1 |
| Table 27 — Item | SOURCE | 1 | 1 |
| Table 5722 — Item Category | SOURCE | 1 | 1 |
| Table 5723 — Product Group | SOURCE | 1 | 1 |
| Table 156 — Resource | VAR | 1 | 1 |
| Table 27 — Item | VAR | 1 | 1 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 50016 — Sales Item Customer Register | VAR | 2 | 1 |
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

# NAV Business Process: Report 50154

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50154`
- Maximum call depth: `2`
- Procedures discovered: `4`
- CALL edges: `4`
- Procedures with condition analysis: `4`
- Table metadata loaded: `10`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 4 |
| Call edges | 4 |
| Tables referenced | 14 |
| Unresolved call targets | 0 |
| Table usage READ | 38 |
| Table usage REF | 6 |
| Table usage SOURCE | 4 |
| Table usage VAR | 10 |
| Source effect exit | 10 |
| Source effect record_filter | 13 |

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
  - Evidence: `AllObjects.txt:2186241-2186243` — `WITH LSalesItem DO
      BEGIN
         LSalesItem.RESET;`
- **record_filter** — IF (PPostingDate <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186245` — `LSalesItem.SETFILTER("Posting Date",PPostingDate);`
- **record_filter** — IF (PEliminasiJG) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186249` — `LSalesItem.SETFILTER("Customer No.",'<>20296');`
- **record_filter** — IF (PItemResNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186252` — `LSalesItem.SETFILTER("Item/Resource No.",PItemResNo);`
- **exit** — IF (PItemResNo <> '') THEN → IF (LSalesItem.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186254` — `EXIT(TRUE)`
- **exit** — IF (PItemResNo <> '') THEN → IF (LSalesItem.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186256` — `EXIT(FALSE);`
- **record_filter** — IF (PItemResNo <> '') ELSE → IF (LResource.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186294-2186295` — `REPEAT
                     LSalesItem.SETFILTER("Item/Resource No.",LResource."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186301` — `EXIT(LVb_Exist);`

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
  - Evidence: `AllObjects.txt:2186170` — `LSalesItem.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186171` — `LSalesItem.SETRANGE(Type,PType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186172` — `LSalesItem.SETFILTER("Item Category Code",ItemCatCodeFilter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186173` — `LSalesItem.SETFILTER("Product Group Code",ProdGroupCodeFilter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186174` — `LSalesItem.SETFILTER("Item/Resource No.",PItemResNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186175` — `LSalesItem.SETFILTER("Posting Date",DateFilter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186176` — `LSalesItem.SETFILTER("Customer No.",CustomerNoFilter);`
- **record_filter** — IF (EliminasiJG) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2186180` — `LSalesItem.SETFILTER("Customer No.",'<>20296');`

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
  - Evidence: `AllObjects.txt:2743879` — `EXIT(TextManagement.MakeDateFilter(DateFilterText));`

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
  - Evidence: `AllObjects.txt:2761351` — `EXIT(0);`
- **exit** — IF (StringPosition = 0) THEN → IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761356` — `EXIT(i);`
- **exit** — IF (StringPosition = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761362` — `EXIT(0);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761368` — `EXIT(i);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761377` — `EXIT(StringPosition + i - 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761382` — `EXIT(0);`

---

## 4. Condition-to-data lineage

### Report 50154.ExistTransactionItemResource

IF condition: PPostingDate <> ''
- Source: AllObjects.txt:2186244
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PPostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PEliminasiJG
- Source: AllObjects.txt:2186246
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PPostingDate <> '') = True
    - Unresolved incoming values: PEliminasiJG
  - Incoming path 2: IF (PPostingDate <> '') = False
    - Unresolved incoming values: PEliminasiJG
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PItemResNo <> ''
- Source: AllObjects.txt:2186250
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
- Source: AllObjects.txt:2186253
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
- Source: AllObjects.txt:2186261
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GETFILTER("Global Dimension 1 Code") <> ''
- Source: AllObjects.txt:2186287
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PPostingDate <> '') = True -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item)
  - Incoming path 2: IF (PPostingDate <> '') = True -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType unmatched
  - Incoming path 3: IF (PPostingDate <> '') = False -> IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PItemCategory <> ''
- Source: AllObjects.txt:2186289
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
- Source: AllObjects.txt:2186291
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
- Source: AllObjects.txt:2186293
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item) -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (PItemCategory <> '') = True -> IF (PProductGroup <> '') = True
  - Incoming path 2: IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType unmatched -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (PItemCategory <> '') = True -> IF (PProductGroup <> '') = True
  - Incoming path 3: IF (PEliminasiJG) = True -> IF (PItemResNo <> '') = False -> CASE PType IN (PType::Item) -> IF (GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (PItemCategory <> '') = True -> IF (PProductGroup <> '') = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesItem.FINDFIRST
- Source: AllObjects.txt:2186296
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
- Source: AllObjects.txt:2186177
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EliminasiJG
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesItem.FINDFIRST
- Source: AllObjects.txt:2186181
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EliminasiJG) = True
    - Unresolved incoming values: LSalesItem.FINDFIRST
  - Incoming path 2: IF (EliminasiJG) = False
    - Unresolved incoming values: LSalesItem.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PACY
- Source: AllObjects.txt:2186188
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
- Source: AllObjects.txt:2761350
- Assignment provenance: path_specific; symbolic only, not evaluated
    - DateFilterText := DELCHR(DateFilterText,'<>') (source line 2761349)
      - Depends on DateFilterText assigned DELCHR(DateFilterText,'<>') at line 2761349
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StringPosition = 0
- Source: AllObjects.txt:2761353
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True
    - StringPosition := STRPOS(DateFilterText,'..') (source line 2761352)
      - Upstream DateFilterText has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False
    - StringPosition := STRPOS(DateFilterText,'..') (source line 2761352)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: AllObjects.txt:2761355
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 2761354)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 2761354)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: AllObjects.txt:2761357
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
- Source: AllObjects.txt:2761358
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
- Source: AllObjects.txt:2761367
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 2761366)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 2761366)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 2761366)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: AllObjects.txt:2761369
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
- Source: AllObjects.txt:2761376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 2761375)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 2761375)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 2761375)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: AllObjects.txt:2761378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - 109 additional incoming paths omitted.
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

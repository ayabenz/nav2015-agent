# NAV Business Process: Page 5

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 5`
- Maximum call depth: `5`
- Procedures discovered: `10`
- CALL edges: `8`
- Procedures with condition analysis: `10`
- Table metadata loaded: `28`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 10 |
| Call edges | 8 |
| Tables referenced | 28 |
| Unresolved call targets | 0 |
| Table usage MODIFY | 6 |
| Table usage READ | 39 |
| Table usage RELATION | 3 |
| Table usage SOURCE | 1 |
| Table usage VAR | 36 |
| Table usage WRITE | 6 |
| Source effect exit | 8 |
| Source effect record_lookup | 5 |

## 3. Procedure call paths

### Page 5.GetCurrency

- Depth: 0
- Call path: Page 5.GetCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5.GetSelectionFilter

- Depth: 0
- Call path: Page 5.GetSelectionFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page5.txt:207` — `EXIT(SelectionFilterManagement.GetSelectionFilterForCurrency(Currency));`

---

### Codeunit 46.GetSelectionFilterForCurrency

- Depth: 1
- Call path: Page 5.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCurrency
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:97` — `EXIT(GetSelectionFilter(RecRef,Currency.FIELDNO(Code)));`

---

### Report 34.SetCurrency

- Depth: 1
- Call path: Page 5 → Report 34.SetCurrency
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report34.txt:354` — `EXIT;`

---

### Table 330.GetCurrentCurrencyFactor

- Depth: 1
- Call path: Page 5 → Table 330.GetCurrentCurrencyFactor
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (FINDLAST) THEN → IF ("Relational Exch. Rate Amount" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:555` — `EXIT("Exchange Rate Amount" / "Relational Exch. Rate Amount")`

---

### Table 330.SetCurrentCurrencyFactor

- Depth: 1
- Call path: Page 5 → Table 330.SetCurrentCurrencyFactor
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 46.GetSelectionFilter

- Depth: 2
- Call path: Page 5.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCurrency → Codeunit 46.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:30` — `TempRecRefCount := TempRecRef.COUNT;`
- **record_lookup** — IF (TempRecRefCount > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:32` — `TempRecRef.FIND('-');`
- **record_lookup** — IF (TempRecRefCount > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:36` — `RecRef.FIND;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:67` — `EXIT(SelectionFilter);`

---

### Report 34.PageSetCurrency

- Depth: 2
- Call path: Page 5 → Report 34.SetCurrency → Report 34.PageSetCurrency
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

- **record_lookup** — IF (Currency.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report34.txt:362` — `Currency.GET(Currency.Code);`
- **record_lookup** — IF (Currency.Code <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report34.txt:368` — `GLSetup.GET;`

---

### Codeunit 46.AddQuotes

- Depth: 3
- Call path: Page 5.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCurrency → Codeunit 46.GetSelectionFilter → Codeunit 46.AddQuotes
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:73` — `EXIT('''' + inString + '''');`

---

### Report 34.CheckApplnRounding

- Depth: 3
- Call path: Page 5 → Report 34.SetCurrency → Report 34.PageSetCurrency → Report 34.CheckApplnRounding
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ColonPlace = 0) THEN → IF (OK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report34.txt:234` — `EXIT(ReturnNumber);`
- **exit** — IF (ColonPlace = 0) ELSE → IF (OK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report34.txt:239` — `EXIT(ReturnNumber);`

---

## 4. Condition-to-data lineage

### Table 330.GetCurrentCurrencyFactor

IF condition: FINDLAST
- Source: Table330.txt:553
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Exch. Rate Amount" <> 0
- Source: Table330.txt:554
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.SetCurrentCurrencyFactor

IF condition: RateForTodayExists
- Source: Table330.txt:569
- Assignment provenance: path_specific; symbolic only, not evaluated
    - RateForTodayExists := GET(CurrencyCode,TODAY) (source line 564)
      - Upstream CurrencyCode has no tracked assignment on this path
      - Upstream TODAY has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 46.GetSelectionFilter

IF condition: TempRecRefCount > 0
- Source: Codeunit46.txt:31
- Assignment provenance: path_specific; symbolic only, not evaluated
    - TempRecRefCount := TempRecRef.COUNT (source line 30)
      - Upstream TempRecRef.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempRecRef.FIND
- Source: Codeunit46.txt:47
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True
    - Unresolved incoming values: TempRecRef.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempRecRefCount = 0
- Source: Codeunit46.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False
    - TempRecRefCount := TempRecRefCount - 1 (source line 53)
      - Depends on TempRecRefCount assigned TempRecRefCount - 1 at line 53
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectionFilter <> ''
- Source: Codeunit46.txt:58
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = True
    - Unresolved incoming values: SelectionFilter
  - Incoming path 2: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = True
    - Unresolved incoming values: SelectionFilter
  - Incoming path 3: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = False
    - Unresolved incoming values: SelectionFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstRecRef = LastRecRef
- Source: Codeunit46.txt:60
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = True -> IF (SelectionFilter <> '') = True
    - Unresolved incoming values: FirstRecRef, LastRecRef
  - Incoming path 2: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = True -> IF (SelectionFilter <> '') = True
    - LastRecRef := FORMAT(FieldRef.VALUE) (source line 52)
      - Upstream FieldRef.VALUE has no tracked assignment on this path
    - Unresolved incoming values: FirstRecRef
  - Incoming path 3: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = False -> IF (SelectionFilter <> '') = True
    - LastRecRef := FORMAT(FieldRef.VALUE) (source line 52)
      - Upstream FieldRef.VALUE has no tracked assignment on this path
    - Unresolved incoming values: FirstRecRef
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempRecRefCount > 0
- Source: Codeunit46.txt:64
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = True -> IF (SelectionFilter <> '') = True -> IF (FirstRecRef = LastRecRef) = True
    - Unresolved incoming values: TempRecRefCount
  - Incoming path 2: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = True -> IF (SelectionFilter <> '') = True -> IF (FirstRecRef = LastRecRef) = True
    - Unresolved incoming values: TempRecRefCount
  - Incoming path 3: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = False -> IF (SelectionFilter <> '') = True -> IF (FirstRecRef = LastRecRef) = True
    - Unresolved incoming values: TempRecRefCount
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 34.PageSetCurrency

IF condition: Currency.Code <> ''
- Source: Report34.txt:361
- Table field references:
  - Currency -> Table 4 (Currency).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Currency.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 34.CheckApplnRounding

IF condition: ColonPlace = 0
- Source: Report34.txt:231
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ColonPlace := STRPOS(AmountDecimalPlaces,':') (source line 229)
      - Upstream AmountDecimalPlaces has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Report34.txt:233
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ColonPlace = 0) = True
    - OK := EVALUATE(ReturnNumber,AmountDecimalPlaces) (source line 232)
      - Upstream ReturnNumber has no tracked assignment on this path
      - Upstream AmountDecimalPlaces has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Report34.txt:238
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ColonPlace = 0) = False
    - OK := EVALUATE(ReturnNumber,TempAmountDecimalPlaces) (source line 237)
      - Upstream ReturnNumber has no tracked assignment on this path
      - Upstream TempAmountDecimalPlaces has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 21 — Cust. Ledger Entry | MODIFY | 1 | 0 |
| Table 25 — Vendor Ledger Entry | MODIFY | 1 | 0 |
| Table 4 — Currency | MODIFY | 2 | 0 |
| Table 98 — General Ledger Setup | MODIFY | 2 | 0 |
| Table 18 — Customer | READ | 3 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 8 | 0 |
| Table 23 — Vendor | READ | 3 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 8 | 0 |
| Table 4 — Currency | READ | 10 | 0 |
| Table 98 — General Ledger Setup | READ | 7 | 0 |
| Table 4 — Currency | RELATION | 3 | 0 |
| Table 4 — Currency | SOURCE | 1 | 0 |
| Table 1103 — Cost Type | VAR | 1 | 0 |
| Table 1110 — Cost Budget Name | VAR | 1 | 0 |
| Table 1112 — Cost Center | VAR | 1 | 0 |
| Table 1113 — Cost Object | VAR | 1 | 0 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 220 — Business Unit | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 1 | 0 |
| Table 27 — Item | VAR | 1 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 0 |
| Table 340 — Customer Discount Group | VAR | 1 | 0 |
| Table 341 — Item Discount Group | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 6 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 5071 — Campaign | VAR | 1 | 0 |
| Table 6 — Customer Price Group | VAR | 1 | 0 |
| Table 6504 — Serial No. Information | VAR | 1 | 0 |
| Table 6505 — Lot No. Information | VAR | 1 | 0 |
| Table 840 — Cash Flow Forecast | VAR | 1 | 0 |
| Table 841 — Cash Flow Account | VAR | 1 | 0 |
| Table 94 — Inventory Posting Group | VAR | 1 | 0 |
| Table 95 — G/L Budget Name | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | WRITE | 1 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 1 | 0 |
| Table 4 — Currency | WRITE | 2 | 0 |
| Table 98 — General Ledger Setup | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Page 5.GetSelectionFilter | MODIFIED_STANDARD | Codeunit 46.GetSelectionFilterForCurrency | STANDARD_UNCHANGED |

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

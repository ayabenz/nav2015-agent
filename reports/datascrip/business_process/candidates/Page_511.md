# NAV Business Process: Page 511

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 511`
- Maximum call depth: `2`
- Procedures discovered: `8`
- CALL edges: `4`
- Procedures with condition analysis: `8`
- Table metadata loaded: `3`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 8 |
| Call edges | 4 |
| Tables referenced | 3 |
| Unresolved call targets | 0 |
| Table usage READ | 2 |
| Table usage RELATION | 2 |
| Table usage VAR | 3 |
| Source effect error | 1 |
| Source effect exit | 8 |

## 3. Procedure call paths

### Page 511.GetParameter

- Depth: 0
- Call path: Page 511.GetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (UseExchRate OR NOT FAUsed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:202` — `EXIT(CurrencyFactor);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:204` — `EXIT(0);`

---

### Page 511.InitForm

- Depth: 0
- Call path: Page 511.InitForm
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:241` — `EXIT;`
- **error** — IF (RefCurrencyCode <> '') THEN → IF ((Fix <> "Fix Exchange Rate Amount"::Both) AND (Fix2 <> "Fix Exchange Rate Amount"::Both)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:291` — `ERROR(Text001,FIELDCAPTION("Fix Exchange Rate Amount"),CurrencyCode,FIELDCAPTION("Relational Currency Code"));`

---

### Page 511.SetCaption

- Depth: 0
- Call path: Page 511.SetCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 511.SetParameter

- Depth: 0
- Call path: Page 511.SetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 511.SetParameterFA

- Depth: 0
- Call path: Page 511.SetParameterFA
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 511.ShowCurrencyCode

- Depth: 0
- Call path: Page 511.ShowCurrencyCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT DoShow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:329` — `EXIT('');`
- **exit** — IF (ShowCurrency = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:331` — `EXIT(GLSetup."LCY Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:333` — `EXIT(ShowCurrency);`

---

### Table 330.ExchangeRate

- Depth: 1
- Call path: Page 511 → Table 330.ExchangeRate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:251` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:280` — `EXIT(CurrencyFactor);`

---

### Table 330.FindCurrency

- Depth: 2
- Call path: Page 511 → Table 330.ExchangeRate → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Page 511.GetParameter

IF condition: UseExchRate OR NOT FAUsed
- Source: AllObjects.txt:201
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseExchRate, FAUsed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 511.InitForm

IF condition: FINDLAST
- Source: AllObjects.txt:255
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Fix
- Source: AllObjects.txt:263
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RefCurrencyCode = ''
- Source: AllObjects.txt:268
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = False -> CASE Fix IN ("Fix Exchange Rate Amount"::Currency)
    - Unresolved incoming values: RefCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RefCurrencyCode = ''
- Source: AllObjects.txt:277
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = False -> CASE Fix IN ("Fix Exchange Rate Amount"::"Relational Currency")
    - Unresolved incoming values: RefCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RefCurrencyCode <> ''
- Source: AllObjects.txt:289
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> CASE Fix IN ("Fix Exchange Rate Amount"::Currency) -> IF (RefCurrencyCode = '') = True
    - Unresolved incoming values: RefCurrencyCode
  - Incoming path 2: IF (FINDLAST) = True -> CASE Fix IN ("Fix Exchange Rate Amount"::Currency) -> IF (RefCurrencyCode = '') = False
    - Unresolved incoming values: RefCurrencyCode
  - Incoming path 3: IF (FINDLAST) = True -> CASE Fix IN ("Fix Exchange Rate Amount"::"Relational Currency") -> IF (RefCurrencyCode = '') = True
    - Unresolved incoming values: RefCurrencyCode
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Fix <> "Fix Exchange Rate Amount"::Both) AND (Fix2 <> "Fix Exchange Rate Amount"::Both)
- Source: AllObjects.txt:290
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> CASE Fix IN ("Fix Exchange Rate Amount"::Currency) -> IF (RefCurrencyCode = '') = True -> IF (RefCurrencyCode <> '') = True
    - Fix2 := "Fix Exchange Rate Amount" (source line 260)
    - Unresolved incoming values: Fix
  - Incoming path 2: IF (FINDLAST) = True -> CASE Fix IN ("Fix Exchange Rate Amount"::Currency) -> IF (RefCurrencyCode = '') = False -> IF (RefCurrencyCode <> '') = True
    - Fix2 := "Fix Exchange Rate Amount" (source line 260)
    - Unresolved incoming values: Fix
  - Incoming path 3: IF (FINDLAST) = True -> CASE Fix IN ("Fix Exchange Rate Amount"::"Relational Currency") -> IF (RefCurrencyCode = '') = True -> IF (RefCurrencyCode <> '') = True
    - Fix2 := "Fix Exchange Rate Amount" (source line 260)
    - Unresolved incoming values: Fix
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Fix2
- Source: AllObjects.txt:292
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True -> CASE Fix IN ("Fix Exchange Rate Amount"::Currency) -> IF (RefCurrencyCode = '') = True -> IF (RefCurrencyCode <> '') = False
    - Unresolved incoming values: CurrencyCode
  - Incoming path 2: IF (FINDLAST) = True -> CASE Fix IN ("Fix Exchange Rate Amount"::Currency) -> IF (RefCurrencyCode = '') = False -> IF (RefCurrencyCode <> '') = False
    - Unresolved incoming values: CurrencyCode
  - Incoming path 3: IF (FINDLAST) = True -> CASE Fix IN ("Fix Exchange Rate Amount"::"Relational Currency") -> IF (RefCurrencyCode = '') = True -> IF (RefCurrencyCode <> '') = False
    - Unresolved incoming values: CurrencyCode
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 511.SetParameterFA

IF condition: NewFactor = 0
- Source: AllObjects.txt:209
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 511.ShowCurrencyCode

IF condition: NOT DoShow
- Source: AllObjects.txt:328
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DoShow
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowCurrency = ''
- Source: AllObjects.txt:330
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DoShow) = True
    - Unresolved incoming values: ShowCurrency
  - Incoming path 2: IF (NOT DoShow) = False
    - Unresolved incoming values: ShowCurrency
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeRate

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:250
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: AllObjects.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:269
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.FindCurrency

IF condition: (CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)
- Source: AllObjects.txt:323
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode2, CacheNo, CurrencyCode, Date2, Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: AllObjects.txt:326
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)) = False
    - Unresolved incoming values: Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 4 — Currency | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |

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

# NAV Business Process: Page 118

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 118`
- Maximum call depth: `5`
- Procedures discovered: `4`
- CALL edges: `4`
- Procedures with condition analysis: `4`
- Table metadata loaded: `9`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 4 |
| Call edges | 4 |
| Tables referenced | 9 |
| Unresolved call targets | 0 |
| Table usage MODIFY | 26 |
| Table usage READ | 223 |
| Table usage RELATION | 1 |
| Table usage VAR | 126 |
| Table usage WRITE | 26 |
| Source effect exit | 3 |
| Source effect record_filter | 10 |
| Source effect record_lookup | 2 |
| Source effect record_write | 2 |

## 3. Procedure call paths

### Codeunit 426.CalcGracePeriodCVLedgEntry

- Depth: 1
- Call path: Page 118 → Codeunit 426.CalcGracePeriodCVLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | MODIFY | 1 |
| Table 25 | MODIFY | 1 |
| Table 18 | READ | 3 |
| Table 21 | READ | 6 |
| Table 23 | READ | 3 |
| Table 25 | READ | 6 |
| Table 21 | WRITE | 1 |
| Table 25 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1034` — `Customer.SETCURRENTKEY("No.");`
- **record_filter** — IF (Customer.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1038-1040` — `REPEAT
          IF NOT Customer."Block Payment Tolerance" THEN BEGIN
            CustLedgEntry.SETCURRENTKEY("Customer No.",Open);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1041` — `CustLedgEntry.SETRANGE("Customer No.",Customer."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1042` — `CustLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1043-1045` — `CustLedgEntry.SETFILTER("Document Type",'%1|%2',
              CustLedgEntry."Document Type"::Invoice,
              CustLedgEntry."Document Type"::"Credit Memo");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1058` — `CustLedgEntry.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1063` — `Vendor.SETCURRENTKEY("No.");`
- **record_filter** — IF (Vendor.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1067-1069` — `REPEAT
          IF NOT Vendor."Block Payment Tolerance" THEN BEGIN
            VendLedgEntry.SETCURRENTKEY("Vendor No.",Open);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1070` — `VendLedgEntry.SETRANGE("Vendor No.",Vendor."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1071` — `VendLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1072-1074` — `VendLedgEntry.SETFILTER("Document Type",'%1|%2',
              VendLedgEntry."Document Type"::Invoice,
              VendLedgEntry."Document Type"::"Credit Memo");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit426.txt:1089` — `VendLedgEntry.MODIFY;`

---

### Report 34.SetCurrency

- Depth: 1
- Call path: Page 118 → Report 34.SetCurrency
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report34.txt:354` — `EXIT;`

---

### Report 34.PageSetCurrency

- Depth: 2
- Call path: Page 118 → Report 34.SetCurrency → Report 34.PageSetCurrency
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

### Report 34.CheckApplnRounding

- Depth: 3
- Call path: Page 118 → Report 34.SetCurrency → Report 34.PageSetCurrency → Report 34.CheckApplnRounding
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

### Codeunit 426.CalcGracePeriodCVLedgEntry

IF condition: Customer.FIND('-')
- Source: Codeunit426.txt:1037
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.FIND('-')
- Source: Codeunit426.txt:1047
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Customer.FIND('-')) = True
  - Incoming path 2: IF (Customer.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vendor.FIND('-')
- Source: Codeunit426.txt:1066
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Customer.FIND('-')) = True -> IF (CustLedgEntry.FIND('-')) = True
  - Incoming path 2: IF (Customer.FIND('-')) = False -> IF (CustLedgEntry.FIND('-')) = True
  - Incoming path 3: IF (Customer.FIND('-')) = True -> IF (CustLedgEntry.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.FIND('-')
- Source: Codeunit426.txt:1076
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Customer.FIND('-')) = True -> IF (CustLedgEntry.FIND('-')) = True -> IF (Vendor.FIND('-')) = True
  - Incoming path 2: IF (Customer.FIND('-')) = False -> IF (CustLedgEntry.FIND('-')) = True -> IF (Vendor.FIND('-')) = True
  - Incoming path 3: IF (Customer.FIND('-')) = True -> IF (CustLedgEntry.FIND('-')) = False -> IF (Vendor.FIND('-')) = True
  - 5 additional incoming paths omitted.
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
| Table 21 — Cust. Ledger Entry | MODIFY | 11 | 0 |
| Table 25 — Vendor Ledger Entry | MODIFY | 11 | 0 |
| Table 4 — Currency | MODIFY | 2 | 0 |
| Table 98 — General Ledger Setup | MODIFY | 2 | 0 |
| Table 18 — Customer | READ | 8 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 88 | 0 |
| Table 23 — Vendor | READ | 8 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 88 | 0 |
| Table 4 — Currency | READ | 16 | 0 |
| Table 98 — General Ledger Setup | READ | 15 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 18 — Customer | VAR | 6 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 34 | 0 |
| Table 23 — Vendor | VAR | 6 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 34 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 3 | 0 |
| Table 382 — CV Ledger Entry Buffer | VAR | 17 | 0 |
| Table 4 — Currency | VAR | 10 | 0 |
| Table 81 — Gen. Journal Line | VAR | 4 | 0 |
| Table 98 — General Ledger Setup | VAR | 12 | 0 |
| Table 21 — Cust. Ledger Entry | WRITE | 11 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 11 | 0 |
| Table 4 — Currency | WRITE | 2 | 0 |
| Table 98 — General Ledger Setup | WRITE | 2 | 0 |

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

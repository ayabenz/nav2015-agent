# NAV Business Process: XMLport 50008

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `XMLport 50008`
- Maximum call depth: `2`
- Procedures discovered: `10`
- CALL edges: `7`
- Procedures with condition analysis: `10`
- Table metadata loaded: `9`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 10 |
| Call edges | 7 |
| Tables referenced | 9 |
| Unresolved call targets | 0 |
| Table usage READ | 73 |
| Table usage SOURCE | 2 |
| Table usage VAR | 44 |
| Table usage WRITE | 8 |
| Source effect error | 2 |
| Source effect exit | 2 |
| Source effect record_calculation | 3 |
| Source effect record_filter | 10 |

## 3. Procedure call paths

### XMLport 50008.CalcCreditLimitLCY

- Depth: 0
- Call path: XMLport 50008.CalcCreditLimitLCY
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — IF ((NoCust <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50008.txt:400` — `recCust.SETRANGE("No.",NoCust);`
- **record_filter** — IF ((NoCust <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50008.txt:401` — `recCust.SETFILTER("Date Filter",'..%1',WORKDATE);`
- **record_calculation** — IF ((NoCust <> '')) THEN → IF (recCust.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50008.txt:404` — `recCust.CALCFIELDS("Balance (LCY)","Outstanding Orders (LCY)","Shipped Not Invoiced (LCY)");`
- **error** — IF ((NoCust <> '')) THEN → IF (recCust.FINDFIRST) THEN → IF (recCust."Credit Limit (LCY)" > 0) THEN → IF (CustCreditAmountLCY > recCust."Credit Limit (LCY)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50008.txt:433-440` — `ERROR('COS Melebihi Kredit Limit...'
                     + '\Balance (LCY) : '+ FORMAT(recCust."Balance (LCY)")
                     + '\Outstanding Amt. LCY : '+ FORMAT(OrderAmountTotalLCY)
                     + '\Shipped/Ret.Rcd. Not : '+ FORMAT((recCust."Shipped Not Invoiced (LCY)" - RcdNotInvdRetOrdersLCY))
                     + '\Current Amount (LCY) : '+ FORMAT(OrderAmountThisOrderLCY)
                     + '\Total Amount (LCY)   : '+ FORMAT(CustCreditAmountLCY)
                     + '\Credit Limit (LCY)   : '+ FORMAT(recCust."Credit Limit (LCY)")
                     );`

---

### XMLport 50008.CalcOverdueBalanceLCY

- Depth: 0
- Call path: XMLport 50008.CalcOverdueBalanceLCY
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50008.CalcReturnAmounts

- Depth: 0
- Call path: XMLport 50008.CalcReturnAmounts
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50008.txt:457` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50008.txt:458` — `SalesLine.SETCURRENTKEY("Document Type","Bill-to Customer No.","Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50008.txt:459` — `SalesLine.SETRANGE("Document Type",SalesLine."Document Type"::"Return Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50008.txt:460` — `SalesLine.SETRANGE("Bill-to Customer No.",NoCust);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50008.txt:461` — `SalesLine.CALCSUMS("Outstanding Amount (LCY)","Return Rcd. Not Invd. (LCY)");`

---

### XMLport 50008.SalesLineShowWarning

- Depth: 0
- Call path: XMLport 50008.SalesLineShowWarning
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50008.SelectStr2

- Depth: 0
- Call path: XMLport 50008.SelectStr2
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (SplitCounter = number) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50008.txt:499` — `ExitValue += FORMAT(options[i]);`

---

### XMLport 50008.SetNomorSO

- Depth: 0
- Call path: XMLport 50008.SetNomorSO
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50008.strReplace

- Depth: 0
- Call path: XMLport 50008.strReplace
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50008.txt:392` — `EXIT (st)`

---

### Codeunit 312.SalesLineManualCheck

- Depth: 1
- Call path: XMLport 50008 → Codeunit 312.SalesLineManualCheck
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 312.CalcReturnAmounts

- Depth: 2
- Call path: XMLport 50008 → Codeunit 312.SalesLineManualCheck → Codeunit 312.CalcReturnAmounts
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:129` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:130` — `SalesLine.SETCURRENTKEY("Document Type","Bill-to Customer No.","Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:131` — `SalesLine.SETRANGE("Document Type",SalesLine."Document Type"::"Return Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:132` — `SalesLine.SETRANGE("Bill-to Customer No.",NoCust);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:133` — `SalesLine.CALCSUMS("Outstanding Amount (LCY)","Return Rcd. Not Invd. (LCY)");`

---

### Page 343.SalesLineShowError

- Depth: 2
- Call path: XMLport 50008 → Codeunit 312.SalesLineManualCheck → Page 343.SalesLineShowError
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (SalesLineShowWarning(SalesLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:588-595` — `ERROR('COS Melebihi Kredit Limit...'
             + '\\Balance (LCY) : '+ FORMAT("Balance (LCY)")
             + '\Outstanding Amt. LCY : '+ FORMAT(OrderAmountTotalLCY)
             + '\Shipped/Ret.Rcd. Not : '+ FORMAT(ShippedRetRcdNotIndLCY)
             + '\Current Amount (LCY) : '+ FORMAT(OrderAmountThisOrderLCY)
             + '\Total Amount (LCY)   : '+ FORMAT(CustCreditAmountLCY)
             + '\Credit Limit (LCY)   : '+ FORMAT("Credit Limit (LCY)")
             );`

---

## 4. Condition-to-data lineage

### XMLport 50008.CalcCreditLimitLCY

IF condition: (NoCust <> '')
- Source: XMLPort50008.txt:399
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoCust
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: recCust.FINDFIRST
- Source: XMLPort50008.txt:402
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((NoCust <> '')) = True
    - Unresolved incoming values: recCust.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OrderAmountTotalLCY > 0)
- Source: XMLPort50008.txt:413
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((NoCust <> '')) = True -> IF (recCust.FINDFIRST) = True
    - Unresolved incoming values: OrderAmountTotalLCY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: recCust."Credit Limit (LCY)" > 0
- Source: XMLPort50008.txt:431
- Table field references:
  - recCust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((NoCust <> '')) = True -> IF (recCust.FINDFIRST) = True -> IF ((OrderAmountTotalLCY > 0)) = True
    - Unresolved incoming values: recCust."Credit Limit (LCY)"
  - Incoming path 2: IF ((NoCust <> '')) = True -> IF (recCust.FINDFIRST) = True -> IF ((OrderAmountTotalLCY > 0)) = False
    - Unresolved incoming values: recCust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustCreditAmountLCY > recCust."Credit Limit (LCY)"
- Source: XMLPort50008.txt:432
- Table field references:
  - recCust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((NoCust <> '')) = True -> IF (recCust.FINDFIRST) = True -> IF ((OrderAmountTotalLCY > 0)) = True -> IF (recCust."Credit Limit (LCY)" > 0) = True
    - CustCreditAmountLCY := recCust."Balance (LCY)" +               (recCust."Shipped Not Invoiced (LCY)" - RcdNotInvdRetOrdersLCY) +               OrderAmountTotalLCY + OrderAmountThisOrderLCY (source line 418)
      - Upstream recCust."Balance (LCY)" has no tracked assignment on this path
      - Upstream recCust."Shipped Not Invoiced (LCY)" has no tracked assignment on this path
    - Unresolved incoming values: recCust."Credit Limit (LCY)"
  - Incoming path 2: IF ((NoCust <> '')) = True -> IF (recCust.FINDFIRST) = True -> IF ((OrderAmountTotalLCY > 0)) = False -> IF (recCust."Credit Limit (LCY)" > 0) = True
    - CustCreditAmountLCY := recCust."Balance (LCY)" +               (recCust."Shipped Not Invoiced (LCY)" - RcdNotInvdRetOrdersLCY) +               OrderAmountTotalLCY + OrderAmountThisOrderLCY (source line 418)
      - Upstream recCust."Balance (LCY)" has no tracked assignment on this path
      - Upstream recCust."Shipped Not Invoiced (LCY)" has no tracked assignment on this path
    - Unresolved incoming values: recCust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50008.SelectStr2

IF condition: SplitCounter = number
- Source: XMLPort50008.txt:498
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SplitCounter, number
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.SalesLineShowError

IF condition: SalesLineShowWarning(SalesLine)
- Source: Page343.txt:586
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 18 — Customer | READ | 25 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 5 | 0 |
| Table 36 — Sales Header | READ | 10 | 1 |
| Table 37 — Sales Line | READ | 23 | 1 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 8 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 0 |
| Table 18 — Customer | SOURCE | 1 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 1 |
| Table 18 — Customer | VAR | 14 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 1 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 1 |
| Table 36 — Sales Header | VAR | 6 | 1 |
| Table 37 — Sales Line | VAR | 11 | 1 |
| Table 5900 — Service Header | VAR | 3 | 0 |
| Table 5902 — Service Line | VAR | 3 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |
| Table 36 — Sales Header | WRITE | 8 | 1 |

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

# NAV Business Process: Report 50036

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50036`
- Maximum call depth: `2`
- Procedures discovered: `6`
- CALL edges: `5`
- Procedures with condition analysis: `6`
- Table metadata loaded: `0`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 6 |
| Call edges | 5 |
| Tables referenced | 11 |
| Unresolved call targets | 0 |
| Table usage READ | 72 |
| Table usage SOURCE | 2 |
| Table usage VAR | 18 |
| Source effect error | 2 |
| Source effect exit | 3 |
| Source effect record_filter | 40 |
| Source effect record_lookup | 1 |
| Source effect record_write | 2 |

## 3. Procedure call paths

### Report 50036.GetExchangeRate

- Depth: 0
- Call path: Report 50036.GetExchangeRate
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 330 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930805` — `CurrExchRate.SETCURRENTKEY("Currency Code","Starting Date");`
- **record_filter** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930807` — `CurrExchRate.SETFILTER("Currency Code",GLSetup."LCY Code")`
- **record_filter** — IF (CurrencyCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930809` — `CurrExchRate.SETFILTER("Currency Code",CurrencyCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930810` — `CurrExchRate.SETRANGE("Starting Date",0D,CurrencyDate);`
- **exit** — IF (CurrExchRate.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930812` — `EXIT(CurrExchRate."Relational Exch. Rate Amount"/CurrExchRate."Exchange Rate Amount")`
- **error** — IF (CurrExchRate.FIND('+')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930814` — `ERROR('Currency Exchange Rate must be entry first !');`

---

### Report 50036.GetMultiplicator

- Depth: 0
- Call path: Report 50036.GetMultiplicator
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 120 | READ | 4 |
| Table 122 | READ | 4 |
| Table 124 | READ | 4 |
| Table 32 | READ | 4 |
| Table 5802 | READ | 13 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930655` — `LPurchRcptHdr.SETCURRENTKEY("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930656` — `LPurchRcptHdr.SETFILTER("No.",DocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930660` — `LItemLedgerEntry.SETCURRENTKEY("Document No.","Document Type","Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930661` — `LItemLedgerEntry.SETFILTER("Document No.",LPurchRcptHdr."No.");`
- **record_filter** — IF (LItemLedgerEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930663-1930664` — `REPEAT
            LValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Source Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930665` — `LValueEntry.SETRANGE(LValueEntry."Item Ledger Entry No.",LItemLedgerEntry."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930666` — `LValueEntry.SETFILTER(LValueEntry."Source Code",'PURCHASES');`
- **record_filter** — IF (LValueEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930668-1930669` — `REPEAT
               LPurchInvHeader.SETCURRENTKEY("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930670` — `LPurchInvHeader.SETFILTER("No.",LValueEntry."Document No.");`
- **record_filter** — IF (LPurchInvHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930672-1930673` — `REPEAT
                  LPurchInvHeaderTemp.SETCURRENTKEY("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930674` — `LPurchInvHeaderTemp.SETFILTER("No.",LPurchInvHeader."No.");`
- **record_write** — IF (NOT LPurchInvHeaderTemp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930679` — `LPurchInvHeaderTemp.INSERT;`
- **record_filter** — IF (NOT LPurchInvHeaderTemp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930686` — `LValueEntry2.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (NOT LPurchInvHeaderTemp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930687` — `LValueEntry2.SETRANGE(LValueEntry2."Document No.",LPurchInvHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930715` — `LPurchCrMemoHeader.SETCURRENTKEY("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930716` — `LPurchCrMemoHeader.SETFILTER("No.",LValueEntry."Document No.");`
- **record_filter** — IF (LPurchCrMemoHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930718-1930719` — `REPEAT
                  LPurchCrMemoHeaderTemp.SETCURRENTKEY("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930720` — `LPurchCrMemoHeaderTemp.SETFILTER("No.",LPurchCrMemoHeader."No.");`
- **record_write** — IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930725` — `LPurchCrMemoHeaderTemp.INSERT;`
- **record_filter** — IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930732` — `LValueEntry2.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930733` — `LValueEntry2.SETRANGE(LValueEntry2."Document No.",LPurchCrMemoHeader."No.");`

---

### Report 50036.GetMultiplicatorItem

- Depth: 0
- Call path: Report 50036.GetMultiplicatorItem
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930774` — `LValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930775` — `LValueEntry.SETRANGE("Item Ledger Entry No.",EntryNo);`

---

### Report 50036.GetUnitFactor

- Depth: 0
- Call path: Report 50036.GetUnitFactor
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 3 |
| Table 5404 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930838` — `LItem.SETCURRENTKEY("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930839` — `LItem.SETFILTER("No.",PItemNo);`
- **record_filter** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930844` — `LItemUnitMeasure.SETCURRENTKEY("Item No.",Code);`
- **record_filter** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930845` — `LItemUnitMeasure.SETFILTER("Item No.",PItemNo);`
- **record_filter** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930846` — `LItemUnitMeasure.SETFILTER(Code,PBaseUnitMeasure);`
- **record_filter** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930849` — `LItemUnitMeasure.RESET;`
- **record_filter** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930850` — `LItemUnitMeasure.SETFILTER("Item No.",PItemNo);`
- **record_filter** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930851` — `LItemUnitMeasure.SETFILTER(Code,LItem."Base Unit of Measure");`
- **exit** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930855` — `EXIT(UnitFactorBM/UnitFactorSystem);`
- **exit** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930860` — `EXIT(1);`
- **error** — IF (LItem.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930863` — `ERROR('Item not register');`

---

### Report 50036.GetUnitPrice

- Depth: 0
- Call path: Report 50036.GetUnitPrice
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 330 | READ | 3 |
| Table 7002 | READ | 4 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930872` — `LGLSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930873-1930875` — `LItemPrice.SETCURRENTKEY
      ("Item No.","Sales Type","Responsibility Center","Sales Code",
      "Starting Date","Currency Code","Variant Code","Unit of Measure Code","Minimum Quantity");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930876` — `LItemPrice.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930877` — `LItemPrice.SETRANGE("Starting Date",0D,TODAY);`
- **record_filter** — IF (LItemPrice.FIND('+')) THEN → IF (LItemPrice."Currency Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930882` — `LCurrExcRate.SETRANGE("Starting Date",0D,TODAY);`
- **record_filter** — IF (LItemPrice.FIND('+')) THEN → IF (LItemPrice."Currency Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930883` — `LCurrExcRate.SETFILTER("Currency Code",LItemPrice."Currency Code");`

---

### Report 50036.IncludeInBM

- Depth: 0
- Call path: Report 50036.IncludeInBM
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930822` — `LItemLedgerEntry.SETCURRENTKEY("Document No.","Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1930823` — `LItemLedgerEntry.SETFILTER("Document No.",DocNo);`

---

## 4. Condition-to-data lineage

### Report 50036.GetExchangeRate

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:1930806
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrExchRate.FIND('+')
- Source: AllObjects.txt:1930811
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50036.GetMultiplicator

IF condition: LPurchRcptHdr.FINDFIRST
- Source: AllObjects.txt:1930657
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LPurchRcptHdr.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemLedgerEntry.FINDFIRST
- Source: AllObjects.txt:1930662
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LPurchRcptHdr.FINDFIRST) = True
    - Unresolved incoming values: LItemLedgerEntry.FINDFIRST
  - Incoming path 2: IF (LPurchRcptHdr.FINDFIRST) = False
    - Unresolved incoming values: LItemLedgerEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LValueEntry.FINDFIRST
- Source: AllObjects.txt:1930667
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LPurchRcptHdr.FINDFIRST) = True -> IF (LItemLedgerEntry.FINDFIRST) = True
    - Unresolved incoming values: LValueEntry.FINDFIRST
  - Incoming path 2: IF (LPurchRcptHdr.FINDFIRST) = False -> IF (LItemLedgerEntry.FINDFIRST) = True
    - Unresolved incoming values: LValueEntry.FINDFIRST
  - Incoming path 3: IF (LPurchRcptHdr.FINDFIRST) = True -> IF (LItemLedgerEntry.FINDFIRST) = False
    - Unresolved incoming values: LValueEntry.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LPurchInvHeader.FINDFIRST
- Source: AllObjects.txt:1930671
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LPurchRcptHdr.FINDFIRST) = True -> IF (LItemLedgerEntry.FINDFIRST) = True -> IF (LValueEntry.FINDFIRST) = True
    - Unresolved incoming values: LPurchInvHeader.FINDFIRST
  - Incoming path 2: IF (LPurchRcptHdr.FINDFIRST) = False -> IF (LItemLedgerEntry.FINDFIRST) = True -> IF (LValueEntry.FINDFIRST) = True
    - Unresolved incoming values: LPurchInvHeader.FINDFIRST
  - Incoming path 3: IF (LPurchRcptHdr.FINDFIRST) = True -> IF (LItemLedgerEntry.FINDFIRST) = False -> IF (LValueEntry.FINDFIRST) = True
    - Unresolved incoming values: LPurchInvHeader.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT LPurchInvHeaderTemp.FINDFIRST
- Source: AllObjects.txt:1930675
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LPurchRcptHdr.FINDFIRST) = True -> IF (LItemLedgerEntry.FINDFIRST) = True -> IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True
    - Unresolved incoming values: LPurchInvHeaderTemp.FINDFIRST
  - Incoming path 2: IF (LPurchRcptHdr.FINDFIRST) = False -> IF (LItemLedgerEntry.FINDFIRST) = True -> IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True
    - Unresolved incoming values: LPurchInvHeaderTemp.FINDFIRST
  - Incoming path 3: IF (LPurchRcptHdr.FINDFIRST) = True -> IF (LItemLedgerEntry.FINDFIRST) = False -> IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True
    - Unresolved incoming values: LPurchInvHeaderTemp.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LPurchInvHeader."Currency Factor"<>0
- Source: AllObjects.txt:1930683
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LPurchRcptHdr.FINDFIRST) = True -> IF (LItemLedgerEntry.FINDFIRST) = True -> IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True
    - Unresolved incoming values: LPurchInvHeader."Currency Factor"
  - Incoming path 2: IF (LPurchRcptHdr.FINDFIRST) = False -> IF (LItemLedgerEntry.FINDFIRST) = True -> IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True
    - Unresolved incoming values: LPurchInvHeader."Currency Factor"
  - Incoming path 3: IF (LPurchRcptHdr.FINDFIRST) = True -> IF (LItemLedgerEntry.FINDFIRST) = False -> IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True
    - Unresolved incoming values: LPurchInvHeader."Currency Factor"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LValueEntry2.FINDFIRST
- Source: AllObjects.txt:1930688
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LPurchRcptHdr.FINDFIRST) = True -> IF (LItemLedgerEntry.FINDFIRST) = True -> IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True
    - Unresolved incoming values: LValueEntry2.FINDFIRST
  - Incoming path 2: IF (LPurchRcptHdr.FINDFIRST) = False -> IF (LItemLedgerEntry.FINDFIRST) = True -> IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True
    - Unresolved incoming values: LValueEntry2.FINDFIRST
  - Incoming path 3: IF (LPurchRcptHdr.FINDFIRST) = True -> IF (LItemLedgerEntry.FINDFIRST) = False -> IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True
    - Unresolved incoming values: LValueEntry2.FINDFIRST
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: j=0
- Source: AllObjects.txt:1930703
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItemLedgerEntry.FINDFIRST) = True -> IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True
    - Unresolved incoming values: j
  - Incoming path 2: IF (LItemLedgerEntry.FINDFIRST) = True -> IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True
    - Unresolved incoming values: j
  - Incoming path 3: IF (LItemLedgerEntry.FINDFIRST) = False -> IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True
    - Unresolved incoming values: j
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LPurchCrMemoHeader.FINDFIRST
- Source: AllObjects.txt:1930717
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True
    - Unresolved incoming values: LPurchCrMemoHeader.FINDFIRST
  - Incoming path 2: IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True
    - Unresolved incoming values: LPurchCrMemoHeader.FINDFIRST
  - Incoming path 3: IF (LValueEntry.FINDFIRST) = True -> IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True
    - Unresolved incoming values: LPurchCrMemoHeader.FINDFIRST
  - 157 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT LPurchCrMemoHeaderTemp.FIND('-')
- Source: AllObjects.txt:1930721
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True
  - Incoming path 2: IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True
  - Incoming path 3: IF (LPurchInvHeader.FINDFIRST) = True -> IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True
  - 317 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LPurchCrMemoHeader."Currency Factor"<>0
- Source: AllObjects.txt:1930729
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True
    - Unresolved incoming values: LPurchCrMemoHeader."Currency Factor"
  - Incoming path 2: IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True
    - Unresolved incoming values: LPurchCrMemoHeader."Currency Factor"
  - Incoming path 3: IF (NOT LPurchInvHeaderTemp.FINDFIRST) = True -> IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True
    - Unresolved incoming values: LPurchCrMemoHeader."Currency Factor"
  - 317 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LValueEntry2.FINDFIRST
- Source: AllObjects.txt:1930734
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True
    - Unresolved incoming values: LValueEntry2.FINDFIRST
  - Incoming path 2: IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True
    - Unresolved incoming values: LValueEntry2.FINDFIRST
  - Incoming path 3: IF (LPurchInvHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True
    - Unresolved incoming values: LValueEntry2.FINDFIRST
  - 637 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: j=0
- Source: AllObjects.txt:1930749
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True
    - Unresolved incoming values: j
  - Incoming path 2: IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True
    - Unresolved incoming values: j
  - Incoming path 3: IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True
    - Unresolved incoming values: j
  - 1597 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BM2 > 0
- Source: AllObjects.txt:1930758
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True
    - BM2 := UnitCost (source line 1930749)
      - Upstream UnitCost has no tracked assignment on this path
  - Incoming path 2: IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True
    - BM2 := UnitCost (source line 1930749)
      - Upstream UnitCost has no tracked assignment on this path
  - Incoming path 3: IF (j=0) = True -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True
    - BM2 := UnitCost (source line 1930749)
      - Upstream UnitCost has no tracked assignment on this path
  - 3197 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RateBM
- Source: AllObjects.txt:1930759
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (BM2 > 0) = True
    - Unresolved incoming values: RateBM
  - Incoming path 2: IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (BM2 > 0) = True
    - Unresolved incoming values: RateBM
  - Incoming path 3: IF (LPurchCrMemoHeader.FINDFIRST) = True -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> IF (LValueEntry2.FINDFIRST) = True -> IF (j=0) = True -> IF (BM2 > 0) = True
    - Unresolved incoming values: RateBM
  - 3197 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50036.GetMultiplicatorItem

IF condition: LValueEntry.FINDFIRST
- Source: AllObjects.txt:1930776
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LValueEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchRcptLine."Unit Cost" <= 0
- Source: AllObjects.txt:1930790
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LValueEntry.FINDFIRST) = True
    - Unresolved incoming values: PurchRcptLine."Unit Cost"
  - Incoming path 2: IF (LValueEntry.FINDFIRST) = False
    - Unresolved incoming values: PurchRcptLine."Unit Cost"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50036.GetUnitFactor

IF condition: LItem.FIND('-')
- Source: AllObjects.txt:1930840
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItem."Base Unit of Measure" <> PBaseUnitMeasure
- Source: AllObjects.txt:1930842
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.FIND('-')) = True
    - Unresolved incoming values: LItem."Base Unit of Measure", PBaseUnitMeasure
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemUnitMeasure.FIND('-')
- Source: AllObjects.txt:1930847
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.FIND('-')) = True -> IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemUnitMeasure.FIND('-')
- Source: AllObjects.txt:1930852
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.FIND('-')) = True -> IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) = True -> IF (LItemUnitMeasure.FIND('-')) = True
  - Incoming path 2: IF (LItem.FIND('-')) = True -> IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) = True -> IF (LItemUnitMeasure.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50036.GetUnitPrice

IF condition: LItemPrice.FIND('+')
- Source: AllObjects.txt:1930878
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemPrice."Currency Code" <> ''
- Source: AllObjects.txt:1930880
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LItemPrice.FIND('+')) = True
    - Unresolved incoming values: LItemPrice."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LCurrExcRate.FIND('+')
- Source: AllObjects.txt:1930884
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LItemPrice.FIND('+')) = True -> IF (LItemPrice."Currency Code" <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50036.IncludeInBM

IF condition: LItemLedgerEntry.FIND('-')
- Source: AllObjects.txt:1930824
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 120 — Purch. Rcpt. Header | READ | 4 | 1 |
| Table 121 — Purch. Rcpt. Line | READ | 5 | 1 |
| Table 122 — Purch. Inv. Header | READ | 4 | 1 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 4 | 1 |
| Table 27 — Item | READ | 6 | 1 |
| Table 32 — Item Ledger Entry | READ | 8 | 1 |
| Table 330 — Currency Exchange Rate | READ | 8 | 1 |
| Table 5404 — Item Unit of Measure | READ | 7 | 1 |
| Table 5802 — Value Entry | READ | 21 | 1 |
| Table 7002 — Sales Price | READ | 4 | 1 |
| Table 98 — General Ledger Setup | READ | 1 | 1 |
| Table 120 — Purch. Rcpt. Header | SOURCE | 1 | 1 |
| Table 32 — Item Ledger Entry | SOURCE | 1 | 1 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 1 |
| Table 121 — Purch. Rcpt. Line | VAR | 1 | 1 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 1 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 1 | 1 |
| Table 27 — Item | VAR | 2 | 1 |
| Table 32 — Item Ledger Entry | VAR | 2 | 1 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 1 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 4 | 1 |
| Table 7002 — Sales Price | VAR | 1 | 1 |
| Table 98 — General Ledger Setup | VAR | 2 | 1 |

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

# NAV Business Process: Report 50036

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50036`
- Maximum call depth: `2`
- Procedures discovered: `6`
- CALL edges: `5`
- Procedures with condition analysis: `6`
- Table metadata loaded: `11`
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
  - Evidence: `Report50036.txt:446` — `CurrExchRate.SETCURRENTKEY("Currency Code","Starting Date");`
- **record_filter** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:448` — `CurrExchRate.SETFILTER("Currency Code",GLSetup."LCY Code")`
- **record_filter** — IF (CurrencyCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:450` — `CurrExchRate.SETFILTER("Currency Code",CurrencyCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:451` — `CurrExchRate.SETRANGE("Starting Date",0D,CurrencyDate);`
- **exit** — IF (CurrExchRate.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:453` — `EXIT(CurrExchRate."Relational Exch. Rate Amount"/CurrExchRate."Exchange Rate Amount")`
- **error** — IF (CurrExchRate.FIND('+')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:455` — `ERROR('Currency Exchange Rate must be entry first !');`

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
  - Evidence: `Report50036.txt:296` — `LPurchRcptHdr.SETCURRENTKEY("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:297` — `LPurchRcptHdr.SETFILTER("No.",DocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:301` — `LItemLedgerEntry.SETCURRENTKEY("Document No.","Document Type","Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:302` — `LItemLedgerEntry.SETFILTER("Document No.",LPurchRcptHdr."No.");`
- **record_filter** — IF (LItemLedgerEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:304-305` — `REPEAT
            LValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Source Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:306` — `LValueEntry.SETRANGE(LValueEntry."Item Ledger Entry No.",LItemLedgerEntry."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:307` — `LValueEntry.SETFILTER(LValueEntry."Source Code",'PURCHASES');`
- **record_filter** — IF (LValueEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:309-310` — `REPEAT
               LPurchInvHeader.SETCURRENTKEY("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:311` — `LPurchInvHeader.SETFILTER("No.",LValueEntry."Document No.");`
- **record_filter** — IF (LPurchInvHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:313-314` — `REPEAT
                  LPurchInvHeaderTemp.SETCURRENTKEY("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:315` — `LPurchInvHeaderTemp.SETFILTER("No.",LPurchInvHeader."No.");`
- **record_write** — IF (NOT LPurchInvHeaderTemp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:320` — `LPurchInvHeaderTemp.INSERT;`
- **record_filter** — IF (NOT LPurchInvHeaderTemp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:327` — `LValueEntry2.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (NOT LPurchInvHeaderTemp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:328` — `LValueEntry2.SETRANGE(LValueEntry2."Document No.",LPurchInvHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:356` — `LPurchCrMemoHeader.SETCURRENTKEY("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:357` — `LPurchCrMemoHeader.SETFILTER("No.",LValueEntry."Document No.");`
- **record_filter** — IF (LPurchCrMemoHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:359-360` — `REPEAT
                  LPurchCrMemoHeaderTemp.SETCURRENTKEY("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:361` — `LPurchCrMemoHeaderTemp.SETFILTER("No.",LPurchCrMemoHeader."No.");`
- **record_write** — IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:366` — `LPurchCrMemoHeaderTemp.INSERT;`
- **record_filter** — IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:373` — `LValueEntry2.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:374` — `LValueEntry2.SETRANGE(LValueEntry2."Document No.",LPurchCrMemoHeader."No.");`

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
  - Evidence: `Report50036.txt:415` — `LValueEntry.SETCURRENTKEY("Item Ledger Entry No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:416` — `LValueEntry.SETRANGE("Item Ledger Entry No.",EntryNo);`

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
  - Evidence: `Report50036.txt:479` — `LItem.SETCURRENTKEY("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:480` — `LItem.SETFILTER("No.",PItemNo);`
- **record_filter** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:485` — `LItemUnitMeasure.SETCURRENTKEY("Item No.",Code);`
- **record_filter** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:486` — `LItemUnitMeasure.SETFILTER("Item No.",PItemNo);`
- **record_filter** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:487` — `LItemUnitMeasure.SETFILTER(Code,PBaseUnitMeasure);`
- **record_filter** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:490` — `LItemUnitMeasure.RESET;`
- **record_filter** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:491` — `LItemUnitMeasure.SETFILTER("Item No.",PItemNo);`
- **record_filter** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:492` — `LItemUnitMeasure.SETFILTER(Code,LItem."Base Unit of Measure");`
- **exit** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:496` — `EXIT(UnitFactorBM/UnitFactorSystem);`
- **exit** — IF (LItem.FIND('-')) THEN → IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:501` — `EXIT(1);`
- **error** — IF (LItem.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:504` — `ERROR('Item not register');`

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
  - Evidence: `Report50036.txt:513` — `LGLSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:514-516` — `LItemPrice.SETCURRENTKEY
      ("Item No.","Sales Type","Responsibility Center","Sales Code",
      "Starting Date","Currency Code","Variant Code","Unit of Measure Code","Minimum Quantity");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:517` — `LItemPrice.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:518` — `LItemPrice.SETRANGE("Starting Date",0D,TODAY);`
- **record_filter** — IF (LItemPrice.FIND('+')) THEN → IF (LItemPrice."Currency Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:523` — `LCurrExcRate.SETRANGE("Starting Date",0D,TODAY);`
- **record_filter** — IF (LItemPrice.FIND('+')) THEN → IF (LItemPrice."Currency Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50036.txt:524` — `LCurrExcRate.SETFILTER("Currency Code",LItemPrice."Currency Code");`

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
  - Evidence: `Report50036.txt:463` — `LItemLedgerEntry.SETCURRENTKEY("Document No.","Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50036.txt:464` — `LItemLedgerEntry.SETFILTER("Document No.",DocNo);`

---

## 4. Condition-to-data lineage

### Report 50036.GetExchangeRate

IF condition: CurrencyCode = ''
- Source: Report50036.txt:447
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrExchRate.FIND('+')
- Source: Report50036.txt:452
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50036.GetMultiplicator

IF condition: LPurchRcptHdr.FINDFIRST
- Source: Report50036.txt:298
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LPurchRcptHdr.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemLedgerEntry.FINDFIRST
- Source: Report50036.txt:303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LPurchRcptHdr.FINDFIRST) = True
    - Unresolved incoming values: LItemLedgerEntry.FINDFIRST
  - Incoming path 2: IF (LPurchRcptHdr.FINDFIRST) = False
    - Unresolved incoming values: LItemLedgerEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LValueEntry.FINDFIRST
- Source: Report50036.txt:308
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
- Source: Report50036.txt:312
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
- Source: Report50036.txt:316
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
- Source: Report50036.txt:324
- Table field references:
  - LPurchInvHeader -> Table 122 (Purch. Inv. Header).Currency Factor [Field 33, Decimal]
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
- Source: Report50036.txt:329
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
- Source: Report50036.txt:344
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
- Source: Report50036.txt:358
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: LPurchCrMemoHeader.FINDFIRST
  - Incoming path 2: CASE 
    - Unresolved incoming values: LPurchCrMemoHeader.FINDFIRST
  - Incoming path 3: CASE 
    - Unresolved incoming values: LPurchCrMemoHeader.FINDFIRST
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT LPurchCrMemoHeaderTemp.FIND('-')
- Source: Report50036.txt:362
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> CASE 
  - Incoming path 2: CASE  -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> CASE 
  - Incoming path 3: CASE  -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LPurchCrMemoHeader."Currency Factor"<>0
- Source: Report50036.txt:370
- Table field references:
  - LPurchCrMemoHeader -> Table 124 (Purch. Cr. Memo Hdr.).Currency Factor [Field 33, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> CASE  -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True
    - Unresolved incoming values: LPurchCrMemoHeader."Currency Factor"
  - Incoming path 2: CASE  -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> CASE  -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True
    - Unresolved incoming values: LPurchCrMemoHeader."Currency Factor"
  - Incoming path 3: CASE  -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> CASE  -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True
    - Unresolved incoming values: LPurchCrMemoHeader."Currency Factor"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LValueEntry2.FINDFIRST
- Source: Report50036.txt:375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> CASE  -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> CASE 
    - Unresolved incoming values: LValueEntry2.FINDFIRST
  - Incoming path 2: CASE  -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> CASE  -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> CASE 
    - Unresolved incoming values: LValueEntry2.FINDFIRST
  - Incoming path 3: CASE  -> IF (LPurchCrMemoHeader.FINDFIRST) = True -> CASE  -> IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> CASE 
    - Unresolved incoming values: LValueEntry2.FINDFIRST
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: j=0
- Source: Report50036.txt:390
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> CASE  -> IF (LValueEntry2.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: j
  - Incoming path 2: IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> CASE  -> IF (LValueEntry2.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: j
  - Incoming path 3: IF (NOT LPurchCrMemoHeaderTemp.FIND('-')) = True -> IF (LPurchCrMemoHeader."Currency Factor"<>0) = True -> CASE  -> IF (LValueEntry2.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: j
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BM2 > 0
- Source: Report50036.txt:399
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LValueEntry2.FINDFIRST) = True -> CASE  -> CASE  -> IF (j=0) = True -> CASE 
    - BM2 := UnitCost (source line 390)
      - Upstream UnitCost has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (LValueEntry2.FINDFIRST) = True -> CASE  -> CASE  -> IF (j=0) = True -> CASE 
    - BM2 := UnitCost (source line 390)
      - Upstream UnitCost has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE 
    - BM2 := UnitCost (source line 390)
      - Upstream UnitCost has no tracked assignment on this path
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RateBM
- Source: Report50036.txt:400
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LValueEntry2.FINDFIRST) = True -> CASE  -> CASE  -> IF (j=0) = True -> CASE  -> IF (BM2 > 0) = True
    - Unresolved incoming values: RateBM
  - Incoming path 2: IF (LValueEntry2.FINDFIRST) = True -> CASE  -> CASE  -> IF (j=0) = True -> CASE  -> IF (BM2 > 0) = True
    - Unresolved incoming values: RateBM
  - Incoming path 3: CASE  -> CASE  -> IF (BM2 > 0) = True
    - Unresolved incoming values: RateBM
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50036.GetMultiplicatorItem

IF condition: LValueEntry.FINDFIRST
- Source: Report50036.txt:417
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LValueEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchRcptLine."Unit Cost" <= 0
- Source: Report50036.txt:431
- Table field references:
  - PurchRcptLine -> Table 121 (Purch. Rcpt. Line).Unit Cost [Field 100, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LValueEntry.FINDFIRST) = True
    - Unresolved incoming values: PurchRcptLine."Unit Cost"
  - Incoming path 2: IF (LValueEntry.FINDFIRST) = False
    - Unresolved incoming values: PurchRcptLine."Unit Cost"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50036.GetUnitFactor

IF condition: LItem.FIND('-')
- Source: Report50036.txt:481
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItem."Base Unit of Measure" <> PBaseUnitMeasure
- Source: Report50036.txt:483
- Table field references:
  - LItem -> Table 27 (Item).Base Unit of Measure [Field 8, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.FIND('-')) = True
    - Unresolved incoming values: LItem."Base Unit of Measure", PBaseUnitMeasure
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemUnitMeasure.FIND('-')
- Source: Report50036.txt:488
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.FIND('-')) = True -> IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemUnitMeasure.FIND('-')
- Source: Report50036.txt:493
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.FIND('-')) = True -> IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) = True -> IF (LItemUnitMeasure.FIND('-')) = True
  - Incoming path 2: IF (LItem.FIND('-')) = True -> IF (LItem."Base Unit of Measure" <> PBaseUnitMeasure) = True -> IF (LItemUnitMeasure.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50036.GetUnitPrice

IF condition: LItemPrice.FIND('+')
- Source: Report50036.txt:519
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemPrice."Currency Code" <> ''
- Source: Report50036.txt:521
- Table field references:
  - LItemPrice -> Table 7002 (Sales Price).Currency Code [Field 3, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LItemPrice.FIND('+')) = True
    - Unresolved incoming values: LItemPrice."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LCurrExcRate.FIND('+')
- Source: Report50036.txt:525
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LItemPrice.FIND('+')) = True -> IF (LItemPrice."Currency Code" <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50036.IncludeInBM

IF condition: LItemLedgerEntry.FIND('-')
- Source: Report50036.txt:465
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

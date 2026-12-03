# NAV Business Process: Codeunit 408

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 408`
- Maximum call depth: `2`
- Procedures discovered: `93`
- CALL edges: `85`
- Procedures with condition analysis: `93`
- Table metadata loaded: `25`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 93 |
| Call edges | 85 |
| Tables referenced | 36 |
| Unresolved call targets | 0 |
| Table usage READ | 85 |
| Table usage REF | 54 |
| Table usage RELATION | 4 |
| Table usage SOURCE | 3 |
| Table usage VAR | 13 |
| Table usage WRITE | 10 |
| Source effect error | 6 |
| Source effect exit | 99 |
| Source effect record_filter | 94 |
| Source effect record_lookup | 22 |
| Source effect record_validation | 11 |
| Source effect record_write | 62 |

## 3. Procedure call paths

### Codeunit 408.AddDimSetIDtoTempEntry

- Depth: 0
- Call path: Codeunit 408.AddDimSetIDtoTempEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — IF (TempDimSetEntry.GET(DimSetID,'')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800611` — `TempDimSetEntry.MODIFY;`
- **record_write** — IF (TempDimSetEntry.GET(DimSetID,'')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800615` — `TempDimSetEntry.INSERT`

---

### Codeunit 408.CheckBlockedDimAndValues

- Depth: 0
- Call path: Codeunit 408.CheckBlockedDimAndValues
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (DimSetID = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799994` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799995` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799996` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800003` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800006` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDim

- Depth: 0
- Call path: Codeunit 408.CheckDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Dim.GET(DimCode)) THEN → IF (Dim.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799948` — `EXIT(FALSE);`
- **exit** — IF (Dim.GET(DimCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799953` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799955` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimBuffer

- Depth: 0
- Call path: Codeunit 408.CheckDimBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 360 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799289` — `TempDimBuf1.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799290` — `TempDimBuf1.DELETEALL;`
- **record_write** — IF (DimBuffer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799299` — `TempDimBuf1.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799303` — `EXIT(CheckDimComb);`

---

### Codeunit 408.CheckDimBufferValuePosting

- Depth: 0
- Call path: Codeunit 408.CheckDimBufferValuePosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799725` — `TempDimBuf2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799726` — `TempDimBuf2.DELETEALL;`
- **exit** — IF (DimBuffer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799735` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799741` — `TempDimBuf2.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799745` — `EXIT(CheckValuePosting(TableID,No));`

---

### Codeunit 408.CheckDimComb

- Depth: 0
- Call path: Codeunit 408.CheckDimComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Source-level effects by branch**

- **exit** — IF (TempDimCombEmpty) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799321` — `EXIT(TRUE);`
- **exit** — IF (NOT TempDimBuf1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799324` — `EXIT(TRUE);`
- **record_filter** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799337` — `DimComb.SETFILTER("Dimension 1 Code",DimFilter);`
- **record_filter** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799338` — `DimComb.SETFILTER("Dimension 2 Code",DimFilter);`
- **exit** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799343` — `EXIT(FALSE);`
- **record_filter** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799345` — `TempDimBuf1.SETRANGE("Dimension Code",DimComb."Dimension 1 Code");`
- **record_lookup** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799346` — `TempDimBuf1.FINDFIRST;`
- **record_filter** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799349` — `TempDimBuf1.SETRANGE("Dimension Code",DimComb."Dimension 2 Code");`
- **record_lookup** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799350` — `TempDimBuf1.FINDFIRST;`
- **exit** — IF (NOT FilterTooLong) ELSE → IF (NOT
                 CheckDimValueComb(
                   TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",
                   CurrentDimCode,CurrentDimValCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799356` — `EXIT(FALSE);`
- **exit** — IF (NOT FilterTooLong) ELSE → IF (NOT
                 CheckDimValueComb(
                   CurrentDimCode,CurrentDimValCode,
                   TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799362` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799365` — `EXIT(TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799371` — `TempDimBuf1.DELETE;`
- **record_lookup** — IF (TempDimBuf1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799373-2799380` — `REPEAT
            IF CurrentDimCode > TempDimBuf1."Dimension Code" THEN BEGIN
              IF DimComb.GET(TempDimBuf1."Dimension Code",CurrentDimCode) THEN BEGIN
                IF DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked THEN BEGIN
                  DimCombErr :=
                    STRSUBSTNO(
                      Text000,
                      TempDimBuf1."Dimension Code",CurrentDimCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799381` — `EXIT(FALSE);`
- **exit** — IF (NOT
                   CheckDimValueComb(
                     TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",
                     CurrentDimCode,CurrentDimValCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799388` — `EXIT(FALSE);`
- **exit** — IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) THEN → IF (DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799397` — `EXIT(FALSE);`
- **exit** — IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) THEN → IF (NOT
                   CheckDimValueComb(
                     CurrentDimCode,CurrentDimValCode,TempDimBuf1."Dimension Code",
                     TempDimBuf1."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799404` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799409` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimIDComb

- Depth: 0
- Call path: Codeunit 408.CheckDimIDComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |
| Table 360 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799134` — `TempDimBuf1.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799135` — `TempDimBuf1.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799136` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799137` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799145` — `TempDimBuf1.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799148` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799149` — `EXIT(CheckDimComb);`

---

### Codeunit 408.CheckDimIDConsistency

- Depth: 0
- Call path: Codeunit 408.CheckDimIDConsistency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 2 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800432` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800442` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800455` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800460` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimValue

- Depth: 0
- Call path: Codeunit 408.CheckDimValue
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) THEN → IF (DimVal.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799968` — `EXIT(FALSE);`
- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) THEN → IF (NOT (DimVal."Dimension Value Type" IN
                  [DimVal."Dimension Value Type"::Standard,
                   DimVal."Dimension Value Type"::"Begin-Total"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799977` — `EXIT(FALSE);`
- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799983` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799986` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimValueComb

- Depth: 0
- Call path: Codeunit 408.CheckDimValueComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 351 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (DimValComb.GET(Dim1,Dim1Value,Dim2,Dim2Value)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799418` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799420` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimValuePosting

- Depth: 0
- Call path: Codeunit 408.CheckDimValuePosting
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 5 |
| Table 480 | READ | 7 |

**Source-level effects by branch**

- **exit** — IF (NOT CheckBlockedDimAndValues(DimSetID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799160` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799161` — `DefaultDim.SETFILTER("Value Posting",'<>%1',DefaultDim."Value Posting"::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799162` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799163` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799165-2799167` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799169-2799170` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799172-2799173` — `REPEAT
                DimSetEntry.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799193` — `EXIT(FALSE);`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799197` — `DimVal.SETRANGE(DimVal."Dimension Code",DefaultDim."Dimension Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799199` — `DimVal.SETFILTER(DimVal.Code,DefaultDim."Prohibit Dimension Value Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799201` — `DimVal.SETRANGE(DimVal.Code,DimSetEntry."Dimension Value Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN → IF (DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799206` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') THEN → IF (NOT DimSetEntry.FINDFIRST OR
                           (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799236` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') ELSE → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799253` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"No Code" → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799273` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799281` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799282` — `EXIT(TRUE);`

---

### Codeunit 408.CheckICDim

- Depth: 0
- Call path: Codeunit 408.CheckICDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (ICDim.GET(ICDimCode)) THEN → IF (ICDim.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800260` — `EXIT(FALSE);`
- **exit** — IF (ICDim.GET(ICDimCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800265` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800267` — `EXIT(TRUE);`

---

### Codeunit 408.CheckICDimValue

- Depth: 0
- Call path: Codeunit 408.CheckICDimValue
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF ((ICDimCode <> '') AND (ICDimValCode <> '')) THEN → IF (ICDimVal.GET(ICDimCode,ICDimValCode)) THEN → IF (ICDimVal.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800231` — `EXIT(FALSE);`
- **exit** — IF ((ICDimCode <> '') AND (ICDimValCode <> '')) THEN → IF (ICDimVal.GET(ICDimCode,ICDimValCode)) THEN → IF (NOT (ICDimVal."Dimension Value Type" IN
                  [ICDimVal."Dimension Value Type"::Standard,
                   ICDimVal."Dimension Value Type"::"Begin-Total"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800240` — `EXIT(FALSE);`
- **exit** — IF ((ICDimCode <> '') AND (ICDimValCode <> '')) THEN → IF (ICDimVal.GET(ICDimCode,ICDimValCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800246` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800249` — `EXIT(TRUE);`

---

### Codeunit 408.CheckValuePosting

- Depth: 0
- Call path: Codeunit 408.CheckValuePosting
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 5 |
| Table 480 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799756` — `DefaultDim.SETFILTER("Value Posting",'<>%1',DefaultDim."Value Posting"::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799758-2799760` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799762-2799763` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799765-2799766` — `REPEAT
                TempDimBuf2.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **exit** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF ((NOT TempDimBuf2.FINDFIRST) OR
                         (TempDimBuf2."Dimension Value Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799788` — `EXIT(FALSE);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799793` — `DimVal.SETRANGE(DimVal."Dimension Code",DefaultDim."Dimension Code");`
- **record_filter** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799795` — `DimVal.SETFILTER(DimVal.Code,DefaultDim."Prohibit Dimension Value Code");`
- **record_filter** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799797` — `DimVal.SETRANGE(DimVal.Code,DimSetEntry."Dimension Value Code");`
- **exit** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN → IF (DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799802` — `EXIT(FALSE);`
- **exit** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') THEN → IF ((NOT TempDimBuf2.FINDFIRST) OR
                           (DefaultDim."Dimension Value Code" <> TempDimBuf2."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799833` — `EXIT(FALSE);`
- **exit** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') ELSE → IF (TempDimBuf2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799850` — `EXIT(FALSE);`
- **exit** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"No Code" → IF (TempDimBuf2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799870` — `EXIT(FALSE);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799875` — `TempDimBuf2.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799880` — `EXIT(TRUE);`

---

### Codeunit 408.ClearDimSetFilter

- Depth: 0
- Call path: Codeunit 408.ClearDimSetFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800621` — `TempDimSetEntry2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800622` — `TempDimSetEntry2.DELETEALL;`

---

### Codeunit 408.ConvertDimtoICDim

- Depth: 0
- Call path: Codeunit 408.ConvertDimtoICDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.ConvertDimValuetoICDimVal

- Depth: 0
- Call path: Codeunit 408.ConvertDimValuetoICDimVal
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.ConvertICDimtoDim

- Depth: 0
- Call path: Codeunit 408.ConvertICDimtoDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.ConvertICDimValuetoDimValue

- Depth: 0
- Call path: Codeunit 408.ConvertICDimValuetoDimValue
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.CopyDimBufToDimSetEntry

- Depth: 0
- Call path: Codeunit 408.CopyDimBufToDimSetEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800506-2800509` — `WITH FromDimBuf DO
        IF FINDSET THEN
          REPEAT
            DimValue.GET("Dimension Code","Dimension Value Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800513` — `DimSetEntry.INSERT;`

---

### Codeunit 408.CopyDocDimtoICDocDim

- Depth: 0
- Call path: Codeunit 408.CopyDocDimtoICDocDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800110` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetEntryID);`
- **record_write** — IF ((ICDim <> '') AND (ICDimValue <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800123` — `InOutBoxDocDim.INSERT;`

---

### Codeunit 408.CopyICDocDimtoICDocDim

- Depth: 0
- Call path: Codeunit 408.CopyICDocDimtoICDocDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800137` — `ToSourceICDocDim.INSERT;`

---

### Codeunit 408.CopyICJnlDimToICJnlDim

- Depth: 0
- Call path: Codeunit 408.CopyICJnlDimToICJnlDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800099` — `ToInOutBoxlineDim.INSERT;`

---

### Codeunit 408.CopyJnlLineDimToICJnlDim

- Depth: 0
- Call path: Codeunit 408.CopyJnlLineDimToICJnlDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800046` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_write** — IF ((ICDim <> '') AND (ICDimValue <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800059` — `InOutBoxJnlLineDim.INSERT;`

---

### Codeunit 408.CopyJobTaskDimToJobTaskDim

- Depth: 0
- Call path: Codeunit 408.CopyJobTaskDimToJobTaskDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800402` — `JobTaskDimension.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800403` — `JobTaskDimension.SETRANGE("Job No.",JobNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800404` — `JobTaskDimension.SETRANGE("Job Task No.",JobTaskNo);`
- **record_lookup** — IF (JobTaskDimension.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800406-2800408` — `REPEAT
          IF NOT JobTaskDimension2.GET(NewJobNo,NewJobTaskNo,JobTaskDimension."Dimension Code") THEN BEGIN
            JobTaskDimension2.INIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800413` — `JobTaskDimension2.INSERT(TRUE);`

---

### Codeunit 408.CreateDimSetEntryFromDimValue

- Depth: 0
- Call path: Codeunit 408.CreateDimSetEntryFromDimValue
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800468` — `TempDimSetEntry.INSERT;`

---

### Codeunit 408.CreateDimSetFromJobTaskDim

- Depth: 0
- Call path: Codeunit 408.CreateDimSetFromJobTaskDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800653-2800654` — `REPEAT
            DimValue.GET("Dimension Code","Dimension Value Code");`
- **record_write** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800658` — `TempDimSetEntry.INSERT(TRUE);`

---

### Codeunit 408.CreateDimSetIDFromDimBuf

- Depth: 0
- Call path: Codeunit 408.CreateDimSetIDFromDimBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_lookup** — IF (DimBuf.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800523-2800524` — `REPEAT
          DimValue.GET(DimBuf."Dimension Code",DimBuf."Dimension Value Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800527` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

---

### Codeunit 408.CreateDimSetIDFromICDocDim

- Depth: 0
- Call path: Codeunit 408.CreateDimSetIDFromICDocDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_lookup** — IF (ICDocDim.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800477-2800480` — `REPEAT
          DimValue.GET(
            ConvertICDimtoDim(ICDocDim."Dimension Code"),
            ConvertICDimValuetoDimValue(ICDocDim."Dimension Code",ICDocDim."Dimension Value Code"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800483` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

---

### Codeunit 408.CreateDimSetIDFromICJnlLineDim

- Depth: 0
- Call path: Codeunit 408.CreateDimSetIDFromICJnlLineDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_lookup** — IF (ICInboxOutboxJnlLineDim.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800492-2800496` — `REPEAT
          DimValue.GET(
            ConvertICDimtoDim(ICInboxOutboxJnlLineDim."Dimension Code"),
            ConvertICDimValuetoDimValue(
              ICInboxOutboxJnlLineDim."Dimension Code",ICInboxOutboxJnlLineDim."Dimension Value Code"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800499` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

---

### Codeunit 408.DefaultDimOnDelete

- Depth: 0
- Call path: Codeunit 408.DefaultDimOnDelete
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 167 | REF | 1 |

---

### Codeunit 408.DefaultDimOnInsert

- Depth: 0
- Call path: Codeunit 408.DefaultDimOnInsert
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 167 | REF | 1 |

---

### Codeunit 408.DefaultDimOnModify

- Depth: 0
- Call path: Codeunit 408.DefaultDimOnModify
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 167 | REF | 1 |

---

### Codeunit 408.DeleteDefaultDim

- Depth: 0
- Call path: Codeunit 408.DeleteDefaultDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 3 |
| Table 352 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799611` — `DefaultDim.SETRANGE("Table ID",TableID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799612` — `DefaultDim.SETRANGE("No.",No);`
- **record_write** — IF (NOT DefaultDim.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799614` — `DefaultDim.DELETEALL;`

---

### Codeunit 408.DeleteICDocDim

- Depth: 0
- Call path: Codeunit 408.DeleteICDocDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — IF (NOT ICDocDim.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800173` — `ICDocDim.DELETEALL;`

---

### Codeunit 408.DeleteICJnlDim

- Depth: 0
- Call path: Codeunit 408.DeleteICJnlDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800180` — `ICJnlDim.SETRANGE("Table ID","Table ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800181` — `ICJnlDim.SETRANGE("Transaction No.","IC Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800182` — `ICJnlDim.SETRANGE("IC Partner Code","IC Partner Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800183` — `ICJnlDim.SETRANGE("Transaction Source","Transaction Source");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800184` — `ICJnlDim.SETRANGE("Line No.",LineNo);`
- **record_write** — IF (NOT ICJnlDim.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800186` — `ICJnlDim.DELETEALL;`

---

### Codeunit 408.DeleteJobTaskTempDim

- Depth: 0
- Call path: Codeunit 408.DeleteJobTaskTempDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800393` — `JobTaskDimTemp.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800394` — `JobTaskDimTemp.DELETEALL;`

---

### Codeunit 408.EditDimensionSet

- Depth: 0
- Call path: Codeunit 408.EditDimensionSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798975` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798977` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798983` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798984` — `EXIT(NewDimSetID);`

---

### Codeunit 408.EditDimensionSet2

- Depth: 0
- Call path: Codeunit 408.EditDimensionSet2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798993` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798995` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799002` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799003` — `EXIT(NewDimSetID);`

---

### Codeunit 408.EditReclasDimensionSet

- Depth: 0
- Call path: Codeunit 408.EditReclasDimensionSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.EditReclasDimensionSet2

- Depth: 0
- Call path: Codeunit 408.EditReclasDimensionSet2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.FilterIncludesBlank

- Depth: 0
- Call path: Codeunit 408.FilterIncludesBlank
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800602` — `TempDimSetEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800603` — `TempDimSetEntry.SETFILTER("Dimension Value Code",DimValueFilter);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800604` — `EXIT(NOT TempDimSetEntry.ISEMPTY);`

---

### Codeunit 408.GetCombinedDimensionSetID

- Depth: 0
- Call path: Codeunit 408.GetCombinedDimensionSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799049` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799050-2799052` — `FOR i := 1 TO 10 DO
        IF DimensionSetIDArr[i] <> 0 THEN BEGIN
          DimSetEntry.SETRANGE("Dimension Set ID",DimensionSetIDArr[i]);`
- **record_write** — IF (DimSetEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799054-2799056` — `REPEAT
              IF TempDimSetEntry.GET(0,DimSetEntry."Dimension Code") THEN
                TempDimSetEntry.DELETE;`
- **record_lookup** — IF (DimSetEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799054-2799056` — `REPEAT
              IF TempDimSetEntry.GET(0,DimSetEntry."Dimension Code") THEN
                TempDimSetEntry.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799059` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799066` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

---

### Codeunit 408.GetConsolidatedDimFilterByDimFilter

- Depth: 0
- Call path: Codeunit 408.GetConsolidatedDimFilterByDimFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800714` — `Dimension.SETFILTER("Consolidation Code",DimFilter);`

---

### Codeunit 408.GetDefaultDimID

- Depth: 0
- Call path: Codeunit 408.GetDefaultDimID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799459` — `TempDimBuf2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799460` — `TempDimBuf2.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799468` — `TempDimBuf2.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799472-2799474` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799476-2799477` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799479-2799481` — `REPEAT
                IF DefaultDim."Dimension Value Code" <> '' THEN BEGIN
                  TempDimBuf2.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799488` — `TempDimBuf2.INSERT;`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) ELSE → IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) THEN → IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) THEN → IF (DefaultDimPriority1.Priority < DefaultDimPriority2.Priority) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799493` — `TempDimBuf2.DELETE;`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) ELSE → IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) THEN → IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) THEN → IF (DefaultDimPriority1.Priority < DefaultDimPriority2.Priority) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799497` — `TempDimBuf2.INSERT;`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) ELSE → IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) THEN → IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799500` — `TempDimBuf2.DELETE;`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) ELSE → IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) THEN → IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799504` — `TempDimBuf2.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799517` — `TempDimBuf2.RESET;`
- **record_lookup** — IF (TempDimBuf2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799519-2799520` — `REPEAT
          DimVal.GET(TempDimBuf2."Dimension Code",TempDimBuf2."Dimension Value Code");`
- **record_write** — IF (TempDimBuf2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799524` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799528` — `EXIT(NewDimSetID);`

---

### Codeunit 408.GetDeltaDimSetID

- Depth: 0
- Call path: Codeunit 408.GetDeltaDimSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Source-level effects by branch**

- **exit** — IF (NewParentDimSetID = OldParentDimSetID) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799077` — `EXIT(DimSetID);`
- **record_write** — IF (TempDimSetEntryDeleted.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799082-2799085` — `REPEAT
          IF TempDimSetEntryNew.GET(NewParentDimSetID,TempDimSetEntryDeleted."Dimension Code") THEN BEGIN
            IF TempDimSetEntryNew."Dimension Value Code" = TempDimSetEntryDeleted."Dimension Value Code" THEN
              TempDimSetEntryNew.DELETE;`
- **record_lookup** — IF (TempDimSetEntryDeleted.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799082-2799085` — `REPEAT
          IF TempDimSetEntryNew.GET(NewParentDimSetID,TempDimSetEntryDeleted."Dimension Code") THEN BEGIN
            IF TempDimSetEntryNew."Dimension Value Code" = TempDimSetEntryDeleted."Dimension Value Code" THEN
              TempDimSetEntryNew.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799086` — `TempDimSetEntryDeleted.DELETE;`
- **record_write** — IF (TempDimSetEntryDeleted.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799091-2799093` — `REPEAT
          IF TempDimSetEntry.GET(DimSetID,TempDimSetEntryDeleted."Dimension Code") THEN
            TempDimSetEntry.DELETE;`
- **record_lookup** — IF (TempDimSetEntryDeleted.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799091-2799093` — `REPEAT
          IF TempDimSetEntry.GET(DimSetID,TempDimSetEntryDeleted."Dimension Code") THEN
            TempDimSetEntry.DELETE;`
- **record_lookup** — IF (TempDimSetEntryNew.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799097-2799100` — `REPEAT
          IF TempDimSetEntry.GET(DimSetID,TempDimSetEntryNew."Dimension Code") THEN BEGIN
            IF TempDimSetEntry."Dimension Value Code" <> TempDimSetEntryNew."Dimension Value Code" THEN BEGIN
              TempDimSetEntry."Dimension Value Code" := TempDimSetEntryNew."Dimension Value Code";`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799102` — `TempDimSetEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799107` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799111` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

---

### Codeunit 408.GetDimCombErr

- Depth: 0
- Call path: Codeunit 408.GetDimCombErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799425` — `EXIT(DimCombErr);`

---

### Codeunit 408.GetDimensionSet

- Depth: 0
- Call path: Codeunit 408.GetDimensionSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798944` — `TempDimSetEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798950` — `TempDimSetEntry.INSERT;`

---

### Codeunit 408.GetDimensionSetID

- Depth: 0
- Call path: Codeunit 408.GetDimensionSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798937` — `EXIT(DimSetEntry.GetDimensionSetID(DimSetEntry2));`

---

### Codeunit 408.GetDimErr

- Depth: 0
- Call path: Codeunit 408.GetDimErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800011` — `EXIT(DimErr);`

---

### Codeunit 408.GetDimSetEntryDefaultDim

- Depth: 0
- Call path: Codeunit 408.GetDimSetEntryDefaultDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 1 |
| Table 480 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (NOT DimSetEntry2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800699` — `DimSetEntry2.DELETEALL;`
- **record_lookup** — IF (TempDimBuf2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800701-2800702` — `REPEAT
          DimValue.GET(TempDimBuf2."Dimension Code",TempDimBuf2."Dimension Value Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800706` — `DimSetEntry2.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800708` — `TempDimBuf2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800709` — `TempDimBuf2.DELETEALL;`

---

### Codeunit 408.GetDimSetIDsForBlank

- Depth: 0
- Call path: Codeunit 408.GetDimSetIDsForBlank
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800553-2800555` — `FOR i := 1 TO 2 DO BEGIN
        IF i = 2 THEN
          DimSetEntry2.SETFILTER("Dimension Code",'%1',DimCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800566` — `TempDimSetEntry.SETFILTER("Dimension Value ID",'%1',1);`

---

### Codeunit 408.GetDimSetIDsForFilter

- Depth: 0
- Call path: Codeunit 408.GetDimSetIDsForFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800534` — `DimSetEntry2.SETFILTER("Dimension Code",'%1',DimCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800535` — `DimSetEntry2.SETFILTER("Dimension Value Code",DimValueFilter);`

---

### Codeunit 408.GetDimValuePostingErr

- Depth: 0
- Call path: Codeunit 408.GetDimValuePostingErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799885` — `EXIT(DimValuePostingErr);`

---

### Codeunit 408.GetDocDimConsistencyErr

- Depth: 0
- Call path: Codeunit 408.GetDocDimConsistencyErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799937` — `EXIT(DocDimConsistencyErr);`

---

### Codeunit 408.GetGLSetup

- Depth: 0
- Call path: Codeunit 408.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotGLSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799119` — `GLSetup.GET;`

---

### Codeunit 408.GetNextDimSetFilterChunk

- Depth: 0
- Call path: Codeunit 408.GetNextDimSetFilterChunk
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800579` — `TempDimSetEntry2.SETFILTER("Dimension Value ID",'%1',DimSetFilterCtr);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800580` — `TempDimSetEntry2.SETFILTER("Dimension Set ID",'>%1',LastDimSetIDInFilter);`

---

### Codeunit 408.GetShortcutDimensions

- Depth: 0
- Call path: Codeunit 408.GetShortcutDimensions
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 1 |

---

### Codeunit 408.GetTempDimSetEntry

- Depth: 0
- Call path: Codeunit 408.GetTempDimSetEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.GlobalDimNo

- Depth: 0
- Call path: Codeunit 408.GlobalDimNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800032-2800034` — `FOR Index := 1 TO ARRAYLEN(GLSetupShortcutDimCode) DO
        IF GLSetupShortcutDimCode[Index] = DimensionCode THEN
          EXIT(Index);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800036` — `EXIT(0);`

---

### Codeunit 408.InsertJobTaskDim

- Depth: 0
- Call path: Codeunit 408.InsertJobTaskDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 4 |
| Table 167 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800318` — `DefaultDim.SETRANGE("Table ID",DATABASE::Job);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800319` — `DefaultDim.SETRANGE("No.","Job No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800328` — `JobTaskDim.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800336` — `JobTaskDimTemp.RESET;`
- **record_lookup** — IF (JobTaskDimTemp.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800338-2800340` — `REPEAT
          IF NOT JobTaskDim.GET("Job No.","Job Task No.",JobTaskDimTemp."Dimension Code") THEN BEGIN
            JobTaskDim.INIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800345` — `JobTaskDim.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800352` — `JobTaskDimTemp.DELETEALL;`

---

### Codeunit 408.LookupDimValueCode

- Depth: 0
- Call path: Codeunit 408.LookupDimValueCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (GLSetupShortcutDimCode[FieldNumber] = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799624` — `ERROR(Text002,GLSetup.TABLECAPTION);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799625` — `DimVal.SETRANGE("Dimension Code",GLSetupShortcutDimCode[FieldNumber]);`

---

### Codeunit 408.LookupDimValueCodeNoUpdate

- Depth: 0
- Call path: Codeunit 408.LookupDimValueCodeNoUpdate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (GLSetupShortcutDimCode[FieldNumber] = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800021` — `ERROR(Text002,GLSetup.TABLECAPTION);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800022` — `DimVal.SETRANGE("Dimension Code",GLSetupShortcutDimCode[FieldNumber]);`

---

### Codeunit 408.MoveICDocDimtoICDocDim

- Depth: 0
- Call path: Codeunit 408.MoveICDocDimtoICDocDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800151` — `ToSourceICDocDim.INSERT;`

---

### Codeunit 408.SaveDefaultDim

- Depth: 0
- Call path: Codeunit 408.SaveDefaultDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 2 |
| Table 352 | WRITE | 3 |

**Source-level effects by branch**

- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799693` — `DefaultDim.VALIDATE("Dimension Value Code",ShortcutDimCode);`
- **record_write** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799694` — `DefaultDim.MODIFY;`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799697` — `DefaultDim.VALIDATE("Table ID",TableID);`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799698` — `DefaultDim.VALIDATE("No.",No);`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799699` — `DefaultDim.VALIDATE("Dimension Code",GLSetupShortcutDimCode[FieldNumber]);`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799700` — `DefaultDim.VALIDATE("Dimension Value Code",ShortcutDimCode);`
- **record_write** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799701` — `DefaultDim.INSERT;`
- **record_write** — IF (ShortcutDimCode <> '') ELSE → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799705` — `DefaultDim.DELETE;`

---

### Codeunit 408.SaveJobTaskDim

- Depth: 0
- Call path: Codeunit 408.SaveJobTaskDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Source-level effects by branch**

- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800278` — `JobTaskDim.VALIDATE("Dimension Value Code",ShortcutDimCode);`
- **record_write** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800279` — `JobTaskDim.MODIFY;`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800282` — `JobTaskDim.VALIDATE("Job No.","Job No.");`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800283` — `JobTaskDim.VALIDATE("Job Task No.","Job Task No.");`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800284` — `JobTaskDim.VALIDATE("Dimension Code",GLSetupShortcutDimCode[FieldNumber]);`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800285` — `JobTaskDim.VALIDATE("Dimension Value Code",ShortcutDimCode);`
- **record_write** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800286` — `JobTaskDim.INSERT;`
- **record_write** — IF (ShortcutDimCode <> '') ELSE → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800290` — `JobTaskDim.DELETE;`

---

### Codeunit 408.SaveJobTaskTempDim

- Depth: 0
- Call path: Codeunit 408.SaveJobTaskTempDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_write** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDimTemp.GET('','',GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800300` — `JobTaskDimTemp.MODIFY;`
- **record_write** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDimTemp.GET('','',GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800305` — `JobTaskDimTemp.INSERT;`
- **record_write** — IF (ShortcutDimCode <> '') ELSE → IF (JobTaskDimTemp.GET('','',GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800309` — `JobTaskDimTemp.DELETE;`

---

### Codeunit 408.SetICDocDimFilters

- Depth: 0
- Call path: Codeunit 408.SetICDocDimFilters
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800159` — `ICDocDim.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800160` — `ICDocDim.SETRANGE("Table ID",TableID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800161` — `ICDocDim.SETRANGE("Transaction No.",TransactionNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800162` — `ICDocDim.SETRANGE("IC Partner Code",PartnerCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800163` — `ICDocDim.SETRANGE("Transaction Source",TransactionSource);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800164` — `ICDocDim.SETRANGE("Line No.",LineNo);`

---

### Codeunit 408.SetupObjectNoList

- Depth: 0
- Call path: Codeunit 408.SetupObjectNoList
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | REF | 1 |
| Table 15 | REF | 1 |
| Table 152 | REF | 1 |
| Table 156 | REF | 1 |
| Table 167 | REF | 1 |
| Table 18 | REF | 1 |
| Table 23 | REF | 1 |
| Table 27 | REF | 1 |
| Table 270 | REF | 1 |
| Table 413 | REF | 1 |
| Table 5071 | REF | 1 |
| Table 5105 | REF | 1 |
| Table 5200 | REF | 1 |
| Table 5600 | REF | 1 |
| Table 5628 | REF | 1 |
| Table 5714 | REF | 1 |
| Table 5723 | REF | 1 |
| Table 5800 | REF | 1 |
| Table 5903 | REF | 1 |
| Table 5904 | REF | 1 |
| Table 5940 | REF | 1 |
| Table 5965 | REF | 1 |
| Table 5968 | REF | 1 |
| Table 849 | REF | 1 |
| Table 850 | REF | 1 |
| Table 99000754 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799924` — `Object.SETRANGE(Type,Object.Type::Table);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799926-2799927` — `FOR Index := 1 TO ARRAYLEN(TableIDArray) DO BEGIN
        Object.SETRANGE(ID,TableIDArray[Index]);`
- **record_write** — IF (Object.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799930` — `TempObject.INSERT;`

---

### Codeunit 408.ShowDimensionSet

- Depth: 0
- Call path: Codeunit 408.ShowDimensionSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798959` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798961` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798965` — `DimSetEntry.RESET;`

---

### Codeunit 408.TypeToTableID1

- Depth: 0
- Call path: Codeunit 408.TypeToTableID1
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | REF | 1 |
| Table 18 | REF | 1 |
| Table 23 | REF | 1 |
| Table 270 | REF | 1 |
| Table 413 | REF | 1 |
| Table 5600 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (Type) = Type::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799535` — `EXIT(DATABASE::"G/L Account");`
- **exit** — CASE (Type) = Type::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799537` — `EXIT(DATABASE::Customer);`
- **exit** — CASE (Type) = Type::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799539` — `EXIT(DATABASE::Vendor);`
- **exit** — CASE (Type) = Type::"Bank Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799541` — `EXIT(DATABASE::"Bank Account");`
- **exit** — CASE (Type) = Type::"Fixed Asset" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799543` — `EXIT(DATABASE::"Fixed Asset");`
- **exit** — CASE (Type) = Type::"IC Partner" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799545` — `EXIT(DATABASE::"IC Partner");`

---

### Codeunit 408.TypeToTableID2

- Depth: 0
- Call path: Codeunit 408.TypeToTableID2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | REF | 1 |
| Table 156 | REF | 1 |
| Table 27 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (Type) = Type::Resource (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799553` — `EXIT(DATABASE::Resource);`
- **exit** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799555` — `EXIT(DATABASE::Item);`
- **exit** — CASE (Type) = Type::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799557` — `EXIT(DATABASE::"G/L Account");`

---

### Codeunit 408.TypeToTableID3

- Depth: 0
- Call path: Codeunit 408.TypeToTableID3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | REF | 1 |
| Table 156 | REF | 1 |
| Table 27 | REF | 1 |
| Table 5600 | REF | 1 |
| Table 5800 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (Type) = Type::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799565` — `EXIT(0);`
- **exit** — CASE (Type) = Type::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799567` — `EXIT(DATABASE::"G/L Account");`
- **exit** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799569` — `EXIT(DATABASE::Item);`
- **exit** — CASE (Type) = Type::Resource (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799571` — `EXIT(DATABASE::Resource);`
- **exit** — CASE (Type) = Type::"Fixed Asset" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799573` — `EXIT(DATABASE::"Fixed Asset");`
- **exit** — CASE (Type) = Type::"Charge (Item)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799575` — `EXIT(DATABASE::"Item Charge");`

---

### Codeunit 408.TypeToTableID4

- Depth: 0
- Call path: Codeunit 408.TypeToTableID4
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 156 | REF | 1 |
| Table 27 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (Type) = Type::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799583` — `EXIT(0);`
- **exit** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799585` — `EXIT(DATABASE::Item);`
- **exit** — CASE (Type) = Type::Resource (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799587` — `EXIT(DATABASE::Resource);`

---

### Codeunit 408.TypeToTableID5

- Depth: 0
- Call path: Codeunit 408.TypeToTableID5
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | REF | 1 |
| Table 156 | REF | 1 |
| Table 27 | REF | 1 |
| Table 5905 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (Type) = Type::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799595` — `EXIT(0);`
- **exit** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799597` — `EXIT(DATABASE::Item);`
- **exit** — CASE (Type) = Type::Resource (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799599` — `EXIT(DATABASE::Resource);`
- **exit** — CASE (Type) = Type::Cost (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799601` — `EXIT(DATABASE::"Service Cost");`
- **exit** — CASE (Type) = Type::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799603` — `EXIT(DATABASE::"G/L Account");`

---

### Codeunit 408.UpdateCostType

- Depth: 0
- Call path: Codeunit 408.UpdateCostType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | REF | 1 |

---

### Codeunit 408.UpdateDefaultDim

- Depth: 0
- Call path: Codeunit 408.UpdateDefaultDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 2 |

---

### Codeunit 408.UpdateGenJnlLineDim

- Depth: 0
- Call path: Codeunit 408.UpdateGenJnlLineDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.UpdateGenJnlLineDimFromCustLedgEntry

- Depth: 0
- Call path: Codeunit 408.UpdateGenJnlLineDimFromCustLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (DtldCustLedgEntry."Cust. Ledger Entry No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800679` — `CustLedgEntry.GET(DtldCustLedgEntry."Cust. Ledger Entry No.");`

---

### Codeunit 408.UpdateGenJnlLineDimFromVendLedgEntry

- Depth: 0
- Call path: Codeunit 408.UpdateGenJnlLineDimFromVendLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (DtldVendLedgEntry."Vendor Ledger Entry No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800689` — `VendLedgEntry.GET(DtldVendLedgEntry."Vendor Ledger Entry No.");`

---

### Codeunit 408.UpdateGlobalDimFromDimSetID

- Depth: 0
- Call path: Codeunit 408.UpdateGlobalDimFromDimSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 2 |

---

### Codeunit 408.UpdateJobTaskDim

- Depth: 0
- Call path: Codeunit 408.UpdateJobTaskDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 167 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (DefaultDimension."Table ID" <> DATABASE::Job) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800361` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800363` — `JobTask.SETRANGE("Job No.",DefaultDimension."No.");`
- **exit** — IF (JobTask.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800365` — `EXIT;`
- **exit** — IF (NOT CONFIRM(Text019,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800368` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800370` — `JobTaskDimension.SETRANGE("Job No.",DefaultDimension."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800371` — `JobTaskDimension.SETRANGE("Dimension Code",DefaultDimension."Dimension Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800372` — `JobTaskDimension.DELETEALL(TRUE);`
- **exit** — IF (FromOnDelete OR
         (DefaultDimension."Value Posting" = DefaultDimension."Value Posting"::"No Code") OR
         (DefaultDimension."Dimension Value Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800378` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800387` — `JobTaskDimension.INSERT(TRUE);`

---

### Codeunit 408.ValidateDimValueCode

- Depth: 0
- Call path: Codeunit 408.ValidateDimValueCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **error** — IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799642` — `ERROR(Text002,GLSetup.TABLECAPTION);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799643` — `DimVal.SETRANGE("Dimension Code",GLSetupShortcutDimCode[FieldNumber]);`
- **record_filter** — IF (ShortcutDimCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799645` — `DimVal.SETRANGE(Code,ShortcutDimCode);`
- **record_filter** — IF (ShortcutDimCode <> '') THEN → IF (NOT DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799647` — `DimVal.SETFILTER(Code,STRSUBSTNO('%1*',ShortcutDimCode));`
- **error** — IF (ShortcutDimCode <> '') THEN → IF (NOT DimVal.FINDFIRST) THEN → IF (DimVal.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799651-2799653` — `ERROR(
              STRSUBSTNO(Text003,
                ShortcutDimCode,DimVal.FIELDCAPTION(Code)));`

---

### Codeunit 408.ValidateShortcutDimValues

- Depth: 0
- Call path: Codeunit 408.ValidateShortcutDimValues
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_lookup** — IF (ShortcutDimCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799666` — `DimVal.GET(DimVal."Dimension Code",ShortcutDimCode);`
- **error** — IF (ShortcutDimCode <> '') THEN → IF (NOT CheckDim(DimVal."Dimension Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799668` — `ERROR(GetDimErr);`
- **error** — IF (ShortcutDimCode <> '') THEN → IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799670` — `ERROR(GetDimErr);`
- **record_write** — IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) THEN → IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799675` — `TempDimSetEntry.DELETE;`

---

### Page 479.SetFormCaption

- Depth: 1
- Call path: Codeunit 408.ShowDimensionSet → Page 479.SetFormCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 480.GetDimensionID

- Depth: 1
- Call path: Codeunit 408.EditDimensionSet → Page 480.GetDimensionID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3134380` — `EXIT(DimSetID);`

---

### Page 480.SetFormCaption

- Depth: 1
- Call path: Codeunit 408.EditDimensionSet → Page 480.SetFormCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 484.GetDimensionIDs

- Depth: 1
- Call path: Codeunit 408.EditReclasDimensionSet → Page 484.GetDimensionIDs
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 484.SetDimensionIDs

- Depth: 1
- Call path: Codeunit 408.EditReclasDimensionSet → Page 484.SetDimensionIDs
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3134551` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3134559` — `DimSetEntry.SETRANGE("Dimension Set ID",NewDimSetId);`

---

### Page 484.SetFormCaption

- Depth: 1
- Call path: Codeunit 408.EditReclasDimensionSet → Page 484.SetFormCaption
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 377.TranslateObject

- Depth: 1
- Call path: Codeunit 408.CheckDimIDConsistency → Table 377.TranslateObject
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Object.GET(ObjectType,ObjectID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:77599` — `EXIT(Object."Object Caption");`

---

### Table 480.GetDimensionSetID

- Depth: 1
- Call path: Codeunit 408.GetDimensionSetID → Table 480.GetDimensionSetID
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 6 |
| Table 481 | READ | 3 |
| Table 481 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (DimSetEntry."Dimension Set ID" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:85908` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetEntry."Dimension Set ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:85910` — `DimSetEntry.SETCURRENTKEY("Dimension Value ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:85911` — `DimSetEntry.SETFILTER("Dimension Code",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:85912` — `DimSetEntry.SETFILTER("Dimension Value Code",'<>%1','');`
- **exit** — IF (NOT DimSetEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:85915` — `EXIT(0);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:85919-85920` — `REPEAT
        DimSetEntry.TESTFIELD("Dimension Value ID");`
- **record_lookup** — IF (NOT Found) THEN → IF (NOT DimSetTreeNode.INSERT(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:85932` — `DimSetTreeNode.GET(DimSetTreeNode."Parent Dimension Set ID",DimSetTreeNode."Dimension Value ID");`
- **record_lookup** — IF (NOT DimSetTreeNode."In Use") THEN → IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:85938` — `DimSetTreeNode.GET(DimSetTreeNode."Parent Dimension Set ID",DimSetTreeNode."Dimension Value ID");`
- **record_write** — IF (NOT DimSetTreeNode."In Use") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:85941` — `DimSetTreeNode.MODIFY;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:85947` — `EXIT(DimSetTreeNode."Dimension Set ID");`

---

### Table 480.InsertDimSetEntries

- Depth: 2
- Call path: Codeunit 408.GetDimensionSetID → Table 480.GetDimensionSetID → Table 480.InsertDimSetEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 2 |
| Table 480 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:85959` — `DimSetEntry2.INSERT;`

---

## 4. Condition-to-data lineage

### Codeunit 408.AddDimSetIDtoTempEntry

IF condition: TempDimSetEntry.GET(DimSetID,'')
- Source: AllObjects.txt:2800609
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckBlockedDimAndValues

IF condition: DimSetID = 0
- Source: AllObjects.txt:2799993
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:2799997
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetID = 0) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetID = 0) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDim

IF condition: Dim.GET(DimCode)
- Source: AllObjects.txt:2799944
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.Blocked
- Source: AllObjects.txt:2799945
- Table field references:
  - Dim -> Table 348 (Dimension).Blocked [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Dim.GET(DimCode)) = True
    - Unresolved incoming values: Dim.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimBuffer

IF condition: DimBuffer.FINDSET
- Source: AllObjects.txt:2799291
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimBuffer.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimBufferValuePosting

IF condition: DimBuffer.FINDSET
- Source: AllObjects.txt:2799727
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimBuffer.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimComb

IF condition: NOT TempDimCombInitialized
- Source: AllObjects.txt:2799314
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempDimCombInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb.ISEMPTY
- Source: AllObjects.txt:2799316
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True
    - Unresolved incoming values: DimComb.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimCombEmpty
- Source: AllObjects.txt:2799320
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True
    - TempDimCombEmpty := TRUE (source line 2799317)
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False
    - Unresolved incoming values: TempDimCombEmpty
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False
    - Unresolved incoming values: TempDimCombEmpty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempDimBuf1.FINDSET
- Source: AllObjects.txt:2799323
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimFilter = ''
- Source: AllObjects.txt:2799330
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True
    - Unresolved incoming values: DimFilter
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True
    - Unresolved incoming values: DimFilter
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True
    - Unresolved incoming values: DimFilter
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterTooLong
- Source: AllObjects.txt:2799336
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True
    - Unresolved incoming values: FilterTooLong
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True
    - Unresolved incoming values: FilterTooLong
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True
    - Unresolved incoming values: FilterTooLong
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb.FINDSET
- Source: AllObjects.txt:2799339
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = True
    - Unresolved incoming values: DimComb.FINDSET
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = True
    - Unresolved incoming values: DimComb.FINDSET
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = True
    - Unresolved incoming values: DimComb.FINDSET
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CheckDimValueComb(                    TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",                    CurrentDimCode,CurrentDimValCode)
- Source: AllObjects.txt:2799351
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 2799347)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 2799348)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 2799347)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 2799348)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 2799347)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 2799348)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CheckDimValueComb(                    CurrentDimCode,CurrentDimValCode,                    TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code")
- Source: AllObjects.txt:2799357
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False -> IF (NOT                  CheckDimValueComb(                    TempDimBuf1."Dimension Code",TempDimBuf1…) = True
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 2: IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False -> IF (NOT                  CheckDimValueComb(                    TempDimBuf1."Dimension Code",TempDimBuf1…) = True
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False -> IF (NOT                  CheckDimValueComb(                    TempDimBuf1."Dimension Code",TempDimBuf1…) = True
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimBuf1.FINDSET
- Source: AllObjects.txt:2799372
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> CASE 
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                    CheckDimValueComb(                      TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",                      CurrentDimCode,CurrentDimValCode)
- Source: AllObjects.txt:2799383
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code", CurrentDimCode, CurrentDimValCode
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code", CurrentDimCode, CurrentDimValCode
  - Incoming path 3: CASE  -> IF (TempDimBuf1.FINDSET) = True -> CASE 
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code", CurrentDimCode, CurrentDimValCode
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")
- Source: AllObjects.txt:2799391
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT                    CheckDimValueComb(                      TempDimBuf1."Dimension Code",TempDim…) = True -> CASE 
    - Unresolved incoming values: CurrentDimCode, TempDimBuf1."Dimension Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: CurrentDimCode, TempDimBuf1."Dimension Code"
  - Incoming path 3: CASE 
    - Unresolved incoming values: CurrentDimCode, TempDimBuf1."Dimension Code"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked
- Source: AllObjects.txt:2799392
- Table field references:
  - DimComb -> Table 350 (Dimension Combination).Combination Restriction [Field 3, Option]
- Option member: Combination Restriction::Blocked - resolved; allowed values: Limited, Blocked
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT                    CheckDimValueComb(                      TempDimBuf1."Dimension Code",TempDim…) = True -> CASE  -> IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) = True
    - Unresolved incoming values: DimComb."Combination Restriction"
  - Incoming path 2: CASE  -> IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) = True
    - Unresolved incoming values: DimComb."Combination Restriction"
  - Incoming path 3: CASE  -> IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) = True
    - Unresolved incoming values: DimComb."Combination Restriction"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                    CheckDimValueComb(                      CurrentDimCode,CurrentDimValCode,TempDimBuf1."Dimension Code",                      TempDimBuf1."Dimension Value Code")
- Source: AllObjects.txt:2799399
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 3: CASE  -> IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) = True -> IF (DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked) = True -> CASE 
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimIDComb

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:2799138
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimIDConsistency

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:2800420
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedDimSetEntry.FINDSET
- Source: AllObjects.txt:2800421
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - Unresolved incoming values: PostedDimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - Unresolved incoming values: PostedDimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValue

IF condition: (DimCode <> '') AND (DimValCode <> '')
- Source: AllObjects.txt:2799962
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimCode, DimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.GET(DimCode,DimValCode)
- Source: AllObjects.txt:2799963
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True
    - Unresolved incoming values: DimCode, DimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.Blocked
- Source: AllObjects.txt:2799964
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Blocked [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True
    - Unresolved incoming values: DimVal.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (DimVal."Dimension Value Type" IN                   [DimVal."Dimension Value Type"::Standard,                    DimVal."Dimension Value Type"::"Begin-Total"])
- Source: AllObjects.txt:2799970
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Dimension Value Type [Field 4, Option]
- Option member: Dimension Value Type::Standard - resolved; allowed values: Standard, Heading, Total, Begin-Total, End-Total
- Option member: Dimension Value Type::Begin-Total - resolved; allowed values: Standard, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True -> IF (DimVal.Blocked) = True
    - Unresolved incoming values: DimVal."Dimension Value Type"
  - Incoming path 2: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True -> IF (DimVal.Blocked) = False
    - Unresolved incoming values: DimVal."Dimension Value Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValueComb

IF condition: DimValComb.GET(Dim1,Dim1Value,Dim2,Dim2Value)
- Source: AllObjects.txt:2799414
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Dim1, Dim1Value, Dim2, Dim2Value
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValuePosting

IF condition: NOT CheckBlockedDimAndValues(DimSetID)
- Source: AllObjects.txt:2799159
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FINDSET
- Source: AllObjects.txt:2799171
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = True
    - Unresolved incoming values: DefaultDim.FINDSET
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False
    - Unresolved incoming values: DefaultDim.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DefaultDim."Value Posting"
- Source: AllObjects.txt:2799174
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Value Posting [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')
- Source: AllObjects.txt:2799177
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory")
    - Unresolved incoming values: DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799178
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Prohibit Dimension Value Code"<>''
- Source: AllObjects.txt:2799196
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Prohibit Dimension Value Code [Field 50001, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: AllObjects.txt:2799198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: AllObjects.txt:2799202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Dimension Value Code" <> ''
- Source: AllObjects.txt:2799216
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code")
    - Unresolved incoming values: DefaultDim."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")
- Source: AllObjects.txt:2799217
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True
    - Unresolved incoming values: DefaultDim."Dimension Value Code", DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799220
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True -> IF (NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSe…) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: AllObjects.txt:2799239
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799240
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: AllObjects.txt:2799259
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code")
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799260
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code") -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckICDim

IF condition: ICDim.GET(ICDimCode)
- Source: AllObjects.txt:2800256
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ICDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ICDim.Blocked
- Source: AllObjects.txt:2800257
- Table field references:
  - ICDim -> Table 411 (IC Dimension).Blocked [Field 3, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ICDim.GET(ICDimCode)) = True
    - Unresolved incoming values: ICDim.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckICDimValue

IF condition: (ICDimCode <> '') AND (ICDimValCode <> '')
- Source: AllObjects.txt:2800225
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ICDimCode, ICDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ICDimVal.GET(ICDimCode,ICDimValCode)
- Source: AllObjects.txt:2800226
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ICDimCode <> '') AND (ICDimValCode <> '')) = True
    - Unresolved incoming values: ICDimCode, ICDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ICDimVal.Blocked
- Source: AllObjects.txt:2800227
- Table field references:
  - ICDimVal -> Table 412 (IC Dimension Value).Blocked [Field 5, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ICDimCode <> '') AND (ICDimValCode <> '')) = True -> IF (ICDimVal.GET(ICDimCode,ICDimValCode)) = True
    - Unresolved incoming values: ICDimVal.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (ICDimVal."Dimension Value Type" IN                   [ICDimVal."Dimension Value Type"::Standard,                    ICDimVal."Dimension Value Type"::"Begin-Total"])
- Source: AllObjects.txt:2800233
- Table field references:
  - ICDimVal -> Table 412 (IC Dimension Value).Dimension Value Type [Field 4, Option]
- Option member: Dimension Value Type::Standard - resolved; allowed values: Standard, Heading, Total, Begin-Total, End-Total
- Option member: Dimension Value Type::Begin-Total - resolved; allowed values: Standard, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ICDimCode <> '') AND (ICDimValCode <> '')) = True -> IF (ICDimVal.GET(ICDimCode,ICDimValCode)) = True -> IF (ICDimVal.Blocked) = True
    - Unresolved incoming values: ICDimVal."Dimension Value Type"
  - Incoming path 2: IF ((ICDimCode <> '') AND (ICDimValCode <> '')) = True -> IF (ICDimVal.GET(ICDimCode,ICDimValCode)) = True -> IF (ICDimVal.Blocked) = False
    - Unresolved incoming values: ICDimVal."Dimension Value Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckValuePosting

IF condition: DefaultDim.FINDSET
- Source: AllObjects.txt:2799764
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDim.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DefaultDim."Value Posting"
- Source: AllObjects.txt:2799767
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Value Posting [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')
- Source: AllObjects.txt:2799770
- Table field references:
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory")
    - Unresolved incoming values: TempDimBuf2.FINDFIRST, TempDimBuf2."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799773
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Prohibit Dimension Value Code"<>''
- Source: AllObjects.txt:2799792
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Prohibit Dimension Value Code [Field 50001, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
  - Incoming path 2: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
  - Incoming path 3: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = False
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: AllObjects.txt:2799794
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 2: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 3: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: AllObjects.txt:2799798
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 3: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Dimension Value Code" <> ''
- Source: AllObjects.txt:2799813
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code")
    - Unresolved incoming values: DefaultDim."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT TempDimBuf2.FINDFIRST) OR                            (DefaultDim."Dimension Value Code" <> TempDimBuf2."Dimension Value Code")
- Source: AllObjects.txt:2799814
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True
    - Unresolved incoming values: TempDimBuf2.FINDFIRST, DefaultDim."Dimension Value Code", TempDimBuf2."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799817
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True -> IF ((NOT TempDimBuf2.FINDFIRST) OR                            (DefaultDim."Dimension Value Code" <> Tem…) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimBuf2.FINDFIRST
- Source: AllObjects.txt:2799836
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False
    - Unresolved incoming values: TempDimBuf2.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799837
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False -> IF (TempDimBuf2.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimBuf2.FINDFIRST
- Source: AllObjects.txt:2799856
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code")
    - Unresolved incoming values: TempDimBuf2.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799857
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code") -> IF (TempDimBuf2.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ConvertDimtoICDim

IF condition: Dim.GET(FromDim)
- Source: AllObjects.txt:2800209
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ConvertDimValuetoICDimVal

IF condition: DimValue.GET(FromDim,FromDimValue)
- Source: AllObjects.txt:2800217
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDim, FromDimValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ConvertICDimtoDim

IF condition: ICDim.GET(FromICDim)
- Source: AllObjects.txt:2800193
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromICDim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ConvertICDimValuetoDimValue

IF condition: ICDimValue.GET(FromICDim,FromICDimValue)
- Source: AllObjects.txt:2800201
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromICDim, FromICDimValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CopyDocDimtoICDocDim

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:2800111
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ICDim <> '') AND (ICDimValue <> '')
- Source: AllObjects.txt:2800115
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - ICDimValue := ConvertDimValuetoICDimVal(DimSetEntry."Dimension Code",DimSetEntry."Dimension Value Code") (source line 2800114)
      - Upstream DimSetEntry."Dimension Code" has no tracked assignment on this path
      - Upstream DimSetEntry."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: ICDim
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - ICDimValue := ConvertDimValuetoICDimVal(DimSetEntry."Dimension Code",DimSetEntry."Dimension Value Code") (source line 2800114)
      - Upstream DimSetEntry."Dimension Code" has no tracked assignment on this path
      - Upstream DimSetEntry."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: ICDim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CopyICDocDimtoICDocDim

IF condition: FINDSET
- Source: AllObjects.txt:2800132
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CopyICJnlDimToICJnlDim

IF condition: FromInOutBoxLineDim.FINDSET
- Source: AllObjects.txt:2800096
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromInOutBoxLineDim.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CopyJnlLineDimToICJnlDim

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:2800047
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ICDim <> '') AND (ICDimValue <> '')
- Source: AllObjects.txt:2800051
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - ICDimValue := ConvertDimValuetoICDimVal(DimSetEntry."Dimension Code",DimSetEntry."Dimension Value Code") (source line 2800050)
      - Upstream DimSetEntry."Dimension Code" has no tracked assignment on this path
      - Upstream DimSetEntry."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: ICDim
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - ICDimValue := ConvertDimValuetoICDimVal(DimSetEntry."Dimension Code",DimSetEntry."Dimension Value Code") (source line 2800050)
      - Upstream DimSetEntry."Dimension Code" has no tracked assignment on this path
      - Upstream DimSetEntry."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: ICDim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CopyJobTaskDimToJobTaskDim

IF condition: JobTaskDimension.FINDSET
- Source: AllObjects.txt:2800405
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobTaskDimension.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CreateDimSetFromJobTaskDim

IF condition: FINDSET
- Source: AllObjects.txt:2800652
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CreateDimSetIDFromDimBuf

IF condition: DimBuf.FINDSET
- Source: AllObjects.txt:2800522
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimBuf.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CreateDimSetIDFromICDocDim

IF condition: ICDocDim.FIND('-')
- Source: AllObjects.txt:2800476
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CreateDimSetIDFromICJnlLineDim

IF condition: ICInboxOutboxJnlLineDim.FIND('-')
- Source: AllObjects.txt:2800491
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.DefaultDimOnDelete

IF condition: DefaultDimension."Table ID" = DATABASE::Job
- Source: AllObjects.txt:2800088
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDimension."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.DefaultDimOnInsert

IF condition: DefaultDimension."Table ID" = DATABASE::Job
- Source: AllObjects.txt:2800068
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDimension."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.DefaultDimOnModify

IF condition: DefaultDimension."Table ID" = DATABASE::Job
- Source: AllObjects.txt:2800078
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDimension."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.DeleteDefaultDim

IF condition: NOT DefaultDim.ISEMPTY
- Source: AllObjects.txt:2799613
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDim.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.DeleteICDocDim

IF condition: NOT ICDocDim.ISEMPTY
- Source: AllObjects.txt:2800172
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ICDocDim.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.DeleteICJnlDim

IF condition: NOT ICJnlDim.ISEMPTY
- Source: AllObjects.txt:2800185
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ICJnlDim.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetCombinedDimensionSetID

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:2799053
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code"
- Source: AllObjects.txt:2799060
- Table field references:
  - TempDimSetEntry -> Table 480 (Dimension Set Entry).Dimension Code [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[2] = TempDimSetEntry."Dimension Code"
- Source: AllObjects.txt:2799062
- Table field references:
  - TempDimSetEntry -> Table 480 (Dimension Set Entry).Dimension Code [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True -> IF (GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code") = True
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False -> IF (GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code") = True
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - Incoming path 3: IF (DimSetEntry.FINDSET) = True -> IF (GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code") = False
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetConsolidatedDimFilterByDimFilter

IF condition: Dimension.FINDSET
- Source: AllObjects.txt:2800716
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Dimension.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDefaultDimID

IF condition: InheritFromDimSetID > 0
- Source: AllObjects.txt:2799457
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InheritFromDimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry0.FINDSET
- Source: AllObjects.txt:2799461
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True
    - Unresolved incoming values: TempDimSetEntry0.FINDSET
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False
    - Unresolved incoming values: TempDimSetEntry0.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FINDSET
- Source: AllObjects.txt:2799478
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True
    - Unresolved incoming values: DefaultDim.FINDSET
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True
    - Unresolved incoming values: DefaultDim.FINDSET
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False
    - Unresolved incoming values: DefaultDim.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempDimBuf2.FINDFIRST
- Source: AllObjects.txt:2799482
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True
    - Unresolved incoming values: TempDimBuf2.FINDFIRST
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True
    - Unresolved incoming values: TempDimBuf2.FINDFIRST
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True
    - Unresolved incoming values: TempDimBuf2.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")
- Source: AllObjects.txt:2799490
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Table ID [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False
    - Unresolved incoming values: SourceCode, DefaultDim."Table ID"
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False
    - Unresolved incoming values: SourceCode, DefaultDim."Table ID"
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False
    - Unresolved incoming values: SourceCode, DefaultDim."Table ID"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")
- Source: AllObjects.txt:2799491
- Table field references:
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Table ID [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True
    - TempDimBuf2."Table ID" := InheritFromTableNo (source line 2799464)
      - Upstream InheritFromTableNo has no tracked assignment on this path
    - Unresolved incoming values: SourceCode
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True
    - TempDimBuf2."Table ID" := InheritFromTableNo (source line 2799464)
      - Upstream InheritFromTableNo has no tracked assignment on this path
    - Unresolved incoming values: SourceCode
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True
    - TempDimBuf2."Table ID" := InheritFromTableNo (source line 2799464)
      - Upstream InheritFromTableNo has no tracked assignment on this path
    - Unresolved incoming values: SourceCode
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDimPriority1.Priority < DefaultDimPriority2.Priority
- Source: AllObjects.txt:2799492
- Table field references:
  - DefaultDimPriority1 -> Table 354 (Default Dimension Priority).Priority [Field 4, Integer]
  - DefaultDimPriority2 -> Table 354 (Default Dimension Priority).Priority [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True -> IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) = True
    - Unresolved incoming values: DefaultDimPriority1.Priority, DefaultDimPriority2.Priority
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True -> IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) = True
    - Unresolved incoming values: DefaultDimPriority1.Priority, DefaultDimPriority2.Priority
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True -> IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) = True
    - Unresolved incoming values: DefaultDimPriority1.Priority, DefaultDimPriority2.Priority
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[1] = TempDimBuf2."Dimension Code"
- Source: AllObjects.txt:2799508
- Table field references:
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 2799486)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 2799486)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 2799486)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[2] = TempDimBuf2."Dimension Code"
- Source: AllObjects.txt:2799510
- Table field references:
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True -> IF (GLSetupShortcutDimCode[1] = TempDimBuf2."Dimension Code") = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 2799486)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True -> IF (GLSetupShortcutDimCode[1] = TempDimBuf2."Dimension Code") = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 2799486)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True -> IF (GLSetupShortcutDimCode[1] = TempDimBuf2."Dimension Code") = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 2799486)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimBuf2.FINDSET
- Source: AllObjects.txt:2799518
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TempDimBuf2.FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempDimBuf2.FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempDimBuf2.FINDSET
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDeltaDimSetID

IF condition: NewParentDimSetID = OldParentDimSetID
- Source: AllObjects.txt:2799076
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewParentDimSetID, OldParentDimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntryDeleted.FINDSET
- Source: AllObjects.txt:2799081
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewParentDimSetID = OldParentDimSetID) = True
    - Unresolved incoming values: TempDimSetEntryDeleted.FINDSET
  - Incoming path 2: IF (NewParentDimSetID = OldParentDimSetID) = False
    - Unresolved incoming values: TempDimSetEntryDeleted.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntryDeleted.FINDSET
- Source: AllObjects.txt:2799090
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewParentDimSetID = OldParentDimSetID) = True -> IF (TempDimSetEntryDeleted.FINDSET) = True
    - Unresolved incoming values: TempDimSetEntryDeleted.FINDSET
  - Incoming path 2: IF (NewParentDimSetID = OldParentDimSetID) = False -> IF (TempDimSetEntryDeleted.FINDSET) = True
    - Unresolved incoming values: TempDimSetEntryDeleted.FINDSET
  - Incoming path 3: IF (NewParentDimSetID = OldParentDimSetID) = True -> IF (TempDimSetEntryDeleted.FINDSET) = False
    - Unresolved incoming values: TempDimSetEntryDeleted.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntryNew.FINDSET
- Source: AllObjects.txt:2799096
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewParentDimSetID = OldParentDimSetID) = True -> IF (TempDimSetEntryDeleted.FINDSET) = True -> IF (TempDimSetEntryDeleted.FINDSET) = True
    - Unresolved incoming values: TempDimSetEntryNew.FINDSET
  - Incoming path 2: IF (NewParentDimSetID = OldParentDimSetID) = False -> IF (TempDimSetEntryDeleted.FINDSET) = True -> IF (TempDimSetEntryDeleted.FINDSET) = True
    - Unresolved incoming values: TempDimSetEntryNew.FINDSET
  - Incoming path 3: IF (NewParentDimSetID = OldParentDimSetID) = True -> IF (TempDimSetEntryDeleted.FINDSET) = False -> IF (TempDimSetEntryDeleted.FINDSET) = True
    - Unresolved incoming values: TempDimSetEntryNew.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDimensionSet

IF condition: FINDSET
- Source: AllObjects.txt:2798947
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDimSetEntryDefaultDim

IF condition: NOT DimSetEntry2.ISEMPTY
- Source: AllObjects.txt:2800698
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimBuf2.FINDSET
- Source: AllObjects.txt:2800700
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimSetEntry2.ISEMPTY) = True
    - Unresolved incoming values: TempDimBuf2.FINDSET
  - Incoming path 2: IF (NOT DimSetEntry2.ISEMPTY) = False
    - Unresolved incoming values: TempDimBuf2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDimSetIDsForBlank

IF condition: DimSetEntry2.FINDSET
- Source: AllObjects.txt:2800556
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry.FINDSET
- Source: AllObjects.txt:2800567
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry2.FINDSET) = True
    - Unresolved incoming values: TempDimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetEntry2.FINDSET) = False
    - Unresolved incoming values: TempDimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDimSetIDsForFilter

IF condition: DimSetEntry2.FINDSET
- Source: AllObjects.txt:2800536
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FilterIncludesBlank(DimCode,DimValueFilter)
- Source: AllObjects.txt:2800540
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry2.FINDSET) = True
    - Unresolved incoming values: DimCode, DimValueFilter
  - Incoming path 2: IF (DimSetEntry2.FINDSET) = False
    - Unresolved incoming values: DimCode, DimValueFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetGLSetup

IF condition: NOT HasGotGLSetup
- Source: AllObjects.txt:2799118
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotGLSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetNextDimSetFilterChunk

IF condition: Length > MAXSTRLEN(DimSetFilterChunk)
- Source: AllObjects.txt:2800577
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Length, DimSetFilterChunk
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry2.FINDSET
- Source: AllObjects.txt:2800581
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Length > MAXSTRLEN(DimSetFilterChunk)) = True
    - Unresolved incoming values: TempDimSetEntry2.FINDSET
  - Incoming path 2: IF (Length > MAXSTRLEN(DimSetFilterChunk)) = False
    - Unresolved incoming values: TempDimSetEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetShortcutDimensions

IF condition: GLSetupShortcutDimCode[i] <> ''
- Source: AllObjects.txt:2799715
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode, i
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[i])
- Source: AllObjects.txt:2799716
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[i] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode, i
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.InsertJobTaskDim

IF condition: DefaultDim.FINDSET(FALSE,FALSE)
- Source: AllObjects.txt:2800320
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]
- Source: AllObjects.txt:2800329
- Table field references:
  - JobTaskDim -> Table 1002 (Job Task Dimension).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True
    - JobTaskDim."Dimension Code" := DefaultDim."Dimension Code" (source line 2800326)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (DefaultDim.FINDSET(FALSE,FALSE)) = False
    - JobTaskDim."Dimension Code" := DefaultDim."Dimension Code" (source line 2800326)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]
- Source: AllObjects.txt:2800331
- Table field references:
  - JobTaskDim -> Table 1002 (Job Task Dimension).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True
    - JobTaskDim."Dimension Code" := DefaultDim."Dimension Code" (source line 2800326)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (DefaultDim.FINDSET(FALSE,FALSE)) = False -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True
    - JobTaskDim."Dimension Code" := DefaultDim."Dimension Code" (source line 2800326)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = False
    - JobTaskDim."Dimension Code" := DefaultDim."Dimension Code" (source line 2800326)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDimTemp.FINDSET
- Source: AllObjects.txt:2800337
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True
    - Unresolved incoming values: JobTaskDimTemp.FINDSET
  - Incoming path 2: IF (DefaultDim.FINDSET(FALSE,FALSE)) = False -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True
    - Unresolved incoming values: JobTaskDimTemp.FINDSET
  - Incoming path 3: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = False -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True
    - Unresolved incoming values: JobTaskDimTemp.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]
- Source: AllObjects.txt:2800346
- Table field references:
  - JobTaskDim -> Table 1002 (Job Task Dimension).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True -> IF (JobTaskDimTemp.FINDSET) = True
    - JobTaskDim."Dimension Code" := JobTaskDimTemp."Dimension Code" (source line 2800343)
      - Upstream JobTaskDimTemp."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (DefaultDim.FINDSET(FALSE,FALSE)) = False -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True -> IF (JobTaskDimTemp.FINDSET) = True
    - JobTaskDim."Dimension Code" := JobTaskDimTemp."Dimension Code" (source line 2800343)
      - Upstream JobTaskDimTemp."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = False -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True -> IF (JobTaskDimTemp.FINDSET) = True
    - JobTaskDim."Dimension Code" := JobTaskDimTemp."Dimension Code" (source line 2800343)
      - Upstream JobTaskDimTemp."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]
- Source: AllObjects.txt:2800348
- Table field references:
  - JobTaskDim -> Table 1002 (Job Task Dimension).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True -> IF (JobTaskDimTemp.FINDSET) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True
    - JobTaskDim."Dimension Code" := JobTaskDimTemp."Dimension Code" (source line 2800343)
      - Upstream JobTaskDimTemp."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (DefaultDim.FINDSET(FALSE,FALSE)) = False -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True -> IF (JobTaskDimTemp.FINDSET) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True
    - JobTaskDim."Dimension Code" := JobTaskDimTemp."Dimension Code" (source line 2800343)
      - Upstream JobTaskDimTemp."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = False -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True -> IF (JobTaskDimTemp.FINDSET) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True
    - JobTaskDim."Dimension Code" := JobTaskDimTemp."Dimension Code" (source line 2800343)
      - Upstream JobTaskDimTemp."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.LookupDimValueCode

IF condition: GLSetupShortcutDimCode[FieldNumber] = ''
- Source: AllObjects.txt:2799623
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,DimVal) = ACTION::LookupOK
- Source: AllObjects.txt:2799628
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[FieldNumber] = '') = True
    - Unresolved incoming values: DimVal, ACTION
  - Incoming path 2: IF (GLSetupShortcutDimCode[FieldNumber] = '') = False
    - Unresolved incoming values: DimVal, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.LookupDimValueCodeNoUpdate

IF condition: GLSetupShortcutDimCode[FieldNumber] = ''
- Source: AllObjects.txt:2800020
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,DimVal) = ACTION::LookupOK
- Source: AllObjects.txt:2800023
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[FieldNumber] = '') = True
    - Unresolved incoming values: DimVal, ACTION
  - Incoming path 2: IF (GLSetupShortcutDimCode[FieldNumber] = '') = False
    - Unresolved incoming values: DimVal, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.MoveICDocDimtoICDocDim

IF condition: FINDSET
- Source: AllObjects.txt:2800146
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.SaveDefaultDim

IF condition: ShortcutDimCode <> ''
- Source: AllObjects.txt:2799690
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])
- Source: AllObjects.txt:2799691
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: TableID, No, GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])
- Source: AllObjects.txt:2799704
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = False
    - Unresolved incoming values: TableID, No, GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.SaveJobTaskDim

IF condition: ShortcutDimCode <> ''
- Source: AllObjects.txt:2800275
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])
- Source: AllObjects.txt:2800276
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])
- Source: AllObjects.txt:2800289
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = False
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.SaveJobTaskTempDim

IF condition: ShortcutDimCode <> ''
- Source: AllObjects.txt:2800296
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDimTemp.GET('','',GLSetupShortcutDimCode[FieldNumber])
- Source: AllObjects.txt:2800297
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDimTemp.GET('','',GLSetupShortcutDimCode[FieldNumber])
- Source: AllObjects.txt:2800308
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = False
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.SetupObjectNoList

IF condition: Object.FINDFIRST
- Source: AllObjects.txt:2799928
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Object.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID1

CASE condition: Type
- Source: AllObjects.txt:2799533
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID2

CASE condition: Type
- Source: AllObjects.txt:2799551
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID3

CASE condition: Type
- Source: AllObjects.txt:2799563
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID4

CASE condition: Type
- Source: AllObjects.txt:2799581
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID5

CASE condition: Type
- Source: AllObjects.txt:2799593
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateCostType

IF condition: CostAccSetup.GET AND (DefaultDimension."Table ID" = DATABASE::"G/L Account")
- Source: AllObjects.txt:2800638
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDimension."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(DefaultDimension."No.")
- Source: AllObjects.txt:2800639
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccSetup.GET AND (DefaultDimension."Table ID" = DATABASE::"G/L Account")) = True
    - Unresolved incoming values: DefaultDimension."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateDefaultDim

IF condition: DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[1])
- Source: AllObjects.txt:2799433
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableID, No, GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[2])
- Source: AllObjects.txt:2799437
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[1])) = True
    - Unresolved incoming values: TableID, No, GLSetupShortcutDimCode
  - Incoming path 2: IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[1])) = False
    - Unresolved incoming values: TableID, No, GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGenJnlLineDimFromCustLedgEntry

IF condition: DtldCustLedgEntry."Cust. Ledger Entry No." <> 0
- Source: AllObjects.txt:2800678
- Table field references:
  - DtldCustLedgEntry -> Table 379 (Detailed Cust. Ledg. Entry).Cust. Ledger Entry No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCustLedgEntry."Cust. Ledger Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGenJnlLineDimFromVendLedgEntry

IF condition: DtldVendLedgEntry."Vendor Ledger Entry No." <> 0
- Source: AllObjects.txt:2800688
- Table field references:
  - DtldVendLedgEntry -> Table 380 (Detailed Vendor Ledg. Entry).Vendor Ledger Entry No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldVendLedgEntry."Vendor Ledger Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGlobalDimFromDimSetID

IF condition: GLSetupShortcutDimCode[1] <> ''
- Source: AllObjects.txt:2799033
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])
- Source: AllObjects.txt:2799034
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[2] <> ''
- Source: AllObjects.txt:2799036
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = True
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = False
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (GLSetupShortcutDimCode[1] <> '') = False
    - Unresolved incoming values: GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[2])
- Source: AllObjects.txt:2799037
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = True -> IF (GLSetupShortcutDimCode[2] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
  - Incoming path 2: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = False -> IF (GLSetupShortcutDimCode[2] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
  - Incoming path 3: IF (GLSetupShortcutDimCode[1] <> '') = False -> IF (GLSetupShortcutDimCode[2] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateJobTaskDim

IF condition: DefaultDimension."Table ID" <> DATABASE::Job
- Source: AllObjects.txt:2800360
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDimension."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTask.ISEMPTY
- Source: AllObjects.txt:2800364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDimension."Table ID" <> DATABASE::Job) = True
    - Unresolved incoming values: JobTask.ISEMPTY
  - Incoming path 2: IF (DefaultDimension."Table ID" <> DATABASE::Job) = False
    - Unresolved incoming values: JobTask.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text019,TRUE)
- Source: AllObjects.txt:2800367
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDimension."Table ID" <> DATABASE::Job) = True -> IF (JobTask.ISEMPTY) = True
    - Unresolved incoming values: Text019
  - Incoming path 2: IF (DefaultDimension."Table ID" <> DATABASE::Job) = False -> IF (JobTask.ISEMPTY) = True
    - Unresolved incoming values: Text019
  - Incoming path 3: IF (DefaultDimension."Table ID" <> DATABASE::Job) = True -> IF (JobTask.ISEMPTY) = False
    - Unresolved incoming values: Text019
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromOnDelete OR          (DefaultDimension."Value Posting" = DefaultDimension."Value Posting"::"No Code") OR          (DefaultDimension."Dimension Value Code" = '')
- Source: AllObjects.txt:2800374
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).Value Posting [Field 5, Option]
  - DefaultDimension -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
- Option member: Value Posting::No Code - unverified; allowed values: [, Code Mandatory, Same Code, No Code]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDimension."Table ID" <> DATABASE::Job) = True -> IF (JobTask.ISEMPTY) = True -> IF (NOT CONFIRM(Text019,TRUE)) = True
    - Unresolved incoming values: FromOnDelete, DefaultDimension."Value Posting", DefaultDimension."Dimension Value Code"
  - Incoming path 2: IF (DefaultDimension."Table ID" <> DATABASE::Job) = False -> IF (JobTask.ISEMPTY) = True -> IF (NOT CONFIRM(Text019,TRUE)) = True
    - Unresolved incoming values: FromOnDelete, DefaultDimension."Value Posting", DefaultDimension."Dimension Value Code"
  - Incoming path 3: IF (DefaultDimension."Table ID" <> DATABASE::Job) = True -> IF (JobTask.ISEMPTY) = False -> IF (NOT CONFIRM(Text019,TRUE)) = True
    - Unresolved incoming values: FromOnDelete, DefaultDimension."Value Posting", DefaultDimension."Dimension Value Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTask.FINDSET
- Source: AllObjects.txt:2800380
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDimension."Table ID" <> DATABASE::Job) = True -> IF (JobTask.ISEMPTY) = True -> IF (NOT CONFIRM(Text019,TRUE)) = True -> IF (FromOnDelete OR          (DefaultDimension."Value Posting" = DefaultDimension."Value Posting"::"No …) = True
    - Unresolved incoming values: JobTask.FINDSET
  - Incoming path 2: IF (DefaultDimension."Table ID" <> DATABASE::Job) = False -> IF (JobTask.ISEMPTY) = True -> IF (NOT CONFIRM(Text019,TRUE)) = True -> IF (FromOnDelete OR          (DefaultDimension."Value Posting" = DefaultDimension."Value Posting"::"No …) = True
    - Unresolved incoming values: JobTask.FINDSET
  - Incoming path 3: IF (DefaultDimension."Table ID" <> DATABASE::Job) = True -> IF (JobTask.ISEMPTY) = False -> IF (NOT CONFIRM(Text019,TRUE)) = True -> IF (FromOnDelete OR          (DefaultDimension."Value Posting" = DefaultDimension."Value Posting"::"No …) = True
    - Unresolved incoming values: JobTask.FINDSET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ValidateDimValueCode

IF condition: (GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')
- Source: AllObjects.txt:2799641
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber, ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShortcutDimCode <> ''
- Source: AllObjects.txt:2799644
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = True
    - Unresolved incoming values: ShortcutDimCode
  - Incoming path 2: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = False
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimVal.FINDFIRST
- Source: AllObjects.txt:2799646
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = True -> IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = False -> IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: AllObjects.txt:2799648
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = True -> IF (ShortcutDimCode <> '') = True -> IF (NOT DimVal.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = False -> IF (ShortcutDimCode <> '') = True -> IF (NOT DimVal.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ValidateShortcutDimValues

IF condition: ShortcutDimCode <> ''
- Source: AllObjects.txt:2799665
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckDim(DimVal."Dimension Code")
- Source: AllObjects.txt:2799667
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Dimension Code [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True
    - DimVal."Dimension Code" := GLSetupShortcutDimCode[FieldNumber] (source line 2799664)
      - Upstream GLSetupShortcutDimCode has no tracked assignment on this path
      - Upstream FieldNumber has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)
- Source: AllObjects.txt:2799669
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Dimension Code [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True
    - Unresolved incoming values: DimVal."Dimension Code", ShortcutDimCode
  - Incoming path 2: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = False
    - DimVal."Dimension Code" := GLSetupShortcutDimCode[FieldNumber] (source line 2799664)
      - Upstream GLSetupShortcutDimCode has no tracked assignment on this path
      - Upstream FieldNumber has no tracked assignment on this path
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")
- Source: AllObjects.txt:2799673
- Table field references:
  - TempDimSetEntry -> Table 480 (Dimension Set Entry).Dimension Set ID [Field 1, Integer]
  - DimVal -> Table 349 (Dimension Value).Dimension Code [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True
    - Unresolved incoming values: TempDimSetEntry."Dimension Set ID", DimVal."Dimension Code"
  - Incoming path 2: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = False -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True
    - Unresolved incoming values: TempDimSetEntry."Dimension Set ID", DimVal."Dimension Code"
  - Incoming path 3: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = False
    - Unresolved incoming values: TempDimSetEntry."Dimension Set ID", DimVal."Dimension Code"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode
- Source: AllObjects.txt:2799674
- Table field references:
  - TempDimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True
    - Unresolved incoming values: TempDimSetEntry."Dimension Value Code", ShortcutDimCode
  - Incoming path 2: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = False -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True
    - Unresolved incoming values: TempDimSetEntry."Dimension Value Code", ShortcutDimCode
  - Incoming path 3: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = False -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True
    - Unresolved incoming values: TempDimSetEntry."Dimension Value Code", ShortcutDimCode
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShortcutDimCode <> ''
- Source: AllObjects.txt:2799676
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True -> IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) = True
    - Unresolved incoming values: ShortcutDimCode
  - Incoming path 2: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = False -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True -> IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) = True
    - Unresolved incoming values: ShortcutDimCode
  - Incoming path 3: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = False -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True -> IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) = True
    - Unresolved incoming values: ShortcutDimCode
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry.INSERT
- Source: AllObjects.txt:2799680
- Table field references:
  - TempDimSetEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True -> IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) = True -> IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: TempDimSetEntry.INSERT
  - Incoming path 2: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = False -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True -> IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) = True -> IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: TempDimSetEntry.INSERT
  - Incoming path 3: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = False -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True -> IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) = True -> IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: TempDimSetEntry.INSERT
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 484.SetDimensionIDs

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:3134552
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:3134560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 377.TranslateObject

IF condition: Object.GET(ObjectType,ObjectID)
- Source: AllObjects.txt:77598
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ObjectType, ObjectID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 480.GetDimensionSetID

IF condition: DimSetEntry."Dimension Set ID" > 0
- Source: AllObjects.txt:85907
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Set ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDSET
- Source: AllObjects.txt:85914
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:85921
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True
    - Found := TRUE (source line 85917)
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True
    - Found := TRUE (source line 85917)
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False
    - Found := TRUE (source line 85917)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")
- Source: AllObjects.txt:85922
- Table field references:
  - DimSetTreeNode -> Table 481 (Dimension Set Tree Node).Dimension Set ID [Field 3, Integer]
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value ID [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True
    - DimSetTreeNode."Dimension Set ID" := 0 (source line 85918)
    - Unresolved incoming values: DimSetEntry."Dimension Value ID"
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True
    - DimSetTreeNode."Dimension Set ID" := 0 (source line 85918)
    - Unresolved incoming values: DimSetEntry."Dimension Value ID"
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True
    - DimSetTreeNode."Dimension Set ID" := 0 (source line 85918)
    - Unresolved incoming values: DimSetEntry."Dimension Value ID"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: AllObjects.txt:85926
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True
    - Found := FALSE (source line 85923)
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True
    - Found := FALSE (source line 85923)
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True
    - Found := FALSE (source line 85923)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetTreeNode.INSERT(TRUE)
- Source: AllObjects.txt:85931
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetTreeNode."In Use"
- Source: AllObjects.txt:85935
- Table field references:
  - DimSetTreeNode -> Table 481 (Dimension Set Tree Node).In Use [Field 4, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True
    - DimSetTreeNode."In Use" := FALSE (source line 85930)
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True
    - DimSetTreeNode."In Use" := FALSE (source line 85930)
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True
    - DimSetTreeNode."In Use" := FALSE (source line 85930)
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:85936
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True -> IF (NOT DimSetTreeNode."In Use") = True
    - Found := FALSE (source line 85923)
  - Incoming path 2: IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True -> IF (NOT DimSetTreeNode."In Use") = True
    - Found := FALSE (source line 85923)
  - Incoming path 3: IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True -> IF (NOT DimSetTreeNode."In Use") = True
    - Found := FALSE (source line 85923)
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 480.InsertDimSetEntries

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:85955
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 349 — Dimension Value | READ | 3 | 0 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 25 | 0 |
| Table 480 — Dimension Set Entry | READ | 53 | 1 |
| Table 481 — Dimension Set Tree Node | READ | 3 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 1 | 0 |
| Table 15 — G/L Account | REF | 6 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 5 | 0 |
| Table 167 — Job | REF | 6 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 23 — Vendor | REF | 2 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 1 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5600 — Fixed Asset | REF | 3 | 0 |
| Table 5628 — Insurance | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 1 | 0 |
| Table 5723 — Product Group | REF | 1 | 1 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 1 | 0 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 99000754 — Work Center | REF | 1 | 0 |
| Table 348 — Dimension | RELATION | 3 | 0 |
| Table 349 — Dimension Value | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | SOURCE | 2 | 0 |
| Table 482 — Reclas. Dimension Set Buffer | SOURCE | 1 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 0 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 8 | 0 |
| Table 481 — Dimension Set Tree Node | VAR | 1 | 0 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 4 | 0 |
| Table 481 — Dimension Set Tree Node | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 408.CheckDimBufferValuePosting | MODIFIED_STANDARD | Codeunit 408.CheckValuePosting | CHANGED |
| Codeunit 408.CheckDimIDConsistency | MODIFIED_STANDARD | Table 377.TranslateObject | STANDARD_UNCHANGED |
| Codeunit 408.CheckDimValuePosting | CHANGED | Codeunit 408.CheckBlockedDimAndValues | MODIFIED_STANDARD |
| Codeunit 408.CheckDimValuePosting | CHANGED | Table 377.TranslateObject | STANDARD_UNCHANGED |
| Codeunit 408.CheckValuePosting | CHANGED | Table 377.TranslateObject | STANDARD_UNCHANGED |
| Codeunit 408.EditReclasDimensionSet | MODIFIED_STANDARD | Page 484.GetDimensionIDs | STANDARD_UNCHANGED |
| Codeunit 408.EditReclasDimensionSet | MODIFIED_STANDARD | Page 484.SetDimensionIDs | STANDARD_UNCHANGED |
| Codeunit 408.EditReclasDimensionSet | MODIFIED_STANDARD | Page 484.SetFormCaption | STANDARD_UNCHANGED |
| Codeunit 408.EditReclasDimensionSet2 | MODIFIED_STANDARD | Page 484.GetDimensionIDs | STANDARD_UNCHANGED |
| Codeunit 408.EditReclasDimensionSet2 | MODIFIED_STANDARD | Page 484.SetDimensionIDs | STANDARD_UNCHANGED |
| Codeunit 408.EditReclasDimensionSet2 | MODIFIED_STANDARD | Page 484.SetFormCaption | STANDARD_UNCHANGED |
| Codeunit 408.GetDimensionSetID | MODIFIED_STANDARD | Table 480.GetDimensionSetID | STANDARD_UNCHANGED |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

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

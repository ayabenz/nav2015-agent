# NAV Business Process: Codeunit 408

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 408`
- Maximum call depth: `5`
- Procedures discovered: `93`
- CALL edges: `85`
- Procedures with condition analysis: `93`
- Table metadata loaded: `51`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 93 |
| Call edges | 85 |
| Tables referenced | 36 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 2 |
| Table usage INSERT | 5 |
| Table usage MODIFY | 2 |
| Table usage READ | 85 |
| Table usage REF | 54 |
| Table usage RELATION | 4 |
| Table usage SOURCE | 3 |
| Table usage VALIDATE | 5 |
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
  - Evidence: `Codeunit408.txt:1737` — `TempDimSetEntry.MODIFY;`
- **record_write** — IF (TempDimSetEntry.GET(DimSetID,'')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1741` — `TempDimSetEntry.INSERT`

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
  - Evidence: `Codeunit408.txt:1120` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1121` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1122` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1129` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1132` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:1074` — `EXIT(FALSE);`
- **exit** — IF (Dim.GET(DimCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1079` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1081` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:415` — `TempDimBuf1.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:416` — `TempDimBuf1.DELETEALL;`
- **record_write** — IF (DimBuffer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:425` — `TempDimBuf1.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:429` — `EXIT(CheckDimComb);`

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
  - Evidence: `Codeunit408.txt:851` — `TempDimBuf2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:852` — `TempDimBuf2.DELETEALL;`
- **exit** — IF (DimBuffer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:861` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:867` — `TempDimBuf2.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:871` — `EXIT(CheckValuePosting(TableID,No));`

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
  - Evidence: `Codeunit408.txt:447` — `EXIT(TRUE);`
- **exit** — IF (NOT TempDimBuf1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:450` — `EXIT(TRUE);`
- **record_filter** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:463` — `DimComb.SETFILTER("Dimension 1 Code",DimFilter);`
- **record_filter** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:464` — `DimComb.SETFILTER("Dimension 2 Code",DimFilter);`
- **exit** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:469` — `EXIT(FALSE);`
- **record_filter** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:471` — `TempDimBuf1.SETRANGE("Dimension Code",DimComb."Dimension 1 Code");`
- **record_lookup** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:472` — `TempDimBuf1.FINDFIRST;`
- **record_filter** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:475` — `TempDimBuf1.SETRANGE("Dimension Code",DimComb."Dimension 2 Code");`
- **record_lookup** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:476` — `TempDimBuf1.FINDFIRST;`
- **exit** — IF (NOT FilterTooLong) ELSE → IF (NOT
                 CheckDimValueComb(
                   TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",
                   CurrentDimCode,CurrentDimValCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:482` — `EXIT(FALSE);`
- **exit** — IF (NOT FilterTooLong) ELSE → IF (NOT
                 CheckDimValueComb(
                   CurrentDimCode,CurrentDimValCode,
                   TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:488` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:491` — `EXIT(TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:497` — `TempDimBuf1.DELETE;`
- **record_lookup** — IF (TempDimBuf1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:499-506` — `REPEAT
            IF CurrentDimCode > TempDimBuf1."Dimension Code" THEN BEGIN
              IF DimComb.GET(TempDimBuf1."Dimension Code",CurrentDimCode) THEN BEGIN
                IF DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked THEN BEGIN
                  DimCombErr :=
                    STRSUBSTNO(
                      Text000,
                      TempDimBuf1."Dimension Code",CurrentDimCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:507` — `EXIT(FALSE);`
- **exit** — IF (NOT
                   CheckDimValueComb(
                     TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",
                     CurrentDimCode,CurrentDimValCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:514` — `EXIT(FALSE);`
- **exit** — IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) THEN → IF (DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:523` — `EXIT(FALSE);`
- **exit** — IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) THEN → IF (NOT
                   CheckDimValueComb(
                     CurrentDimCode,CurrentDimValCode,TempDimBuf1."Dimension Code",
                     TempDimBuf1."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:530` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:535` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:260` — `TempDimBuf1.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:261` — `TempDimBuf1.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:262` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:263` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:271` — `TempDimBuf1.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:274` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:275` — `EXIT(CheckDimComb);`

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
  - Evidence: `Codeunit408.txt:1558` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1568` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1581` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1586` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:1094` — `EXIT(FALSE);`
- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) THEN → IF (NOT (DimVal."Dimension Value Type" IN
                  [DimVal."Dimension Value Type"::Standard,
                   DimVal."Dimension Value Type"::"Begin-Total"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1103` — `EXIT(FALSE);`
- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1109` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1112` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:544` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:546` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:286` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:287` — `DefaultDim.SETFILTER("Value Posting",'<>%1',DefaultDim."Value Posting"::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:288` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:289` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:291-293` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:295-296` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:298-299` — `REPEAT
                DimSetEntry.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:319` — `EXIT(FALSE);`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:323` — `DimVal.SETRANGE(DimVal."Dimension Code",DefaultDim."Dimension Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:325` — `DimVal.SETFILTER(DimVal.Code,DefaultDim."Prohibit Dimension Value Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:327` — `DimVal.SETRANGE(DimVal.Code,DimSetEntry."Dimension Value Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN → IF (DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:332` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') THEN → IF (NOT DimSetEntry.FINDFIRST OR
                           (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:362` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') ELSE → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:379` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"No Code" → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:399` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:407` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:408` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:1386` — `EXIT(FALSE);`
- **exit** — IF (ICDim.GET(ICDimCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1391` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1393` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:1357` — `EXIT(FALSE);`
- **exit** — IF ((ICDimCode <> '') AND (ICDimValCode <> '')) THEN → IF (ICDimVal.GET(ICDimCode,ICDimValCode)) THEN → IF (NOT (ICDimVal."Dimension Value Type" IN
                  [ICDimVal."Dimension Value Type"::Standard,
                   ICDimVal."Dimension Value Type"::"Begin-Total"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1366` — `EXIT(FALSE);`
- **exit** — IF ((ICDimCode <> '') AND (ICDimValCode <> '')) THEN → IF (ICDimVal.GET(ICDimCode,ICDimValCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1372` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1375` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:882` — `DefaultDim.SETFILTER("Value Posting",'<>%1',DefaultDim."Value Posting"::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:884-886` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:888-889` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:891-892` — `REPEAT
                TempDimBuf2.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **exit** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF ((NOT TempDimBuf2.FINDFIRST) OR
                         (TempDimBuf2."Dimension Value Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:914` — `EXIT(FALSE);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:919` — `DimVal.SETRANGE(DimVal."Dimension Code",DefaultDim."Dimension Code");`
- **record_filter** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:921` — `DimVal.SETFILTER(DimVal.Code,DefaultDim."Prohibit Dimension Value Code");`
- **record_filter** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:923` — `DimVal.SETRANGE(DimVal.Code,DimSetEntry."Dimension Value Code");`
- **exit** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN → IF (DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:928` — `EXIT(FALSE);`
- **exit** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') THEN → IF ((NOT TempDimBuf2.FINDFIRST) OR
                           (DefaultDim."Dimension Value Code" <> TempDimBuf2."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:959` — `EXIT(FALSE);`
- **exit** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') ELSE → IF (TempDimBuf2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:976` — `EXIT(FALSE);`
- **exit** — IF (DefaultDim.FINDSET) THEN → CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"No Code" → IF (TempDimBuf2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:996` — `EXIT(FALSE);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1001` — `TempDimBuf2.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1006` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit408.txt:1747` — `TempDimSetEntry2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1748` — `TempDimSetEntry2.DELETEALL;`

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
| Table 480 | INSERT | 1 |
| Table 480 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1632-1635` — `WITH FromDimBuf DO
        IF FINDSET THEN
          REPEAT
            DimValue.GET("Dimension Code","Dimension Value Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1639` — `DimSetEntry.INSERT;`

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
  - Evidence: `Codeunit408.txt:1236` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetEntryID);`
- **record_write** — IF ((ICDim <> '') AND (ICDimValue <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1249` — `InOutBoxDocDim.INSERT;`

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
  - Evidence: `Codeunit408.txt:1263` — `ToSourceICDocDim.INSERT;`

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
  - Evidence: `Codeunit408.txt:1225` — `ToInOutBoxlineDim.INSERT;`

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
  - Evidence: `Codeunit408.txt:1172` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_write** — IF ((ICDim <> '') AND (ICDimValue <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1185` — `InOutBoxJnlLineDim.INSERT;`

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
  - Evidence: `Codeunit408.txt:1528` — `JobTaskDimension.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1529` — `JobTaskDimension.SETRANGE("Job No.",JobNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1530` — `JobTaskDimension.SETRANGE("Job Task No.",JobTaskNo);`
- **record_lookup** — IF (JobTaskDimension.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1532-1534` — `REPEAT
          IF NOT JobTaskDimension2.GET(NewJobNo,NewJobTaskNo,JobTaskDimension."Dimension Code") THEN BEGIN
            JobTaskDimension2.INIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1539` — `JobTaskDimension2.INSERT(TRUE);`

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
  - Evidence: `Codeunit408.txt:1594` — `TempDimSetEntry.INSERT;`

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
  - Evidence: `Codeunit408.txt:1779-1780` — `REPEAT
            DimValue.GET("Dimension Code","Dimension Value Code");`
- **record_write** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1784` — `TempDimSetEntry.INSERT(TRUE);`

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
  - Evidence: `Codeunit408.txt:1649-1650` — `REPEAT
          DimValue.GET(DimBuf."Dimension Code",DimBuf."Dimension Value Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1653` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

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
  - Evidence: `Codeunit408.txt:1603-1606` — `REPEAT
          DimValue.GET(
            ConvertICDimtoDim(ICDocDim."Dimension Code"),
            ConvertICDimValuetoDimValue(ICDocDim."Dimension Code",ICDocDim."Dimension Value Code"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1609` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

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
  - Evidence: `Codeunit408.txt:1618-1622` — `REPEAT
          DimValue.GET(
            ConvertICDimtoDim(ICInboxOutboxJnlLineDim."Dimension Code"),
            ConvertICDimValuetoDimValue(
              ICInboxOutboxJnlLineDim."Dimension Code",ICInboxOutboxJnlLineDim."Dimension Value Code"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1625` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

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
| Table 352 | DELETEALL | 1 |
| Table 352 | READ | 3 |
| Table 352 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:737` — `DefaultDim.SETRANGE("Table ID",TableID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:738` — `DefaultDim.SETRANGE("No.",No);`
- **record_write** — IF (NOT DefaultDim.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:740` — `DefaultDim.DELETEALL;`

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
  - Evidence: `Codeunit408.txt:1299` — `ICDocDim.DELETEALL;`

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
  - Evidence: `Codeunit408.txt:1306` — `ICJnlDim.SETRANGE("Table ID","Table ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1307` — `ICJnlDim.SETRANGE("Transaction No.","IC Transaction No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1308` — `ICJnlDim.SETRANGE("IC Partner Code","IC Partner Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1309` — `ICJnlDim.SETRANGE("Transaction Source","Transaction Source");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1310` — `ICJnlDim.SETRANGE("Line No.",LineNo);`
- **record_write** — IF (NOT ICJnlDim.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1312` — `ICJnlDim.DELETEALL;`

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
  - Evidence: `Codeunit408.txt:1519` — `JobTaskDimTemp.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1520` — `JobTaskDimTemp.DELETEALL;`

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
  - Evidence: `Codeunit408.txt:101` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:103` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:109` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:110` — `EXIT(NewDimSetID);`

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
  - Evidence: `Codeunit408.txt:119` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:121` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:128` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:129` — `EXIT(NewDimSetID);`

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
  - Evidence: `Codeunit408.txt:1728` — `TempDimSetEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1729` — `TempDimSetEntry.SETFILTER("Dimension Value Code",DimValueFilter);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1730` — `EXIT(NOT TempDimSetEntry.ISEMPTY);`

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
  - Evidence: `Codeunit408.txt:175` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:176-178` — `FOR i := 1 TO 10 DO
        IF DimensionSetIDArr[i] <> 0 THEN BEGIN
          DimSetEntry.SETRANGE("Dimension Set ID",DimensionSetIDArr[i]);`
- **record_write** — IF (DimSetEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:180-182` — `REPEAT
              IF TempDimSetEntry.GET(0,DimSetEntry."Dimension Code") THEN
                TempDimSetEntry.DELETE;`
- **record_lookup** — IF (DimSetEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:180-182` — `REPEAT
              IF TempDimSetEntry.GET(0,DimSetEntry."Dimension Code") THEN
                TempDimSetEntry.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:185` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:192` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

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
  - Evidence: `Codeunit408.txt:1840` — `Dimension.SETFILTER("Consolidation Code",DimFilter);`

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
  - Evidence: `Codeunit408.txt:585` — `TempDimBuf2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:586` — `TempDimBuf2.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:594` — `TempDimBuf2.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:598-600` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:602-603` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:605-607` — `REPEAT
                IF DefaultDim."Dimension Value Code" <> '' THEN BEGIN
                  TempDimBuf2.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:614` — `TempDimBuf2.INSERT;`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) ELSE → IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) THEN → IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) THEN → IF (DefaultDimPriority1.Priority < DefaultDimPriority2.Priority) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:619` — `TempDimBuf2.DELETE;`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) ELSE → IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) THEN → IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) THEN → IF (DefaultDimPriority1.Priority < DefaultDimPriority2.Priority) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:623` — `TempDimBuf2.INSERT;`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) ELSE → IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) THEN → IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:626` — `TempDimBuf2.DELETE;`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) ELSE → IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) THEN → IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:630` — `TempDimBuf2.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:643` — `TempDimBuf2.RESET;`
- **record_lookup** — IF (TempDimBuf2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:645-646` — `REPEAT
          DimVal.GET(TempDimBuf2."Dimension Code",TempDimBuf2."Dimension Value Code");`
- **record_write** — IF (TempDimBuf2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:650` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:654` — `EXIT(NewDimSetID);`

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
  - Evidence: `Codeunit408.txt:203` — `EXIT(DimSetID);`
- **record_write** — IF (TempDimSetEntryDeleted.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:208-211` — `REPEAT
          IF TempDimSetEntryNew.GET(NewParentDimSetID,TempDimSetEntryDeleted."Dimension Code") THEN BEGIN
            IF TempDimSetEntryNew."Dimension Value Code" = TempDimSetEntryDeleted."Dimension Value Code" THEN
              TempDimSetEntryNew.DELETE;`
- **record_lookup** — IF (TempDimSetEntryDeleted.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:208-211` — `REPEAT
          IF TempDimSetEntryNew.GET(NewParentDimSetID,TempDimSetEntryDeleted."Dimension Code") THEN BEGIN
            IF TempDimSetEntryNew."Dimension Value Code" = TempDimSetEntryDeleted."Dimension Value Code" THEN
              TempDimSetEntryNew.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:212` — `TempDimSetEntryDeleted.DELETE;`
- **record_write** — IF (TempDimSetEntryDeleted.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:217-219` — `REPEAT
          IF TempDimSetEntry.GET(DimSetID,TempDimSetEntryDeleted."Dimension Code") THEN
            TempDimSetEntry.DELETE;`
- **record_lookup** — IF (TempDimSetEntryDeleted.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:217-219` — `REPEAT
          IF TempDimSetEntry.GET(DimSetID,TempDimSetEntryDeleted."Dimension Code") THEN
            TempDimSetEntry.DELETE;`
- **record_lookup** — IF (TempDimSetEntryNew.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:223-226` — `REPEAT
          IF TempDimSetEntry.GET(DimSetID,TempDimSetEntryNew."Dimension Code") THEN BEGIN
            IF TempDimSetEntry."Dimension Value Code" <> TempDimSetEntryNew."Dimension Value Code" THEN BEGIN
              TempDimSetEntry."Dimension Value Code" := TempDimSetEntryNew."Dimension Value Code";`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:228` — `TempDimSetEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:233` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:237` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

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
  - Evidence: `Codeunit408.txt:551` — `EXIT(DimCombErr);`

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
  - Evidence: `Codeunit408.txt:70` — `TempDimSetEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:76` — `TempDimSetEntry.INSERT;`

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
  - Evidence: `Codeunit408.txt:63` — `EXIT(DimSetEntry.GetDimensionSetID(DimSetEntry2));`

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
  - Evidence: `Codeunit408.txt:1137` — `EXIT(DimErr);`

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
| Table 480 | DELETEALL | 1 |
| Table 480 | INSERT | 1 |
| Table 480 | READ | 1 |
| Table 480 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (NOT DimSetEntry2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1825` — `DimSetEntry2.DELETEALL;`
- **record_lookup** — IF (TempDimBuf2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1827-1828` — `REPEAT
          DimValue.GET(TempDimBuf2."Dimension Code",TempDimBuf2."Dimension Value Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1832` — `DimSetEntry2.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1834` — `TempDimBuf2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1835` — `TempDimBuf2.DELETEALL;`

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
  - Evidence: `Codeunit408.txt:1679-1681` — `FOR i := 1 TO 2 DO BEGIN
        IF i = 2 THEN
          DimSetEntry2.SETFILTER("Dimension Code",'%1',DimCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1692` — `TempDimSetEntry.SETFILTER("Dimension Value ID",'%1',1);`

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
  - Evidence: `Codeunit408.txt:1660` — `DimSetEntry2.SETFILTER("Dimension Code",'%1',DimCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1661` — `DimSetEntry2.SETFILTER("Dimension Value Code",DimValueFilter);`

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
  - Evidence: `Codeunit408.txt:1011` — `EXIT(DimValuePostingErr);`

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
  - Evidence: `Codeunit408.txt:1063` — `EXIT(DocDimConsistencyErr);`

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
  - Evidence: `Codeunit408.txt:245` — `GLSetup.GET;`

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
  - Evidence: `Codeunit408.txt:1705` — `TempDimSetEntry2.SETFILTER("Dimension Value ID",'%1',DimSetFilterCtr);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1706` — `TempDimSetEntry2.SETFILTER("Dimension Set ID",'>%1',LastDimSetIDInFilter);`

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
  - Evidence: `Codeunit408.txt:1158-1160` — `FOR Index := 1 TO ARRAYLEN(GLSetupShortcutDimCode) DO
        IF GLSetupShortcutDimCode[Index] = DimensionCode THEN
          EXIT(Index);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1162` — `EXIT(0);`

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
  - Evidence: `Codeunit408.txt:1444` — `DefaultDim.SETRANGE("Table ID",DATABASE::Job);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1445` — `DefaultDim.SETRANGE("No.","Job No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1454` — `JobTaskDim.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1462` — `JobTaskDimTemp.RESET;`
- **record_lookup** — IF (JobTaskDimTemp.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1464-1466` — `REPEAT
          IF NOT JobTaskDim.GET("Job No.","Job Task No.",JobTaskDimTemp."Dimension Code") THEN BEGIN
            JobTaskDim.INIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1471` — `JobTaskDim.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1478` — `JobTaskDimTemp.DELETEALL;`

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
  - Evidence: `Codeunit408.txt:750` — `ERROR(Text002,GLSetup.TABLECAPTION);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:751` — `DimVal.SETRANGE("Dimension Code",GLSetupShortcutDimCode[FieldNumber]);`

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
  - Evidence: `Codeunit408.txt:1147` — `ERROR(Text002,GLSetup.TABLECAPTION);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1148` — `DimVal.SETRANGE("Dimension Code",GLSetupShortcutDimCode[FieldNumber]);`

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
  - Evidence: `Codeunit408.txt:1277` — `ToSourceICDocDim.INSERT;`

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
| Table 352 | DELETE | 1 |
| Table 352 | INSERT | 1 |
| Table 352 | MODIFY | 1 |
| Table 352 | READ | 2 |
| Table 352 | VALIDATE | 5 |
| Table 352 | WRITE | 3 |

**Source-level effects by branch**

- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:819` — `DefaultDim.VALIDATE("Dimension Value Code",ShortcutDimCode);`
- **record_write** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:820` — `DefaultDim.MODIFY;`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:823` — `DefaultDim.VALIDATE("Table ID",TableID);`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:824` — `DefaultDim.VALIDATE("No.",No);`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:825` — `DefaultDim.VALIDATE("Dimension Code",GLSetupShortcutDimCode[FieldNumber]);`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:826` — `DefaultDim.VALIDATE("Dimension Value Code",ShortcutDimCode);`
- **record_write** — IF (ShortcutDimCode <> '') THEN → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:827` — `DefaultDim.INSERT;`
- **record_write** — IF (ShortcutDimCode <> '') ELSE → IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:831` — `DefaultDim.DELETE;`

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
  - Evidence: `Codeunit408.txt:1404` — `JobTaskDim.VALIDATE("Dimension Value Code",ShortcutDimCode);`
- **record_write** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1405` — `JobTaskDim.MODIFY;`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1408` — `JobTaskDim.VALIDATE("Job No.","Job No.");`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1409` — `JobTaskDim.VALIDATE("Job Task No.","Job Task No.");`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1410` — `JobTaskDim.VALIDATE("Dimension Code",GLSetupShortcutDimCode[FieldNumber]);`
- **record_validation** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1411` — `JobTaskDim.VALIDATE("Dimension Value Code",ShortcutDimCode);`
- **record_write** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1412` — `JobTaskDim.INSERT;`
- **record_write** — IF (ShortcutDimCode <> '') ELSE → IF (JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1416` — `JobTaskDim.DELETE;`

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
  - Evidence: `Codeunit408.txt:1426` — `JobTaskDimTemp.MODIFY;`
- **record_write** — IF (ShortcutDimCode <> '') THEN → IF (JobTaskDimTemp.GET('','',GLSetupShortcutDimCode[FieldNumber])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1431` — `JobTaskDimTemp.INSERT;`
- **record_write** — IF (ShortcutDimCode <> '') ELSE → IF (JobTaskDimTemp.GET('','',GLSetupShortcutDimCode[FieldNumber])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1435` — `JobTaskDimTemp.DELETE;`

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
  - Evidence: `Codeunit408.txt:1285` — `ICDocDim.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1286` — `ICDocDim.SETRANGE("Table ID",TableID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1287` — `ICDocDim.SETRANGE("Transaction No.",TransactionNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1288` — `ICDocDim.SETRANGE("IC Partner Code",PartnerCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1289` — `ICDocDim.SETRANGE("Transaction Source",TransactionSource);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1290` — `ICDocDim.SETRANGE("Line No.",LineNo);`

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
  - Evidence: `Codeunit408.txt:1050` — `Object.SETRANGE(Type,Object.Type::Table);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1052-1053` — `FOR Index := 1 TO ARRAYLEN(TableIDArray) DO BEGIN
        Object.SETRANGE(ID,TableIDArray[Index]);`
- **record_write** — IF (Object.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1056` — `TempObject.INSERT;`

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
  - Evidence: `Codeunit408.txt:85` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:87` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:91` — `DimSetEntry.RESET;`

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
  - Evidence: `Codeunit408.txt:661` — `EXIT(DATABASE::"G/L Account");`
- **exit** — CASE (Type) = Type::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:663` — `EXIT(DATABASE::Customer);`
- **exit** — CASE (Type) = Type::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:665` — `EXIT(DATABASE::Vendor);`
- **exit** — CASE (Type) = Type::"Bank Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:667` — `EXIT(DATABASE::"Bank Account");`
- **exit** — CASE (Type) = Type::"Fixed Asset" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:669` — `EXIT(DATABASE::"Fixed Asset");`
- **exit** — CASE (Type) = Type::"IC Partner" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:671` — `EXIT(DATABASE::"IC Partner");`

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
  - Evidence: `Codeunit408.txt:679` — `EXIT(DATABASE::Resource);`
- **exit** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:681` — `EXIT(DATABASE::Item);`
- **exit** — CASE (Type) = Type::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:683` — `EXIT(DATABASE::"G/L Account");`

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
  - Evidence: `Codeunit408.txt:691` — `EXIT(0);`
- **exit** — CASE (Type) = Type::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:693` — `EXIT(DATABASE::"G/L Account");`
- **exit** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:695` — `EXIT(DATABASE::Item);`
- **exit** — CASE (Type) = Type::Resource (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:697` — `EXIT(DATABASE::Resource);`
- **exit** — CASE (Type) = Type::"Fixed Asset" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:699` — `EXIT(DATABASE::"Fixed Asset");`
- **exit** — CASE (Type) = Type::"Charge (Item)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:701` — `EXIT(DATABASE::"Item Charge");`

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
  - Evidence: `Codeunit408.txt:709` — `EXIT(0);`
- **exit** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:711` — `EXIT(DATABASE::Item);`
- **exit** — CASE (Type) = Type::Resource (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:713` — `EXIT(DATABASE::Resource);`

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
  - Evidence: `Codeunit408.txt:721` — `EXIT(0);`
- **exit** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:723` — `EXIT(DATABASE::Item);`
- **exit** — CASE (Type) = Type::Resource (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:725` — `EXIT(DATABASE::Resource);`
- **exit** — CASE (Type) = Type::Cost (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:727` — `EXIT(DATABASE::"Service Cost");`
- **exit** — CASE (Type) = Type::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:729` — `EXIT(DATABASE::"G/L Account");`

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
  - Evidence: `Codeunit408.txt:1805` — `CustLedgEntry.GET(DtldCustLedgEntry."Cust. Ledger Entry No.");`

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
  - Evidence: `Codeunit408.txt:1815` — `VendLedgEntry.GET(DtldVendLedgEntry."Vendor Ledger Entry No.");`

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
  - Evidence: `Codeunit408.txt:1487` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1489` — `JobTask.SETRANGE("Job No.",DefaultDimension."No.");`
- **exit** — IF (JobTask.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1491` — `EXIT;`
- **exit** — IF (NOT CONFIRM(Text019,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1494` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1496` — `JobTaskDimension.SETRANGE("Job No.",DefaultDimension."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1497` — `JobTaskDimension.SETRANGE("Dimension Code",DefaultDimension."Dimension Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1498` — `JobTaskDimension.DELETEALL(TRUE);`
- **exit** — IF (FromOnDelete OR
         (DefaultDimension."Value Posting" = DefaultDimension."Value Posting"::"No Code") OR
         (DefaultDimension."Dimension Value Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1504` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1513` — `JobTaskDimension.INSERT(TRUE);`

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
  - Evidence: `Codeunit408.txt:768` — `ERROR(Text002,GLSetup.TABLECAPTION);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:769` — `DimVal.SETRANGE("Dimension Code",GLSetupShortcutDimCode[FieldNumber]);`
- **record_filter** — IF (ShortcutDimCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:771` — `DimVal.SETRANGE(Code,ShortcutDimCode);`
- **record_filter** — IF (ShortcutDimCode <> '') THEN → IF (NOT DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:773` — `DimVal.SETFILTER(Code,STRSUBSTNO('%1*',ShortcutDimCode));`
- **error** — IF (ShortcutDimCode <> '') THEN → IF (NOT DimVal.FINDFIRST) THEN → IF (DimVal.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:777-779` — `ERROR(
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
  - Evidence: `Codeunit408.txt:792` — `DimVal.GET(DimVal."Dimension Code",ShortcutDimCode);`
- **error** — IF (ShortcutDimCode <> '') THEN → IF (NOT CheckDim(DimVal."Dimension Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:794` — `ERROR(GetDimErr);`
- **error** — IF (ShortcutDimCode <> '') THEN → IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:796` — `ERROR(GetDimErr);`
- **record_write** — IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) THEN → IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:801` — `TempDimSetEntry.DELETE;`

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
  - Evidence: `Page480.txt:66` — `EXIT(DimSetID);`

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
  - Evidence: `Page484.txt:65` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page484.txt:73` — `DimSetEntry.SETRANGE("Dimension Set ID",NewDimSetId);`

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
  - Evidence: `Table377.txt:56` — `EXIT(Object."Object Caption");`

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
| Table 481 | INSERT | 1 |
| Table 481 | MODIFY | 1 |
| Table 480 | READ | 6 |
| Table 481 | READ | 3 |
| Table 481 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (DimSetEntry."Dimension Set ID" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:90` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetEntry."Dimension Set ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:92` — `DimSetEntry.SETCURRENTKEY("Dimension Value ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:93` — `DimSetEntry.SETFILTER("Dimension Code",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:94` — `DimSetEntry.SETFILTER("Dimension Value Code",'<>%1','');`
- **exit** — IF (NOT DimSetEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:97` — `EXIT(0);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:101-102` — `REPEAT
        DimSetEntry.TESTFIELD("Dimension Value ID");`
- **record_lookup** — IF (NOT Found) THEN → IF (NOT DimSetTreeNode.INSERT(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:114` — `DimSetTreeNode.GET(DimSetTreeNode."Parent Dimension Set ID",DimSetTreeNode."Dimension Value ID");`
- **record_lookup** — IF (NOT DimSetTreeNode."In Use") THEN → IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:120` — `DimSetTreeNode.GET(DimSetTreeNode."Parent Dimension Set ID",DimSetTreeNode."Dimension Value ID");`
- **record_write** — IF (NOT DimSetTreeNode."In Use") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:123` — `DimSetTreeNode.MODIFY;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:129` — `EXIT(DimSetTreeNode."Dimension Set ID");`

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
| Table 480 | INSERT | 1 |
| Table 480 | READ | 2 |
| Table 480 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:141` — `DimSetEntry2.INSERT;`

---

## 4. Condition-to-data lineage

### Codeunit 408.AddDimSetIDtoTempEntry

IF condition: TempDimSetEntry.GET(DimSetID,'')
- Source: Codeunit408.txt:1735
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckBlockedDimAndValues

IF condition: DimSetID = 0
- Source: Codeunit408.txt:1119
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:1123
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetID = 0) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetID = 0) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDim

IF condition: Dim.GET(DimCode)
- Source: Codeunit408.txt:1070
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.Blocked
- Source: Codeunit408.txt:1071
- Table field references:
  - Dim -> Table 348 (Dimension).Blocked [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Dim.GET(DimCode)) = True
    - Unresolved incoming values: Dim.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimBuffer

IF condition: DimBuffer.FINDSET
- Source: Codeunit408.txt:417
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimBuffer.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimBufferValuePosting

IF condition: DimBuffer.FINDSET
- Source: Codeunit408.txt:853
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimBuffer.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimComb

IF condition: NOT TempDimCombInitialized
- Source: Codeunit408.txt:440
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempDimCombInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb.ISEMPTY
- Source: Codeunit408.txt:442
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True
    - Unresolved incoming values: DimComb.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimCombEmpty
- Source: Codeunit408.txt:446
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True
    - TempDimCombEmpty := TRUE (source line 443)
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False
    - Unresolved incoming values: TempDimCombEmpty
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False
    - Unresolved incoming values: TempDimCombEmpty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempDimBuf1.FINDSET
- Source: Codeunit408.txt:449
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
- Source: Codeunit408.txt:456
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
- Source: Codeunit408.txt:462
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
- Source: Codeunit408.txt:465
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
- Source: Codeunit408.txt:477
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 473)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 474)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 473)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 474)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 473)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 474)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CheckDimValueComb(                    CurrentDimCode,CurrentDimValCode,                    TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code")
- Source: Codeunit408.txt:483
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
- Source: Codeunit408.txt:498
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
- Source: Codeunit408.txt:509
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
- Source: Codeunit408.txt:517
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
- Source: Codeunit408.txt:518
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
- Source: Codeunit408.txt:525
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
- Source: Codeunit408.txt:264
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimIDConsistency

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:1546
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedDimSetEntry.FINDSET
- Source: Codeunit408.txt:1547
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - Unresolved incoming values: PostedDimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - Unresolved incoming values: PostedDimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValue

IF condition: (DimCode <> '') AND (DimValCode <> '')
- Source: Codeunit408.txt:1088
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimCode, DimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.GET(DimCode,DimValCode)
- Source: Codeunit408.txt:1089
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True
    - Unresolved incoming values: DimCode, DimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.Blocked
- Source: Codeunit408.txt:1090
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Blocked [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True
    - Unresolved incoming values: DimVal.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (DimVal."Dimension Value Type" IN                   [DimVal."Dimension Value Type"::Standard,                    DimVal."Dimension Value Type"::"Begin-Total"])
- Source: Codeunit408.txt:1096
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
- Source: Codeunit408.txt:540
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Dim1, Dim1Value, Dim2, Dim2Value
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValuePosting

IF condition: NOT CheckBlockedDimAndValues(DimSetID)
- Source: Codeunit408.txt:285
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FINDSET
- Source: Codeunit408.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = True
    - Unresolved incoming values: DefaultDim.FINDSET
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False
    - Unresolved incoming values: DefaultDim.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DefaultDim."Value Posting"
- Source: Codeunit408.txt:300
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Value Posting [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')
- Source: Codeunit408.txt:303
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory")
    - Unresolved incoming values: DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:304
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Prohibit Dimension Value Code"<>''
- Source: Codeunit408.txt:322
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
- Source: Codeunit408.txt:324
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: Codeunit408.txt:328
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Dimension Value Code" <> ''
- Source: Codeunit408.txt:342
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code")
    - Unresolved incoming values: DefaultDim."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")
- Source: Codeunit408.txt:343
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True
    - Unresolved incoming values: DefaultDim."Dimension Value Code", DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:346
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True -> IF (NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSe…) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:365
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:366
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:385
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code")
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:386
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code") -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckICDim

IF condition: ICDim.GET(ICDimCode)
- Source: Codeunit408.txt:1382
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ICDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ICDim.Blocked
- Source: Codeunit408.txt:1383
- Table field references:
  - ICDim -> Table 411 (IC Dimension).Blocked [Field 3, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ICDim.GET(ICDimCode)) = True
    - Unresolved incoming values: ICDim.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckICDimValue

IF condition: (ICDimCode <> '') AND (ICDimValCode <> '')
- Source: Codeunit408.txt:1351
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ICDimCode, ICDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ICDimVal.GET(ICDimCode,ICDimValCode)
- Source: Codeunit408.txt:1352
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ICDimCode <> '') AND (ICDimValCode <> '')) = True
    - Unresolved incoming values: ICDimCode, ICDimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ICDimVal.Blocked
- Source: Codeunit408.txt:1353
- Table field references:
  - ICDimVal -> Table 412 (IC Dimension Value).Blocked [Field 5, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ICDimCode <> '') AND (ICDimValCode <> '')) = True -> IF (ICDimVal.GET(ICDimCode,ICDimValCode)) = True
    - Unresolved incoming values: ICDimVal.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (ICDimVal."Dimension Value Type" IN                   [ICDimVal."Dimension Value Type"::Standard,                    ICDimVal."Dimension Value Type"::"Begin-Total"])
- Source: Codeunit408.txt:1359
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
- Source: Codeunit408.txt:890
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDim.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DefaultDim."Value Posting"
- Source: Codeunit408.txt:893
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Value Posting [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')
- Source: Codeunit408.txt:896
- Table field references:
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory")
    - Unresolved incoming values: TempDimBuf2.FINDFIRST, TempDimBuf2."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:899
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Prohibit Dimension Value Code"<>''
- Source: Codeunit408.txt:918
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
- Source: Codeunit408.txt:920
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 2: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 3: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: Codeunit408.txt:924
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 3: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF ((NOT TempDimBuf2.FINDFIRST) OR                          (TempDimBuf2."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Dimension Value Code" <> ''
- Source: Codeunit408.txt:939
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code")
    - Unresolved incoming values: DefaultDim."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT TempDimBuf2.FINDFIRST) OR                            (DefaultDim."Dimension Value Code" <> TempDimBuf2."Dimension Value Code")
- Source: Codeunit408.txt:940
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True
    - Unresolved incoming values: TempDimBuf2.FINDFIRST, DefaultDim."Dimension Value Code", TempDimBuf2."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:943
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True -> IF ((NOT TempDimBuf2.FINDFIRST) OR                            (DefaultDim."Dimension Value Code" <> Tem…) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimBuf2.FINDFIRST
- Source: Codeunit408.txt:962
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False
    - Unresolved incoming values: TempDimBuf2.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:963
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False -> IF (TempDimBuf2.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimBuf2.FINDFIRST
- Source: Codeunit408.txt:982
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code")
    - Unresolved incoming values: TempDimBuf2.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:983
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = True -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code") -> IF (TempDimBuf2.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ConvertDimtoICDim

IF condition: Dim.GET(FromDim)
- Source: Codeunit408.txt:1335
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ConvertDimValuetoICDimVal

IF condition: DimValue.GET(FromDim,FromDimValue)
- Source: Codeunit408.txt:1343
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDim, FromDimValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ConvertICDimtoDim

IF condition: ICDim.GET(FromICDim)
- Source: Codeunit408.txt:1319
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromICDim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ConvertICDimValuetoDimValue

IF condition: ICDimValue.GET(FromICDim,FromICDimValue)
- Source: Codeunit408.txt:1327
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromICDim, FromICDimValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CopyDocDimtoICDocDim

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:1237
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ICDim <> '') AND (ICDimValue <> '')
- Source: Codeunit408.txt:1241
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - ICDimValue := ConvertDimValuetoICDimVal(DimSetEntry."Dimension Code",DimSetEntry."Dimension Value Code") (source line 1240)
      - Upstream DimSetEntry."Dimension Code" has no tracked assignment on this path
      - Upstream DimSetEntry."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: ICDim
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - ICDimValue := ConvertDimValuetoICDimVal(DimSetEntry."Dimension Code",DimSetEntry."Dimension Value Code") (source line 1240)
      - Upstream DimSetEntry."Dimension Code" has no tracked assignment on this path
      - Upstream DimSetEntry."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: ICDim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CopyICDocDimtoICDocDim

IF condition: FINDSET
- Source: Codeunit408.txt:1258
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CopyICJnlDimToICJnlDim

IF condition: FromInOutBoxLineDim.FINDSET
- Source: Codeunit408.txt:1222
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromInOutBoxLineDim.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CopyJnlLineDimToICJnlDim

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:1173
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ICDim <> '') AND (ICDimValue <> '')
- Source: Codeunit408.txt:1177
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - ICDimValue := ConvertDimValuetoICDimVal(DimSetEntry."Dimension Code",DimSetEntry."Dimension Value Code") (source line 1176)
      - Upstream DimSetEntry."Dimension Code" has no tracked assignment on this path
      - Upstream DimSetEntry."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: ICDim
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - ICDimValue := ConvertDimValuetoICDimVal(DimSetEntry."Dimension Code",DimSetEntry."Dimension Value Code") (source line 1176)
      - Upstream DimSetEntry."Dimension Code" has no tracked assignment on this path
      - Upstream DimSetEntry."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: ICDim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CopyJobTaskDimToJobTaskDim

IF condition: JobTaskDimension.FINDSET
- Source: Codeunit408.txt:1531
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobTaskDimension.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CreateDimSetFromJobTaskDim

IF condition: FINDSET
- Source: Codeunit408.txt:1778
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CreateDimSetIDFromDimBuf

IF condition: DimBuf.FINDSET
- Source: Codeunit408.txt:1648
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimBuf.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CreateDimSetIDFromICDocDim

IF condition: ICDocDim.FIND('-')
- Source: Codeunit408.txt:1602
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CreateDimSetIDFromICJnlLineDim

IF condition: ICInboxOutboxJnlLineDim.FIND('-')
- Source: Codeunit408.txt:1617
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.DefaultDimOnDelete

IF condition: DefaultDimension."Table ID" = DATABASE::Job
- Source: Codeunit408.txt:1214
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDimension."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.DefaultDimOnInsert

IF condition: DefaultDimension."Table ID" = DATABASE::Job
- Source: Codeunit408.txt:1194
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDimension."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.DefaultDimOnModify

IF condition: DefaultDimension."Table ID" = DATABASE::Job
- Source: Codeunit408.txt:1204
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDimension."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.DeleteDefaultDim

IF condition: NOT DefaultDim.ISEMPTY
- Source: Codeunit408.txt:739
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDim.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.DeleteICDocDim

IF condition: NOT ICDocDim.ISEMPTY
- Source: Codeunit408.txt:1298
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ICDocDim.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.DeleteICJnlDim

IF condition: NOT ICJnlDim.ISEMPTY
- Source: Codeunit408.txt:1311
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ICJnlDim.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetCombinedDimensionSetID

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:179
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code"
- Source: Codeunit408.txt:186
- Table field references:
  - TempDimSetEntry -> Table 480 (Dimension Set Entry).Dimension Code [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[2] = TempDimSetEntry."Dimension Code"
- Source: Codeunit408.txt:188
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
- Source: Codeunit408.txt:1842
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Dimension.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDefaultDimID

IF condition: InheritFromDimSetID > 0
- Source: Codeunit408.txt:583
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InheritFromDimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry0.FINDSET
- Source: Codeunit408.txt:587
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True
    - Unresolved incoming values: TempDimSetEntry0.FINDSET
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False
    - Unresolved incoming values: TempDimSetEntry0.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FINDSET
- Source: Codeunit408.txt:604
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
- Source: Codeunit408.txt:608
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
- Source: Codeunit408.txt:616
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
- Source: Codeunit408.txt:617
- Table field references:
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Table ID [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True
    - TempDimBuf2."Table ID" := InheritFromTableNo (source line 590)
      - Upstream InheritFromTableNo has no tracked assignment on this path
    - Unresolved incoming values: SourceCode
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True
    - TempDimBuf2."Table ID" := InheritFromTableNo (source line 590)
      - Upstream InheritFromTableNo has no tracked assignment on this path
    - Unresolved incoming values: SourceCode
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True
    - TempDimBuf2."Table ID" := InheritFromTableNo (source line 590)
      - Upstream InheritFromTableNo has no tracked assignment on this path
    - Unresolved incoming values: SourceCode
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDimPriority1.Priority < DefaultDimPriority2.Priority
- Source: Codeunit408.txt:618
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
- Source: Codeunit408.txt:634
- Table field references:
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 612)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 612)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 612)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[2] = TempDimBuf2."Dimension Code"
- Source: Codeunit408.txt:636
- Table field references:
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True -> IF (GLSetupShortcutDimCode[1] = TempDimBuf2."Dimension Code") = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 612)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True -> IF (GLSetupShortcutDimCode[1] = TempDimBuf2."Dimension Code") = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 612)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True -> IF (GLSetupShortcutDimCode[1] = TempDimBuf2."Dimension Code") = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 612)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimBuf2.FINDSET
- Source: Codeunit408.txt:644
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
- Source: Codeunit408.txt:202
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewParentDimSetID, OldParentDimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntryDeleted.FINDSET
- Source: Codeunit408.txt:207
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewParentDimSetID = OldParentDimSetID) = True
    - Unresolved incoming values: TempDimSetEntryDeleted.FINDSET
  - Incoming path 2: IF (NewParentDimSetID = OldParentDimSetID) = False
    - Unresolved incoming values: TempDimSetEntryDeleted.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntryDeleted.FINDSET
- Source: Codeunit408.txt:216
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
- Source: Codeunit408.txt:222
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
- Source: Codeunit408.txt:73
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDimSetEntryDefaultDim

IF condition: NOT DimSetEntry2.ISEMPTY
- Source: Codeunit408.txt:1824
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimBuf2.FINDSET
- Source: Codeunit408.txt:1826
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimSetEntry2.ISEMPTY) = True
    - Unresolved incoming values: TempDimBuf2.FINDSET
  - Incoming path 2: IF (NOT DimSetEntry2.ISEMPTY) = False
    - Unresolved incoming values: TempDimBuf2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDimSetIDsForBlank

IF condition: DimSetEntry2.FINDSET
- Source: Codeunit408.txt:1682
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry.FINDSET
- Source: Codeunit408.txt:1693
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry2.FINDSET) = True
    - Unresolved incoming values: TempDimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetEntry2.FINDSET) = False
    - Unresolved incoming values: TempDimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDimSetIDsForFilter

IF condition: DimSetEntry2.FINDSET
- Source: Codeunit408.txt:1662
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FilterIncludesBlank(DimCode,DimValueFilter)
- Source: Codeunit408.txt:1666
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry2.FINDSET) = True
    - Unresolved incoming values: DimCode, DimValueFilter
  - Incoming path 2: IF (DimSetEntry2.FINDSET) = False
    - Unresolved incoming values: DimCode, DimValueFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetGLSetup

IF condition: NOT HasGotGLSetup
- Source: Codeunit408.txt:244
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotGLSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetNextDimSetFilterChunk

IF condition: Length > MAXSTRLEN(DimSetFilterChunk)
- Source: Codeunit408.txt:1703
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Length, DimSetFilterChunk
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry2.FINDSET
- Source: Codeunit408.txt:1707
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Length > MAXSTRLEN(DimSetFilterChunk)) = True
    - Unresolved incoming values: TempDimSetEntry2.FINDSET
  - Incoming path 2: IF (Length > MAXSTRLEN(DimSetFilterChunk)) = False
    - Unresolved incoming values: TempDimSetEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetShortcutDimensions

IF condition: GLSetupShortcutDimCode[i] <> ''
- Source: Codeunit408.txt:841
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode, i
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[i])
- Source: Codeunit408.txt:842
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[i] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode, i
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.InsertJobTaskDim

IF condition: DefaultDim.FINDSET(FALSE,FALSE)
- Source: Codeunit408.txt:1446
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]
- Source: Codeunit408.txt:1455
- Table field references:
  - JobTaskDim -> Table 1002 (Job Task Dimension).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True
    - JobTaskDim."Dimension Code" := DefaultDim."Dimension Code" (source line 1452)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (DefaultDim.FINDSET(FALSE,FALSE)) = False
    - JobTaskDim."Dimension Code" := DefaultDim."Dimension Code" (source line 1452)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]
- Source: Codeunit408.txt:1457
- Table field references:
  - JobTaskDim -> Table 1002 (Job Task Dimension).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True
    - JobTaskDim."Dimension Code" := DefaultDim."Dimension Code" (source line 1452)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (DefaultDim.FINDSET(FALSE,FALSE)) = False -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True
    - JobTaskDim."Dimension Code" := DefaultDim."Dimension Code" (source line 1452)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = False
    - JobTaskDim."Dimension Code" := DefaultDim."Dimension Code" (source line 1452)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDimTemp.FINDSET
- Source: Codeunit408.txt:1463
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
- Source: Codeunit408.txt:1472
- Table field references:
  - JobTaskDim -> Table 1002 (Job Task Dimension).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True -> IF (JobTaskDimTemp.FINDSET) = True
    - JobTaskDim."Dimension Code" := JobTaskDimTemp."Dimension Code" (source line 1469)
      - Upstream JobTaskDimTemp."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (DefaultDim.FINDSET(FALSE,FALSE)) = False -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True -> IF (JobTaskDimTemp.FINDSET) = True
    - JobTaskDim."Dimension Code" := JobTaskDimTemp."Dimension Code" (source line 1469)
      - Upstream JobTaskDimTemp."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = False -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True -> IF (JobTaskDimTemp.FINDSET) = True
    - JobTaskDim."Dimension Code" := JobTaskDimTemp."Dimension Code" (source line 1469)
      - Upstream JobTaskDimTemp."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]
- Source: Codeunit408.txt:1474
- Table field references:
  - JobTaskDim -> Table 1002 (Job Task Dimension).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True -> IF (JobTaskDimTemp.FINDSET) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True
    - JobTaskDim."Dimension Code" := JobTaskDimTemp."Dimension Code" (source line 1469)
      - Upstream JobTaskDimTemp."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (DefaultDim.FINDSET(FALSE,FALSE)) = False -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True -> IF (JobTaskDimTemp.FINDSET) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True
    - JobTaskDim."Dimension Code" := JobTaskDimTemp."Dimension Code" (source line 1469)
      - Upstream JobTaskDimTemp."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (DefaultDim.FINDSET(FALSE,FALSE)) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = False -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[2]) = True -> IF (JobTaskDimTemp.FINDSET) = True -> IF (JobTaskDim."Dimension Code" = GLSetupShortcutDimCode[1]) = True
    - JobTaskDim."Dimension Code" := JobTaskDimTemp."Dimension Code" (source line 1469)
      - Upstream JobTaskDimTemp."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.LookupDimValueCode

IF condition: GLSetupShortcutDimCode[FieldNumber] = ''
- Source: Codeunit408.txt:749
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,DimVal) = ACTION::LookupOK
- Source: Codeunit408.txt:754
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[FieldNumber] = '') = True
    - Unresolved incoming values: DimVal, ACTION
  - Incoming path 2: IF (GLSetupShortcutDimCode[FieldNumber] = '') = False
    - Unresolved incoming values: DimVal, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.LookupDimValueCodeNoUpdate

IF condition: GLSetupShortcutDimCode[FieldNumber] = ''
- Source: Codeunit408.txt:1146
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,DimVal) = ACTION::LookupOK
- Source: Codeunit408.txt:1149
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[FieldNumber] = '') = True
    - Unresolved incoming values: DimVal, ACTION
  - Incoming path 2: IF (GLSetupShortcutDimCode[FieldNumber] = '') = False
    - Unresolved incoming values: DimVal, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.MoveICDocDimtoICDocDim

IF condition: FINDSET
- Source: Codeunit408.txt:1272
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.SaveDefaultDim

IF condition: ShortcutDimCode <> ''
- Source: Codeunit408.txt:816
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])
- Source: Codeunit408.txt:817
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: TableID, No, GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[FieldNumber])
- Source: Codeunit408.txt:830
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = False
    - Unresolved incoming values: TableID, No, GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.SaveJobTaskDim

IF condition: ShortcutDimCode <> ''
- Source: Codeunit408.txt:1401
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])
- Source: Codeunit408.txt:1402
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDim.GET("Job No.","Job Task No.",GLSetupShortcutDimCode[FieldNumber])
- Source: Codeunit408.txt:1415
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = False
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.SaveJobTaskTempDim

IF condition: ShortcutDimCode <> ''
- Source: Codeunit408.txt:1422
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDimTemp.GET('','',GLSetupShortcutDimCode[FieldNumber])
- Source: Codeunit408.txt:1423
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskDimTemp.GET('','',GLSetupShortcutDimCode[FieldNumber])
- Source: Codeunit408.txt:1434
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = False
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.SetupObjectNoList

IF condition: Object.FINDFIRST
- Source: Codeunit408.txt:1054
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Object.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID1

CASE condition: Type
- Source: Codeunit408.txt:659
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID2

CASE condition: Type
- Source: Codeunit408.txt:677
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID3

CASE condition: Type
- Source: Codeunit408.txt:689
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID4

CASE condition: Type
- Source: Codeunit408.txt:707
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID5

CASE condition: Type
- Source: Codeunit408.txt:719
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateCostType

IF condition: CostAccSetup.GET AND (DefaultDimension."Table ID" = DATABASE::"G/L Account")
- Source: Codeunit408.txt:1764
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDimension."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(DefaultDimension."No.")
- Source: Codeunit408.txt:1765
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CostAccSetup.GET AND (DefaultDimension."Table ID" = DATABASE::"G/L Account")) = True
    - Unresolved incoming values: DefaultDimension."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateDefaultDim

IF condition: DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[1])
- Source: Codeunit408.txt:559
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableID, No, GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[2])
- Source: Codeunit408.txt:563
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[1])) = True
    - Unresolved incoming values: TableID, No, GLSetupShortcutDimCode
  - Incoming path 2: IF (DefaultDim.GET(TableID,No,GLSetupShortcutDimCode[1])) = False
    - Unresolved incoming values: TableID, No, GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGenJnlLineDimFromCustLedgEntry

IF condition: DtldCustLedgEntry."Cust. Ledger Entry No." <> 0
- Source: Codeunit408.txt:1804
- Table field references:
  - DtldCustLedgEntry -> Table 379 (Detailed Cust. Ledg. Entry).Cust. Ledger Entry No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldCustLedgEntry."Cust. Ledger Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGenJnlLineDimFromVendLedgEntry

IF condition: DtldVendLedgEntry."Vendor Ledger Entry No." <> 0
- Source: Codeunit408.txt:1814
- Table field references:
  - DtldVendLedgEntry -> Table 380 (Detailed Vendor Ledg. Entry).Vendor Ledger Entry No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DtldVendLedgEntry."Vendor Ledger Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGlobalDimFromDimSetID

IF condition: GLSetupShortcutDimCode[1] <> ''
- Source: Codeunit408.txt:159
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])
- Source: Codeunit408.txt:160
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[2] <> ''
- Source: Codeunit408.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = True
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = False
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (GLSetupShortcutDimCode[1] <> '') = False
    - Unresolved incoming values: GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[2])
- Source: Codeunit408.txt:163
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
- Source: Codeunit408.txt:1486
- Table field references:
  - DefaultDimension -> Table 352 (Default Dimension).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultDimension."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTask.ISEMPTY
- Source: Codeunit408.txt:1490
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDimension."Table ID" <> DATABASE::Job) = True
    - Unresolved incoming values: JobTask.ISEMPTY
  - Incoming path 2: IF (DefaultDimension."Table ID" <> DATABASE::Job) = False
    - Unresolved incoming values: JobTask.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text019,TRUE)
- Source: Codeunit408.txt:1493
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
- Source: Codeunit408.txt:1500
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
- Source: Codeunit408.txt:1506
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
- Source: Codeunit408.txt:767
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber, ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShortcutDimCode <> ''
- Source: Codeunit408.txt:770
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = True
    - Unresolved incoming values: ShortcutDimCode
  - Incoming path 2: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = False
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimVal.FINDFIRST
- Source: Codeunit408.txt:772
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = True -> IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = False -> IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: Codeunit408.txt:774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = True -> IF (ShortcutDimCode <> '') = True -> IF (NOT DimVal.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = False -> IF (ShortcutDimCode <> '') = True -> IF (NOT DimVal.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ValidateShortcutDimValues

IF condition: ShortcutDimCode <> ''
- Source: Codeunit408.txt:791
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckDim(DimVal."Dimension Code")
- Source: Codeunit408.txt:793
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Dimension Code [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True
    - DimVal."Dimension Code" := GLSetupShortcutDimCode[FieldNumber] (source line 790)
      - Upstream GLSetupShortcutDimCode has no tracked assignment on this path
      - Upstream FieldNumber has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)
- Source: Codeunit408.txt:795
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Dimension Code [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True
    - Unresolved incoming values: DimVal."Dimension Code", ShortcutDimCode
  - Incoming path 2: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = False
    - DimVal."Dimension Code" := GLSetupShortcutDimCode[FieldNumber] (source line 790)
      - Upstream GLSetupShortcutDimCode has no tracked assignment on this path
      - Upstream FieldNumber has no tracked assignment on this path
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")
- Source: Codeunit408.txt:799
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
- Source: Codeunit408.txt:800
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
- Source: Codeunit408.txt:802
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
- Source: Codeunit408.txt:806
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
- Source: Page484.txt:66
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDSET
- Source: Page484.txt:74
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 377.TranslateObject

IF condition: Object.GET(ObjectType,ObjectID)
- Source: Table377.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ObjectType, ObjectID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 480.GetDimensionSetID

IF condition: DimSetEntry."Dimension Set ID" > 0
- Source: Table480.txt:89
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Set ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDSET
- Source: Table480.txt:96
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: Table480.txt:103
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True
    - Found := TRUE (source line 99)
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True
    - Found := TRUE (source line 99)
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False
    - Found := TRUE (source line 99)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")
- Source: Table480.txt:104
- Table field references:
  - DimSetTreeNode -> Table 481 (Dimension Set Tree Node).Dimension Set ID [Field 3, Integer]
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value ID [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True
    - DimSetTreeNode."Dimension Set ID" := 0 (source line 100)
    - Unresolved incoming values: DimSetEntry."Dimension Value ID"
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True
    - DimSetTreeNode."Dimension Set ID" := 0 (source line 100)
    - Unresolved incoming values: DimSetEntry."Dimension Value ID"
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True
    - DimSetTreeNode."Dimension Set ID" := 0 (source line 100)
    - Unresolved incoming values: DimSetEntry."Dimension Value ID"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Table480.txt:108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True
    - Found := FALSE (source line 105)
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True
    - Found := FALSE (source line 105)
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True
    - Found := FALSE (source line 105)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetTreeNode.INSERT(TRUE)
- Source: Table480.txt:113
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetTreeNode."In Use"
- Source: Table480.txt:117
- Table field references:
  - DimSetTreeNode -> Table 481 (Dimension Set Tree Node).In Use [Field 4, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True
    - DimSetTreeNode."In Use" := FALSE (source line 112)
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True
    - DimSetTreeNode."In Use" := FALSE (source line 112)
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True
    - DimSetTreeNode."In Use" := FALSE (source line 112)
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: Table480.txt:118
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True -> IF (NOT DimSetTreeNode."In Use") = True
    - Found := FALSE (source line 105)
  - Incoming path 2: IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True -> IF (NOT DimSetTreeNode."In Use") = True
    - Found := FALSE (source line 105)
  - Incoming path 3: IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True -> IF (NOT DimSetTreeNode."In Use") = True
    - Found := FALSE (source line 105)
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 480.InsertDimSetEntries

IF condition: DimSetEntry.FINDSET
- Source: Table480.txt:137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 352 — Default Dimension | DELETE | 1 | 0 |
| Table 352 — Default Dimension | DELETEALL | 1 | 0 |
| Table 480 — Dimension Set Entry | DELETEALL | 1 | 0 |
| Table 352 — Default Dimension | INSERT | 1 | 0 |
| Table 480 — Dimension Set Entry | INSERT | 3 | 0 |
| Table 481 — Dimension Set Tree Node | INSERT | 1 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 0 |
| Table 481 — Dimension Set Tree Node | MODIFY | 1 | 0 |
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
| Table 352 — Default Dimension | VALIDATE | 5 | 0 |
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

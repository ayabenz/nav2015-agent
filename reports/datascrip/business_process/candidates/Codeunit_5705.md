# NAV Business Process: Codeunit 5705

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5705`
- Maximum call depth: `2`
- Procedures discovered: `134`
- CALL edges: `169`
- Procedures with condition analysis: `134`
- Table metadata loaded: `233`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 134 |
| Call edges | 169 |
| Tables referenced | 217 |
| Unresolved call targets | 0 |
| Table usage READ | 2820 |
| Table usage REF | 628 |
| Table usage RELATION | 349 |
| Table usage SOURCE | 6 |
| Table usage VAR | 1641 |
| Table usage WRITE | 289 |
| Source effect commit | 8 |
| Source effect confirmation | 1 |
| Source effect error | 27 |
| Source effect exit | 170 |
| Source effect message | 1 |
| Source effect record_calculation | 6 |
| Source effect record_filter | 243 |
| Source effect record_lookup | 57 |
| Source effect record_validation | 57 |
| Source effect record_write | 85 |

## 3. Procedure call paths

### Codeunit 5705.CheckDim

- Depth: 0
- Call path: Codeunit 5705.CheckDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:580` — `TransLine.SETRANGE("Document No.",TransHeader."No.");`

---

### Codeunit 5705.CheckDimComb

- Depth: 0
- Call path: Codeunit 5705.CheckDimComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (TransferLine."Line No." = 0) THEN → IF (NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:591-593` — `ERROR(
            Text005,
            TransHeader."No.",DimMgt.GetDimCombErr);`
- **error** — IF (TransferLine."Line No." <> 0) THEN → IF (NOT DimMgt.CheckDimIDComb(TransferLine."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:596-598` — `ERROR(
            Text006,
            TransHeader."No.",TransferLine."Line No.",DimMgt.GetDimCombErr);`

---

### Codeunit 5705.CheckDimValuePosting

- Depth: 0
- Call path: Codeunit 5705.CheckDimValuePosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (TransferLine."Line No." = 0) THEN → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:610-612` — `ERROR(
            Text007,
            TransHeader."No.",TransferLine."Line No.",DimMgt.GetDimValuePostingErr);`
- **error** — IF (TransferLine."Line No." <> 0) THEN → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferLine."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:616-618` — `ERROR(
            Text007,
            TransHeader."No.",TransferLine."Line No.",DimMgt.GetDimValuePostingErr);`

---

### Codeunit 5705.CheckWarehouse

- Depth: 0
- Call path: Codeunit 5705.CheckWarehouse
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 2 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (Location."Require Receive" OR Location."Require Put-away") THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:756-760` — `ERROR(
                Text002,
                TransLine2."Document No.",
                TransLine2.FIELDCAPTION("Line No."),
                TransLine2."Line No.");`

---

### Codeunit 5705.CopyCommentLines

- Depth: 0
- Call path: Codeunit 5705.CopyCommentLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5748 | READ | 4 |
| Table 5748 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:563` — `InvtCommentLine.SETRANGE("Document Type",FromDocumentType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:564` — `InvtCommentLine.SETRANGE("No.",FromNumber);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:570` — `InvtCommentLine2.INSERT;`

---

### Codeunit 5705.GenerateItemJnl

- Depth: 0
- Call path: Codeunit 5705.GenerateItemJnl
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1142` — `lRec_Location.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1143` — `lRec_Location.GET(par_TO."Transfer-from Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1147` — `lRec_Location.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1148` — `lRec_Location.GET(par_TO."Transfer-to Code");`
- **exit** — IF ((lVar_Condition1) AND (lVar_Condition2)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1153` — `EXIT(TRUE)`
- **exit** — IF ((lVar_Condition1) AND (lVar_Condition2)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1155` — `EXIT(FALSE);`

---

### Codeunit 5705.GetDocNo

- Depth: 0
- Call path: Codeunit 5705.GetDocNo
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 233 | READ | 3 |
| Table 83 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1034` — `ItemJnlBatch.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1035` — `ItemJnlBatch.SETFILTER("Journal Template Name",TransRcptHeader."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1036` — `ItemJnlBatch.SETFILTER(Name,TransRcptHeader."Journal Batch Name");`
- **record_filter** — IF (ItemJnlBatch.FIND('-')) THEN → IF (ItemJnlBatch."No. Series" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1042` — `ItemJnlLine.RESET;`
- **record_filter** — IF (ItemJnlBatch.FIND('-')) THEN → IF (ItemJnlBatch."No. Series" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1043` — `ItemJnlLine.SETRANGE("Journal Template Name",TransRcptHeader."Journal Template Name");`
- **record_filter** — IF (ItemJnlBatch.FIND('-')) THEN → IF (ItemJnlBatch."No. Series" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1044` — `ItemJnlLine.SETRANGE("Journal Batch Name",TransRcptHeader."Journal Batch Name");`
- **record_filter** — IF (ItemJnlBatch.FIND('-')) THEN → IF (ItemJnlBatch."No. Series" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1045` — `ItemJnlLine.SETRANGE("Order Type",ItemJnlLine."Order Type"::Transfer);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1063` — `EXIT(DocNo);`

---

### Codeunit 5705.GetIntegerPos

- Depth: 0
- Call path: Codeunit 5705.GetIntegerPos
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5705.GetLocation

- Depth: 0
- Call path: Codeunit 5705.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LocationCode = '') ELSE → IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:790` — `Location.GET(LocationCode);`

---

### Codeunit 5705.GetNewLineNo

- Depth: 0
- Call path: Codeunit 5705.GetNewLineNo
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1015` — `ItemJrnlLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1016` — `ItemJrnlLine.SETFILTER("Journal Template Name",TransRcptHeader."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1017` — `ItemJrnlLine.SETFILTER("Journal Batch Name",TransRcptHeader."Journal Batch Name");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1021` — `EXIT(LineNo);`

---

### Codeunit 5705.IncrementNoText

- Depth: 0
- Call path: Codeunit 5705.IncrementNoText
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5705.InsertItemJnlLine

- Depth: 0
- Call path: Codeunit 5705.InsertItemJnlLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 23

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 2 |
| Table 27 | READ | 1 |
| Table 337 | READ | 8 |
| Table 5741 | REF | 1 |
| Table 83 | REF | 1 |
| Table 337 | WRITE | 1 |
| Table 83 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1172` — `ItemJnlLine.VALIDATE("Journal Template Name",TransRcptHeader2."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1173` — `ItemJnlLine.VALIDATE("Journal Batch Name",TransRcptHeader2."Journal Batch Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1174` — `ItemJnlLine.VALIDATE("Gen. Bus. Posting Group",TransRcptHeader2."Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1175` — `ItemJnlLine.VALIDATE("Posting Date",TransRcptHeader2."Posting Date");`
- **record_lookup** — IF (ItemJnlLine."P2B Document No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1194` — `Rec_Loc.GET(TransRcptHeader2."Transfer-to Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1200` — `ItemJnlLine.VALIDATE("Item No.",TransRcptLine2."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1201` — `ItemJnlLine.VALIDATE("Salespers./Purch. Code",TransRcptHeader2."Salesperson Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1202` — `ItemJnlLine.VALIDATE("Shortcut Dimension 1 Code",TransRcptLine2."Shortcut Dimension 1 Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1203` — `ItemJnlLine.VALIDATE("Shortcut Dimension 2 Code",TransRcptLine2."Shortcut Dimension 2 Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1204` — `ItemJnlLine.VALIDATE("Location Code",TransRcptHeader2."Transfer-to Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1205` — `ItemJnlLine.VALIDATE(Quantity,TransRcptLine2."Quantity Received");`
- **record_lookup** — IF (TransHeader."In-Transit Code" <> '') THEN → IF (NewLocation.Code <> TransHeader."In-Transit Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1241` — `NewLocation.GET(TransHeader."In-Transit Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1251` — `ItemJnlLine.INSERT;`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1258` — `tRE.RESET;`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1259` — `tRE.SETRANGE("Item No.", TransLine3."Item No.");`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1260` — `tRE.SETRANGE("Location Code", TransLine3."Transfer-to Code");`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1261` — `tRE.SETRANGE("Source Type", DATABASE::"Transfer Line");`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1262` — `tRE.SETRANGE("Source ID", TransLine3."Document No.");`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN → IF (TransLine3."Quantity Shipped" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1264` — `tRE.SETRANGE("Source Prod. Order Line", TransLine3."Line No.")`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN → IF (TransLine3."Quantity Shipped" > 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1266` — `tRE.SETRANGE("Source Ref. No.", TransLine3."Line No.");`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN → IF (tRE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1270` — `tReservEntry.RESET;`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN → IF (tRE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1276` — `tReservEntry.RESET;`
- **record_write** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN → IF (tRE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1323` — `tReservEntry.INSERT;`

---

### Codeunit 5705.InsertRcptEntryRelation

- Depth: 0
- Call path: Codeunit 5705.InsertRcptEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6507 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:713` — `TempItemEntryRelation2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:714` — `TempItemEntryRelation2.DELETEALL;`
- **record_write** — IF (ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation)) THEN → IF (TempItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:721` — `ItemEntryRelation.INSERT;`
- **record_write** — IF (ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation)) THEN → IF (TempItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:723` — `TempItemEntryRelation2.INSERT;`
- **exit** — IF (ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation)) THEN → IF (TempItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:725` — `EXIT(0);`
- **exit** — IF (ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:728` — `EXIT(ItemJnlLine."Item Shpt. Entry No.");`

---

### Codeunit 5705.PostItemJnlLine

- Depth: 0
- Call path: Codeunit 5705.PostItemJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (TransHeader."In-Transit Code" <> '') THEN → IF (NewLocation.Code <> TransHeader."In-Transit Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:518` — `NewLocation.GET(TransHeader."In-Transit Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:523` — `ItemJnlLine."Entry/Exit Point" := TransRcptHeader2."Entry/Exit Point";`

---

### Codeunit 5705.PostItemJnlLineNegative

- Depth: 0
- Call path: Codeunit 5705.PostItemJnlLineNegative
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 2 |
| Table 27 | READ | 3 |
| Table 32 | READ | 7 |
| Table 337 | READ | 2 |
| Table 83 | REF | 1 |
| Table 337 | WRITE | 1 |
| Table 83 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (lRec_ItemJnl."P2B Document No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:858` — `lRec_Loc.GET(TransRcptHeader2."Transfer-to Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:888` — `ItemNo.SETFILTER("No.", TransRcptLine2."Item No.") ;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:889` — `ItemNo.FINDFIRST ;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:891` — `lRec_ItemJnl.VALIDATE("Unit Amount",AverageCostLCY);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:892` — `lRec_ItemJnl.VALIDATE("Unit Cost",AverageCostLCY);`
- **record_lookup** — IF (TransHeader."In-Transit Code" <> '') THEN → IF (NewLocation.Code <> TransHeader."In-Transit Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:897` — `NewLocation.GET(TransHeader."In-Transit Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:901` — `lRec_ItemJnl.INSERT;`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:923` — `ItemLedgerEntry.RESET;`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:924` — `ItemLedgerEntry.SETCURRENTKEY("Document No.","Document Type","Document Line No.");`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:925` — `ItemLedgerEntry.SETRANGE("Document No.",TransRcptHeader2."No.");`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:926` — `ItemLedgerEntry.SETRANGE("Document Type",ItemLedgerEntry."Document Type"::"Transfer Receipt");`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:927` — `ItemLedgerEntry.SETRANGE("Document Line No.",TransRcptLine2."Line No.");`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:928` — `ItemLedgerEntry.SETRANGE(Open,TRUE);`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN → IF (ItemLedgerEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:932` — `tReservEntry.RESET;`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN → IF (ItemLedgerEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:933` — `tReservEntry.SETRANGE(Positive,FALSE);`
- **record_filter** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN → IF (ItemLedgerEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:942` — `tReservEntry.RESET;`
- **record_write** — IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) THEN → IF (ItemLedgerEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:998` — `tReservEntry.INSERT;`

---

### Codeunit 5705.PostWhseJnlLine

- Depth: 0
- Call path: Codeunit 5705.PostWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5705.ReplaceNoText

- Depth: 0
- Call path: Codeunit 5705.ReplaceNoText
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo)  > 20) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:1125-1127` — `ERROR(
          Text010,
          DocNo);`

---

### Codeunit 5705.SaveTempWhseSplitSpec

- Depth: 0
- Call path: Codeunit 5705.SaveTempWhseSplitSpec
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:769` — `TempWhseSplitSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:770` — `TempWhseSplitSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:780` — `TempWhseSplitSpecification.INSERT;`

---

### Codeunit 5705.SetHideValidationDialog

- Depth: 0
- Call path: Codeunit 5705.SetHideValidationDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5705.SetWhseRcptHeader

- Depth: 0
- Call path: Codeunit 5705.SetWhseRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:822` — `TempWhseRcptHeader.INSERT;`

---

### Codeunit 5705.WriteDownDerivedLines

- Depth: 0
- Call path: Codeunit 5705.WriteDownDerivedLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 8 |
| Table 5741 | READ | 4 |
| Table 5741 | REF | 1 |
| Table 5741 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:636` — `TransLine4.SETRANGE("Document No.",TransLine3."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:637` — `TransLine4.SETRANGE("Derived From Line No.",TransLine3."Line No.");`
- **record_filter** — IF (TransLine4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:642-644` — `T337.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — IF (TransLine4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:645` — `T337.SETRANGE("Source ID",TransLine3."Document No.");`
- **record_filter** — IF (TransLine4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:646` — `T337.SETRANGE("Source Ref. No.");`
- **record_filter** — IF (TransLine4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:647` — `T337.SETRANGE("Source Type",DATABASE::"Transfer Line");`
- **record_filter** — IF (TransLine4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:648` — `T337.SETRANGE("Source Subtype",1);`
- **record_filter** — IF (TransLine4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:649` — `T337.SETRANGE("Source Batch Name",'');`
- **record_filter** — IF (TransLine4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:650` — `T337.SETRANGE("Source Prod. Order Line",TransLine3."Line No.");`
- **record_filter** — IF (TransLine4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:651` — `T337.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_filter** — IF (TransLine4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:656-658` — `REPEAT
          IF TrackingSpecificationExists THEN BEGIN
            TempDerivedSpecification.SETRANGE("Source Ref. No.",TransLine4."Line No.");`
- **record_write** — IF (TransLine4."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:685` — `TransLine4.DELETE`
- **record_write** — IF (TransLine4."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:699` — `TransLine4.MODIFY;`
- **error** — IF (BaseQtyToReceive <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5705.txt:705` — `ERROR(Text008);`

---

### Codeunit 22.CollectItemEntryRelation

- Depth: 1
- Call path: Codeunit 5705.InsertRcptEntryRelation → Codeunit 22.CollectItemEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3580` — `TempItemEntryRelation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3581` — `TargetItemEntryRelation.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3586` — `TargetItemEntryRelation.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3589` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3591` — `TempItemEntryRelation.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3593` — `EXIT(TRUE);`

---

### Codeunit 22.CollectTrackingSpecification

- Depth: 1
- Call path: Codeunit 5705.SaveTempWhseSplitSpec → Codeunit 22.CollectTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3542` — `TempTrackingSpecification.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3543` — `TargetTrackingSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3544` — `TargetTrackingSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3549` — `TargetTrackingSpecification.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3552` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3554` — `TempTrackingSpecification.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3556` — `EXIT(TRUE);`

---

### Codeunit 22.RunWithCheck

- Depth: 1
- Call path: Codeunit 5705.PostItemJnlLine → Codeunit 22.RunWithCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.SetPostponeReservationHandling

- Depth: 1
- Call path: Codeunit 5705.PostItemJnlLine → Codeunit 22.SetPostponeReservationHandling
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 241.SkipConfirmation

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 241.SkipConfirmation
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo

- Depth: 1
- Call path: Codeunit 5705.GetDocNo → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 408.CheckDimIDComb

- Depth: 1
- Call path: Codeunit 5705.CheckDimComb → Codeunit 408.CheckDimIDComb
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

### Codeunit 408.CheckDimValuePosting

- Depth: 1
- Call path: Codeunit 5705.CheckDimValuePosting → Codeunit 408.CheckDimValuePosting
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

### Codeunit 408.GetDimCombErr

- Depth: 1
- Call path: Codeunit 5705.CheckDimComb → Codeunit 408.GetDimCombErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:551` — `EXIT(DimCombErr);`

---

### Codeunit 408.GetDimValuePostingErr

- Depth: 1
- Call path: Codeunit 5705.CheckDimValuePosting → Codeunit 408.GetDimValuePostingErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1011` — `EXIT(DimValuePostingErr);`

---

### Codeunit 410.UpdateAll

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 410.UpdateAll
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:97` — `AnalysisView2.SETRANGE(Blocked,FALSE);`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:99` — `AnalysisView2.SETRANGE("Update on Posting",TRUE);`
- **exit** — IF (AnalysisView2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:102` — `EXIT;`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:107` — `AnalysisView2.SETFILTER("Last Entry No.",'<%1',LastGLEntryNo);`

---

### Codeunit 50107.BlockStocktakeTransferHeader

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 50107.BlockStocktakeTransferHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50063 | READ | 5 |
| Table 5740 | READ | 2 |
| Table 5741 | READ | 15 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:132` — `TransferHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:133` — `TransferHeader.SETFILTER("No.", "Transfer Header"."No.");`
- **exit** — IF (NOT TransferHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:134` — `EXIT;`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:138` — `TransferLine.RESET;`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:139` — `TransferLine.SETRANGE("Document No.", TransferHeader."No.");`
- **exit** — IF ((TransferHeader."No." <> '')) THEN → IF (NOT TransferLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:140` — `EXIT;`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:142` — `tblStocktake.RESET;`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:143` — `tblStocktake.SETFILTER("Start Date", '<=%1', CURRENTDATETIME);`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:144` — `tblStocktake.SETFILTER("End Date", '>=%1', CURRENTDATETIME);`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:145` — `tblStocktake.SETFILTER("Jenis Transaksi", 'ALL|'+JenisTransaksi);`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (tblStocktake.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:148-149` — `REPEAT
            TransferLine.SETRANGE("Item Category Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:150` — `TransferLine.SETRANGE("Product Group Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:151` — `TransferLine.SETRANGE("Item No.");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaksi"::ALL]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:155` — `TransferLine.SETRANGE("Transfer-to Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaksi"::ALL]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:156` — `TransferLine.SETFILTER("Transfer-from Code", tblStocktake."Location Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (NOT TransferLine.FINDFIRST) THEN → IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transaksi"::ALL]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:162` — `TransferLine.SETRANGE("Transfer-from Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (NOT TransferLine.FINDFIRST) THEN → IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transaksi"::ALL]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:163` — `TransferLine.SETFILTER("Transfer-to Code", tblStocktake."Location Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:169` — `TransferLine.SETFILTER("Item Category Code", tblStocktake."Item Category Code")`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:171` — `TransferLine.SETFILTER("Product Group Code", tblStocktake."Product Group Code")`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:173` — `TransferLine.SETFILTER("Item No.", tblStocktake."Item No.");`
- **error** — IF ((TransferHeader."No." <> '')) THEN → IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF (TransferLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:175` — `ERROR(Text001, FORMAT(TransferLine."Item No."));`

---

### Codeunit 5760.CreatePostedRcptHeader

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 5760.CreatePostedRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5770 | READ | 5 |
| Table 7318 | READ | 1 |
| Table 5770 | WRITE | 1 |
| Table 7318 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT WhseRcptHeader."Create Posted Header") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:486` — `PostedWhseRcptHeader.GET(WhseRcptHeader."Last Receiving No.");`
- **exit** — IF (NOT WhseRcptHeader."Create Posted Header") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:487` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:500` — `PostedWhseRcptHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:502` — `WhseComment.SETRANGE("Table Name",WhseComment."Table Name"::"Whse. Receipt");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:503` — `WhseComment.SETRANGE(Type,WhseComment.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:504` — `WhseComment.SETRANGE("No.",WhseRcptHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:511` — `WhseComment2.INSERT;`

---

### Codeunit 5760.CreatePostedRcptLine

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 5760.CreatePostedRcptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5760.PostUpdateWhseDocuments

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 5760.PostUpdateWhseDocuments
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7317 | READ | 3 |
| Table 7316 | WRITE | 2 |
| Table 7317 | WRITE | 2 |
| Table 7324 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:436` — `WhseRcptLine2.GET("No.","Line No.");`
- **record_write** — IF ("Qty. Outstanding" = "Qty. to Receive") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:438` — `WhseRcptLine2.DELETE`
- **record_validation** — IF ("Qty. Outstanding" = "Qty. to Receive") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:440` — `WhseRcptLine2.VALIDATE("Qty. Received","Qty. Received" + "Qty. to Receive");`
- **record_validation** — IF ("Qty. Outstanding" = "Qty. to Receive") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:441` — `WhseRcptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Receive");`
- **record_write** — IF ("Qty. Outstanding" = "Qty. to Receive") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:445` — `WhseRcptLine2.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:457` — `WhseRcptLine2.SETRANGE("No.",WhseRcptHeader."No.");`
- **record_write** — IF (WhseRcptLine2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:460` — `WhseRcptHeader.MODIFY;`
- **record_write** — IF (WhseRcptLine2.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:463` — `WhseRcptHeader.DELETE;`

---

### Codeunit 5760.SetItemEntryRelation

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 5760.SetItemEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6507 | READ | 2 |
| Table 7319 | REF | 1 |

**Source-level effects by branch**

- **record_write** — IF (ItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:797` — `TempWhseItemEntryRelation.DELETEALL;`
- **record_write** — IF (ItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:804` — `TempWhseItemEntryRelation.INSERT;`

---

### Codeunit 5773.Release

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 5773.Release
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 4 |
| Table 5741 | REF | 2 |
| Table 5765 | WRITE | 6 |

**Source-level effects by branch**

- **record_write** — IF (Location.RequireReceive("Transfer-to Code") OR
           Location.RequirePutaway("Transfer-to Code")) THEN → IF (CalledFromTransferOrder) ELSE → IF (NOT WhseRqst.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5773.txt:53` — `WhseRqst.MODIFY;`
- **record_write** — IF (Location.RequireShipment("Transfer-from Code") OR
           Location.RequirePicking("Transfer-from Code")) THEN → IF (NOT WhseRqst.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5773.txt:73` — `WhseRqst.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5773.txt:76` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5773.txt:77` — `WhseRqst.SETCURRENTKEY("Source Type","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5773.txt:78` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Transfer Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5773.txt:79` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5773.txt:80` — `WhseRqst.SETRANGE("Document Status",Status::Open);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5773.txt:81` — `WhseRqst.DELETEALL(TRUE);`

---

### Codeunit 5777.WhseLinesExist

- Depth: 1
- Call path: Codeunit 5705.CheckWarehouse → Codeunit 5777.WhseLinesExist
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 7 |
| Table 7317 | READ | 6 |
| Table 7321 | READ | 6 |
| Table 37 | REF | 4 |
| Table 39 | REF | 4 |
| Table 5741 | REF | 2 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:396-397` — `WhseRcptLine.SETCURRENTKEY(
          "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:398` — `WhseRcptLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:399` — `WhseRcptLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:400` — `WhseRcptLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:401` — `WhseRcptLine.SETRANGE("Source Line No.",SourceLineNo);`
- **exit** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN → IF (NOT WhseRcptLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:404` — `EXIT(TRUE);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:415-416` — `WhseShptLine.SETCURRENTKEY(
          "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:417` — `WhseShptLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:418` — `WhseShptLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:419` — `WhseShptLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:420` — `WhseShptLine.SETRANGE("Source Line No.",SourceLineNo);`
- **exit** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN → IF (NOT WhseShptLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:423` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:427-428` — `WhseActivLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:429` — `WhseActivLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:430` — `WhseActivLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:431` — `WhseActivLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:432` — `WhseActivLine.SETRANGE("Source Line No.",SourceLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:433` — `WhseActivLine.SETRANGE("Source Subline No.",SourceSublineNo);`
- **exit** — IF (NOT WhseActivLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:436` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:440` — `EXIT(FALSE);`

---

### Codeunit 5804.CalculateAverageCost

- Depth: 1
- Call path: Codeunit 5705.PostItemJnlLineNegative → Codeunit 5804.CalculateAverageCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (AverageQty <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:242` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:244` — `EXIT(TRUE);`

---

### Codeunit 5895.MakeMultiLevelAdjmt

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 5895.MakeMultiLevelAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5895.SetProperties

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 5895.SetProperties
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SplitWhseJnlLine

- Depth: 1
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 6500.SplitWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 7311 | REF | 1 |
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1093` — `TempWhseJnlLine2.DELETEALL;`
- **record_write** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1098` — `TempWhseJnlLine2.INSERT;`
- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1099` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1177` — `TempWhseJnlLine2.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1181` — `TempWhseJnlLine2.INSERT;`

---

### Codeunit 6500.SumUpItemTracking

- Depth: 1
- Call path: Codeunit 5705.WriteDownDerivedLines → Codeunit 6500.SumUpItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:365` — `TempHandlingSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:366` — `TempHandlingSpecification.DELETEALL;`
- **record_filter** — IF (SumPerLotSN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:368` — `TempHandlingSpecification.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:371-374` — `REPEAT
          IF (ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '') THEN BEGIN
            IF SumPerLine THEN
              TempHandlingSpecification.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — IF (SumPerLotSN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:376` — `TempHandlingSpecification.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_filter** — IF (SumPerLotSN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:377` — `TempHandlingSpecification.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_filter** — IF (SumPerLotSN) THEN → IF (ReservEntry."New Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:379` — `TempHandlingSpecification.SETRANGE("New Serial No.",ReservEntry."New Serial No." );`
- **record_filter** — IF (SumPerLotSN) THEN → IF (ReservEntry."New Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:381` — `TempHandlingSpecification.SETRANGE("New Lot No.",ReservEntry."New Lot No.");`
- **record_write** — IF (TempHandlingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:397` — `TempHandlingSpecification.MODIFY;`
- **record_write** — IF (TempHandlingSpecification.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:417` — `TempHandlingSpecification.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:422` — `TempHandlingSpecification.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:423` — `EXIT(TempHandlingSpecification.FINDFIRST);`

---

### Codeunit 7150.UpdateAll

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 7150.UpdateAll
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7152 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:93` — `ItemAnalysisView2.SETRANGE(Blocked,FALSE);`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:95` — `ItemAnalysisView2.SETRANGE("Update on Posting",TRUE);`
- **exit** — IF (ItemAnalysisView2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:98` — `EXIT;`
- **record_filter** — IF (DirectlyFromPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:103` — `ItemAnalysisView2.SETFILTER("Last Entry No.",'<%1',LastValueEntryNo);`

---

### Codeunit 7302.CheckWhseJnlLine

- Depth: 1
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6502 | READ | 1 |
| Table 7302 | READ | 5 |

**Source-level effects by branch**

- **error** — IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:391-395` — `ERROR(
                Text006,
                FIELDCAPTION("Zone Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF ("To Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:397-401` — `ERROR(
                Text006,
                FIELDCAPTION("Bin Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF (Location."Directed Put-away and Pick" AND ("From Zone Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:411-415` — `ERROR(
                Text006,
                FIELDCAPTION("Zone Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF ("From Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:417-421` — `ERROR(
                Text006,
                FIELDCAPTION("Bin Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::" ",SourceJnl::ItemJnl → IF (("From Bin Code" <> '') AND
                 ("From Bin Code" <> Location."Adjustment Bin Code") AND
                 Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:437-439` — `BinContent.GET(
                  "Location Code","From Bin Code",
                  "Item No.","Variant Code","Unit of Measure Code");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::OutputJnl,SourceJnl::ConsumpJnl → IF (("From Bin Code" <> '') AND
                 Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:471-473` — `BinContent.GET(
                  "Location Code","From Bin Code",
                  "Item No.","Variant Code","Unit of Measure Code");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::WhseJnl → IF (("From Bin Code" <> '') AND
                 ("From Bin Code" <> Location."Adjustment Bin Code") AND
                 Location."Directed Put-away and Pick") THEN → IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:500-502` — `BinContent.GET(
                    "Location Code","From Bin Code",
                    "Item No.","Variant Code","Unit of Measure Code");`

---

### Codeunit 7302.CreateWhseJnlLine

- Depth: 1
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CreateWhseJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:50-55` — `WITH ItemJnlLine DO BEGIN
        IF ((NOT "Phys. Inventory") AND (Quantity = 0) AND ("Invoiced Quantity" = 0)) OR
           ("Value Entry Type" IN ["Value Entry Type"::Rounding,"Value Entry Type"::Revaluation]) OR
           Adjustment
        THEN
          EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:171` — `EXIT(TRUE);`

---

### Codeunit 7302.SetTransferLine

- Depth: 1
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.SetTransferLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | REF | 1 |

---

### Codeunit 99000836.TransferTransferToItemJnlLine

- Depth: 1
- Call path: Codeunit 5705.WriteDownDerivedLines → Codeunit 99000836.TransferTransferToItemJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT FindReservEntry(TransLine,OldReservEntry,Direction)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:326` — `EXIT;`
- **record_validation** — CASE (Direction) = Direction::Outbound (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:334` — `ItemJnlLine.TESTFIELD("Location Code",TransferLocation);`
- **record_validation** — CASE (Direction) = Direction::Inbound (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:339` — `ItemJnlLine.TESTFIELD("New Location Code",TransferLocation);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:343` — `ItemJnlLine.TESTFIELD("Item No.",TransLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:344` — `ItemJnlLine.TESTFIELD("Variant Code",TransLine."Variant Code");`
- **exit** — IF (TransferQty = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:347` — `EXIT;`
- **record_validation** — IF (ReservEngineMgt.InitRecordSet(OldReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:349-350` — `REPEAT
          OldReservEntry.TESTFIELD("Item No.",TransLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:351` — `OldReservEntry.TESTFIELD("Variant Code",TransLine."Variant Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:352` — `OldReservEntry.TESTFIELD("Location Code",TransferLocation);`

---

### Codeunit 99000836.UpdateItemTrackingAfterPosting

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 99000836.UpdateItemTrackingAfterPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 9 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:558` — `ReservEntry.SETRANGE("Source Type",DATABASE::"Transfer Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:559` — `ReservEntry.SETRANGE("Source Subtype",Direction);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:560` — `ReservEntry.SETRANGE("Source ID",TransHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:561` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — IF (Direction = Direction::Outbound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:563` — `ReservEntry.SETRANGE("Source Prod. Order Line",0)`
- **record_filter** — IF (Direction = Direction::Outbound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:565` — `ReservEntry.SETFILTER("Source Prod. Order Line",'<>%1',0);`
- **record_filter** — IF (Direction = Direction::Outbound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:569` — `ReservEntry2.SETRANGE("Source Subtype",Direction::Inbound);`
- **record_filter** — IF (Direction = Direction::Outbound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:570` — `ReservEntry2.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_filter** — IF (Direction = Direction::Outbound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:571` — `ReservEntry2.SETRANGE("Serial No.",ReservEntry."Serial No.");`

---

### Codeunit 99000845.DeleteReservEntries

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 99000845.DeleteReservEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 8 |
| Table 246 | REF | 2 |
| Table 99000829 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1870` — `CalcReservEntry4.RESET;`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1874` — `CalcReservEntry4.SETRANGE("Reservation Status",CalcReservEntry4."Reservation Status"::Reservation);`
- **record_calculation** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN → IF (NOT CalcReservEntry4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1876` — `CalcReservEntry4.CALCSUMS("Quantity (Base)");`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1879` — `CalcReservEntry4.SETFILTER("Reservation Status",'<>%1',CalcReservEntry4."Reservation Status"::Reservation);`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1880` — `CalcReservEntry4.SETFILTER("Item Tracking",'<>%1',CalcReservEntry4."Item Tracking"::None);`
- **record_calculation** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN → IF (NOT CalcReservEntry4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1882` — `CalcReservEntry4.CALCSUMS("Quantity (Base)");`

---

### Codeunit 99000845.SetItemJnlLine

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 99000845.SetItemJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:230` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetItemTrackingHandling

- Depth: 1
- Call path: Codeunit 5705 → Codeunit 99000845.SetItemTrackingHandling
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 14.GetLocationSetup

- Depth: 1
- Call path: Codeunit 5705.GetLocation → Table 14.GetLocationSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:522` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:531` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:535` — `EXIT(TRUE);`

---

### Table 5740.SetHideValidationDialog

- Depth: 1
- Call path: Codeunit 5705 → Table 5740.SetHideValidationDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5741.UpdateWithWarehouseShipReceive

- Depth: 1
- Call path: Codeunit 5705 → Table 5741.UpdateWithWarehouseShipReceive
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 6507.TransferFieldsTransRcptLine

- Depth: 1
- Call path: Codeunit 5705.InsertRcptEntryRelation → Table 6507.TransferFieldsTransRcptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5747 | REF | 1 |

---

### Table 83.IsP2B

- Depth: 1
- Call path: Codeunit 5705.InsertItemJnlLine → Table 83.IsP2B
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 22.Code

- Depth: 2
- Call path: Codeunit 5705.PostItemJnlLine → Codeunit 22.RunWithCheck → Codeunit 22.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 252 | READ | 1 |
| Table 32 | READ | 1 |
| Table 5802 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:150-153` — `WITH ItemJnlLine DO BEGIN
        IF EmptyLine AND NOT Correction AND NOT Adjustment THEN
          IF NOT IsValueEntryForDeletedItem THEN
            EXIT;`
- **record_lookup** — IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
           ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:239` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`

---

### Codeunit 22.CorrectOutputValuationDate

- Depth: 2
- Call path: Codeunit 5705.PostItemJnlLine → Codeunit 22.RunWithCheck → Codeunit 22.CorrectOutputValuationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5405 | READ | 1 |
| Table 5802 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."Entry Type"::Output])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4596` — `EXIT;`
- **exit** — IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4599` — `EXIT;`
- **exit** — IF (NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4602` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4606` — `ValueEntry.SETCURRENTKEY("Order Type","Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4607` — `ValueEntry.SETFILTER("Valuation Date",'<%1',ValuationDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4608` — `ValueEntry.SETRANGE("Order No.",ItemLedgerEntry."Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4609` — `ValueEntry.SETRANGE("Item Ledger Entry Type",ValueEntry."Item Ledger Entry Type"::Output);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4613` — `TempValueEntry.INSERT;`

---

### Codeunit 22.IsNotInternalWhseMovement

- Depth: 2
- Call path: Codeunit 5705.PostItemJnlLine → Codeunit 22.RunWithCheck → Codeunit 22.IsNotInternalWhseMovement
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4006-4013` — `WITH ItemJnlLine DO BEGIN
        IF ("Entry Type" = "Entry Type"::Transfer) AND
           ("Location Code" = "New Location Code") AND
           ("Dimension Set ID" = "New Dimension Set ID") AND
           ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND
           NOT Adjustment
        THEN
          EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4014` — `EXIT(TRUE)`

---

### Codeunit 22.RedoApplications

- Depth: 2
- Call path: Codeunit 5705.PostItemJnlLine → Codeunit 22.RunWithCheck → Codeunit 22.RedoApplications
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4363` — `TouchedItemLedgerEntries.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive,"Location Code","Posting Date");`
- **record_lookup** — IF (TouchedItemLedgerEntries.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4367` — `Count := TouchedItemLedgerEntries.COUNT;`
- **record_lookup** — IF (TouchedItemLedgerEntries.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4373` — `TouchedItemLedgEntry.GET(TouchedItemLedgerEntries."Entry No.");`
- **record_lookup** — IF (TouchedItemLedgerEntries.FIND('-')) THEN → IF (TouchedItemLedgEntry."Remaining Quantity" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4376` — `TouchedItemLedgEntry.GET(TouchedItemLedgerEntries."Entry No.");`
- **record_write** — IF (TouchedItemLedgerEntries.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4381` — `TouchedItemLedgerEntries.DELETEALL;`

---

### Codeunit 22.SetupSplitJnlLine

- Depth: 2
- Call path: Codeunit 5705.PostItemJnlLine → Codeunit 22.RunWithCheck → Codeunit 22.SetupSplitJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3385` — `TempSplitItemJnlLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3386` — `TempSplitItemJnlLine.DELETEALL;`
- **record_validation** — IF (Item.GET(ItemJnlLine2."Item No.")) THEN → IF (NOT CalledFromAdjustment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3393` — `Item.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF (Item."Costing Method" = Item."Costing Method"::Specific) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3405` — `Item.TESTFIELD("Item Tracking Code");`
- **record_validation** — IF (Item."Costing Method" = Item."Costing Method"::Specific) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3406` — `ItemTrackingCode.TESTFIELD("SN Specific Tracking",TRUE);`
- **error** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) THEN → IF (NOT TempTrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3424` — `ERROR(Text021,ItemJnlLine2.FIELDCAPTION("Operation No."),ItemJnlLine2."Operation No.");`
- **error** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE → IF (TempTrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3427` — `ERROR(Text100);`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3428` — `ItemJnlLine2.TESTFIELD("Serial No.",'');`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3429` — `ItemJnlLine2.TESTFIELD("Lot No.",'');`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3430` — `ItemJnlLine2.TESTFIELD("New Serial No.",'');`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3431` — `ItemJnlLine2.TESTFIELD("New Lot No.",'');`
- **record_calculation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3442-3443` — `TempTrackingSpecification.CALCSUMS(
            "Qty. to Handle (Base)","Qty. to Invoice (Base)","Qty. to Handle","Qty. to Invoice");`
- **record_lookup** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3456` — `TempTrackingSpecification.FINDSET;`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3457-3459` — `REPEAT
            IF ItemTrackingCode."Man. Warranty Date Entry Reqd." THEN
              TempTrackingSpecification.TESTFIELD("Warranty Date");`
- **record_write** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3467` — `TempTrackingSpecification.MODIFY;`
- **record_write** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3475` — `TempSplitItemJnlLine.INSERT;`

---

### Codeunit 22.SplitJnlLine

- Depth: 2
- Call path: Codeunit 5705.PostItemJnlLine → Codeunit 22.RunWithCheck → Codeunit 22.SplitJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Source-level effects by branch**

- **record_filter** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3500` — `TempTrackingSpecification.SETRANGE("Serial No.",ItemJnlLine2."Serial No.");`
- **record_filter** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3501` — `TempTrackingSpecification.SETRANGE("Lot No.",ItemJnlLine2."Lot No.");`
- **record_write** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN → IF (TempTrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3504` — `TempTrackingSpecification.DELETE;`
- **record_validation** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN → IF (TempTrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3505` — `ItemJnlLine2.TESTFIELD("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_validation** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN → IF (TempTrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3506` — `ItemJnlLine2.TESTFIELD("Lot No.",TempTrackingSpecification."Lot No.");`
- **error** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN → IF (TempTrackingSpecification.FINDFIRST) ELSE → IF ((ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '')) THEN → IF (NOT ItemJnlLine2.Correction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3525` — `ERROR(Text011);`
- **record_write** — IF (TempSplitItemJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3532` — `TempSplitItemJnlLine.DELETE;`
- **exit** — IF (TempSplitItemJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3533` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3537` — `EXIT(FALSE);`

---

### Codeunit 396.GetNextNo3

- Depth: 2
- Call path: Codeunit 5705.GetDocNo → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:247` — `NoSeries.GET(NoSeriesCode);`
- **exit** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:251` — `EXIT('');`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:252` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NOT NoSeriesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:254-256` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:257-259` — `ERROR(
            Text005,
            NoSeriesCode);`
- **exit** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:266` — `EXIT('');`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:267-269` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **exit** — IF (NoSeriesLine."Last No. Used" = '') THEN → IF (NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:274` — `EXIT('');`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:275` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:286` — `EXIT('');`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:287-289` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:298` — `EXIT('');`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:300-302` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:304` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:307` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:310` — `EXIT(NoSeriesLine."Last No. Used");`

---

### Codeunit 408.CheckBlockedDimAndValues

- Depth: 2
- Call path: Codeunit 5705.CheckDimValuePosting → Codeunit 408.CheckDimValuePosting → Codeunit 408.CheckBlockedDimAndValues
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

### Codeunit 408.CheckDimComb

- Depth: 2
- Call path: Codeunit 5705.CheckDimComb → Codeunit 408.CheckDimIDComb → Codeunit 408.CheckDimComb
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

### Codeunit 410.InitLastEntryNo

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 410.UpdateAll → Codeunit 410.InitLastEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:73` — `GLEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:74` — `GLBudgetEntry.RESET;`
- **exit** — IF (LastEntryNoIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:76` — `EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:78` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:83` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:89` — `COMMIT;`

---

### Codeunit 410.UpdateOne

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 410.UpdateAll → Codeunit 410.UpdateOne
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 96 | READ | 1 |
| Table 365 | REF | 2 |
| Table 366 | REF | 1 |
| Table 363 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:129` — `AnalysisView.TESTFIELD(Blocked,FALSE);`
- **record_filter** — IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:155` — `CFForecastEntry.RESET;`
- **record_filter** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         NewAnalysisView."Include Budgets") THEN → IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:169` — `GLBudgetEntry.RESET;`
- **record_filter** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         NewAnalysisView."Include Budgets") THEN → IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:170` — `GLBudgetEntry.SETRANGE("Entry No.",AnalysisView."Last Budget Entry No." + 1,LastBudgetEntryNo);`
- **record_write** — IF (Updated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit410.txt:179` — `AnalysisView.MODIFY;`

---

### Codeunit 5760.Code

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5760.CreatePostedRcptHeader → Codeunit 5760.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5765 | READ | 1 |
| Table 7316 | READ | 1 |
| Table 7316 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:67-68` — `WhseRqst.GET(
              WhseRqst.Type::Inbound,"Location Code","Source Type","Source Subtype","Source No.");`
- **error** — IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:70` — `ERROR(Text000,"Source Document","Source No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:72` — `Rec_Loc.GET("Location Code");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:78` — `ERROR(Text001);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:85` — `WhseRcptHeader.GET("No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:86` — `WhseRcptHeader.TESTFIELD("Posting Date");`
- **record_validation** — IF (WhseRcptHeader."Receiving No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:89` — `WhseRcptHeader.TESTFIELD("Receiving No. Series");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:95` — `WhseRcptHeader.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:96` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:108` — `COMMIT;`

---

### Codeunit 5760.GetLocation

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5760.CreatePostedRcptHeader → Codeunit 5760.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

---

### Codeunit 5760.PostUpdatePenerimaan

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5760.PostUpdateWhseDocuments → Codeunit 5760.PostUpdatePenerimaan
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50032 | READ | 3 |
| Table 50033 | READ | 4 |
| Table 50032 | WRITE | 1 |
| Table 50033 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:816` — `PenerimaanBrgApply.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:817` — `PenerimaanBrgApply.SETFILTER(PenerimaanBrgApply."Whse. Receipt No.", DocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:818` — `PenerimaanBrgApply.SETRANGE(PenerimaanBrgApply."Whse. Receipt Line No.", LineNo);`
- **record_filter** — IF (PenerimaanBrgApply.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:820-821` — `REPEAT
        PenerimaanBrgLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:822` — `PenerimaanBrgLine.SETFILTER(PenerimaanBrgLine."No.", PenerimaanBrgApply."Penerimaan No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:823` — `PenerimaanBrgLine.SETRANGE(PenerimaanBrgLine."Line No.", PenerimaanBrgApply."Penerimaan Line No.");`
- **record_validation** — IF (PenerimaanBrgLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:826` — `PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. Applied", PenerimaanBrgLine."Qty. Applied" + PenerimaanBrgApply."Qty. to Apply");`
- **record_validation** — IF (PenerimaanBrgLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:827` — `PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. On Apply", PenerimaanBrgLine."Qty. On Apply" - PenerimaanBrgApply."Qty. to Apply");`
- **record_write** — IF (PenerimaanBrgLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:828` — `PenerimaanBrgLine.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:834` — `PenerimaanBrgApply.MODIFY;`

---

### Codeunit 5760.PostWhseJnlLine

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5760.CreatePostedRcptLine → Codeunit 5760.PostWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:577` — `TempWhseJnlLine.GET('','',"Location Code","Line No.");`

---

### Codeunit 5760.UpdateWhseRcptLineBuf

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5760.CreatePostedRcptLine → Codeunit 5760.UpdateWhseRcptLineBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — IF (NOT WhseRcptLineBuf.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:561` — `WhseRcptLineBuf.INSERT;`

---

### Codeunit 5773.CheckUnitOfMeasureCode

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5773.Release → Codeunit 5773.CheckUnitOfMeasureCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5773.txt:110` — `TransLine.SETRANGE("Document No.",DocumentNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5773.txt:111` — `TransLine.SETRANGE("Unit of Measure Code",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5773.txt:112` — `TransLine.SETFILTER("Item No.",'<>%1','');`
- **record_validation** — IF (TransLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5773.txt:114` — `TransLine.TESTFIELD("Unit of Measure Code");`

---

### Codeunit 5775.GetSourceDocument

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 5775.GetSourceDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:28` — `EXIT(SourceDocument::"S. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:30` — `EXIT(SourceDocument::"S. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:32` — `EXIT(SourceDocument::"S. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:34` — `EXIT(SourceDocument::"S. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:39` — `EXIT(SourceDocument::"P. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:41` — `EXIT(SourceDocument::"P. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:43` — `EXIT(SourceDocument::"P. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:45` — `EXIT(SourceDocument::"P. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:48` — `EXIT(SourceDocument::"Serv. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:50` — `EXIT(SourceDocument::"Prod. Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:52` — `EXIT(SourceDocument::"Assembly Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:54` — `EXIT(SourceDocument::"Assembly Order");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:58` — `EXIT(SourceDocument::"Outb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:60` — `EXIT(SourceDocument::"Inb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:65` — `EXIT(SourceDocument::"Item Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:67` — `EXIT(SourceDocument::"Reclass. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:69` — `EXIT(SourceDocument::"Phys. Invt. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:71` — `EXIT(SourceDocument::"Consumption Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:73` — `EXIT(SourceDocument::"Output Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:76` — `EXIT(SourceDocument::"Job Jnl.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:78` — `ERROR(Text000);`

---

### Codeunit 5804.CalculateCostAmt

- Depth: 2
- Call path: Codeunit 5705.PostItemJnlLineNegative → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateCostAmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Actual) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:278` — `EXIT("Cost Amount (Actual)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:281` — `EXIT("Cost Amount (Expected)");`

---

### Codeunit 5804.CalculateCostAmtACY

- Depth: 2
- Call path: Codeunit 5705.PostItemJnlLineNegative → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateCostAmtACY
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Actual) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:293` — `EXIT("Cost Amount (Actual) (ACY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:296` — `EXIT("Cost Amount (Expected) (ACY)");`

---

### Codeunit 5804.CalculateQuantity

- Depth: 2
- Call path: Codeunit 5705.PostItemJnlLineNegative → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:266` — `EXIT("Item Ledger Entry Quantity");`

---

### Codeunit 5804.ExcludeOpenOutbndCosts

- Depth: 2
- Call path: Codeunit 5705.PostItemJnlLineNegative → Codeunit 5804.CalculateAverageCost → Codeunit 5804.ExcludeOpenOutbndCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:305-306` — `WITH OpenValueEntry DO BEGIN
        OpenItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:307` — `OpenItemLedgEntry.SETRANGE("Item No.",Item."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:308` — `OpenItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:309` — `OpenItemLedgEntry.SETRANGE(Positive,FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:310` — `OpenItemLedgEntry.SETFILTER("Location Code",Item.GETFILTER("Location Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:311` — `OpenItemLedgEntry.SETFILTER("Variant Code",Item.GETFILTER("Variant Filter"));`

---

### Codeunit 5804.GetGLSetup

- Depth: 2
- Call path: Codeunit 5705.PostItemJnlLineNegative → Codeunit 5804.CalculateAverageCost → Codeunit 5804.GetGLSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:357` — `GLSetup.GET;`

---

### Codeunit 5895.AssemblyToAdjustExists

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.AssemblyToAdjustExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5896 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1520` — `EXIT(ToInventoryAdjmtEntryOrder.FINDFIRST);`

---

### Codeunit 5895.FinalizeAdjmt

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.FinalizeAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:132` — `AvgCostRndgBuf.DELETEALL;`

---

### Codeunit 5895.InitializeAdjmt

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InitializeAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |
| Table 313 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:117` — `InvtSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:118` — `GLSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:122` — `SourceCodeSetup.GET;`

---

### Codeunit 5895.InvtToAdjustExist

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.InvtToAdjustExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:165` — `EXIT(NOT ToItem.ISEMPTY);`

---

### Codeunit 5895.MakeAssemblyAdjmt

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeAssemblyAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5896 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1548` — `InvtAdjmtEntryOrder.MODIFY;`

---

### Codeunit 5895.MakeSingleLevelAdjmt

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeSingleLevelAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:179` — `TheItem.SETCURRENTKEY("Low-Level Code");`
- **record_filter** — IF (TheItem.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:181` — `TheItem.SETRANGE("Low-Level Code",TheItem."Low-Level Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:190` — `TempAvgCostAdjmtEntryPoint.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:191` — `TempAvgCostAdjmtEntryPoint.DELETEALL;`

---

### Codeunit 5895.MakeWIPAdjmt

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.MakeWIPAdjmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5896 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1443` — `InvtAdjmtEntryOrder.MODIFY;`

---

### Codeunit 5895.SetAppliedEntryToAdjustFromBuf

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.SetAppliedEntryToAdjustFromBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1784-1787` — `WITH AppliedEntryToAdjustBuf DO BEGIN
        IF FINDSET THEN BEGIN
          REPEAT
            ItemLedgEntry.GET(Number);`

---

### Codeunit 5895.UpdateJobItemCost

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.UpdateJobItemCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 315 | READ | 1 |

---

### Codeunit 5895.WIPToAdjustExist

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5895.MakeMultiLevelAdjmt → Codeunit 5895.WIPToAdjustExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5896 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5895.txt:1415` — `EXIT(ToInventoryAdjmtEntryOrder.FINDFIRST);`

---

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 6500.SplitWhseJnlLine → Codeunit 6500.CheckWhseItemTrkgSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1859` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN → IF (ItemTrackingCode.Code <> Item."Item Tracking Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1862` — `ItemTrackingCode.GET(Item."Item Tracking Code");`
- **error** — IF (NOT (SNRequired OR LNRequired) AND ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1867` — `ERROR(Text005,Item.FIELDCAPTION("No."),ItemNo);`

---

### Codeunit 6500.ExistingExpirationDate

- Depth: 2
- Call path: Codeunit 5705.WriteDownDerivedLines → Codeunit 6500.SumUpItemTracking → Codeunit 6500.ExistingExpirationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2369` — `EXIT;`
- **record_filter** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2376` — `ItemLedgEntry.SETFILTER("Expiration Date",'<>%1',ItemLedgEntry."Expiration Date");`
- **record_filter** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2377` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **error** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN → IF (NOT ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2379` — `ERROR(Text007,LotNo);`

---

### Codeunit 6500.SetWhseSerialLotNo

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 6500.SplitWhseJnlLine → Codeunit 6500.SetWhseSerialLotNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7150.InitLastEntryNo

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 7150.UpdateAll → Codeunit 7150.InitLastEntryNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:69` — `ValueEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:70` — `ItemBudgetEntry.RESET;`
- **exit** — IF (LastEntryNoIsInitialized) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:72` — `EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:74` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:80` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:86` — `COMMIT;`

---

### Codeunit 7150.UpdateOne

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 7150.UpdateAll → Codeunit 7150.UpdateOne
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7134 | READ | 1 |
| Table 7154 | REF | 1 |
| Table 7156 | REF | 1 |
| Table 7152 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:124` — `ItemAnalysisView.TESTFIELD(Blocked,FALSE);`
- **record_filter** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         ItemAnalysisView."Include Budgets") THEN → IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:145` — `ItemBudgetEntry.RESET;`
- **record_filter** — IF ((Which IN [Which::"Budget Entries",Which::Both]) AND
         ItemAnalysisView."Include Budgets") THEN → IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:146` — `ItemBudgetEntry.SETRANGE("Entry No.",ItemAnalysisView."Last Budget Entry No." + 1,LastItemBudgetEntryNo);`
- **record_write** — IF (Updated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7150.txt:155` — `ItemAnalysisView.MODIFY;`

---

### Codeunit 7302.CalcCubageAndWeight

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.CalcCubageAndWeight
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7302.CalcReservEntryQuantity

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CalcReservEntryQuantity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 12 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1676-1679` — `WITH WhseJnlLine DO BEGIN
        ReservEntry.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1680` — `ReservEntry.SETRANGE("Source ID","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1681` — `ReservEntry.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1682` — `ReservEntry.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1683` — `ReservEntry.SETRANGE("Source Batch Name","Journal Batch Name");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1685` — `ReservEntry.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1686` — `ReservEntry.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1688` — `ReservEntry.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1689` — `ReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1691` — `ReservEntry.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1692` — `ReservEntry.SETRANGE("Lot No.","Lot No.");`
- **exit** — IF (ReservEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1694` — `EXIT(ReservEntry."Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1695` — `EXIT("Qty. (Base)");`

---

### Codeunit 7302.CheckAdjBinCode

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CheckAdjBinCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7309 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:527-529` — `WITH WhseJnlLine DO BEGIN
        IF "Entry Type" = "Entry Type"::Movement THEN
          EXIT;`
- **exit** — IF (NOT Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:533` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:535` — `WarehouseJournalTemplate.GET("Journal Template Name");`
- **exit** — IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:537` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:539` — `Location.TESTFIELD("Adjustment Bin Code");`
- **error** — IF (FieldCapTxt <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:549-554` — `ERROR(
            Text006,
            STRSUBSTNO('%1 = ''%2''',FieldCapTxt,Location."Adjustment Bin Code"),
            "Whse. Document Type",
            FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
            FIELDCAPTION("Line No."),"Line No.");`

---

### Codeunit 7302.CheckLotNo

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CheckLotNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1464` — `BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UOMCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1465` — `BinContent.SETRANGE("Lot No. Filter",LotNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1466` — `BinContent.CALCFIELDS("Quantity (Base)");`
- **record_validation** — IF (BinContent."Quantity (Base)" < ABS(QuantityBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1468-1469` — `BinContent.FIELDERROR(
          "Quantity (Base)",STRSUBSTNO(Text000,BinContent."Quantity (Base)" - ABS(QuantityBase)));`

---

### Codeunit 7302.CheckSerialNo

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CheckSerialNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1452` — `BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UOMCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1453` — `BinContent.SETRANGE("Serial No. Filter",SerialNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1454` — `BinContent.CALCFIELDS("Quantity (Base)");`
- **record_validation** — IF (BinContent."Quantity (Base)" < ABS(QuantityBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1456-1457` — `BinContent.FIELDERROR(
          "Quantity (Base)",STRSUBSTNO(Text000,ABS(QuantityBase) - 1));`

---

### Codeunit 7302.GetBaseUOM

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.GetBaseUOM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1055` — `EXIT(Item."Base Unit of Measure");`

---

### Codeunit 7302.GetBin

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.GetBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((Bin."Location Code" <> LocationCode) OR
         (Bin.Code <> BinCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1036` — `Bin.GET(LocationCode,BinCode);`
- **record_validation** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1040` — `Bin.TESTFIELD("Zone Code");`

---

### Codeunit 7302.GetItem

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (ItemNo = Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1061` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1063` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1065` — `ItemTrackingCode.GET(Item."Item Tracking Code")`

---

### Codeunit 7302.GetLocation

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LocationCode = '') ELSE → IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1028` — `Location.GET(LocationCode);`

---

### Codeunit 7302.GetWhseJnlLineBinCode

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.GetWhseJnlLineBinCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (BinCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1800` — `EXIT(AdjBinCode);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1801` — `SourceCodeSetup.GET;`
- **exit** — IF (SourceCode = SourceCodeSetup."Service Management") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1803` — `EXIT(BinCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1804` — `EXIT(AdjBinCode);`

---

### Codeunit 7302.TransferWhseItemTrkg

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CreateWhseJnlLine → Codeunit 7302.TransferWhseItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1401` — `EXIT;`
- **record_validation** — IF (WhseSNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1403` — `WhseJnlLine.TESTFIELD("Qty. per Unit of Measure",1);`

---

### Codeunit 99000778.DerivePlanningFilter

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 99000845.DeleteReservEntries → Codeunit 99000778.DerivePlanningFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 246 | READ | 1 |
| Table 99000829 | READ | 1 |
| Table 246 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) THEN → IF (NOT FilterPlanningComponent.GET(FromReservEntry.GETFILTER("Source ID"),FromReservEntry.GETFILTER("Source Batch Name"),
               FilterPlanningComponent."Worksheet Line No.",FilterPlanningComponent."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000778.txt:875` — `EXIT(FALSE);`
- **exit** — IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) ELSE → IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) THEN → IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),
                 FromReservEntry.GETFILTER("Source Batch Name"),FilterReqLine."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000778.txt:899` — `EXIT(FALSE);`

---

### Codeunit 99000830.SignFactor

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 99000845.SetItemJnlLine → Codeunit 99000830.SignFactor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:428` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:430` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:433` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:435` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:438` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:440` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:443` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:446` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:448` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:450` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Ledger Entry" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:452` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:454` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:456` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:458` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:460` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Planning Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:462` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:465` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:467` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:470` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:472` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Planning Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:474` — `EXIT(-1);`

---

### Codeunit 99000830.TransferReservEntry

- Depth: 2
- Call path: Codeunit 5705.WriteDownDerivedLines → Codeunit 99000836.TransferTransferToItemJnlLine → Codeunit 99000830.TransferReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 5 |
| Table 32 | REF | 2 |
| Table 37 | REF | 1 |
| Table 83 | REF | 2 |
| Table 337 | WRITE | 9 |

**Source-level effects by branch**

- **exit** — IF (TransferQty = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:269` — `EXIT;`
- **exit** — IF (QtyToHandleThisLine = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:292` — `EXIT(xTransferQty * CurrSignFactor);`
- **record_validation** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:345` — `NewReservEntry.VALIDATE("Quantity (Base)",TransferQty);`
- **record_write** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) THEN → IF (NOT ReservEntry.GET(NewReservEntry."Entry No.",NewReservEntry.Positive)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:351` — `NewReservEntry.INSERT;`
- **record_write** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) THEN → IF (NOT ReservEntry.GET(NewReservEntry."Entry No.",NewReservEntry.Positive)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:354` — `NewReservEntry.DELETE;`
- **record_write** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) THEN → IF (NOT ReservEntry.GET(NewReservEntry."Entry No.",NewReservEntry.Positive)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:356` — `NewReservEntry.MODIFY;`
- **record_lookup** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) THEN → IF (NOT ReservEntry.GET(NewReservEntry."Entry No.",NewReservEntry.Positive)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:358` — `NewReservEntry.GET(NewReservEntry."Entry No.",NOT NewReservEntry.Positive);`
- **record_validation** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) THEN → IF (NOT ReservEntry.GET(NewReservEntry."Entry No.",NewReservEntry.Positive)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:359` — `NewReservEntry.VALIDATE("Quantity (Base)",-TransferQty);`
- **record_write** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) THEN → IF (NOT ReservEntry.GET(NewReservEntry."Entry No.",NewReservEntry.Positive)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:360` — `NewReservEntry.MODIFY;`
- **record_validation** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) ELSE → IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:375` — `NewReservEntry.VALIDATE("Quantity (Base)",TransferQty);`
- **record_write** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) ELSE → IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:376` — `NewReservEntry.MODIFY;`
- **record_validation** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) ELSE → IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) THEN → IF (NewReservEntry.GET(NewReservEntry."Entry No.",NOT NewReservEntry.Positive)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:378` — `NewReservEntry.VALIDATE("Quantity (Base)",-TransferQty);`
- **record_write** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) ELSE → IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) THEN → IF (NewReservEntry.GET(NewReservEntry."Entry No.",NOT NewReservEntry.Positive)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:379` — `NewReservEntry.MODIFY;`
- **record_write** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) ELSE → IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:382` — `NewReservEntry.MODIFY;`
- **record_write** — IF ((TransferQty >= 0) <> OldReservEntry.Positive) ELSE → IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) ELSE → IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") THEN → IF (NewReservEntry.GET(NewReservEntry."Entry No.",NOT NewReservEntry.Positive)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:390` — `NewReservEntry.MODIFY;`
- **record_validation** — IF ((CarriedSerialNo + CarriedLotNo) <> '') THEN → IF (NewReservEntry."Qty. to Handle (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:411` — `NewReservEntry.VALIDATE("Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:419` — `EXIT(xTransferQty * CurrSignFactor);`

---

### Codeunit 99000830.UpdateItemTrackingAfterPosting

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 99000836.UpdateItemTrackingAfterPosting → Codeunit 99000830.UpdateItemTrackingAfterPosting
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ReservEntry.FINDSET(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:821` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:829` — `ReservEntry.MODIFY;`

---

### Codeunit 99000831.InitFilterAndSortingLookupFor

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 99000836.UpdateItemTrackingAfterPosting → Codeunit 99000831.InitFilterAndSortingLookupFor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:448` — `FilterReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:449-452` — `FilterReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — IF (SetFilters) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:454` — `FilterReservEntry.SETRANGE("Reservation Status",FilterReservEntry."Reservation Status"::Reservation);`

---

### Codeunit 99000831.InitRecordSet

- Depth: 2
- Call path: Codeunit 5705.WriteDownDerivedLines → Codeunit 99000836.TransferTransferToItemJnlLine → Codeunit 99000831.InitRecordSet
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:915` — `EXIT(InitRecordSet2(ReservEntry,'',''));`

---

### Codeunit 99000831.NEXTRecord

- Depth: 2
- Call path: Codeunit 5705.WriteDownDerivedLines → Codeunit 99000836.TransferTransferToItemJnlLine → Codeunit 99000831.NEXTRecord
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Source-level effects by branch**

- **exit** — IF (NOT TempSortRec1.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:977` — `EXIT(0);`
- **record_lookup** — IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) THEN → IF (NOT TempSortRec4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:981` — `TempSortRec4.FINDFIRST;`
- **record_write** — IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) THEN → IF (NOT TempSortRec4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:983` — `TempSortRec4.DELETE;`
- **record_lookup** — IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) THEN → IF (NOT TempSortRec4.ISEMPTY) ELSE → IF (NOT TempSortRec3.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:987` — `TempSortRec3.FINDFIRST;`
- **record_write** — IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) THEN → IF (NOT TempSortRec4.ISEMPTY) ELSE → IF (NOT TempSortRec3.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:989` — `TempSortRec3.DELETE;`
- **record_filter** — IF (NOT Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:994` — `TempSortRec2.SETRANGE("Reservation Status",TempSortRec1."Reservation Status");`
- **record_lookup** — IF (NOT Found) THEN → IF (NOT TempSortRec2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:996` — `TempSortRec2.FINDFIRST;`
- **record_write** — IF (NOT Found) THEN → IF (NOT TempSortRec2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:998` — `TempSortRec2.DELETE;`
- **record_filter** — IF (NOT Found) THEN → IF (NOT TempSortRec2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:1000` — `TempSortRec2.SETRANGE("Reservation Status");`
- **record_lookup** — IF (NOT Found) THEN → IF (NOT TempSortRec2.ISEMPTY) ELSE → IF (NOT TempSortRec2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:1002` — `TempSortRec2.FINDFIRST;`
- **record_write** — IF (NOT Found) THEN → IF (NOT TempSortRec2.ISEMPTY) ELSE → IF (NOT TempSortRec2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:1004` — `TempSortRec2.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:1010` — `TempSortRec1.DELETE;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:1011` — `EXIT(1);`

---

### Codeunit 99000836.FindReservEntry

- Depth: 2
- Call path: Codeunit 5705.WriteDownDerivedLines → Codeunit 99000836.TransferTransferToItemJnlLine → Codeunit 99000836.FindReservEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000836.txt:133` — `EXIT(ReservEntry.FINDLAST);`

---

### Codeunit 99000845.AutoTrack

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2591` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (CalcReservEntry."Item No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2593` — `EXIT;`
- **exit** — IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2597` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]) THEN → IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2601` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) THEN → IF (CalcReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2606` — `EXIT;`
- **exit** — IF (QtyToTrack = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2614` — `EXIT;`

---

### Codeunit 99000845.CallCalcReservedQtyOnPick

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 99000845.SetItemJnlLine → Codeunit 99000845.CallCalcReservedQtyOnPick
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

---

### Codeunit 99000845.DeleteReservEntries2

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 246 | READ | 1 |
| Table 337 | READ | 15 |
| Table 99000849 | READ | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 337 | WRITE | 6 |
| Table 99000849 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1913` — `ReservEntry.SETRANGE("Reservation Status");`
- **exit** — IF (ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1915` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1921` — `ReservEntry.TESTFIELD("Source Type");`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1938` — `ReservEntry.SETRANGE("Serial No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1939` — `ReservEntry.SETRANGE("Lot No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1948` — `ReservEntry.SETRANGE("Serial No.",CurrentSerialNo);`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1949` — `ReservEntry.SETRANGE("Lot No.",CurrentLotNo);`
- **exit** — IF (SignFactor * QtyTracked * DownToQuantity < 0) ELSE → IF (ABS(QtyTracked) < ABS(DownToQuantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1960` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1964-1965` — `FOR Status := Status::Prospect DOWNTO Status::Reservation DO BEGIN
        ReservEntry.SETRANGE("Reservation Status",Status);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) THEN → CASE (Status) = Status::Prospect (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1969-1971` — `REPEAT
                IF (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll THEN BEGIN
                  ReservEntry.DELETE;`
- **record_validation** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1975` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1976` — `ReservEntry.MODIFY;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1981-1984` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1981-1984` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) THEN → IF (NOT DeleteAll AND
                     ((CalcReservEntry4."Lot No." <> '') OR (CalcReservEntry4."Serial No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1993` — `CalcReservEntry4.INSERT;`
- **record_validation** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1997` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1998` — `ReservEntry.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2004-2008` — `Status::Tracking,Status::Reservation:
              FOR Release := Release::"Non-Inventory" TO Release::Inventory DO BEGIN
                // Release non-inventory reservations in first cycle
                REPEAT
                  CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2015` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2016` — `ReservEntry.MODIFY;`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE → IF (NOT QuantityIsValidated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2043` — `CalcReservEntry4.VALIDATE("Quantity (Base)",-ReservEntry."Quantity (Base)");`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2045` — `CalcReservEntry4.MODIFY;`

---

### Codeunit 99000845.GetItemSetup

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 99000845.SetItemJnlLine → Codeunit 99000845.GetItemSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3044` — `Item.GET(ReservEntry."Item No.");`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN → IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3046` — `ItemTrackingCode.GET(Item."Item Tracking Code")`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3051` — `MfgSetup.GET;`

---

### Codeunit 99000845.SetPointerFilter

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SetPointerFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2499-2502` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2503` — `ReservEntry.SETRANGE("Source ID",ReservEntry."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2504` — `ReservEntry.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2505` — `ReservEntry.SETRANGE("Source Type",ReservEntry."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2506` — `ReservEntry.SETRANGE("Source Subtype",ReservEntry."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2507` — `ReservEntry.SETRANGE("Source Batch Name",ReservEntry."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2508` — `ReservEntry.SETRANGE("Source Prod. Order Line",ReservEntry."Source Prod. Order Line");`

---

### Codeunit 99000845.SourceQuantity

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2785` — `EXIT(GetSourceRecordValue(ReservEntry,SetAsCurrent,0));`

---

### Table 14.RequirePicking

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5773.Release → Table 14.RequirePicking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:496` — `EXIT(Location."Require Pick");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:497` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:498` — `EXIT(WhseSetup."Require Pick");`

---

### Table 14.RequirePutaway

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5773.Release → Table 14.RequirePutaway
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:512` — `EXIT(Location."Require Put-away");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:513` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:514` — `EXIT(WhseSetup."Require Put-away");`

---

### Table 14.RequireReceive

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5773.Release → Table 14.RequireReceive
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:504` — `EXIT(Location."Require Receive");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:505` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:506` — `EXIT(WhseSetup."Require Receive");`

---

### Table 14.RequireShipment

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5773.Release → Table 14.RequireShipment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:488` — `EXIT(Location."Require Shipment");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:489` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:490` — `EXIT(WhseSetup."Require Shipment");`

---

### Table 337.Lock

- Depth: 2
- Call path: Codeunit 5705.WriteDownDerivedLines → Codeunit 99000836.TransferTransferToItemJnlLine → Table 337.Lock
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table337.txt:259` — `Rec2.SETCURRENTKEY("Item No.");`
- **record_filter** — IF ("Item No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:261` — `Rec2.SETRANGE("Item No.","Item No.");`

---

### Table 377.TranslateObject

- Depth: 2
- Call path: Codeunit 5705.CheckDimValuePosting → Codeunit 408.CheckDimValuePosting → Table 377.TranslateObject
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Object.GET(ObjectType,ObjectID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table377.txt:56` — `EXIT(Object."Object Caption");`

---

### Table 7302.CheckDecreaseBinContent

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 10 |

**Source-level effects by branch**

- **exit** — IF ("Bin Code" = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:610` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:612-615` — `WhseActivLine.SETCURRENTKEY(
        "Item No.","Bin Code","Location Code","Action Type",
        "Variant Code","Unit of Measure Code","Breakbulk No.",
        "Activity Type","Lot No.","Serial No.","Original Breakbulk");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:616` — `WhseActivLine.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:617` — `WhseActivLine.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:618` — `WhseActivLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:619` — `WhseActivLine.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:620` — `WhseActivLine.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:623` — `WhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Take);`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:624` — `WhseActivLine.SETRANGE("Original Breakbulk",TRUE);`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:625` — `WhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_calculation** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:626` — `WhseActivLine.CALCSUMS("Qty. (Base)");`

---

### Table 7302.CheckIncreaseBinContent

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF ("Bin Code" = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:655` — `EXIT;`
- **exit** — IF (NOT CheckWhseClass(IgnoreError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:658` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:693` — `EXIT(TRUE);`

---

### Table 7316.DeleteRelatedLines

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5760.PostUpdateWhseDocuments → Table 7316.DeleteRelatedLines
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 31

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 5 |
| Table 50032 | READ | 3 |
| Table 50033 | READ | 5 |
| Table 5768 | READ | 2 |
| Table 5770 | READ | 3 |
| Table 7317 | READ | 3 |
| Table 7318 | READ | 2 |
| Table 337 | WRITE | 1 |
| Table 50032 | WRITE | 1 |
| Table 50033 | WRITE | 1 |
| Table 5768 | WRITE | 1 |
| Table 5770 | WRITE | 1 |
| Table 7317 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:360` — `WhseRcptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:361` — `WhseRcptLine.SETRANGE("No.","No.");`
- **error** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:364-369` — `REPEAT
            IF (WhseRcptLine.Quantity <> WhseRcptLine."Qty. Outstanding") AND
               (WhseRcptLine."Qty. Outstanding" <> 0)
            THEN
              IF NOT CONFIRM(Text008,FALSE) THEN
                ERROR(Text009)`
- **confirmation** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:364-369` — `REPEAT
            IF (WhseRcptLine.Quantity <> WhseRcptLine."Qty. Outstanding") AND
               (WhseRcptLine."Qty. Outstanding" <> 0)
            THEN
              IF NOT CONFIRM(Text008,FALSE) THEN
                ERROR(Text009)`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:376` — `PostedWhseRcptHdr.RESET;`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:377` — `PostedWhseRcptHdr.SETFILTER(PostedWhseRcptHdr."Whse. Receipt No.",WhseRcptLine."No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:380` — `PenerimaanBrgApp.RESET;`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:381` — `PenerimaanBrgApp.SETFILTER(PenerimaanBrgApp."Whse. Receipt No.", WhseRcptLine."No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:382` — `PenerimaanBrgApp.SETRANGE(PenerimaanBrgApp."Whse. Receipt Line No.", WhseRcptLine."Line No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:383` — `PenerimaanBrgApp.SETFILTER(PenerimaanBrgApp."Penerimaan No.", "No. Penerimaan");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN → IF (PenerimaanBrgApp.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:385-386` — `REPEAT
                    PenerimaanBrgLine.RESET;`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:387` — `PenerimaanBrgLine.SETFILTER(PenerimaanBrgLine."No.", PenerimaanBrgApp."Penerimaan No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:388` — `PenerimaanBrgLine.SETRANGE(PenerimaanBrgLine."Line No.", PenerimaanBrgApp."Penerimaan Line No.");`
- **record_validation** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN → IF (PenerimaanBrgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:391` — `PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. On Apply", (PenerimaanBrgLine."Qty. On Apply" - PenerimaanBrgApp."Qty. to Apply"));`
- **record_write** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN → IF (PenerimaanBrgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:392` — `PenerimaanBrgLine.MODIFY;`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:395` — `ReservEntry.RESET;`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:396` — `ReservEntry.SETFILTER(ReservEntry."Source ID",WhseRcptLine."Source No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:397` — `ReservEntry.SETRANGE(ReservEntry."Source Ref. No.",WhseRcptLine."Source Line No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:398` — `ReservEntry.SETFILTER(ReservEntry."Lot No.",PenerimaanBrgApp."Lot No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:399` — `ReservEntry.SETRANGE(ReservEntry."Quantity (Base)",PenerimaanBrgApp."Qty. to Apply");`
- **record_write** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN → IF (ReservEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:401` — `ReservEntry.DELETE;`
- **record_write** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:403` — `PenerimaanBrgApp.DELETE(TRUE);`
- **record_write** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:410` — `WhseRcptLine.DELETEALL;`
- **record_write** — IF (UseTableTrigger) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7316.txt:413` — `WhseRcptLine.DELETEALL(UseTableTrigger);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:415` — `CrossDockOpp.SETRANGE("Source Template Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:416` — `CrossDockOpp.SETRANGE("Source Name/No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:417` — `CrossDockOpp.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:419` — `WhseCommentLine.SETRANGE("Table Name",WhseCommentLine."Table Name"::"Whse. Receipt");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:420` — `WhseCommentLine.SETRANGE(Type,WhseCommentLine.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:421` — `WhseCommentLine.SETRANGE("No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:422` — `WhseCommentLine.DELETEALL;`

---

### Table 7316.GetHeaderStatus

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5760.PostUpdateWhseDocuments → Table 7316.GetHeaderStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7317 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:430` — `WhseReceiptLine2.SETRANGE("No.","No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7316.txt:445` — `EXIT(OrderStatus);`

---

### Table 7317.GetLineStatus

- Depth: 2
- Call path: Codeunit 5705 → Codeunit 5760.PostUpdateWhseDocuments → Table 7317.GetLineStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7317.txt:376` — `EXIT(Status);`

---

### Table 7354.CheckIncreaseBin

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7354.CheckIncreaseBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Code = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7354.txt:504` — `EXIT;`
- **exit** — IF (ItemNo <> '') THEN → IF (NOT CheckWhseClass(ItemNo,IgnoreError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7354.txt:508` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:533` — `EXIT(TRUE);`

---

### Table 7354.CheckWhseClass

- Depth: 2
- Call path: Codeunit 5705.PostWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7354.CheckWhseClass
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5723 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (IgnoreError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7354.txt:422` — `EXIT("Warehouse Class Code" = ProductGroup."Warehouse Class Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:424` — `EXIT(TRUE);`

---

## 4. Condition-to-data lineage

### Codeunit 5705.CheckDim

IF condition: TransLine.FINDFIRST
- Source: Codeunit5705.txt:581
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.CheckDimComb

IF condition: TransferLine."Line No." = 0
- Source: Codeunit5705.txt:589
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Line No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransferLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID")
- Source: Codeunit5705.txt:590
- Table field references:
  - TransferHeader -> Table 5740 (Transfer Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine."Line No." = 0) = True
    - Unresolved incoming values: TransferHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferLine."Line No." <> 0
- Source: Codeunit5705.txt:594
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Line No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID")) = True
    - Unresolved incoming values: TransferLine."Line No."
  - Incoming path 2: IF (TransferLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID")) = False
    - Unresolved incoming values: TransferLine."Line No."
  - Incoming path 3: IF (TransferLine."Line No." = 0) = False
    - Unresolved incoming values: TransferLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb(TransferLine."Dimension Set ID")
- Source: Codeunit5705.txt:595
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID")) = True -> IF (TransferLine."Line No." <> 0) = True
    - Unresolved incoming values: TransferLine."Dimension Set ID"
  - Incoming path 2: IF (TransferLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID")) = False -> IF (TransferLine."Line No." <> 0) = True
    - Unresolved incoming values: TransferLine."Dimension Set ID"
  - Incoming path 3: IF (TransferLine."Line No." = 0) = False -> IF (TransferLine."Line No." <> 0) = True
    - Unresolved incoming values: TransferLine."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.CheckDimValuePosting

IF condition: TransferLine."Line No." = 0
- Source: Codeunit5705.txt:608
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Line No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransferLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID")
- Source: Codeunit5705.txt:609
- Table field references:
  - TransferHeader -> Table 5740 (Transfer Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine."Line No." = 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, TransferHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferLine."Line No." <> 0
- Source: Codeunit5705.txt:614
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Line No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID")) = True
    - Unresolved incoming values: TransferLine."Line No."
  - Incoming path 2: IF (TransferLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID")) = False
    - Unresolved incoming values: TransferLine."Line No."
  - Incoming path 3: IF (TransferLine."Line No." = 0) = False
    - Unresolved incoming values: TransferLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferLine."Dimension Set ID")
- Source: Codeunit5705.txt:615
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID")) = True -> IF (TransferLine."Line No." <> 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, TransferLine."Dimension Set ID"
  - Incoming path 2: IF (TransferLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID")) = False -> IF (TransferLine."Line No." <> 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, TransferLine."Dimension Set ID"
  - Incoming path 3: IF (TransferLine."Line No." = 0) = False -> IF (TransferLine."Line No." <> 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, TransferLine."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.CheckWarehouse

IF condition: TransLine2.FIND('-')
- Source: Codeunit5705.txt:738
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Receive" OR Location."Require Put-away"
- Source: Codeunit5705.txt:741
- Table field references:
  - Location -> Table 14 (Location).Require Receive [Field 5730, Boolean]
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine2.FIND('-')) = True
    - Unresolved incoming values: Location."Require Receive", Location."Require Put-away"
  - Incoming path 2: IF (TransLine2.FIND('-')) = False
    - Unresolved incoming values: Location."Require Receive", Location."Require Put-away"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit5705.txt:742
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine2.FIND('-')) = True -> IF (Location."Require Receive" OR Location."Require Put-away") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (TransLine2.FIND('-')) = False -> IF (Location."Require Receive" OR Location."Require Put-away") = True
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseValidateSourceLine.WhseLinesExist(                    DATABASE::"Transfer Line",                    1,// In                    TransLine2."Document No.",                    TransLine2."Line No.",                    0,                  …
- Source: Codeunit5705.txt:745
- Table field references:
  - TransLine2 -> Table 5741 (Transfer Line).Document No. [Field 1, Code20]
  - TransLine2 -> Table 5741 (Transfer Line).Line No. [Field 2, Integer]
  - TransLine2 -> Table 5741 (Transfer Line).Quantity [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine2.FIND('-')) = True -> IF (Location."Require Receive" OR Location."Require Put-away") = True -> IF (Location."Bin Mandatory") = False
    - Unresolved incoming values: DATABASE, TransLine2."Document No.", TransLine2."Line No.", TransLine2.Quantity
  - Incoming path 2: IF (TransLine2.FIND('-')) = False -> IF (Location."Require Receive" OR Location."Require Put-away") = True -> IF (Location."Bin Mandatory") = False
    - Unresolved incoming values: DATABASE, TransLine2."Document No.", TransLine2."Line No.", TransLine2.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: Codeunit5705.txt:755
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine2.FIND('-')) = True -> IF (Location."Require Receive" OR Location."Require Put-away") = True -> IF (Location."Bin Mandatory") = True
    - ShowError := TRUE (source line 743)
  - Incoming path 2: IF (TransLine2.FIND('-')) = False -> IF (Location."Require Receive" OR Location."Require Put-away") = True -> IF (Location."Bin Mandatory") = True
    - ShowError := TRUE (source line 743)
  - Incoming path 3: IF (TransLine2.FIND('-')) = True -> IF (Location."Require Receive" OR Location."Require Put-away") = True -> IF (Location."Bin Mandatory") = False -> IF (WhseValidateSourceLine.WhseLinesExist(                    DATABASE::"Transfer Line",               …) = True
    - ShowError := TRUE (source line 753)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.CopyCommentLines

IF condition: InvtCommentLine.FIND('-')
- Source: Codeunit5705.txt:565
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.GenerateItemJnl

IF condition: lRec_Location.Ownership
- Source: Codeunit5705.txt:1144
- Table field references:
  - lRec_Location -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_Location.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_Location."Auto Post Item Journal"
- Source: Codeunit5705.txt:1149
- Table field references:
  - lRec_Location -> Table 14 (Location).Auto Post Item Journal [Field 50053, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_Location.Ownership) = True
    - Unresolved incoming values: lRec_Location."Auto Post Item Journal"
  - Incoming path 2: IF (lRec_Location.Ownership) = False
    - Unresolved incoming values: lRec_Location."Auto Post Item Journal"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (lVar_Condition1) AND (lVar_Condition2)
- Source: Codeunit5705.txt:1152
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_Location.Ownership) = True -> IF (lRec_Location."Auto Post Item Journal") = True
    - lVar_Condition1 := TRUE (source line 1145)
    - lVar_Condition2 := TRUE (source line 1150)
  - Incoming path 2: IF (lRec_Location.Ownership) = False -> IF (lRec_Location."Auto Post Item Journal") = True
    - lVar_Condition2 := TRUE (source line 1150)
    - Unresolved incoming values: lVar_Condition1
  - Incoming path 3: IF (lRec_Location.Ownership) = True -> IF (lRec_Location."Auto Post Item Journal") = False
    - lVar_Condition1 := TRUE (source line 1145)
    - Unresolved incoming values: lVar_Condition2
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.GetDocNo

IF condition: ItemJnlBatch.FIND('-')
- Source: Codeunit5705.txt:1038
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlBatch."No. Series" <> ''
- Source: Codeunit5705.txt:1040
- Table field references:
  - ItemJnlBatch -> Table 233 (Item Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlBatch.FIND('-')) = True
    - Unresolved incoming values: ItemJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine.FIND('+')
- Source: Codeunit5705.txt:1047
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlBatch.FIND('-')) = True -> IF (ItemJnlBatch."No. Series" <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Order No." <> TransRcptHeader."Transfer Order No."
- Source: Codeunit5705.txt:1049
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Order No. [Field 91, Code20]
  - TransRcptHeader -> Table 5746 (Transfer Receipt Header).Transfer Order No. [Field 25, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlBatch.FIND('-')) = True -> IF (ItemJnlBatch."No. Series" <> '') = True -> IF (ItemJnlLine.FIND('+')) = True
    - Unresolved incoming values: ItemJnlLine."Order No.", TransRcptHeader."Transfer Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Increment-by No." <= 1
- Source: Codeunit5705.txt:1051
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Increment-by No. [Field 7, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlBatch.FIND('-')) = True -> IF (ItemJnlBatch."No. Series" <> '') = True -> IF (ItemJnlLine.FIND('+')) = True -> IF (ItemJnlLine."Order No." <> TransRcptHeader."Transfer Order No.") = True
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.GetIntegerPos

IF condition: No <> ''
- Source: Codeunit5705.txt:1090
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsDigit
- Source: Codeunit5705.txt:1094
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True
    - Unresolved incoming values: IsDigit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndPos = 0
- Source: Codeunit5705.txt:1095
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True -> IF (IsDigit) = True
    - Unresolved incoming values: EndPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.GetLocation

IF condition: LocationCode = ''
- Source: Codeunit5705.txt:786
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Codeunit5705.txt:789
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.GetNewLineNo

IF condition: ItemJrnlLine.FINDLAST
- Source: Codeunit5705.txt:1019
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJrnlLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.InsertItemJnlLine

IF condition: ItemJnlLine."P2B Document No." <> ''
- Source: Codeunit5705.txt:1193
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).P2B Document No. [Field 50001, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ItemJnlLine."P2B Document No." := TransRcptHeader2."P2B Document No." (source line 1190)
      - Upstream TransRcptHeader2."P2B Document No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")
- Source: Codeunit5705.txt:1195
- Table field references:
  - Rec_Loc -> Table 14 (Location).Use in P2B [Field 50055, Boolean]
  - Rec_Loc -> Table 14 (Location).Use as Loan [Field 50000, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."P2B Document No." <> '') = True
    - Unresolved incoming values: Rec_Loc."Use in P2B", Rec_Loc."Use as Loan"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransHeader."In-Transit Code" <> ''
- Source: Codeunit5705.txt:1239
- Table field references:
  - TransHeader -> Table 5740 (Transfer Header).In-Transit Code [Field 27, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."P2B Document No." <> '') = True -> IF ((Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")) = True
    - Unresolved incoming values: TransHeader."In-Transit Code"
  - Incoming path 2: IF (ItemJnlLine."P2B Document No." <> '') = True -> IF ((Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")) = False
    - Unresolved incoming values: TransHeader."In-Transit Code"
  - Incoming path 3: IF (ItemJnlLine."P2B Document No." <> '') = False
    - Unresolved incoming values: TransHeader."In-Transit Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewLocation.Code <> TransHeader."In-Transit Code"
- Source: Codeunit5705.txt:1240
- Table field references:
  - NewLocation -> Table 14 (Location).Code [Field 1, Code10]
  - TransHeader -> Table 5740 (Transfer Header).In-Transit Code [Field 27, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."P2B Document No." <> '') = True -> IF ((Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")) = True -> IF (TransHeader."In-Transit Code" <> '') = True
    - Unresolved incoming values: NewLocation.Code, TransHeader."In-Transit Code"
  - Incoming path 2: IF (ItemJnlLine."P2B Document No." <> '') = True -> IF ((Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")) = False -> IF (TransHeader."In-Transit Code" <> '') = True
    - Unresolved incoming values: NewLocation.Code, TransHeader."In-Transit Code"
  - Incoming path 3: IF (ItemJnlLine."P2B Document No." <> '') = False -> IF (TransHeader."In-Transit Code" <> '') = True
    - Unresolved incoming values: NewLocation.Code, TransHeader."In-Transit Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')
- Source: Codeunit5705.txt:1255
- Table field references:
  - TransLine3 -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
  - tItem -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."P2B Document No." <> '') = True -> IF ((Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")) = True -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True
    - Unresolved incoming values: TransLine3."Item No.", tItem."Item Tracking Code"
  - Incoming path 2: IF (ItemJnlLine."P2B Document No." <> '') = True -> IF ((Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")) = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True
    - Unresolved incoming values: TransLine3."Item No.", tItem."Item Tracking Code"
  - Incoming path 3: IF (ItemJnlLine."P2B Document No." <> '') = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True
    - Unresolved incoming values: TransLine3."Item No.", tItem."Item Tracking Code"
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine3."Quantity Shipped" > 0
- Source: Codeunit5705.txt:1263
- Table field references:
  - TransLine3 -> Table 5741 (Transfer Line).Quantity Shipped [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."P2B Document No." <> '') = True -> IF ((Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")) = True -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True
    - Unresolved incoming values: TransLine3."Quantity Shipped"
  - Incoming path 2: IF (ItemJnlLine."P2B Document No." <> '') = True -> IF ((Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")) = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True
    - Unresolved incoming values: TransLine3."Quantity Shipped"
  - Incoming path 3: IF (ItemJnlLine."P2B Document No." <> '') = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True
    - Unresolved incoming values: TransLine3."Quantity Shipped"
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tRE.FIND('-')
- Source: Codeunit5705.txt:1267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine."P2B Document No." <> '') = True -> IF ((Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")) = True -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True -> IF (TransLine3."Quantity Shipped" > 0) = True
  - Incoming path 2: IF (ItemJnlLine."P2B Document No." <> '') = True -> IF ((Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")) = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True -> IF (TransLine3."Quantity Shipped" > 0) = True
  - Incoming path 3: IF (ItemJnlLine."P2B Document No." <> '') = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True -> IF (TransLine3."Quantity Shipped" > 0) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tReservEntry.FIND('+')
- Source: Codeunit5705.txt:1271
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")) = True -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True -> IF (TransLine3."Quantity Shipped" > 0) = True -> IF (tRE.FIND('-')) = True
  - Incoming path 2: IF ((Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan")) = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True -> IF (TransLine3."Quantity Shipped" > 0) = True -> IF (tRE.FIND('-')) = True
  - Incoming path 3: IF (ItemJnlLine."P2B Document No." <> '') = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True -> IF (TransLine3."Quantity Shipped" > 0) = True -> IF (tRE.FIND('-')) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.InsertRcptEntryRelation

IF condition: ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation)
- Source: Codeunit5705.txt:716
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemEntryRelation
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemEntryRelation.FIND('-')
- Source: Codeunit5705.txt:717
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.PostItemJnlLine

IF condition: Rec_Loc.GET(TransRcptHeader2."Transfer-to Code") AND Rec_Loc.Ownership
- Source: Codeunit5705.txt:468
- Table field references:
  - TransRcptHeader2 -> Table 5746 (Transfer Receipt Header).Transfer-to Code [Field 11, Code10]
  - Rec_Loc -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransRcptHeader2."Transfer-to Code", Rec_Loc.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransRcptLine2.Owner <> '')
- Source: Codeunit5705.txt:469
- Table field references:
  - TransRcptLine2 -> Table 5747 (Transfer Receipt Line).Owner [Field 50035, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Loc.GET(TransRcptHeader2."Transfer-to Code") AND Rec_Loc.Ownership) = True
    - Unresolved incoming values: TransRcptLine2.Owner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransHeader."In-Transit Code" <> ''
- Source: Codeunit5705.txt:516
- Table field references:
  - TransHeader -> Table 5740 (Transfer Header).In-Transit Code [Field 27, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Loc.GET(TransRcptHeader2."Transfer-to Code") AND Rec_Loc.Ownership) = True -> IF ((TransRcptLine2.Owner <> '')) = True
    - Unresolved incoming values: TransHeader."In-Transit Code"
  - Incoming path 2: IF (Rec_Loc.GET(TransRcptHeader2."Transfer-to Code") AND Rec_Loc.Ownership) = True -> IF ((TransRcptLine2.Owner <> '')) = False
    - Unresolved incoming values: TransHeader."In-Transit Code"
  - Incoming path 3: IF (Rec_Loc.GET(TransRcptHeader2."Transfer-to Code") AND Rec_Loc.Ownership) = False
    - Unresolved incoming values: TransHeader."In-Transit Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewLocation.Code <> TransHeader."In-Transit Code"
- Source: Codeunit5705.txt:517
- Table field references:
  - NewLocation -> Table 14 (Location).Code [Field 1, Code10]
  - TransHeader -> Table 5740 (Transfer Header).In-Transit Code [Field 27, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Loc.GET(TransRcptHeader2."Transfer-to Code") AND Rec_Loc.Ownership) = True -> IF ((TransRcptLine2.Owner <> '')) = True -> IF (TransHeader."In-Transit Code" <> '') = True
    - Unresolved incoming values: NewLocation.Code, TransHeader."In-Transit Code"
  - Incoming path 2: IF (Rec_Loc.GET(TransRcptHeader2."Transfer-to Code") AND Rec_Loc.Ownership) = True -> IF ((TransRcptLine2.Owner <> '')) = False -> IF (TransHeader."In-Transit Code" <> '') = True
    - Unresolved incoming values: NewLocation.Code, TransHeader."In-Transit Code"
  - Incoming path 3: IF (Rec_Loc.GET(TransRcptHeader2."Transfer-to Code") AND Rec_Loc.Ownership) = False -> IF (TransHeader."In-Transit Code" <> '') = True
    - Unresolved incoming values: NewLocation.Code, TransHeader."In-Transit Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.PostItemJnlLineNegative

IF condition: lRec_ItemJnl."P2B Document No." <> ''
- Source: Codeunit5705.txt:857
- Table field references:
  - lRec_ItemJnl -> Table 83 (Item Journal Line).P2B Document No. [Field 50001, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - lRec_ItemJnl."P2B Document No." := TransRcptHeader2."P2B Document No." (source line 855)
      - Upstream TransRcptHeader2."P2B Document No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan")
- Source: Codeunit5705.txt:859
- Table field references:
  - lRec_Loc -> Table 14 (Location).Use in P2B [Field 50055, Boolean]
  - lRec_Loc -> Table 14 (Location).Use as Loan [Field 50000, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_ItemJnl."P2B Document No." <> '') = True
    - Unresolved incoming values: lRec_Loc."Use in P2B", lRec_Loc."Use as Loan"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransHeader."In-Transit Code" <> ''
- Source: Codeunit5705.txt:895
- Table field references:
  - TransHeader -> Table 5740 (Transfer Header).In-Transit Code [Field 27, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_ItemJnl."P2B Document No." <> '') = True -> IF ((lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan")) = True
    - Unresolved incoming values: TransHeader."In-Transit Code"
  - Incoming path 2: IF (lRec_ItemJnl."P2B Document No." <> '') = True -> IF ((lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan")) = False
    - Unresolved incoming values: TransHeader."In-Transit Code"
  - Incoming path 3: IF (lRec_ItemJnl."P2B Document No." <> '') = False
    - Unresolved incoming values: TransHeader."In-Transit Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewLocation.Code <> TransHeader."In-Transit Code"
- Source: Codeunit5705.txt:896
- Table field references:
  - NewLocation -> Table 14 (Location).Code [Field 1, Code10]
  - TransHeader -> Table 5740 (Transfer Header).In-Transit Code [Field 27, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_ItemJnl."P2B Document No." <> '') = True -> IF ((lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan")) = True -> IF (TransHeader."In-Transit Code" <> '') = True
    - Unresolved incoming values: NewLocation.Code, TransHeader."In-Transit Code"
  - Incoming path 2: IF (lRec_ItemJnl."P2B Document No." <> '') = True -> IF ((lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan")) = False -> IF (TransHeader."In-Transit Code" <> '') = True
    - Unresolved incoming values: NewLocation.Code, TransHeader."In-Transit Code"
  - Incoming path 3: IF (lRec_ItemJnl."P2B Document No." <> '') = False -> IF (TransHeader."In-Transit Code" <> '') = True
    - Unresolved incoming values: NewLocation.Code, TransHeader."In-Transit Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')
- Source: Codeunit5705.txt:905
- Table field references:
  - TransLine3 -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
  - tItem -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_ItemJnl."P2B Document No." <> '') = True -> IF ((lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan")) = True -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True
    - Unresolved incoming values: TransLine3."Item No.", tItem."Item Tracking Code"
  - Incoming path 2: IF (lRec_ItemJnl."P2B Document No." <> '') = True -> IF ((lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan")) = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True
    - Unresolved incoming values: TransLine3."Item No.", tItem."Item Tracking Code"
  - Incoming path 3: IF (lRec_ItemJnl."P2B Document No." <> '') = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True
    - Unresolved incoming values: TransLine3."Item No.", tItem."Item Tracking Code"
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgerEntry.FINDSET
- Source: Codeunit5705.txt:929
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_ItemJnl."P2B Document No." <> '') = True -> IF ((lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan")) = True -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True
    - Unresolved incoming values: ItemLedgerEntry.FINDSET
  - Incoming path 2: IF (lRec_ItemJnl."P2B Document No." <> '') = True -> IF ((lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan")) = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True
    - Unresolved incoming values: ItemLedgerEntry.FINDSET
  - Incoming path 3: IF (lRec_ItemJnl."P2B Document No." <> '') = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True
    - Unresolved incoming values: ItemLedgerEntry.FINDSET
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tReservEntry.FIND('+')
- Source: Codeunit5705.txt:934
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_ItemJnl."P2B Document No." <> '') = True -> IF ((lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan")) = True -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True -> IF (ItemLedgerEntry.FINDSET) = True
  - Incoming path 2: IF (lRec_ItemJnl."P2B Document No." <> '') = True -> IF ((lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan")) = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True -> IF (ItemLedgerEntry.FINDSET) = True
  - Incoming path 3: IF (lRec_ItemJnl."P2B Document No." <> '') = False -> IF (TransHeader."In-Transit Code" <> '') = True -> IF (NewLocation.Code <> TransHeader."In-Transit Code") = True -> IF (tItem.GET(TransLine3."Item No.") AND (tItem."Item Tracking Code" <> '')) = True -> IF (ItemLedgerEntry.FINDSET) = True
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.PostWhseJnlLine

IF condition: Location."Bin Mandatory"
- Source: Codeunit5705.txt:805
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WMSMgmt.CreateWhseJnlLine(ItemJnlLine,1,WhseJnlLine,TRUE)
- Source: Codeunit5705.txt:806
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: ItemJnlLine, WhseJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine2.FIND('-')
- Source: Codeunit5705.txt:809
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (WMSMgmt.CreateWhseJnlLine(ItemJnlLine,1,WhseJnlLine,TRUE)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.ReplaceNoText

IF condition: StartPos > 1
- Source: Codeunit5705.txt:1114
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndPos < STRLEN(DocNo)
- Source: Codeunit5705.txt:1116
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True
    - Unresolved incoming values: EndPos, DocNo
  - Incoming path 2: IF (StartPos > 1) = False
    - Unresolved incoming values: EndPos, DocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FixedLength > OldLength
- Source: Codeunit5705.txt:1120
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(DocNo)) = True
    - OldLength := EndPos - StartPos + 1 (source line 1119)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(DocNo)) = True
    - OldLength := EndPos - StartPos + 1 (source line 1119)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(DocNo)) = False
    - OldLength := EndPos - StartPos + 1 (source line 1119)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldLength > NewLength
- Source: Codeunit5705.txt:1122
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(DocNo)) = True -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 1121)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 1118)
      - Upstream NewNo has no tracked assignment on this path
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(DocNo)) = True -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 1121)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 1118)
      - Upstream NewNo has no tracked assignment on this path
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(DocNo)) = False -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 1121)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 1118)
      - Upstream NewNo has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo)  > 20
- Source: Codeunit5705.txt:1124
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(DocNo)) = True -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 1123)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(DocNo)) = True -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 1123)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(DocNo)) = False -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 1123)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.SaveTempWhseSplitSpec

IF condition: ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification)
- Source: Codeunit5705.txt:771
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempHandlingSpecification
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.FIND('-')
- Source: Codeunit5705.txt:772
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5705.WriteDownDerivedLines

IF condition: TransLine4.FIND('-')
- Source: Codeunit5705.txt:638
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDerivedSpecification.FINDFIRST
- Source: Codeunit5705.txt:659
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine4.FIND('-')) = True
    - Unresolved incoming values: TempDerivedSpecification.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine4."Qty. to Receive (Base)" <= BaseQtyToReceive
- Source: Codeunit5705.txt:667
- Table field references:
  - TransLine4 -> Table 5741 (Transfer Line).Qty. to Receive (Base) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine4.FIND('-')) = True -> IF (TempDerivedSpecification.FINDFIRST) = True
    - TransLine4."Qty. to Receive (Base)" := TempDerivedSpecification."Qty. to Handle (Base)" (source line 660)
      - Upstream TempDerivedSpecification."Qty. to Handle (Base)" has no tracked assignment on this path
    - Unresolved incoming values: BaseQtyToReceive
  - Incoming path 2: IF (TransLine4.FIND('-')) = True -> IF (TempDerivedSpecification.FINDFIRST) = False
    - TransLine4."Qty. to Receive (Base)" := 0 (source line 663)
    - Unresolved incoming values: BaseQtyToReceive
  - Incoming path 3: IF (TransLine4.FIND('-')) = False
    - Unresolved incoming values: TransLine4."Qty. to Receive (Base)", BaseQtyToReceive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine4."Quantity (Base)" = 0
- Source: Codeunit5705.txt:684
- Table field references:
  - TransLine4 -> Table 5741 (Transfer Line).Quantity (Base) [Field 16, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine4.FIND('-')) = True -> IF (TempDerivedSpecification.FINDFIRST) = True -> IF (TransLine4."Qty. to Receive (Base)" <= BaseQtyToReceive) = True
    - Unresolved incoming values: TransLine4."Quantity (Base)"
  - Incoming path 2: IF (TransLine4.FIND('-')) = True -> IF (TempDerivedSpecification.FINDFIRST) = False -> IF (TransLine4."Qty. to Receive (Base)" <= BaseQtyToReceive) = True
    - Unresolved incoming values: TransLine4."Quantity (Base)"
  - Incoming path 3: IF (TransLine4.FIND('-')) = False -> IF (TransLine4."Qty. to Receive (Base)" <= BaseQtyToReceive) = True
    - Unresolved incoming values: TransLine4."Quantity (Base)"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BaseQtyToReceive <> 0
- Source: Codeunit5705.txt:704
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine4.FIND('-')) = True -> IF (TempDerivedSpecification.FINDFIRST) = True -> IF (TransLine4."Qty. to Receive (Base)" <= BaseQtyToReceive) = True -> IF (TransLine4."Quantity (Base)" = 0) = True
    - Unresolved incoming values: BaseQtyToReceive
  - Incoming path 2: IF (TransLine4.FIND('-')) = True -> IF (TempDerivedSpecification.FINDFIRST) = False -> IF (TransLine4."Qty. to Receive (Base)" <= BaseQtyToReceive) = True -> IF (TransLine4."Quantity (Base)" = 0) = True
    - Unresolved incoming values: BaseQtyToReceive
  - Incoming path 3: IF (TransLine4.FIND('-')) = False -> IF (TransLine4."Qty. to Receive (Base)" <= BaseQtyToReceive) = True -> IF (TransLine4."Quantity (Base)" = 0) = True
    - Unresolved incoming values: BaseQtyToReceive
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CollectItemEntryRelation

IF condition: TempItemEntryRelation.FINDSET
- Source: Codeunit22.txt:3583
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CollectTrackingSpecification

IF condition: TempTrackingSpecification.FINDSET
- Source: Codeunit22.txt:3546
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.RunWithCheck

IF condition: NOT PostItemJnlLine
- Source: Codeunit22.txt:137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostItemJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimIDComb

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:264
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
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

### Codeunit 410.UpdateAll

IF condition: DirectlyFromPosting
- Source: Codeunit410.txt:98
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DirectlyFromPosting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView2.ISEMPTY
- Source: Codeunit410.txt:101
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.ISEMPTY
  - Incoming path 2: IF (DirectlyFromPosting) = False
    - Unresolved incoming values: AnalysisView2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DirectlyFromPosting
- Source: Codeunit410.txt:106
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = True
    - Unresolved incoming values: DirectlyFromPosting
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (AnalysisView2.ISEMPTY) = True
    - Unresolved incoming values: DirectlyFromPosting
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = False
    - Unresolved incoming values: DirectlyFromPosting
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView2.FINDSET
- Source: Codeunit410.txt:110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.FINDSET
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (AnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.FINDSET
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (AnalysisView2.ISEMPTY) = False -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: AnalysisView2.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50107.BlockStocktakeTransferHeader

IF condition: NOT TransferHeader.FINDFIRST
- Source: Codeunit50107.txt:134
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransferHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransferHeader."No." <> '')
- Source: Codeunit50107.txt:136
- Table field references:
  - TransferHeader -> Table 5740 (Transfer Header).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True
    - Unresolved incoming values: TransferHeader."No."
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False
    - Unresolved incoming values: TransferHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TransferLine.FINDFIRST
- Source: Codeunit50107.txt:140
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False -> IF ((TransferHeader."No." <> '')) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake.FINDFIRST
- Source: Codeunit50107.txt:147
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 3: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = False
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaksi"::ALL]
- Source: Codeunit50107.txt:153
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Jenis Transaksi [Field 7, Option]
- Option member: Jenis Transaksi::OUT - resolved; allowed values: IN, OUT, ALL
- Option member: Jenis Transaksi::ALL - resolved; allowed values: IN, OUT, ALL
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Jenis Transaksi"
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Jenis Transaksi"
  - Incoming path 3: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = False -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Jenis Transaksi"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TransferLine.FINDFIRST
- Source: Codeunit50107.txt:159
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - Incoming path 3: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = False -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transaksi"::ALL]
- Source: Codeunit50107.txt:160
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Jenis Transaksi [Field 7, Option]
- Option member: Jenis Transaksi::IN - resolved; allowed values: IN, OUT, ALL
- Option member: Jenis Transaksi::ALL - resolved; allowed values: IN, OUT, ALL
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Jenis Transaksi"
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Jenis Transaksi"
  - Incoming path 3: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = False -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Jenis Transaksi"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))
- Source: Codeunit50107.txt:166
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 2: IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 3: IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = False -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')
- Source: Codeunit50107.txt:168
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
- Option member: Block Type::Item Category - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 2: IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 3: IF (NOT TransferLine.FINDFIRST) = False -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')
- Source: Codeunit50107.txt:170
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
- Option member: Block Type::Product Group - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 2: IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 3: IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')
- Source: Codeunit50107.txt:172
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Option member: Block Type::Item - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 2: IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 3: IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferLine.FINDFIRST
- Source: Codeunit50107.txt:174
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - Incoming path 2: IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - Incoming path 3: IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.CreatePostedRcptHeader

IF condition: NOT WhseRcptHeader."Create Posted Header"
- Source: Codeunit5760.txt:485
- Table field references:
  - WhseRcptHeader -> Table 7316 (Warehouse Receipt Header).Create Posted Header [Field 50, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRcptHeader."Create Posted Header"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Require Put-away"
- Source: Codeunit5760.txt:497
- Table field references:
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseRcptHeader."Create Posted Header") = True
    - Unresolved incoming values: Location."Require Put-away"
  - Incoming path 2: IF (NOT WhseRcptHeader."Create Posted Header") = False
    - Unresolved incoming values: Location."Require Put-away"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseComment.FIND('-')
- Source: Codeunit5760.txt:505
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseRcptHeader."Create Posted Header") = True -> IF (NOT Location."Require Put-away") = True
  - Incoming path 2: IF (NOT WhseRcptHeader."Create Posted Header") = False -> IF (NOT Location."Require Put-away") = True
  - Incoming path 3: IF (NOT WhseRcptHeader."Create Posted Header") = True -> IF (NOT Location."Require Put-away") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.CreatePostedRcptLine

CASE condition: WhseRcptLine."Source Document"
- Source: Codeunit5760.txt:524
- Table field references:
  - WhseRcptLine -> Table 7317 (Warehouse Receipt Line).Source Document [Field 9, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Require Put-away"
- Source: Codeunit5760.txt:538
- Table field references:
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseRcptLine."Source Document" IN (WhseRcptLine."Source Document"::"Purchase Order")
    - Unresolved incoming values: Location."Require Put-away"
  - Incoming path 2: CASE WhseRcptLine."Source Document" IN (WhseRcptLine."Source Document"::"Sales Order")
    - Unresolved incoming values: Location."Require Put-away"
  - Incoming path 3: CASE WhseRcptLine."Source Document" IN (WhseRcptLine."Source Document"::"Purchase Return Order")
    - Unresolved incoming values: Location."Require Put-away"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.PostUpdateWhseDocuments

IF condition: "Qty. Outstanding" = "Qty. to Receive"
- Source: Codeunit5760.txt:437
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptHeader."Create Posted Header"
- Source: Codeunit5760.txt:451
- Table field references:
  - WhseRcptHeader -> Table 7316 (Warehouse Receipt Header).Create Posted Header [Field 50, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = "Qty. to Receive") = True
    - Unresolved incoming values: WhseRcptHeader."Create Posted Header"
  - Incoming path 2: IF ("Qty. Outstanding" = "Qty. to Receive") = False
    - Unresolved incoming values: WhseRcptHeader."Create Posted Header"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptLine2.FINDFIRST
- Source: Codeunit5760.txt:458
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = "Qty. to Receive") = True -> IF (WhseRcptHeader."Create Posted Header") = True
    - Unresolved incoming values: WhseRcptLine2.FINDFIRST
  - Incoming path 2: IF ("Qty. Outstanding" = "Qty. to Receive") = False -> IF (WhseRcptHeader."Create Posted Header") = True
    - Unresolved incoming values: WhseRcptLine2.FINDFIRST
  - Incoming path 3: IF ("Qty. Outstanding" = "Qty. to Receive") = True -> IF (WhseRcptHeader."Create Posted Header") = False
    - Unresolved incoming values: WhseRcptLine2.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Put-away"
- Source: Codeunit5760.txt:467
- Table field references:
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = "Qty. to Receive") = True -> IF (WhseRcptHeader."Create Posted Header") = True -> IF (WhseRcptLine2.FINDFIRST) = True
    - Unresolved incoming values: Location."Require Put-away"
  - Incoming path 2: IF ("Qty. Outstanding" = "Qty. to Receive") = False -> IF (WhseRcptHeader."Create Posted Header") = True -> IF (WhseRcptLine2.FINDFIRST) = True
    - Unresolved incoming values: Location."Require Put-away"
  - Incoming path 3: IF ("Qty. Outstanding" = "Qty. to Receive") = True -> IF (WhseRcptHeader."Create Posted Header") = False -> IF (WhseRcptLine2.FINDFIRST) = True
    - Unresolved incoming values: Location."Require Put-away"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsePutawayRequest.INSERT
- Source: Codeunit5760.txt:473
- Table field references:
  - WhsePutawayRequest.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = "Qty. to Receive") = True -> IF (WhseRcptHeader."Create Posted Header") = True -> IF (WhseRcptLine2.FINDFIRST) = True -> IF (Location."Require Put-away") = True
    - Unresolved incoming values: WhsePutawayRequest.INSERT
  - Incoming path 2: IF ("Qty. Outstanding" = "Qty. to Receive") = False -> IF (WhseRcptHeader."Create Posted Header") = True -> IF (WhseRcptLine2.FINDFIRST) = True -> IF (Location."Require Put-away") = True
    - Unresolved incoming values: WhsePutawayRequest.INSERT
  - Incoming path 3: IF ("Qty. Outstanding" = "Qty. to Receive") = True -> IF (WhseRcptHeader."Create Posted Header") = False -> IF (WhseRcptLine2.FINDFIRST) = True -> IF (Location."Require Put-away") = True
    - Unresolved incoming values: WhsePutawayRequest.INSERT
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.SetItemEntryRelation

IF condition: ItemEntryRelation.FIND('-')
- Source: Codeunit5760.txt:796
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5773.Release

IF condition: Location.RequireReceive("Transfer-to Code") OR            Location.RequirePutaway("Transfer-to Code")
- Source: Codeunit5773.txt:33
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFromTransferOrder
- Source: Codeunit5773.txt:49
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.RequireReceive("Transfer-to Code") OR            Location.RequirePutaway("Transfer-to Code…) = True
    - Unresolved incoming values: CalledFromTransferOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRqst.MODIFY
- Source: Codeunit5773.txt:50
- Table field references:
  - WhseRqst.MODIFY: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.RequireReceive("Transfer-to Code") OR            Location.RequirePutaway("Transfer-to Code…) = True -> IF (CalledFromTransferOrder) = True
    - Unresolved incoming values: WhseRqst.MODIFY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseRqst.INSERT
- Source: Codeunit5773.txt:52
- Table field references:
  - WhseRqst.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.RequireReceive("Transfer-to Code") OR            Location.RequirePutaway("Transfer-to Code…) = True -> IF (CalledFromTransferOrder) = False
    - Unresolved incoming values: WhseRqst.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireShipment("Transfer-from Code") OR            Location.RequirePicking("Transfer-from Code")
- Source: Codeunit5773.txt:55
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location.RequireReceive("Transfer-to Code") OR            Location.RequirePutaway("Transfer-to Code…) = True -> IF (CalledFromTransferOrder) = True -> IF (WhseRqst.MODIFY) = True
  - Incoming path 2: IF (Location.RequireReceive("Transfer-to Code") OR            Location.RequirePutaway("Transfer-to Code…) = True -> IF (CalledFromTransferOrder) = True -> IF (WhseRqst.MODIFY) = False
  - Incoming path 3: IF (Location.RequireReceive("Transfer-to Code") OR            Location.RequirePutaway("Transfer-to Code…) = True -> IF (CalledFromTransferOrder) = False -> IF (NOT WhseRqst.INSERT) = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseRqst.INSERT
- Source: Codeunit5773.txt:72
- Table field references:
  - WhseRqst.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location.RequireReceive("Transfer-to Code") OR            Location.RequirePutaway("Transfer-to Code…) = True -> IF (CalledFromTransferOrder) = True -> IF (WhseRqst.MODIFY) = True -> IF (Location.RequireShipment("Transfer-from Code") OR            Location.RequirePicking("Transfer-from…) = True
    - Unresolved incoming values: WhseRqst.INSERT
  - Incoming path 2: IF (Location.RequireReceive("Transfer-to Code") OR            Location.RequirePutaway("Transfer-to Code…) = True -> IF (CalledFromTransferOrder) = True -> IF (WhseRqst.MODIFY) = False -> IF (Location.RequireShipment("Transfer-from Code") OR            Location.RequirePicking("Transfer-from…) = True
    - Unresolved incoming values: WhseRqst.INSERT
  - Incoming path 3: IF (Location.RequireReceive("Transfer-to Code") OR            Location.RequirePutaway("Transfer-to Code…) = True -> IF (CalledFromTransferOrder) = False -> IF (NOT WhseRqst.INSERT) = True -> IF (Location.RequireShipment("Transfer-from Code") OR            Location.RequirePicking("Transfer-from…) = True
    - Unresolved incoming values: WhseRqst.INSERT
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.WhseLinesExist

IF condition: ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR          ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR          ((SourceType = DATABASE::"Sales Line") A…
- Source: Codeunit5777.txt:390
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseRcptLine.ISEMPTY
- Source: Codeunit5777.txt:402
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True
    - Unresolved incoming values: WhseRcptLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR          ((SourceType = DATABASE::"Sales Line") A…
- Source: Codeunit5777.txt:408
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = True
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
  - Incoming path 2: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = False
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
  - Incoming path 3: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = False
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShptLine.ISEMPTY
- Source: Codeunit5777.txt:421
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = True -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True
    - Unresolved incoming values: WhseShptLine.ISEMPTY
  - Incoming path 2: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True
    - Unresolved incoming values: WhseShptLine.ISEMPTY
  - Incoming path 3: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True
    - Unresolved incoming values: WhseShptLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseActivLine.ISEMPTY
- Source: Codeunit5777.txt:434
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = True -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True -> IF (NOT WhseShptLine.ISEMPTY) = True
    - Unresolved incoming values: WhseActivLine.ISEMPTY
  - Incoming path 2: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True -> IF (NOT WhseShptLine.ISEMPTY) = True
    - Unresolved incoming values: WhseActivLine.ISEMPTY
  - Incoming path 3: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True -> IF (NOT WhseShptLine.ISEMPTY) = True
    - Unresolved incoming values: WhseActivLine.ISEMPTY
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateAverageCost

IF condition: CalledFromAdjustment
- Source: Codeunit5804.txt:224
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageQty <> 0
- Source: Codeunit5804.txt:228
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True
    - AverageQty := AverageQty + CalculateQuantity(Item) (source line 226)
      - Depends on AverageQty assigned AverageQty + CalculateQuantity(Item) at line 226
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (CalledFromAdjustment) = False
    - AverageQty := AverageQty + CalculateQuantity(Item) (source line 226)
      - Depends on AverageQty assigned AverageQty + CalculateQuantity(Item) at line 226
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageCost < 0
- Source: Codeunit5804.txt:230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True
    - AverageCost := (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty (source line 229)
      - Depends on AverageCost assigned (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty at line 229
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True
    - AverageCost := (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty (source line 229)
      - Depends on AverageCost assigned (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty at line 229
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)
- Source: Codeunit5804.txt:235
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 233)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 233
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 233)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 233
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = False
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 233)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 233
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageQty <= 0
- Source: Codeunit5804.txt:241
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True -> IF ((GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)) = True
    - Unresolved incoming values: AverageQty
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True -> IF ((GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)) = True
    - Unresolved incoming values: AverageQty
  - Incoming path 3: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = False -> IF ((GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)) = True
    - Unresolved incoming values: AverageQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.MakeMultiLevelAdjmt

IF condition: AssemblyToAdjustExists(TempInventoryAdjmtEntryOrder)
- Source: Codeunit5895.txt:94
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempInventoryAdjmtEntryOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WIPToAdjustExist(TempInventoryAdjmtEntryOrder)
- Source: Codeunit5895.txt:96
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AssemblyToAdjustExists(TempInventoryAdjmtEntryOrder)) = True
    - Unresolved incoming values: TempInventoryAdjmtEntryOrder
  - Incoming path 2: IF (AssemblyToAdjustExists(TempInventoryAdjmtEntryOrder)) = False
    - Unresolved incoming values: TempInventoryAdjmtEntryOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SplitWhseJnlLine

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: Codeunit6500.txt:1096
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 1095)
    - WhseLNRequired := FALSE (source line 1095)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TempWhseJnlLine."Source Type"
- Source: Codeunit6500.txt:1108
- Table field references:
  - TempWhseJnlLine -> Table 7311 (Warehouse Journal Line).Source Type [Field 20, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6500.txt:1132
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L…
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0)
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched
    - Unresolved incoming values: FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: Codeunit6500.txt:1138
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS("Quantity (Base)") <> 1
- Source: Codeunit6500.txt:1139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransfer
- Source: Codeunit6500.txt:1142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True
    - Unresolved incoming values: ToTransfer
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "New Expiration Date" <> 0D
- Source: Codeunit6500.txt:1145
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine.Quantity > 0
- Source: Codeunit6500.txt:1159
- Table field references:
  - TempWhseJnlLine -> Table 7311 (Warehouse Journal Line).Quantity [Field 10, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True -> IF ("New Expiration Date" <> 0D) = True
    - Unresolved incoming values: TempWhseJnlLine.Quantity
  - Incoming path 2: CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True -> IF ("New Expiration Date" <> 0D) = True
    - Unresolved incoming values: TempWhseJnlLine.Quantity
  - Incoming path 3: CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True -> IF ("New Expiration Date" <> 0D) = True
    - Unresolved incoming values: TempWhseJnlLine.Quantity
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SplitFactor < 1
- Source: Codeunit6500.txt:1167
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 1166)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - Incoming path 2: CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 1166)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 1166)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SumUpItemTracking

IF condition: SumPerLotSN
- Source: Codeunit6500.txt:367
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SumPerLotSN
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET
- Source: Codeunit6500.txt:370
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - Incoming path 2: IF (SumPerLotSN) = False
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SumPerLotSN
- Source: Codeunit6500.txt:375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: SumPerLotSN
  - Incoming path 2: IF (SumPerLotSN) = False -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: SumPerLotSN
  - Incoming path 3: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = False
    - Unresolved incoming values: SumPerLotSN
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."New Serial No." <> ''
- Source: Codeunit6500.txt:378
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).New Serial No. [Field 80, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True
    - Unresolved incoming values: ReservEntry."New Serial No."
  - Incoming path 2: IF (SumPerLotSN) = False -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True
    - Unresolved incoming values: ReservEntry."New Serial No."
  - Incoming path 3: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = False -> IF (SumPerLotSN) = True
    - Unresolved incoming values: ReservEntry."New Serial No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."New Lot No." <> ''
- Source: Codeunit6500.txt:380
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).New Lot No. [Field 81, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True
    - Unresolved incoming values: ReservEntry."New Lot No."
  - Incoming path 2: IF (SumPerLotSN) = False -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True
    - Unresolved incoming values: ReservEntry."New Lot No."
  - Incoming path 3: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = False -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True
    - Unresolved incoming values: ReservEntry."New Lot No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.FINDFIRST
- Source: Codeunit6500.txt:383
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True
    - Unresolved incoming values: TempHandlingSpecification.FINDFIRST
  - Incoming path 2: IF (SumPerLotSN) = False -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True
    - Unresolved incoming values: TempHandlingSpecification.FINDFIRST
  - Incoming path 3: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = False -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True
    - Unresolved incoming values: TempHandlingSpecification.FINDFIRST
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" > ReservEntry."Reservation Status"::Tracking
- Source: Codeunit6500.txt:394
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Tracking - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (SumPerLotSN) = False -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 3: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = False -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" > ReservEntry."Reservation Status"::Tracking
- Source: Codeunit6500.txt:409
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Tracking - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (SumPerLotSN) = False -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 3: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = False -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntriesExist
- Source: Codeunit6500.txt:415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = False -> IF (ReservEntry."Reservation Status" > ReservEntry."Reservation Status"::Tracking) = True
    - Unresolved incoming values: EntriesExist
  - Incoming path 2: IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = False -> IF (ReservEntry."Reservation Status" > ReservEntry."Reservation Status"::Tracking) = True
    - Unresolved incoming values: EntriesExist
  - Incoming path 3: IF (ReservEntry.FINDSET) = False -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = False -> IF (ReservEntry."Reservation Status" > ReservEntry."Reservation Status"::Tracking) = True
    - Unresolved incoming values: EntriesExist
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.UpdateAll

IF condition: DirectlyFromPosting
- Source: Codeunit7150.txt:94
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DirectlyFromPosting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAnalysisView2.ISEMPTY
- Source: Codeunit7150.txt:97
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.ISEMPTY
  - Incoming path 2: IF (DirectlyFromPosting) = False
    - Unresolved incoming values: ItemAnalysisView2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DirectlyFromPosting
- Source: Codeunit7150.txt:102
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (ItemAnalysisView2.ISEMPTY) = True
    - Unresolved incoming values: DirectlyFromPosting
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (ItemAnalysisView2.ISEMPTY) = True
    - Unresolved incoming values: DirectlyFromPosting
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (ItemAnalysisView2.ISEMPTY) = False
    - Unresolved incoming values: DirectlyFromPosting
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAnalysisView2.FINDSET
- Source: Codeunit7150.txt:106
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DirectlyFromPosting) = True -> IF (ItemAnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.FINDSET
  - Incoming path 2: IF (DirectlyFromPosting) = False -> IF (ItemAnalysisView2.ISEMPTY) = True -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.FINDSET
  - Incoming path 3: IF (DirectlyFromPosting) = True -> IF (ItemAnalysisView2.ISEMPTY) = False -> IF (DirectlyFromPosting) = True
    - Unresolved incoming values: ItemAnalysisView2.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckWhseJnlLine

IF condition: SourceJnl = SourceJnl::WhseJnl
- Source: Codeunit7302.txt:357
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.GET(Item."Item Tracking Code")
- Source: Codeunit7302.txt:360
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN Specific Tracking" AND              ("From Bin Code" <> Location."Adjustment Bin Code") AND              (((Location."Adjustment Bin Code" …
- Source: Codeunit7302.txt:361
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", Location."Adjustment Bin Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot Specific Tracking" AND              ("From Bin Code" <> Location."Adjustment Bin Code") AND              (((Location."Adjustment Bin Code" <>…
- Source: Codeunit7302.txt:374
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", Location."Adjustment Bin Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", Location."Adjustment Bin Code"
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", Location."Adjustment Bin Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]
- Source: Codeunit7302.txt:388
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceJnl = SourceJnl::" "
- Source: Codeunit7302.txt:389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick" AND ("To Zone Code" = '')
- Source: Codeunit7302.txt:390
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "To Bin Code" = ''
- Source: Codeunit7302.txt:396
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Movement) OR ToTransfer
- Source: Codeunit7302.txt:403
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:404
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]
- Source: Codeunit7302.txt:408
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - Incoming path 2: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - Incoming path 3: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceJnl = SourceJnl::" "
- Source: Codeunit7302.txt:409
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 2: IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 3: IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick" AND ("From Zone Code" = '')
- Source: Codeunit7302.txt:410
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "From Bin Code" = ''
- Source: Codeunit7302.txt:416
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer
- Source: Codeunit7302.txt:423
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:424
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceJnl
- Source: Codeunit7302.txt:430
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:433
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl)
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:443
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(                      "Location Code","To Bin Code",                      "Item No.","Variant Code","Unit of Measure Code")
- Source: Codeunit7302.txt:447
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Reference Document" = "Reference Document"::"Posted Rcpt.") OR                      ("Reference Document" = "Reference Document"::"Posted Rtrn. Rcpt.") OR                      ("Reference Document" = "Reference Document"::"Posted T. Rece…
- Source: Codeunit7302.txt:451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True -> IF (BinContent.GET(                      "Location Code","To Bin Code",                      "Item No."…) = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True -> IF (BinContent.GET(                      "Location Code","To Bin Code",                      "Item No."…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:468
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl)
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:477
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(                      "Location Code","To Bin Code",                      "Item No.","Variant Code","Unit of Measure Code")
- Source: Codeunit7302.txt:480
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True -> IF (("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = False -> IF (("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:494
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl)
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: Codeunit7302.txt:499
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True
    - WhseSNRequired := FALSE (source line 498)
    - WhseLNRequired := FALSE (source line 498)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:506
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 3: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAbsBase <> "Qty. (Absolute, Base)"
- Source: Codeunit7302.txt:515
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - Incoming path 2: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - Incoming path 3: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CreateWhseJnlLine

IF condition: ToTransfer
- Source: Codeunit7302.txt:57
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"::"Assembly Output"]) AND             (Quantity > 0)) OR            (("Entry Type" IN              ["Entry Type"::Sale,"Entry Type"::"Negati…
- Source: Codeunit7302.txt:69
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True
    - Unresolved incoming values: Quantity, ToTransfer
  - Incoming path 2: IF (ToTransfer) = False
    - Unresolved incoming values: Quantity, ToTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: Codeunit7302.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:81
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]
- Source: Codeunit7302.txt:82
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransfer
- Source: Codeunit7302.txt:87
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: ToTransfer
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"::"Assembly Output"]) AND               (Quantity < 0)) OR              (("Entry Type" IN                ["Entry Type"::Sale,"Entry Type":…
- Source: Codeunit7302.txt:94
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False
    - Unresolved incoming values: Quantity, ToTransfer
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False
    - Unresolved incoming values: Quantity, ToTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: Codeunit7302.txt:102
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:106
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]
- Source: Codeunit7302.txt:107
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:113
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Phys. Inventory" AND (Quantity = 0) AND ("Invoiced Quantity" = 0)
- Source: Codeunit7302.txt:119
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:121
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False -> IF ("Phys. Inventory" AND (Quantity = 0) AND ("Invoiced Quantity" = 0)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False -> IF ("Phys. Inventory" AND (Quantity = 0) AND ("Invoiced Quantity" = 0)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:128
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 43 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')
- Source: Codeunit7302.txt:140
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: Codeunit7302.txt:147
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')) = False
  - Incoming path 2: IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')) = False
  - Incoming path 3: IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')) = False
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." = ''
- Source: Codeunit7302.txt:158
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:163
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Job No." = '') = True -> CASE 
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> IF ("Job No." = '') = True -> CASE 
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: CASE  -> IF ("Job No." = '') = True -> CASE 
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.SetTransferLine

IF condition: PostingType = PostingType::Shipment
- Source: Codeunit7302.txt:1420
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000836.TransferTransferToItemJnlLine

IF condition: NOT FindReservEntry(TransLine,OldReservEntry,Direction)
- Source: Codeunit99000836.txt:325
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine, OldReservEntry, Direction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Direction
- Source: Codeunit99000836.txt:330
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferQty = 0
- Source: Codeunit99000836.txt:346
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FindReservEntry(TransLine,OldReservEntry,Direction)) = True -> CASE Direction IN (Direction::Outbound)
    - Unresolved incoming values: TransferQty
  - Incoming path 2: IF (NOT FindReservEntry(TransLine,OldReservEntry,Direction)) = True -> CASE Direction IN (Direction::Inbound)
    - Unresolved incoming values: TransferQty
  - Incoming path 3: IF (NOT FindReservEntry(TransLine,OldReservEntry,Direction)) = True -> CASE Direction unmatched
    - Unresolved incoming values: TransferQty
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEngineMgt.InitRecordSet(OldReservEntry)
- Source: Codeunit99000836.txt:348
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FindReservEntry(TransLine,OldReservEntry,Direction)) = True -> CASE Direction IN (Direction::Outbound) -> IF (TransferQty = 0) = True
    - Unresolved incoming values: OldReservEntry
  - Incoming path 2: IF (NOT FindReservEntry(TransLine,OldReservEntry,Direction)) = True -> CASE Direction IN (Direction::Inbound) -> IF (TransferQty = 0) = True
    - Unresolved incoming values: OldReservEntry
  - Incoming path 3: IF (NOT FindReservEntry(TransLine,OldReservEntry,Direction)) = True -> CASE Direction unmatched -> IF (TransferQty = 0) = True
    - Unresolved incoming values: OldReservEntry
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000836.UpdateItemTrackingAfterPosting

IF condition: Direction = Direction::Outbound
- Source: Codeunit99000836.txt:562
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Direction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Direction = Direction::Outbound
- Source: Codeunit99000836.txt:567
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Direction = Direction::Outbound) = True
    - Unresolved incoming values: Direction
  - Incoming path 2: IF (Direction = Direction::Outbound) = False
    - Unresolved incoming values: Direction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.DeleteReservEntries

IF condition: ((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Order Type" = ForReqLine."Ref. Order Type"::Transfer))
- Source: Codeunit99000845.txt:1856
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ForReqLine -> Table 246 (Requisition Line).Ref. Order Type [Field 99000905, Option]
- Option member: Ref. Order Type::Transfer - resolved; allowed values: [, Purchase, Prod. Order, Transfer, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Ref. Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteAll
- Source: Codeunit99000845.txt:1865
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False
    - Unresolved incoming values: DeleteAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR            (CalcReservEntry."Source Type" = DATABASE::"Planning Component")
- Source: Codeunit99000845.txt:1866
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ForReqLine -> Table 246 (Requisition Line).Planning Line Origin [Field 99000915, Option]
- Option member: Planning Line Origin:: - unverified; allowed values: [, Action Message, Planning, Order Planning]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Planning Line Origin"
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Planning Line Origin"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)
- Source: Codeunit99000845.txt:1871
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True
    - Unresolved incoming values: CalcReservEntry2, CalcReservEntry4
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True
    - Unresolved incoming values: CalcReservEntry2, CalcReservEntry4
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry4.FINDFIRST
- Source: Codeunit99000845.txt:1872
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True
    - Unresolved incoming values: CalcReservEntry4.FINDFIRST
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True
    - Unresolved incoming values: CalcReservEntry4.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcReservEntry4.ISEMPTY
- Source: Codeunit99000845.txt:1875
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcReservEntry4.ISEMPTY
- Source: Codeunit99000845.txt:1881
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 3: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = False
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" = DATABASE::"Planning Component"
- Source: Codeunit99000845.txt:1885
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = False -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.GetLocationSetup

IF condition: NOT GET(LocationCode)
- Source: Table14.txt:519
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5741.UpdateWithWarehouseShipReceive

IF condition: Location.RequireShipment("Transfer-from Code")
- Source: Table5741.txt:942
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireReceive("Transfer-to Code")
- Source: Table5741.txt:947
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location.RequireShipment("Transfer-from Code")) = True
  - Incoming path 2: IF (Location.RequireShipment("Transfer-from Code")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.Code

IF condition: "Document Date" = 0D
- Source: Codeunit22.txt:160
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntryNo = 0
- Source: Codeunit22.txt:163
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True
    - Unresolved incoming values: ItemLedgEntryNo
  - Incoming path 2: IF ("Document Date" = 0D) = False
    - Unresolved incoming values: ItemLedgEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalItemLedgEntry.FINDLAST
- Source: Codeunit22.txt:165
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry.FINDLAST
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)
- Source: Codeunit22.txt:179
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True
  - Incoming path 3: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])
- Source: Codeunit22.txt:187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True
  - Incoming path 3: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Transfer Receipt"
- Source: Codeunit22.txt:189
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True
  - Incoming path 3: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntryNo = 0
- Source: Codeunit22.txt:199
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True
    - Unresolved incoming values: ValueEntryNo
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True
    - Unresolved incoming values: ValueEntryNo
  - Incoming path 3: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True
    - Unresolved incoming values: ValueEntryNo
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalValueEntry.FINDLAST
- Source: Codeunit22.txt:201
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True
    - Unresolved incoming values: GlobalValueEntry.FINDLAST
  - Incoming path 2: IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True
    - Unresolved incoming values: GlobalValueEntry.FINDLAST
  - Incoming path 3: IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True
    - Unresolved incoming values: GlobalValueEntry.FINDLAST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromAdjustment
- Source: Codeunit22.txt:205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True -> IF (GlobalValueEntry.FINDLAST) = True
    - Unresolved incoming values: CalledFromAdjustment
  - Incoming path 2: IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True -> IF (GlobalValueEntry.FINDLAST) = True
    - Unresolved incoming values: CalledFromAdjustment
  - Incoming path 3: IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True -> IF (GlobalValueEntry.FINDLAST) = True
    - Unresolved incoming values: CalledFromAdjustment
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND            NOT DisableItemTracking AND NOT Adjustment AND            NOT Subcontracting AND NOT IsAssembly…
- Source: Codeunit22.txt:208
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: SNRequired, LotRequired, DisableItemTracking, Adjustment, Subcontracting, IsAssemblyResourceConsumpLine
  - Incoming path 2: CASE 
    - Unresolved incoming values: SNRequired, LotRequired, DisableItemTracking, Adjustment, Subcontracting, IsAssemblyResourceConsumpLine
  - Incoming path 3: CASE 
    - Unresolved incoming values: SNRequired, LotRequired, DisableItemTracking, Adjustment, Subcontracting, IsAssemblyResourceConsumpLine
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Correction
- Source: Codeunit22.txt:215
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE 
    - Unresolved incoming values: Correction
  - Incoming path 2: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE 
    - Unresolved incoming values: Correction
  - Incoming path 3: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE 
    - Unresolved incoming values: Correction
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembly Consumption","Entry Type"::"Assembly Output"]) AND            NOT ("Value Entry Type" = "Value Entry Type"::Revaluation) AND            NO…
- Source: Codeunit22.txt:218
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE 
    - Unresolved incoming values: OnlyStopTime
  - Incoming path 2: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE 
    - Unresolved incoming values: OnlyStopTime
  - Incoming path 3: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE 
    - Unresolved incoming values: OnlyStopTime
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: Codeunit22.txt:223
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsAssemblyOutputLine
- Source: Codeunit22.txt:230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE 
    - Unresolved incoming values: IsAssemblyOutputLine
  - Incoming path 2: IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE 
    - Unresolved incoming values: IsAssemblyOutputLine
  - Incoming path 3: IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE 
    - Unresolved incoming values: IsAssemblyOutputLine
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: Codeunit22.txt:236
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE 
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 2: CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE 
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 3: CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE 
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Unit of Measure" = 0
- Source: Codeunit22.txt:241
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE 
  - Incoming path 2: CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE 
  - Incoming path 3: CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Cap. Unit of Measure" = 0
- Source: Codeunit22.txt:243
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE  -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE  -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Subcontracting AND            (("Entry Type" = "Entry Type"::Output) OR             IsAssemblyResourceConsumpLine)
- Source: Codeunit22.txt:254
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting, IsAssemblyResourceConsumpLine
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting, IsAssemblyResourceConsumpLine
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting, IsAssemblyResourceConsumpLine
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit22.txt:276
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Subcontracting
- Source: Codeunit22.txt:293
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT Subcontracting AND            (("Entry Type" = "Entry Type"::Output) OR             IsAssemblyR…) = True -> CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - Incoming path 2: CASE  -> CASE  -> IF (NOT Subcontracting AND            (("Entry Type" = "Entry Type"::Output) OR             IsAssemblyR…) = True -> CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CorrectOutputValuationDate

IF condition: NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."Entry Type"::Output])
- Source: Codeunit22.txt:4595
- Table field references:
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Output - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgerEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")
- Source: Codeunit22.txt:4598
- Table field references:
  - ProductionOrder -> Table 5405 (Production Order).Status [Field 1, Option]
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Order No. [Field 91, Code20]
- Option member: Status::Released - resolved; allowed values: Simulated, Planned, Firm Planned, Released, Finished
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True
    - Unresolved incoming values: ProductionOrder.Status, ItemLedgerEntry."Order No."
  - Incoming path 2: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = False
    - Unresolved incoming values: ProductionOrder.Status, ItemLedgerEntry."Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")
- Source: Codeunit22.txt:4601
- Table field references:
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Order No. [Field 91, Code20]
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = True
    - Unresolved incoming values: ItemLedgerEntry."Order No.", ItemLedgerEntry."Item No."
  - Incoming path 2: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = False -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = True
    - Unresolved incoming values: ItemLedgerEntry."Order No.", ItemLedgerEntry."Item No."
  - Incoming path 3: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = False
    - Unresolved incoming values: ItemLedgerEntry."Order No.", ItemLedgerEntry."Item No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry.FINDSET
- Source: Codeunit22.txt:4610
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = True -> IF (NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 2: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = False -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = True -> IF (NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 3: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = False -> IF (NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.RedoApplications

IF condition: TouchedItemLedgerEntries.FIND('-')
- Source: Codeunit22.txt:4364
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TouchedItemLedgEntry."Remaining Quantity" <> 0
- Source: Codeunit22.txt:4374
- Table field references:
  - TouchedItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TouchedItemLedgerEntries.FIND('-')) = True
    - Unresolved incoming values: TouchedItemLedgEntry."Remaining Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnyTouchedEntries
- Source: Codeunit22.txt:4379
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TouchedItemLedgerEntries.FIND('-')) = True -> IF (TouchedItemLedgEntry."Remaining Quantity" <> 0) = True
    - Unresolved incoming values: AnyTouchedEntries
  - Incoming path 2: IF (TouchedItemLedgerEntries.FIND('-')) = True -> IF (TouchedItemLedgEntry."Remaining Quantity" <> 0) = False
    - Unresolved incoming values: AnyTouchedEntries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.SetupSplitJnlLine

IF condition: Item.GET(ItemJnlLine2."Item No.")
- Source: Codeunit22.txt:3391
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Item No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine2."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromAdjustment
- Source: Codeunit22.txt:3392
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Specific
- Source: Codeunit22.txt:3404
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Specific - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False
    - Unresolved incoming values: Item."Costing Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationHandling
- Source: Codeunit22.txt:3411
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type", PostponeReservationHandling
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type", PostponeReservationHandling
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type", PostponeReservationHandling
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)
- Source: Codeunit22.txt:3418
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Quantity (Base) [Field 5413, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True
    - Unresolved incoming values: ItemJnlLine2."Quantity (Base)", ItemJnlLine2, TempTrackingSpecification
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True
    - Unresolved incoming values: ItemJnlLine2."Quantity (Base)", ItemJnlLine2, TempTrackingSpecification
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True
    - Unresolved incoming values: ItemJnlLine2."Quantity (Base)", ItemJnlLine2, TempTrackingSpecification
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DisableItemTracking
- Source: Codeunit22.txt:3422
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True
    - Unresolved incoming values: DisableItemTracking
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True
    - Unresolved incoming values: DisableItemTracking
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True
    - Unresolved incoming values: DisableItemTracking
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrackingSpecification.ISEMPTY
- Source: Codeunit22.txt:3423
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.ISEMPTY
- Source: Codeunit22.txt:3426
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT(ItemTrackingCode."Warranty Date Formula") <> ''
- Source: Codeunit22.txt:3433
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Warranty Date Formula [Field 3, DateFormula]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingCode."Warranty Date Formula"
  - Incoming path 2: IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingCode."Warranty Date Formula"
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingCode."Warranty Date Formula"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT(Item."Expiration Calculation") <> ''
- Source: Codeunit22.txt:3435
- Table field references:
  - Item -> Table 27 (Item).Expiration Calculation [Field 6502, DateFormula]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True
    - Unresolved incoming values: Item."Expiration Calculation"
  - Incoming path 2: IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True
    - Unresolved incoming values: Item."Expiration Calculation"
  - Incoming path 3: IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True
    - Unresolved incoming values: Item."Expiration Calculation"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * ItemJnlLine2.Quantity < 0
- Source: Codeunit22.txt:3438
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True
    - Unresolved incoming values: SignFactor, ItemJnlLine2.Quantity
  - Incoming path 2: IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True
    - Unresolved incoming values: SignFactor, ItemJnlLine2.Quantity
  - Incoming path 3: IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True
    - Unresolved incoming values: SignFactor, ItemJnlLine2.Quantity
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking"
- Source: Codeunit22.txt:3439
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True -> IF (SignFactor * ItemJnlLine2.Quantity < 0) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 2: IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True -> IF (SignFactor * ItemJnlLine2.Quantity < 0) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 3: IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True -> IF (SignFactor * ItemJnlLine2.Quantity < 0) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit22.txt:3447
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Invoice
  - Incoming path 2: CASE 
    - Unresolved incoming values: Invoice
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Invoice
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification."Warranty Date" = 0D
- Source: Codeunit22.txt:3464
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Warranty Date [Field 40, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Invoice) = True -> CASE 
    - Unresolved incoming values: TempTrackingSpecification."Warranty Date"
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempTrackingSpecification."Warranty Date"
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempTrackingSpecification."Warranty Date"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.SplitJnlLine

IF condition: (ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))
- Source: Codeunit22.txt:3485
- Table field references:
  - ItemJnlLine2.Quantity (Base) Serial No.: unresolved (field_not_found)
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Lot No. [Field 6501, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine2."Quantity (Base)", ItemJnlLine2."Serial No.", ItemJnlLine2."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLine2."Entry Type"::"Negative Adjmt.",              ItemJnlLine2."Entry Type"::Consumption,              ItemJnlLine2."Entry Type"::"Assembly C…
- Source: Codeunit22.txt:3488
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Sale - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Negative Adjmt. - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Assembly Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type", PostponeReservationHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FINDFIRST
- Source: Codeunit22.txt:3502
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDFIRST
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False
    - Unresolved incoming values: TempTrackingSpecification.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostItemJnlLine
- Source: Codeunit22.txt:3519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True
    - Unresolved incoming values: PostItemJnlLine
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = True
    - Unresolved incoming values: PostItemJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '')
- Source: Codeunit22.txt:3523
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Item Charge No. [Field 5801, Code20]
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Job No. [Field 1000, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ItemJnlLine2."Item Charge No.", ItemJnlLine2."Job No."
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ItemJnlLine2."Item Charge No.", ItemJnlLine2."Job No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemJnlLine2.Correction
- Source: Codeunit22.txt:3524
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Correction [Field 5817, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = False -> IF ((ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '')) = True
    - Unresolved incoming values: ItemJnlLine2.Correction
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = False -> IF ((ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '')) = True
    - Unresolved incoming values: ItemJnlLine2.Correction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSplitItemJnlLine.FINDFIRST
- Source: Codeunit22.txt:3528
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = True
    - Unresolved incoming values: TempSplitItemJnlLine.FINDFIRST
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = True
    - Unresolved incoming values: TempSplitItemJnlLine.FINDFIRST
  - Incoming path 3: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = False
    - Unresolved incoming values: TempSplitItemJnlLine.FINDFIRST
  - 8 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Phys. Inventory"
- Source: Codeunit22.txt:3535
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Phys. Inventory [Field 56, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = True -> IF (TempSplitItemJnlLine.FINDFIRST) = True
    - Unresolved incoming values: ItemJnlLine."Phys. Inventory"
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = True -> IF (TempSplitItemJnlLine.FINDFIRST) = True
    - Unresolved incoming values: ItemJnlLine."Phys. Inventory"
  - Incoming path 3: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = False -> IF (TempSplitItemJnlLine.FINDFIRST) = True
    - Unresolved incoming values: ItemJnlLine."Phys. Inventory"
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetNextNo3

IF condition: SeriesDate = 0D
- Source: Codeunit396.txt:241
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: Codeunit396.txt:244
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:245
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FINDFIRST
- Source: Codeunit396.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:250
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.ISEMPTY
- Source: Codeunit396.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")
- Source: Codeunit396.txt:264
- Table field references:
  - NoSeries -> Table 308 (No. Series).Date Order [Field 5, Boolean]
  - NoSeriesLine -> Table 309 (No. Series Line).Last Date Used [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Last No. Used" = ''
- Source: Codeunit396.txt:272
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 2: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 3: IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')
- Source: Codeunit396.txt:273
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Starting No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Increment-by No." <= 1
- Source: Codeunit396.txt:278
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Increment-by No. [Field 7, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")
- Source: Codeunit396.txt:282
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND          (NoSeriesCode <> WarningNoSeriesCode) AND          (TryNoSeriesCode = …
- Source: Codeunit396.txt:291
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Warning No. [Field 6, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - 63 additional incoming paths omitted.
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

### Codeunit 410.InitLastEntryNo

IF condition: LastEntryNoIsInitialized
- Source: Codeunit410.txt:75
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastEntryNoIsInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: Codeunit410.txt:81
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastEntryNoIsInitialized) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (LastEntryNoIsInitialized) = False
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: Codeunit410.txt:87
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastEntryNoIsInitialized) = True -> IF (FINDLAST) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (LastEntryNoIsInitialized) = False -> IF (FINDLAST) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 3: IF (LastEntryNoIsInitialized) = True -> IF (FINDLAST) = False
    - Unresolved incoming values: FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 410.UpdateOne

CASE condition: TRUE
- Source: Codeunit410.txt:132
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit410.txt:141
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP'))
    - ShowProgressWindow := ShowWindow (source line 140)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP'))
    - ShowProgressWindow := ShowWindow (source line 140)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP'))
    - ShowProgressWindow := ShowWindow (source line 140)
      - Upstream ShowWindow has no tracked assignment on this path
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account"
- Source: Codeunit410.txt:144
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Source [Field 3, Option]
- Option member: Account Source::G/L Account - resolved; allowed values: G/L Account, Cash Flow Accoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: AnalysisView."Account Source"
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: AnalysisView."Account Source"
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: AnalysisView."Account Source"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Which IN [Which::"Ledger Entries",Which::Both]
- Source: Codeunit410.txt:145
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True
    - Unresolved incoming values: Which
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True
    - Unresolved incoming values: Which
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True
    - Unresolved incoming values: Which
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastGLEntryNo > AnalysisView."Last Entry No."
- Source: Codeunit410.txt:146
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Last Entry No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastGLEntryNo, AnalysisView."Last Entry No."
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastGLEntryNo, AnalysisView."Last Entry No."
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastGLEntryNo, AnalysisView."Last Entry No."
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit410.txt:147
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 140)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 140)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 140)
      - Upstream ShowWindow has no tracked assignment on this path
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit410.txt:157
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = False
    - ShowProgressWindow := ShowWindow (source line 140)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = False
    - ShowProgressWindow := ShowWindow (source line 140)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = False
    - ShowProgressWindow := ShowWindow (source line 140)
      - Upstream ShowWindow has no tracked assignment on this path
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets"
- Source: Codeunit410.txt:163
- Table field references:
  - NewAnalysisView -> Table 363 (Analysis View).Include Budgets [Field 17, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ((AnalysisView."Dimension 1 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which, NewAnalysisView."Include Budgets"
  - Incoming path 2: CASE TRUE IN ((AnalysisView."Dimension 2 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which, NewAnalysisView."Include Budgets"
  - Incoming path 3: CASE TRUE IN ((AnalysisView."Dimension 3 Code" = 'SUBGROUP')) -> IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which, NewAnalysisView."Include Budgets"
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastBudgetEntryNo > AnalysisView."Last Budget Entry No."
- Source: Codeunit410.txt:166
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Last Budget Entry No. [Field 5, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastBudgetEntryNo, AnalysisView."Last Budget Entry No."
  - Incoming path 2: IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastBudgetEntryNo, AnalysisView."Last Budget Entry No."
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastBudgetEntryNo, AnalysisView."Last Budget Entry No."
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit410.txt:167
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True -> IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True -> IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (AnalysisView."Account Source" = AnalysisView."Account Source"::"G/L Account") = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastGLEntryNo > AnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          NewAnalysisView."Include Budgets") = True -> IF (LastBudgetEntryNo > AnalysisView."Last Budget Entry No.") = True
    - Unresolved incoming values: ShowProgressWindow
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Updated
- Source: Codeunit410.txt:177
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Updated := TRUE (source line 173)
  - Incoming path 2: CASE  -> CASE 
    - Updated := TRUE (source line 173)
  - Incoming path 3: CASE  -> CASE 
    - Updated := TRUE (source line 173)
  - 72 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit410.txt:182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (Updated) = True -> CASE 
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: CASE  -> CASE  -> IF (Updated) = True -> CASE 
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: CASE  -> CASE  -> IF (Updated) = True -> CASE 
    - Unresolved incoming values: ShowProgressWindow
  - 72 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.Code

IF condition: FIND('-')
- Source: Codeunit5760.txt:64
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRqst."Document Status" <> WhseRqst."Document Status"::Released
- Source: Codeunit5760.txt:69
- Table field references:
  - WhseRqst -> Table 5765 (Warehouse Request).Document Status [Field 5, Option]
- Option member: Document Status::Released - resolved; allowed values: Open, Released
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: WhseRqst."Document Status"
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: WhseRqst."Document Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_Loc.Ownership
- Source: Codeunit5760.txt:73
- Table field references:
  - Rec_Loc -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True
    - Unresolved incoming values: Rec_Loc.Ownership
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True
    - Unresolved incoming values: Rec_Loc.Ownership
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = False
    - Unresolved incoming values: Rec_Loc.Ownership
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptHeader."Receiving No." = ''
- Source: Codeunit5760.txt:88
- Table field references:
  - WhseRcptHeader -> Table 7316 (Warehouse Receipt Header).Receiving No. [Field 51, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True -> IF (Rec_Loc.Ownership) = True
    - Unresolved incoming values: WhseRcptHeader."Receiving No."
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True -> IF (Rec_Loc.Ownership) = True
    - Unresolved incoming values: WhseRcptHeader."Receiving No."
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = False -> IF (Rec_Loc.Ownership) = True
    - Unresolved incoming values: WhseRcptHeader."Receiving No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: Codeunit5760.txt:113
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True -> IF (Rec_Loc.Ownership) = True -> IF (WhseRcptHeader."Receiving No." = '') = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True -> IF (Rec_Loc.Ownership) = True -> IF (WhseRcptHeader."Receiving No." = '') = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = False -> IF (Rec_Loc.Ownership) = True -> IF (WhseRcptHeader."Receiving No." = '') = True
    - Unresolved incoming values: FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PutAwayRequired AND NOT Location."Use Put-away Worksheet"
- Source: Codeunit5760.txt:121
- Table field references:
  - Location -> Table 14 (Location).Use Put-away Worksheet [Field 7306, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True -> IF (Rec_Loc.Ownership) = True -> IF (WhseRcptHeader."Receiving No." = '') = True -> IF (FINDLAST) = True
    - PutAwayRequired := Location.RequirePutaway("Location Code") (source line 120)
    - Unresolved incoming values: Location."Use Put-away Worksheet"
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True -> IF (Rec_Loc.Ownership) = True -> IF (WhseRcptHeader."Receiving No." = '') = True -> IF (FINDLAST) = True
    - PutAwayRequired := Location.RequirePutaway("Location Code") (source line 120)
    - Unresolved incoming values: Location."Use Put-away Worksheet"
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = False -> IF (Rec_Loc.Ownership) = True -> IF (WhseRcptHeader."Receiving No." = '') = True -> IF (FINDLAST) = True
    - PutAwayRequired := Location.RequirePutaway("Location Code") (source line 120)
    - Unresolved incoming values: Location."Use Put-away Worksheet"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.GetLocation

IF condition: LocationCode <> Location.Code
- Source: Codeunit5760.txt:776
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode, Location.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location.GET(LocationCode)
- Source: Codeunit5760.txt:777
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode <> Location.Code) = True
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.PostUpdatePenerimaan

IF condition: PenerimaanBrgApply.FIND('-')
- Source: Codeunit5760.txt:819
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PenerimaanBrgLine.FIND('-')
- Source: Codeunit5760.txt:824
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PenerimaanBrgApply.FIND('-')) = True
  - Incoming path 2: IF (PenerimaanBrgApply.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.PostWhseJnlLine

IF condition: Location."Bin Mandatory"
- Source: Codeunit5760.txt:574
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine2.FIND('-')
- Source: Codeunit5760.txt:587
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.UpdateWhseRcptLineBuf

IF condition: NOT WhseRcptLineBuf.FIND
- Source: Codeunit5760.txt:558
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRcptLineBuf.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5773.CheckUnitOfMeasureCode

IF condition: TransLine.FINDFIRST
- Source: Codeunit5773.txt:113
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5775.GetSourceDocument

CASE condition: SourceType
- Source: Codeunit5775.txt:24
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:26
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:37
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:56
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:63
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateCostAmt

IF condition: Actual
- Source: Codeunit5804.txt:276
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateCostAmtACY

IF condition: Actual
- Source: Codeunit5804.txt:291
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.ExcludeOpenOutbndCosts

IF condition: OpenItemLedgEntry.FIND('-')
- Source: Codeunit5804.txt:313
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5804.txt:316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OpenItemLedgEntry.FIND('-')) = True
  - Incoming path 2: IF (OpenItemLedgEntry.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Codeunit5804.txt:356
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.AssemblyToAdjustExists

IF condition: IsOnlineAdjmt
- Source: Codeunit5895.txt:1516
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsOnlineAdjmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.FinalizeAdjmt

IF condition: WindowIsOpen
- Source: Codeunit5895.txt:133
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WindowIsOpen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.InitializeAdjmt

IF condition: NOT IsOnlineAdjmt
- Source: Codeunit5895.txt:111
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsOnlineAdjmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.InvtToAdjustExist

IF condition: GETFILTER("No.") = ''
- Source: Codeunit5895.txt:154
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsOnlineAdjmt
- Source: Codeunit5895.txt:157
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("No.") = '') = True
    - Unresolved incoming values: IsOnlineAdjmt
  - Incoming path 2: IF (GETFILTER("No.") = '') = False
    - Unresolved incoming values: IsOnlineAdjmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.AppliedEntryToAdjustExists('')
- Source: Codeunit5895.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("No.") = '') = True -> IF (IsOnlineAdjmt) = True
  - Incoming path 2: IF (GETFILTER("No.") = '') = False -> IF (IsOnlineAdjmt) = True
  - Incoming path 3: IF (GETFILTER("No.") = '') = True -> IF (IsOnlineAdjmt) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.MakeAssemblyAdjmt

IF condition: NOT "Completely Invoiced"
- Source: Codeunit5895.txt:1542
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.MakeSingleLevelAdjmt

IF condition: TheItem.FINDLAST
- Source: Codeunit5895.txt:180
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TheItem.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.MakeWIPAdjmt

IF condition: NOT "Completely Invoiced"
- Source: Codeunit5895.txt:1437
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.UpdateJobItemCost

IF condition: NOT SkipUpdateJobItemCost
- Source: Codeunit5895.txt:2138
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkipUpdateJobItemCost
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobsSetup.FIND
- Source: Codeunit5895.txt:2139
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SkipUpdateJobItemCost) = True
    - Unresolved incoming values: JobsSetup.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobsSetup."Automatic Update Job Item Cost"
- Source: Codeunit5895.txt:2140
- Table field references:
  - JobsSetup -> Table 315 (Jobs Setup).Automatic Update Job Item Cost [Field 1001, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SkipUpdateJobItemCost) = True -> IF (JobsSetup.FIND) = True
    - Unresolved incoming values: JobsSetup."Automatic Update Job Item Cost"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5895.WIPToAdjustExist

IF condition: IsOnlineAdjmt
- Source: Codeunit5895.txt:1411
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsOnlineAdjmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CheckWhseItemTrkgSetup

IF condition: Item."No." <> ItemNo
- Source: Codeunit6500.txt:1858
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit6500.txt:1860
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.Code <> Item."Item Tracking Code"
- Source: Codeunit6500.txt:1861
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Code [Field 1, Code10]
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True
    - Unresolved incoming values: ItemTrackingCode.Code, Item."Item Tracking Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False -> IF (Item."Item Tracking Code" <> '') = True
    - Unresolved incoming values: ItemTrackingCode.Code, Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SNRequired OR LNRequired) AND ShowError
- Source: Codeunit6500.txt:1866
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 1863)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 1864)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 2: IF (Item."No." <> ItemNo) = False -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 1863)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 1864)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 3: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = False
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 1863)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 1864)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ExistingExpirationDate

IF condition: NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)
- Source: Codeunit6500.txt:2367
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Variant, LotNo, SerialNo, ItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)
- Source: Codeunit6500.txt:2375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True
    - Unresolved incoming values: TestMultiple, ItemNo, SerialNo, LotNo
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False
    - Unresolved incoming values: TestMultiple, ItemNo, SerialNo, LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgEntry.ISEMPTY
- Source: Codeunit6500.txt:2378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True -> IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False -> IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SetWhseSerialLotNo

IF condition: NoRequired
- Source: Codeunit6500.txt:3636
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.InitLastEntryNo

IF condition: LastEntryNoIsInitialized
- Source: Codeunit7150.txt:71
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastEntryNoIsInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: Codeunit7150.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastEntryNoIsInitialized) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (LastEntryNoIsInitialized) = False
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: Codeunit7150.txt:83
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastEntryNoIsInitialized) = True -> IF (FINDLAST) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (LastEntryNoIsInitialized) = False -> IF (FINDLAST) = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 3: IF (LastEntryNoIsInitialized) = True -> IF (FINDLAST) = False
    - Unresolved incoming values: FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7150.UpdateOne

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:126
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ShowProgressWindow := ShowWindow (source line 125)
      - Upstream ShowWindow has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Which IN [Which::"Ledger Entries",Which::Both]
- Source: Codeunit7150.txt:129
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which
  - Incoming path 2: IF (ShowProgressWindow) = False
    - Unresolved incoming values: Which
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastValueEntryNo > ItemAnalysisView."Last Entry No."
- Source: Codeunit7150.txt:130
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Last Entry No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastValueEntryNo, ItemAnalysisView."Last Entry No."
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True
    - Unresolved incoming values: LastValueEntryNo, ItemAnalysisView."Last Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 125)
      - Upstream ShowWindow has no tracked assignment on this path
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 125)
      - Upstream ShowWindow has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets"
- Source: Codeunit7150.txt:139
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Include Budgets [Field 17, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which, ItemAnalysisView."Include Budgets"
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True
    - Unresolved incoming values: Which, ItemAnalysisView."Include Budgets"
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = False
    - Unresolved incoming values: Which, ItemAnalysisView."Include Budgets"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No."
- Source: Codeunit7150.txt:142
- Table field references:
  - ItemAnalysisView -> Table 7152 (Item Analysis View).Last Budget Entry No. [Field 5, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastItemBudgetEntryNo, ItemAnalysisView."Last Budget Entry No."
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastItemBudgetEntryNo, ItemAnalysisView."Last Budget Entry No."
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = False -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True
    - Unresolved incoming values: LastItemBudgetEntryNo, ItemAnalysisView."Last Budget Entry No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:143
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (ShowProgressWindow) = False -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (ShowProgressWindow) = True -> IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = False -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True
    - ShowProgressWindow := ShowWindow (source line 125)
      - Upstream ShowWindow has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Updated
- Source: Codeunit7150.txt:153
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True
    - Updated := TRUE (source line 149)
  - Incoming path 2: IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True
    - Updated := TRUE (source line 149)
  - Incoming path 3: IF (Which IN [Which::"Ledger Entries",Which::Both]) = True -> IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = False -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True
    - Updated := TRUE (source line 149)
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowProgressWindow
- Source: Codeunit7150.txt:157
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True -> IF (Updated) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 2: IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = True -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True -> IF (Updated) = True
    - Unresolved incoming values: ShowProgressWindow
  - Incoming path 3: IF (LastValueEntryNo > ItemAnalysisView."Last Entry No.") = True -> IF (ShowProgressWindow) = False -> IF ((Which IN [Which::"Budget Entries",Which::Both]) AND          ItemAnalysisView."Include Budgets") = True -> IF (LastItemBudgetEntryNo > ItemAnalysisView."Last Budget Entry No.") = True -> IF (ShowProgressWindow) = True -> IF (Updated) = True
    - Unresolved incoming values: ShowProgressWindow
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CalcCubageAndWeight

IF condition: ItemNo <> ''
- Source: Codeunit7302.txt:806
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CalcReservEntryQuantity

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: Codeunit7302.txt:1684
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDFIRST
- Source: Codeunit7302.txt:1693
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: ReservEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckAdjBinCode

IF condition: NOT Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:532
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item
- Source: Codeunit7302.txt:536
- Table field references:
  - WarehouseJournalTemplate -> Table 7309 (Warehouse Journal Template).Type [Field 9, Option]
- Option member: Type::Item - resolved; allowed values: Item, Physical Inventory, Reclassification
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: WarehouseJournalTemplate.Type
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: WarehouseJournalTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: Codeunit7302.txt:540
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "From Bin Code" <> Location."Adjustment Bin Code"
- Source: Codeunit7302.txt:542
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = False -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = False -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.")
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "To Bin Code" <> Location."Adjustment Bin Code"
- Source: Codeunit7302.txt:545
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = False -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = False -> CASE "Entry Type" IN ("Entry Type"::"Negative Adjmt.")
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldCapTxt <> ''
- Source: Codeunit7302.txt:548
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.") -> IF ("From Bin Code" <> Location."Adjustment Bin Code") = True
    - FieldCapTxt := FIELDCAPTION("From Bin Code") (source line 543)
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.") -> IF ("From Bin Code" <> Location."Adjustment Bin Code") = False
    - Unresolved incoming values: FieldCapTxt
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Negative Adjmt.") -> IF ("To Bin Code" <> Location."Adjustment Bin Code") = True
    - FieldCapTxt := FIELDCAPTION("To Bin Code") (source line 546)
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckLotNo

IF condition: BinContent."Quantity (Base)" < ABS(QuantityBase)
- Source: Codeunit7302.txt:1467
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Quantity (Base) [Field 50, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent."Quantity (Base)", QuantityBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckSerialNo

IF condition: BinContent."Quantity (Base)" < ABS(QuantityBase)
- Source: Codeunit7302.txt:1455
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Quantity (Base) [Field 50, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent."Quantity (Base)", QuantityBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetBin

IF condition: (Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)
- Source: Codeunit7302.txt:1033
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:1039
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetItem

IF condition: ItemNo = Item."No."
- Source: Codeunit7302.txt:1060
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit7302.txt:1064
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo = Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (ItemNo = Item."No.") = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetLocation

IF condition: LocationCode = ''
- Source: Codeunit7302.txt:1024
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Codeunit7302.txt:1027
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetWhseJnlLineBinCode

IF condition: BinCode = ''
- Source: Codeunit7302.txt:1799
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceCode = SourceCodeSetup."Service Management"
- Source: Codeunit7302.txt:1802
- Table field references:
  - SourceCodeSetup -> Table 242 (Source Code Setup).Service Management [Field 5900, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BinCode = '') = True
    - Unresolved incoming values: SourceCode, SourceCodeSetup."Service Management"
  - Incoming path 2: IF (BinCode = '') = False
    - Unresolved incoming values: SourceCode, SourceCodeSetup."Service Management"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.TransferWhseItemTrkg

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: Codeunit7302.txt:1400
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 1398)
    - WhseLNRequired := FALSE (source line 1398)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: Codeunit7302.txt:1402
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - WhseSNRequired := FALSE (source line 1398)
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - WhseSNRequired := FALSE (source line 1398)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLNRequired
- Source: Codeunit7302.txt:1406
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseSNRequired) = True
    - WhseLNRequired := FALSE (source line 1398)
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseSNRequired) = True
    - WhseLNRequired := FALSE (source line 1398)
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseSNRequired) = False
    - WhseLNRequired := FALSE (source line 1398)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000778.DerivePlanningFilter

IF condition: FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")
- Source: Codeunit99000778.txt:868
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterPlanningComponent.GET(FromReservEntry.GETFILTER("Source ID"),FromReservEntry.GETFILTER("Source Batch Name"),                FilterPlanningComponent."Worksheet Line No.",FilterPlanningComponent."Line No.")
- Source: Codeunit99000778.txt:872
- Table field references:
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Worksheet Line No. [Field 3, Integer]
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Line No. [Field 5, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True
    - Unresolved incoming values: FilterPlanningComponent."Worksheet Line No.", FilterPlanningComponent."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FilterPlanningComponent."Ref. Order Type"
- Source: Codeunit99000778.txt:883
- Table field references:
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Ref. Order Type [Field 46, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")
- Source: Codeunit99000778.txt:894
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETFILTER("Source Batch Name"),FilterReqLine."Line No.")
- Source: Codeunit99000778.txt:896
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Line No. [Field 3, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True
    - Unresolved incoming values: FilterReqLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FilterReqLine."Action Message" > FilterReqLine."Action Message"::New
- Source: Codeunit99000778.txt:900
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Action Message [Field 99000916, Option]
- Option member: Action Message::New - resolved; allowed values: [, New, Change Qty., Reschedule, Resched. & Chg. Qty., Cancel]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True -> IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETF…) = True
    - Unresolved incoming values: FilterReqLine."Action Message"
  - Incoming path 2: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True -> IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETF…) = False
    - Unresolved incoming values: FilterReqLine."Action Message"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FilterReqLine."Ref. Order Type"
- Source: Codeunit99000778.txt:904
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Ref. Order Type [Field 99000905, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.SignFactor

CASE condition: ReservEntry."Source Type"
- Source: Codeunit99000830.txt:425
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: Codeunit99000830.txt:427
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 1
- Source: Codeunit99000830.txt:432
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Requisition Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: Codeunit99000830.txt:437
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Purchase Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Subtype" = 4) AND Inbound
- Source: Codeunit99000830.txt:442
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line")
    - Unresolved incoming values: ReservEntry."Source Subtype", Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [1,3,4,5]
- Source: Codeunit99000830.txt:445
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line") -> IF ((ReservEntry."Source Subtype" = 4) AND Inbound) = False
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 0
- Source: Codeunit99000830.txt:464
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3]
- Source: Codeunit99000830.txt:469
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Service Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.TransferReservEntry

IF condition: TransferQty = 0
- Source: Codeunit99000830.txt:268
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransferQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseQtyToHandle
- Source: Codeunit99000830.txt:279
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferQty = 0) = True
    - Unresolved incoming values: UseQtyToHandle
  - Incoming path 2: IF (TransferQty = 0) = False
    - Unresolved incoming values: UseQtyToHandle
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TransferQty) > ABS(QtyToHandleThisLine)
- Source: Codeunit99000830.txt:282
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferQty = 0) = True -> IF (UseQtyToHandle) = True
    - Unresolved incoming values: TransferQty, QtyToHandleThisLine
  - Incoming path 2: IF (TransferQty = 0) = False -> IF (UseQtyToHandle) = True
    - Unresolved incoming values: TransferQty, QtyToHandleThisLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseQtyToInvoice
- Source: Codeunit99000830.txt:284
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferQty = 0) = True -> IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = True
    - Unresolved incoming values: UseQtyToInvoice
  - Incoming path 2: IF (TransferQty = 0) = False -> IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = True
    - Unresolved incoming values: UseQtyToInvoice
  - Incoming path 3: IF (TransferQty = 0) = True -> IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = False
    - Unresolved incoming values: UseQtyToInvoice
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TransferQty) > ABS(QtyToInvoiceThisLine)
- Source: Codeunit99000830.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferQty = 0) = True -> IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = True -> IF (UseQtyToInvoice) = True
    - TransferQty := QtyToHandleThisLine (source line 283)
      - Upstream QtyToHandleThisLine has no tracked assignment on this path
    - QtyToInvoiceThisLine := OldReservEntry."Qty. to Invoice (Base)" (source line 281)
      - Upstream OldReservEntry."Qty. to Invoice (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (TransferQty = 0) = False -> IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = True -> IF (UseQtyToInvoice) = True
    - TransferQty := QtyToHandleThisLine (source line 283)
      - Upstream QtyToHandleThisLine has no tracked assignment on this path
    - QtyToInvoiceThisLine := OldReservEntry."Qty. to Invoice (Base)" (source line 281)
      - Upstream OldReservEntry."Qty. to Invoice (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (TransferQty = 0) = True -> IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = False -> IF (UseQtyToInvoice) = True
    - QtyToInvoiceThisLine := OldReservEntry."Qty. to Invoice (Base)" (source line 281)
      - Upstream OldReservEntry."Qty. to Invoice (Base)" has no tracked assignment on this path
    - Unresolved incoming values: TransferQty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToHandleThisLine = 0
- Source: Codeunit99000830.txt:291
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferQty = 0) = True -> IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = True -> IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True
    - Unresolved incoming values: QtyToHandleThisLine
  - Incoming path 2: IF (TransferQty = 0) = False -> IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = True -> IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True
    - Unresolved incoming values: QtyToHandleThisLine
  - Incoming path 3: IF (TransferQty = 0) = True -> IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = False -> IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True
    - Unresolved incoming values: QtyToHandleThisLine
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking
- Source: Codeunit99000830.txt:307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferQty = 0) = True -> IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = True -> IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True
    - Unresolved incoming values: NewType, DATABASE, NewSubtype, OverruleItemTracking
  - Incoming path 2: IF (TransferQty = 0) = False -> IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = True -> IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True
    - Unresolved incoming values: NewType, DATABASE, NewSubtype, OverruleItemTracking
  - Incoming path 3: IF (TransferQty = 0) = True -> IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = False -> IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True
    - Unresolved incoming values: NewType, DATABASE, NewSubtype, OverruleItemTracking
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InsertReservEntry."New Serial No." <> '') OR (InsertReservEntry."New Lot No." <> '')
- Source: Codeunit99000830.txt:308
- Table field references:
  - InsertReservEntry -> Table 337 (Reservation Entry).New Serial No. [Field 80, Code20]
  - InsertReservEntry -> Table 337 (Reservation Entry).New Lot No. [Field 81, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = True -> IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True -> IF ((NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking) = True
    - Unresolved incoming values: InsertReservEntry."New Serial No.", InsertReservEntry."New Lot No."
  - Incoming path 2: IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = True -> IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True -> IF ((NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking) = True
    - Unresolved incoming values: InsertReservEntry."New Serial No.", InsertReservEntry."New Lot No."
  - Incoming path 3: IF (UseQtyToHandle) = True -> IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = False -> IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True -> IF ((NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking) = True
    - Unresolved incoming values: InsertReservEntry."New Serial No.", InsertReservEntry."New Lot No."
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewReservEntry."Qty. to Handle (Base)" = 0
- Source: Codeunit99000830.txt:311
- Table field references:
  - NewReservEntry -> Table 337 (Reservation Entry).Qty. to Handle (Base) [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = True -> IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True -> IF ((NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking) = True -> IF ((InsertReservEntry."New Serial No." <> '') OR (InsertReservEntry."New Lot No." <> '')) = True
    - Unresolved incoming values: NewReservEntry."Qty. to Handle (Base)"
  - Incoming path 2: IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = True -> IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True -> IF ((NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking) = True -> IF ((InsertReservEntry."New Serial No." <> '') OR (InsertReservEntry."New Lot No." <> '')) = True
    - Unresolved incoming values: NewReservEntry."Qty. to Handle (Base)"
  - Incoming path 3: IF (ABS(TransferQty) > ABS(QtyToHandleThisLine)) = False -> IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True -> IF ((NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking) = True -> IF ((InsertReservEntry."New Serial No." <> '') OR (InsertReservEntry."New Lot No." <> '')) = True
    - Unresolved incoming values: NewReservEntry."Qty. to Handle (Base)"
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransferQty >= 0) AND (NewReservEntry.Binding = NewReservEntry.Binding::"Order-to-Order")
- Source: Codeunit99000830.txt:317
- Table field references:
  - NewReservEntry -> Table 337 (Reservation Entry).Binding [Field 32, Option]
- Option member: Binding::Order-to-Order - unverified; allowed values: [, Order-to-Order]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True -> IF ((NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking) = True -> IF ((InsertReservEntry."New Serial No." <> '') OR (InsertReservEntry."New Lot No." <> '')) = True -> IF (NewReservEntry."Qty. to Handle (Base)" = 0) = True
    - Unresolved incoming values: TransferQty, NewReservEntry.Binding
  - Incoming path 2: IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True -> IF ((NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking) = True -> IF ((InsertReservEntry."New Serial No." <> '') OR (InsertReservEntry."New Lot No." <> '')) = True -> IF (NewReservEntry."Qty. to Handle (Base)" = 0) = True
    - Unresolved incoming values: TransferQty, NewReservEntry.Binding
  - Incoming path 3: IF (UseQtyToInvoice) = True -> IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True -> IF ((NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking) = True -> IF ((InsertReservEntry."New Serial No." <> '') OR (InsertReservEntry."New Lot No." <> '')) = True -> IF (NewReservEntry."Qty. to Handle (Base)" = 0) = True
    - Unresolved incoming values: TransferQty, NewReservEntry.Binding
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseQtyToHandle
- Source: Codeunit99000830.txt:320
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True -> IF ((NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking) = True -> IF ((InsertReservEntry."New Serial No." <> '') OR (InsertReservEntry."New Lot No." <> '')) = True -> IF (NewReservEntry."Qty. to Handle (Base)" = 0) = True -> IF ((TransferQty >= 0) AND (NewReservEntry.Binding = NewReservEntry.Binding::"Order-to-Order")) = True
    - Unresolved incoming values: UseQtyToHandle
  - Incoming path 2: IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True -> IF ((NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking) = True -> IF ((InsertReservEntry."New Serial No." <> '') OR (InsertReservEntry."New Lot No." <> '')) = True -> IF (NewReservEntry."Qty. to Handle (Base)" = 0) = True -> IF ((TransferQty >= 0) AND (NewReservEntry.Binding = NewReservEntry.Binding::"Order-to-Order")) = True
    - Unresolved incoming values: UseQtyToHandle
  - Incoming path 3: IF (ABS(TransferQty) > ABS(QtyToInvoiceThisLine)) = True -> IF (QtyToHandleThisLine = 0) = True -> IF ((NewType = DATABASE::"Item Journal Line") AND (NewSubtype IN [3,5,6]) OR OverruleItemTracking) = True -> IF ((InsertReservEntry."New Serial No." <> '') OR (InsertReservEntry."New Lot No." <> '')) = True -> IF (NewReservEntry."Qty. to Handle (Base)" = 0) = True -> IF ((TransferQty >= 0) AND (NewReservEntry.Binding = NewReservEntry.Binding::"Order-to-Order")) = True
    - Unresolved incoming values: UseQtyToHandle
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertReservEntry."Item Ledger Entry No." <> 0
- Source: Codeunit99000830.txt:326
- Table field references:
  - InsertReservEntry -> Table 337 (Reservation Entry).Item Ledger Entry No. [Field 16, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: InsertReservEntry."Item Ledger Entry No."
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: InsertReservEntry."Item Ledger Entry No."
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: InsertReservEntry."Item Ledger Entry No."
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry"
- Source: Codeunit99000830.txt:331
- Table field references:
  - NewReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (InsertReservEntry."Item Ledger Entry No." <> 0) = True -> CASE 
    - Unresolved incoming values: NewReservEntry."Source Type", DATABASE
  - Incoming path 2: CASE  -> CASE  -> IF (InsertReservEntry."Item Ledger Entry No." <> 0) = True -> CASE 
    - Unresolved incoming values: NewReservEntry."Source Type", DATABASE
  - Incoming path 3: CASE  -> CASE  -> IF (InsertReservEntry."Item Ledger Entry No." <> 0) = True -> CASE 
    - Unresolved incoming values: NewReservEntry."Source Type", DATABASE
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewReservEntry."Quantity (Base)" > 0
- Source: Codeunit99000830.txt:332
- Table field references:
  - NewReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (InsertReservEntry."Item Ledger Entry No." <> 0) = True -> CASE  -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: NewReservEntry."Quantity (Base)"
  - Incoming path 2: CASE  -> CASE  -> IF (InsertReservEntry."Item Ledger Entry No." <> 0) = True -> CASE  -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: NewReservEntry."Quantity (Base)"
  - Incoming path 3: CASE  -> CASE  -> IF (InsertReservEntry."Item Ledger Entry No." <> 0) = True -> CASE  -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: NewReservEntry."Quantity (Base)"
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransferQty >= 0) <> OldReservEntry.Positive
- Source: Codeunit99000830.txt:339
- Table field references:
  - OldReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InsertReservEntry."Item Ledger Entry No." <> 0) = True -> CASE  -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: TransferQty, OldReservEntry.Positive
  - Incoming path 2: IF (InsertReservEntry."Item Ledger Entry No." <> 0) = True -> CASE  -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: TransferQty, OldReservEntry.Positive
  - Incoming path 3: IF (InsertReservEntry."Item Ledger Entry No." <> 0) = True -> CASE  -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: TransferQty, OldReservEntry.Positive
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.GET(NewReservEntry."Entry No.",NewReservEntry.Positive)
- Source: Codeunit99000830.txt:349
- Table field references:
  - NewReservEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
  - NewReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = True
    - NewReservEntry.Positive := NOT NewReservEntry.Positive (source line 347)
      - Depends on NewReservEntry.Positive assigned NOT NewReservEntry.Positive at line 347
    - Unresolved incoming values: NewReservEntry."Entry No."
  - Incoming path 2: CASE  -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = True
    - NewReservEntry.Positive := NOT NewReservEntry.Positive (source line 347)
      - Depends on NewReservEntry.Positive assigned NOT NewReservEntry.Positive at line 347
    - Unresolved incoming values: NewReservEntry."Entry No."
  - Incoming path 3: CASE  -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = True
    - NewReservEntry.Positive := NOT NewReservEntry.Positive (source line 347)
      - Depends on NewReservEntry.Positive assigned NOT NewReservEntry.Positive at line 347
    - Unresolved incoming values: NewReservEntry."Entry No."
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")
- Source: Codeunit99000830.txt:363
- Table field references:
  - OldReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False
    - Unresolved incoming values: TransferQty, OldReservEntry."Quantity (Base)"
  - Incoming path 2: CASE  -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False
    - Unresolved incoming values: TransferQty, OldReservEntry."Quantity (Base)"
  - Incoming path 3: CASE  -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False
    - Unresolved incoming values: TransferQty, OldReservEntry."Quantity (Base)"
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldReservEntry.Binding = OldReservEntry.Binding::"Order-to-Order"
- Source: Codeunit99000830.txt:364
- Table field references:
  - OldReservEntry -> Table 337 (Reservation Entry).Binding [Field 32, Option]
- Option member: Binding::Order-to-Order - unverified; allowed values: [, Order-to-Order]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = True
    - Unresolved incoming values: OldReservEntry.Binding
  - Incoming path 2: IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = True
    - Unresolved incoming values: OldReservEntry.Binding
  - Incoming path 3: IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = True
    - Unresolved incoming values: OldReservEntry.Binding
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldReservEntry."Disallow Cancellation"
- Source: Codeunit99000830.txt:366
- Table field references:
  - OldReservEntry -> Table 337 (Reservation Entry).Disallow Cancellation [Field 900, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = True -> IF (OldReservEntry.Binding = OldReservEntry.Binding::"Order-to-Order") = True -> CASE 
    - Unresolved incoming values: OldReservEntry."Disallow Cancellation"
  - Incoming path 2: CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = True -> IF (OldReservEntry.Binding = OldReservEntry.Binding::"Order-to-Order") = True -> CASE 
    - Unresolved incoming values: OldReservEntry."Disallow Cancellation"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: OldReservEntry."Disallow Cancellation"
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToInvoiceThisLine) > ABS(TransferQty)
- Source: Codeunit99000830.txt:368
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = True -> IF (OldReservEntry.Binding = OldReservEntry.Binding::"Order-to-Order") = True -> CASE  -> IF (OldReservEntry."Disallow Cancellation") = True -> CASE 
    - Unresolved incoming values: QtyToInvoiceThisLine, TransferQty
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: QtyToInvoiceThisLine, TransferQty
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: QtyToInvoiceThisLine, TransferQty
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewReservEntry.GET(NewReservEntry."Entry No.",NOT NewReservEntry.Positive)
- Source: Codeunit99000830.txt:377
- Table field references:
  - NewReservEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
  - NewReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: NewReservEntry."Entry No.", NewReservEntry.Positive
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: NewReservEntry."Entry No.", NewReservEntry.Positive
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: NewReservEntry."Entry No.", NewReservEntry.Positive
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry"
- Source: Codeunit99000830.txt:384
- Table field references:
  - NewReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False
    - Unresolved incoming values: NewReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False
    - Unresolved incoming values: NewReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False
    - Unresolved incoming values: NewReservEntry."Source Type", DATABASE
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewReservEntry.GET(NewReservEntry."Entry No.",NOT NewReservEntry.Positive)
- Source: Codeunit99000830.txt:385
- Table field references:
  - NewReservEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
  - NewReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: NewReservEntry."Entry No.", NewReservEntry.Positive
  - Incoming path 2: IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: NewReservEntry."Entry No.", NewReservEntry.Positive
  - Incoming path 3: IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: NewReservEntry."Entry No.", NewReservEntry.Positive
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewReservEntry."Quantity (Base)" < 0
- Source: Codeunit99000830.txt:386
- Table field references:
  - NewReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry.GET(NewReservEntry."Entry No.",NOT NewReservEntry.Positive)) = True
    - Unresolved incoming values: NewReservEntry."Quantity (Base)"
  - Incoming path 2: CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry.GET(NewReservEntry."Entry No.",NOT NewReservEntry.Positive)) = True
    - Unresolved incoming values: NewReservEntry."Quantity (Base)"
  - Incoming path 3: CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry.GET(NewReservEntry."Entry No.",NOT NewReservEntry.Positive)) = True
    - Unresolved incoming values: NewReservEntry."Quantity (Base)"
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NewReservEntry."Source Type" = DATABASE::"Sales Line") AND                (OldReservEntry."Source Type" = DATABASE::"Item Journal Line") AND                (OldReservEntry."Reservation Status" = OldReservEntry."Reservation Status"::Reserv…
- Source: Codeunit99000830.txt:394
- Table field references:
  - NewReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - OldReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - OldReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry.GET(NewReservEntry."Entry No.",NOT NewReservEntry.Positive)) = True -> IF (NewReservEntry."Quantity (Base)" < 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: NewReservEntry."Source Type", DATABASE, OldReservEntry."Source Type", OldReservEntry."Reservation Status"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: NewReservEntry."Source Type", DATABASE, OldReservEntry."Source Type", OldReservEntry."Reservation Status"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: NewReservEntry."Source Type", DATABASE, OldReservEntry."Source Type", OldReservEntry."Reservation Status"
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SNRequired OR LNRequired) AND                  Location.RequireShipment(OldReservEntry."Location Code")
- Source: Codeunit99000830.txt:399
- Table field references:
  - OldReservEntry -> Table 337 (Reservation Entry).Location Code [Field 3, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (NewReservEntry.GET(NewReservEntry."Entry No.",NOT NewReservEntry.Positive)) = True -> IF (NewReservEntry."Quantity (Base)" < 0) = True -> CASE  -> CASE  -> IF ((NewReservEntry."Source Type" = DATABASE::"Sales Line") AND                (OldReservEntry."Source …) = True
    - SNRequired := FALSE (source line 398)
    - LNRequired := FALSE (source line 398)
    - Unresolved incoming values: OldReservEntry."Location Code"
  - Incoming path 2: CASE  -> CASE  -> IF ((NewReservEntry."Source Type" = DATABASE::"Sales Line") AND                (OldReservEntry."Source …) = True
    - SNRequired := FALSE (source line 398)
    - LNRequired := FALSE (source line 398)
    - Unresolved incoming values: OldReservEntry."Location Code"
  - Incoming path 3: CASE  -> CASE  -> IF ((NewReservEntry."Source Type" = DATABASE::"Sales Line") AND                (OldReservEntry."Source …) = True
    - SNRequired := FALSE (source line 398)
    - LNRequired := FALSE (source line 398)
    - Unresolved incoming values: OldReservEntry."Location Code"
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CarriedSerialNo + CarriedLotNo) <> ''
- Source: Codeunit99000830.txt:405
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = False
    - Unresolved incoming values: CarriedSerialNo, CarriedLotNo
  - Incoming path 2: IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = False
    - Unresolved incoming values: CarriedSerialNo, CarriedLotNo
  - Incoming path 3: IF (NewReservEntry."Quantity (Base)" > 0) = True -> CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = False
    - Unresolved incoming values: CarriedSerialNo, CarriedLotNo
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewReservEntry.GET(NewReservEntry."Entry No.",NOT NewReservEntry.Positive)
- Source: Codeunit99000830.txt:406
- Table field references:
  - NewReservEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
  - NewReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = False -> IF ((CarriedSerialNo + CarriedLotNo) <> '') = True
    - Unresolved incoming values: NewReservEntry."Entry No.", NewReservEntry.Positive
  - Incoming path 2: CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = False -> IF ((CarriedSerialNo + CarriedLotNo) <> '') = True
    - Unresolved incoming values: NewReservEntry."Entry No.", NewReservEntry.Positive
  - Incoming path 3: CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = False -> IF (ABS(TransferQty) < ABS(OldReservEntry."Quantity (Base)")) = False -> IF (NewReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = False -> IF ((CarriedSerialNo + CarriedLotNo) <> '') = True
    - Unresolved incoming values: NewReservEntry."Entry No.", NewReservEntry.Positive
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CarriedSerialNo + CarriedLotNo) <> ''
- Source: Codeunit99000830.txt:409
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = True -> IF (NOT ReservEntry.GET(NewReservEntry."Entry No.",NewReservEntry.Positive)) = True -> CASE  -> CASE 
    - Unresolved incoming values: CarriedSerialNo, CarriedLotNo
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: CarriedSerialNo, CarriedLotNo
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: CarriedSerialNo, CarriedLotNo
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewReservEntry."Qty. to Handle (Base)" = 0
- Source: Codeunit99000830.txt:410
- Table field references:
  - NewReservEntry -> Table 337 (Reservation Entry).Qty. to Handle (Base) [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((TransferQty >= 0) <> OldReservEntry.Positive) = True -> IF (NOT ReservEntry.GET(NewReservEntry."Entry No.",NewReservEntry.Positive)) = True -> CASE  -> CASE  -> IF ((CarriedSerialNo + CarriedLotNo) <> '') = True
    - Unresolved incoming values: NewReservEntry."Qty. to Handle (Base)"
  - Incoming path 2: CASE  -> CASE  -> IF ((CarriedSerialNo + CarriedLotNo) <> '') = True
    - Unresolved incoming values: NewReservEntry."Qty. to Handle (Base)"
  - Incoming path 3: CASE  -> CASE  -> IF ((CarriedSerialNo + CarriedLotNo) <> '') = True
    - Unresolved incoming values: NewReservEntry."Qty. to Handle (Base)"
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewReservEntry.MODIFY
- Source: Codeunit99000830.txt:415
- Table field references:
  - NewReservEntry.MODIFY: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: NewReservEntry.MODIFY
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: NewReservEntry.MODIFY
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: NewReservEntry.MODIFY
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.UpdateItemTrackingAfterPosting

IF condition: NOT ReservEntry.FINDSET(TRUE)
- Source: Codeunit99000830.txt:820
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.NEXT = 0
- Source: Codeunit99000830.txt:830
- Table field references:
  - ReservEntry.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReservEntry.FINDSET(TRUE)) = True
    - Unresolved incoming values: ReservEntry.NEXT
  - Incoming path 2: IF (NOT ReservEntry.FINDSET(TRUE)) = False
    - Unresolved incoming values: ReservEntry.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.InitFilterAndSortingLookupFor

IF condition: SetFilters
- Source: Codeunit99000831.txt:453
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetFilters
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.NEXTRecord

IF condition: NOT TempSortRec1.FINDFIRST
- Source: Codeunit99000831.txt:976
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempSortRec1.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation
- Source: Codeunit99000831.txt:979
- Table field references:
  - TempSortRec1 -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempSortRec1.FINDFIRST) = True
    - Unresolved incoming values: TempSortRec1."Reservation Status"
  - Incoming path 2: IF (NOT TempSortRec1.FINDFIRST) = False
    - Unresolved incoming values: TempSortRec1."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempSortRec4.ISEMPTY
- Source: Codeunit99000831.txt:980
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempSortRec1.FINDFIRST) = True -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True
    - Unresolved incoming values: TempSortRec4.ISEMPTY
  - Incoming path 2: IF (NOT TempSortRec1.FINDFIRST) = False -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True
    - Unresolved incoming values: TempSortRec4.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempSortRec3.ISEMPTY
- Source: Codeunit99000831.txt:986
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempSortRec1.FINDFIRST) = True -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True -> IF (NOT TempSortRec4.ISEMPTY) = False
    - Unresolved incoming values: TempSortRec3.ISEMPTY
  - Incoming path 2: IF (NOT TempSortRec1.FINDFIRST) = False -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True -> IF (NOT TempSortRec4.ISEMPTY) = False
    - Unresolved incoming values: TempSortRec3.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Codeunit99000831.txt:993
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempSortRec1.FINDFIRST) = True -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True -> IF (NOT TempSortRec4.ISEMPTY) = True
    - Found := TRUE (source line 984)
  - Incoming path 2: IF (NOT TempSortRec1.FINDFIRST) = False -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True -> IF (NOT TempSortRec4.ISEMPTY) = True
    - Found := TRUE (source line 984)
  - Incoming path 3: IF (NOT TempSortRec1.FINDFIRST) = True -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True -> IF (NOT TempSortRec4.ISEMPTY) = False -> IF (NOT TempSortRec3.ISEMPTY) = True
    - Found := TRUE (source line 990)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempSortRec2.ISEMPTY
- Source: Codeunit99000831.txt:995
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempSortRec1.FINDFIRST) = True -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True -> IF (NOT TempSortRec4.ISEMPTY) = True -> IF (NOT Found) = True
    - Unresolved incoming values: TempSortRec2.ISEMPTY
  - Incoming path 2: IF (NOT TempSortRec1.FINDFIRST) = False -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True -> IF (NOT TempSortRec4.ISEMPTY) = True -> IF (NOT Found) = True
    - Unresolved incoming values: TempSortRec2.ISEMPTY
  - Incoming path 3: IF (NOT TempSortRec1.FINDFIRST) = True -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True -> IF (NOT TempSortRec4.ISEMPTY) = False -> IF (NOT TempSortRec3.ISEMPTY) = True -> IF (NOT Found) = True
    - Unresolved incoming values: TempSortRec2.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempSortRec2.ISEMPTY
- Source: Codeunit99000831.txt:1001
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempSortRec1.FINDFIRST) = True -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True -> IF (NOT TempSortRec4.ISEMPTY) = True -> IF (NOT Found) = True -> IF (NOT TempSortRec2.ISEMPTY) = False
    - Unresolved incoming values: TempSortRec2.ISEMPTY
  - Incoming path 2: IF (NOT TempSortRec1.FINDFIRST) = False -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True -> IF (NOT TempSortRec4.ISEMPTY) = True -> IF (NOT Found) = True -> IF (NOT TempSortRec2.ISEMPTY) = False
    - Unresolved incoming values: TempSortRec2.ISEMPTY
  - Incoming path 3: IF (NOT TempSortRec1.FINDFIRST) = True -> IF (TempSortRec1."Reservation Status" = TempSortRec1."Reservation Status"::Reservation) = True -> IF (NOT TempSortRec4.ISEMPTY) = False -> IF (NOT TempSortRec3.ISEMPTY) = True -> IF (NOT Found) = True -> IF (NOT TempSortRec2.ISEMPTY) = False
    - Unresolved incoming values: TempSortRec2.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoTrack

IF condition: CalcReservEntry."Item No." = ''
- Source: Codeunit99000845.txt:2592
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment"
- Source: Codeunit99000845.txt:2596
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
  - ForSalesLine -> Table 37 (Sales Line).Drop Shipment [Field 73, Boolean]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True
    - Unresolved incoming values: Item."Order Tracking Policy", ForSalesLine."Drop Shipment"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False
    - Unresolved incoming values: Item."Order Tracking Policy", ForSalesLine."Drop Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]
- Source: Codeunit99000845.txt:2599
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (CalcReservEntry."Source Subtype" IN [1,5])
- Source: Codeunit99000845.txt:2600
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]
- Source: Codeunit99000845.txt:2603
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Subtype" = 0
- Source: Codeunit99000845.txt:2605
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToTrack = 0
- Source: Codeunit99000845.txt:2612
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToTrack <> 0
- Source: Codeunit99000845.txt:2620
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentBindingIsSet
- Source: Codeunit99000845.txt:2621
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2625
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CallCalcReservedQtyOnPick

IF condition: Positive AND          (CalcReservEntry."Location Code" <> '') AND          Location.GET(CalcReservEntry."Location Code") AND          (Location."Bin Mandatory" OR Location."Require Pick")
- Source: Codeunit99000845.txt:3681
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Location Code [Field 3, Code10]
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive, CalcReservEntry."Location Code", Location."Bin Mandatory", Location."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.DeleteReservEntries2

IF condition: ReservEntry.ISEMPTY
- Source: Codeunit99000845.txt:1914
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)
- Source: Codeunit99000845.txt:1928
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")
- Source: Codeunit99000845.txt:1929
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source ID [Field 12, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Source Batch Name [Field 13, Code10]
  - ReservEntry -> Table 337 (Reservation Entry).Source Ref. No. [Field 15, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True
    - Unresolved incoming values: ReservEntry."Source ID", ReservEntry."Source Batch Name", ReservEntry."Source Ref. No."
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True
    - Unresolved incoming values: ReservEntry."Source ID", ReservEntry."Source Batch Name", ReservEntry."Source Ref. No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking"
- Source: Codeunit99000845.txt:1933
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 3: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = False
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemTrackingHandling
- Source: Codeunit99000845.txt:1935
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))
- Source: Codeunit99000845.txt:1943
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match)
    - Unresolved incoming values: CurrentSerialNo, CurrentLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)
- Source: Codeunit99000845.txt:1945
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True
    - QtyToReleaseForLotSN := QuantityTracked2(ReservEntry) (source line 1944)
      - Upstream ReservEntry has no tracked assignment on this path
    - Unresolved incoming values: CurrentQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyTracked * DownToQuantity < 0
- Source: Codeunit99000845.txt:1956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None)
    - QtyTracked := QuantityTracked(ReservEntry) (source line 1924)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 1930)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
    - Unresolved incoming values: SignFactor
  - Incoming path 2: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 1946
    - Unresolved incoming values: SignFactor, QtyTracked
  - Incoming path 3: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 1944
    - Unresolved incoming values: SignFactor, QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyTracked) < ABS(DownToQuantity)
- Source: Codeunit99000845.txt:1959
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - QtyTracked := QuantityTracked(ReservEntry) (source line 1924)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 1930)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 1946
    - Unresolved incoming values: QtyTracked
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 1944
    - Unresolved incoming values: QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET AND (QtyToRelease <> 0)
- Source: Codeunit99000845.txt:1966
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Depends on QtyTracked assigned QuantityTracked(ReservEntry) at line 1924
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 1947
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 1947
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Status
- Source: Codeunit99000845.txt:1967
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll
- Source: Codeunit99000845.txt:1985
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DeleteAll AND                      ((CalcReservEntry4."Lot No." <> '') OR (CalcReservEntry4."Serial No." <> ''))
- Source: Codeunit99000845.txt:1989
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - Incoming path 2: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - Incoming path 3: CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")
- Source: Codeunit99000845.txt:2009
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - Incoming path 3: CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll
- Source: Codeunit99000845.txt:2010
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None
- Source: Codeunit99000845.txt:2019
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry4."Quantity (Base)" > 0
- Source: Codeunit99000845.txt:2020
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToRelease <> 0
- Source: Codeunit99000845.txt:2029
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2032
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingHandling = ItemTrackingHandling::None
- Source: Codeunit99000845.txt:2038
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT QuantityIsValidated
- Source: Codeunit99000845.txt:2042
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - Incoming path 2: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - Incoming path 3: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.FINDFIRST
- Source: Codeunit99000845.txt:2051
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 2: CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HandleItemTracking2
- Source: Codeunit99000845.txt:2057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - Incoming path 2: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - Incoming path 3: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RunThroughActionMsg
- Source: Codeunit99000845.txt:2060
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - Incoming path 2: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - Incoming path 3: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry.GET(ActionMessageEntry."Reservation Entry",FALSE)
- Source: Codeunit99000845.txt:2063
- Table field references:
  - ActionMessageEntry -> Table 99000849 (Action Message Entry).Reservation Entry [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - Incoming path 2: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - Incoming path 3: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetItemSetup

IF condition: ReservEntry."Item No." <> Item."No."
- Source: Codeunit99000845.txt:3043
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Item No.", Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit99000845.txt:3045
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Item No." <> Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePicking

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:495
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePutaway

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:511
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireReceive

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:503
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireShipment

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:487
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 337.Lock

IF condition: "Item No." <> ''
- Source: Table337.txt:260
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec2.FINDLAST
- Source: Table337.txt:263
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Item No." <> '') = True
    - Unresolved incoming values: Rec2.FINDLAST
  - Incoming path 2: IF ("Item No." <> '') = False
    - Unresolved incoming values: Rec2.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 377.TranslateObject

IF condition: Object.GET(ObjectType,ObjectID)
- Source: Table377.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ObjectType, ObjectID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.CheckDecreaseBinContent

IF condition: "Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]
- Source: Table7302.txt:605
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = Location."Adjustment Bin Code"
- Source: Table7302.txt:609
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Allow Breakbulk"
- Source: Table7302.txt:622
- Table field references:
  - Location -> Table 14 (Location).Allow Breakbulk [Field 7308, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False
    - Unresolved incoming values: Location."Allow Breakbulk"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToPickBase < QtyBase
- Source: Table7302.txt:631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 630)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 630)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 630)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToPick = Qty
- Source: Table7302.txt:634
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 633)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 633)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 633)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.CheckIncreaseBinContent

IF condition: "Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]
- Source: Table7302.txt:649
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT StockProposal
- Source: Table7302.txt:650
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True
    - Unresolved incoming values: StockProposal
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = Location."Adjustment Bin Code"
- Source: Table7302.txt:654
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckWhseClass(IgnoreError)
- Source: Table7302.txt:657
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: IgnoreError
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyBase <> 0
- Source: Table7302.txt:660
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True
    - Unresolved incoming values: QtyBase
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True
    - Unresolved incoming values: QtyBase
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True
    - Unresolved incoming values: QtyBase
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max. Capacity",             Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap."]
- Source: Table7302.txt:661
- Table field references:
  - Location -> Table 14 (Location).Bin Capacity Policy [Field 7309, Option]
- Option member: Bin Capacity Policy::Allow More Than Max. Capacity - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Option member: Bin Capacity Policy::Prohibit More Than Max. Cap. - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Max. Qty." <> 0
- Source: Table7302.txt:665
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)
- Source: Table7302.txt:673
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Cubage [Field 22, Decimal]
  - Bin -> Table 7354 (Bin).Maximum Weight [Field 23, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False
    - Unresolved incoming values: Bin."Maximum Cubage", Bin."Maximum Weight"
  - Incoming path 2: IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False
    - Unresolved incoming values: Bin."Maximum Cubage", Bin."Maximum Weight"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False
    - Unresolved incoming values: Bin."Maximum Cubage", Bin."Maximum Weight"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledbyPosting
- Source: Table7302.txt:675
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 2: IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 3: IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)
- Source: Table7302.txt:680
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Cubage [Field 22, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 676)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 676
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - Incoming path 2: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 676)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 676
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - Incoming path 3: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 676)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 676
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Weight" <> 0) AND (PutawayWeight > AvailableWeight)
- Source: Table7302.txt:686
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Weight [Field 23, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ((Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: Bin."Maximum Weight", PutawayWeight, AvailableWeight
  - Incoming path 2: IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ((Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: Bin."Maximum Weight", PutawayWeight, AvailableWeight
  - Incoming path 3: IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ((Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: Bin."Maximum Weight", PutawayWeight, AvailableWeight
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7316.DeleteRelatedLines

IF condition: UseTableTrigger
- Source: Table7316.txt:362
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseTableTrigger
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptLine.FIND('-')
- Source: Table7316.txt:363
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (UseTableTrigger) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptLine."Qty. to Receive" <> 0
- Source: Table7316.txt:374
- Table field references:
  - WhseRcptLine -> Table 7317 (Warehouse Receipt Line).Qty. to Receive [Field 21, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True
    - Unresolved incoming values: WhseRcptLine."Qty. to Receive"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PostedWhseRcptHdr.FIND('-')
- Source: Table7316.txt:378
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PenerimaanBrgApp.FIND('-')
- Source: Table7316.txt:384
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True -> IF (NOT PostedWhseRcptHdr.FIND('-')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PenerimaanBrgLine.FINDFIRST
- Source: Table7316.txt:389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True -> IF (NOT PostedWhseRcptHdr.FIND('-')) = True -> IF (PenerimaanBrgApp.FIND('-')) = True
    - Unresolved incoming values: PenerimaanBrgLine.FINDFIRST
  - Incoming path 2: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True -> IF (NOT PostedWhseRcptHdr.FIND('-')) = True -> IF (PenerimaanBrgApp.FIND('-')) = False
    - Unresolved incoming values: PenerimaanBrgLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FIND('-')
- Source: Table7316.txt:400
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True -> IF (NOT PostedWhseRcptHdr.FIND('-')) = True -> IF (PenerimaanBrgApp.FIND('-')) = True -> IF (PenerimaanBrgLine.FINDFIRST) = True
  - Incoming path 2: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True -> IF (NOT PostedWhseRcptHdr.FIND('-')) = True -> IF (PenerimaanBrgApp.FIND('-')) = False -> IF (PenerimaanBrgLine.FINDFIRST) = True
  - Incoming path 3: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True -> IF (NOT PostedWhseRcptHdr.FIND('-')) = True -> IF (PenerimaanBrgApp.FIND('-')) = True -> IF (PenerimaanBrgLine.FINDFIRST) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7316.GetHeaderStatus

IF condition: FIND('-')
- Source: Table7316.txt:434
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7317.GetLineStatus

IF condition: "Qty. Outstanding" = 0
- Source: Table7317.txt:368
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity = "Qty. Outstanding"
- Source: Table7317.txt:371
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = 0) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CheckIncreaseBin

IF condition: "Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]
- Source: Table7354.txt:499
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Code = Location."Adjustment Bin Code"
- Source: Table7354.txt:503
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True
    - Unresolved incoming values: Code, Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Code, Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> ''
- Source: Table7354.txt:506
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: ItemNo
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: ItemNo
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False
    - Unresolved incoming values: ItemNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckWhseClass(ItemNo,IgnoreError)
- Source: Table7354.txt:507
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo, IgnoreError
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo, IgnoreError
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo, IgnoreError
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))
- Source: Table7354.txt:510
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True
    - Unresolved incoming values: Qty
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True
    - Unresolved incoming values: Qty
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True
    - Unresolved incoming values: Qty
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max. Capacity",             Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap."]
- Source: Table7354.txt:511
- Table field references:
  - Location -> Table 14 (Location).Bin Capacity Policy [Field 7309, Option]
- Option member: Bin Capacity Policy::Allow More Than Max. Capacity - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Option member: Bin Capacity Policy::Prohibit More Than Max. Cap. - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledbyPosting
- Source: Table7354.txt:516
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
    - Unresolved incoming values: CalledbyPosting
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)
- Source: Table7354.txt:521
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 517)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 517
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - Incoming path 2: IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 517)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 517
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - Incoming path 3: IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 517)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 517
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Maximum Weight" <> 0) AND (PutawayWeight > AvailableWeight)
- Source: Table7354.txt:527
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - Incoming path 2: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - Incoming path 3: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CheckWhseClass

IF condition: ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")
- Source: Table7354.txt:420
- Table field references:
  - Item -> Table 27 (Item).Item Category Code [Field 5702, Code10]
  - Item -> Table 27 (Item).Product Group Code [Field 5704, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Category Code", Item."Product Group Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IgnoreError
- Source: Table7354.txt:421
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 2: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = False
    - Unresolved incoming values: IgnoreError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 29 | 0 |
| Table 1020 — Job Usage Link | READ | 5 | 0 |
| Table 110 — Sales Shipment Header | READ | 2 | 0 |
| Table 111 — Sales Shipment Line | READ | 9 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 5 | 0 |
| Table 14 — Location | READ | 63 | 1 |
| Table 156 — Resource | READ | 1 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 169 — Job Ledger Entry | READ | 1 | 0 |
| Table 17 — G/L Entry | READ | 2 | 1 |
| Table 18 — Customer | READ | 2 | 1 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 222 — Ship-to Address | READ | 2 | 1 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 5 | 1 |
| Table 242 — Source Code Setup | READ | 6 | 0 |
| Table 246 — Requisition Line | READ | 27 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 73 | 1 |
| Table 281 — Phys. Inventory Ledger Entry | READ | 1 | 0 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 13 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 8 | 1 |
| Table 315 — Jobs Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 268 | 1 |
| Table 336 — Tracking Specification | READ | 56 | 1 |
| Table 337 — Reservation Entry | READ | 472 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 339 — Item Application Entry | READ | 49 | 0 |
| Table 343 — Item Application Entry History | READ | 2 | 0 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 25 | 0 |
| Table 36 — Sales Header | READ | 9 | 1 |
| Table 363 — Analysis View | READ | 11 | 0 |
| Table 364 — Analysis View Filter | READ | 6 | 0 |
| Table 365 — Analysis View Entry | READ | 2 | 0 |
| Table 366 — Analysis View Budget Entry | READ | 3 | 0 |
| Table 37 — Sales Line | READ | 62 | 1 |
| Table 38 — Purchase Header | READ | 7 | 0 |
| Table 39 — Purchase Line | READ | 53 | 1 |
| Table 4 — Currency | READ | 2 | 0 |
| Table 46 — Item Register | READ | 1 | 0 |
| Table 480 — Dimension Set Entry | READ | 48 | 1 |
| Table 50 — Accounting Period | READ | 4 | 0 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 50032 — Penerimaan Barang Line | READ | 9 | 1 |
| Table 50033 — Penerimaan Barang Application | READ | 14 | 1 |
| Table 50035 — Ownership Ledger Entry | READ | 7 | 1 |
| Table 50058 — Eliminated Setup Analys. View | READ | 4 | 1 |
| Table 50063 — Setting Blocked Stocktake | READ | 22 | 1 |
| Table 5401 — Item Variant | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 2 | 0 |
| Table 5405 — Production Order | READ | 9 | 0 |
| Table 5406 — Prod. Order Line | READ | 43 | 0 |
| Table 5407 — Prod. Order Component | READ | 35 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 12 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 13 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 3 | 0 |
| Table 5723 — Product Group | READ | 2 | 0 |
| Table 5740 — Transfer Header | READ | 10 | 1 |
| Table 5741 — Transfer Line | READ | 108 | 1 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 3 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5748 — Inventory Comment Line | READ | 12 | 1 |
| Table 5765 — Warehouse Request | READ | 14 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 79 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | READ | 2 | 0 |
| Table 5769 — Warehouse Setup | READ | 12 | 1 |
| Table 5770 — Warehouse Comment Line | READ | 8 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5802 — Value Entry | READ | 122 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | READ | 11 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 7 | 0 |
| Table 5813 — Inventory Posting Setup | READ | 4 | 0 |
| Table 5820 — Cost Element Buffer | READ | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | READ | 2 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 4 | 0 |
| Table 5900 — Service Header | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 29 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5991 — Service Shipment Line | READ | 9 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 7 | 1 |
| Table 6504 — Serial No. Information | READ | 14 | 0 |
| Table 6505 — Lot No. Information | READ | 14 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 67 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7134 — Item Budget Entry | READ | 6 | 0 |
| Table 7152 — Item Analysis View | READ | 11 | 0 |
| Table 7153 — Item Analysis View Filter | READ | 5 | 0 |
| Table 7154 — Item Analysis View Entry | READ | 2 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | READ | 4 | 0 |
| Table 7300 — Zone | READ | 2 | 0 |
| Table 7301 — Warehouse Employee | READ | 20 | 1 |
| Table 7302 — Bin Content | READ | 73 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 4 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 24 | 0 |
| Table 7312 — Warehouse Entry | READ | 56 | 1 |
| Table 7316 — Warehouse Receipt Header | READ | 23 | 1 |
| Table 7317 — Warehouse Receipt Line | READ | 54 | 1 |
| Table 7318 — Posted Whse. Receipt Header | READ | 5 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 9 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 12 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 27 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 6 | 0 |
| Table 7354 — Bin | READ | 19 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 82 — Item Journal Template | READ | 3 | 0 |
| Table 83 — Item Journal Line | READ | 36 | 1 |
| Table 847 — Cash Flow Forecast Entry | READ | 6 | 0 |
| Table 900 — Assembly Header | READ | 27 | 0 |
| Table 901 — Assembly Line | READ | 31 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 5 | 0 |
| Table 96 — G/L Budget Entry | READ | 5 | 0 |
| Table 98 — General Ledger Setup | READ | 6 | 0 |
| Table 99000754 — Work Center | READ | 8 | 0 |
| Table 99000758 — Machine Center | READ | 3 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 5 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 17 | 0 |
| Table 99000849 — Action Message Entry | READ | 35 | 0 |
| Table 1003 — Job Planning Line | REF | 14 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 5 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 6 | 0 |
| Table 14 — Location | REF | 8 | 0 |
| Table 15 — G/L Account | REF | 6 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 5 | 0 |
| Table 167 — Job | REF | 6 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 210 — Job Journal Line | REF | 11 | 0 |
| Table 23 — Vendor | REF | 2 | 0 |
| Table 246 — Requisition Line | REF | 22 | 0 |
| Table 27 — Item | REF | 14 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 32 — Item Ledger Entry | REF | 34 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 365 — Analysis View Entry | REF | 2 | 0 |
| Table 366 — Analysis View Budget Entry | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 53 | 1 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 48 | 1 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 1 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5401 — Item Variant | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 39 | 0 |
| Table 5407 — Prod. Order Component | REF | 51 | 0 |
| Table 5600 — Fixed Asset | REF | 3 | 0 |
| Table 5628 — Insurance | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 1 | 0 |
| Table 5723 — Product Group | REF | 1 | 1 |
| Table 5741 — Transfer Line | REF | 69 | 1 |
| Table 5745 — Transfer Shipment Line | REF | 3 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 2 | 0 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 28 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 1 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 4 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 3 | 0 |
| Table 6651 — Return Shipment Line | REF | 3 | 0 |
| Table 6661 — Return Receipt Line | REF | 2 | 0 |
| Table 7154 — Item Analysis View Entry | REF | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7316 — Warehouse Receipt Header | REF | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | REF | 3 | 1 |
| Table 7319 — Posted Whse. Receipt Line | REF | 12 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 7 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 3 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 2 | 0 |
| Table 7345 — Registered Invt. Movement Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 29 | 1 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 900 — Assembly Header | REF | 22 | 0 |
| Table 901 — Assembly Line | REF | 31 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 911 — Posted Assembly Line | REF | 3 | 0 |
| Table 99000754 — Work Center | REF | 6 | 0 |
| Table 99000829 — Planning Component | REF | 19 | 0 |
| Table 10 — Shipment Method | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 77 | 0 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 18 — Customer | RELATION | 9 | 1 |
| Table 2000000120 — User | RELATION | 2 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 1 |
| Table 225 — Post Code | RELATION | 11 | 0 |
| Table 23 — Vendor | RELATION | 5 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 233 — Item Journal Batch | RELATION | 2 | 1 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 1 |
| Table 251 — Gen. Product Posting Group | RELATION | 2 | 0 |
| Table 258 — Transaction Type | RELATION | 2 | 0 |
| Table 259 — Transport Method | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 51 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 2 | 0 |
| Table 284 — Area | RELATION | 2 | 0 |
| Table 285 — Transaction Specification | RELATION | 2 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 4 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 3 | 0 |
| Table 337 — Reservation Entry | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 17 | 1 |
| Table 349 — Dimension Value | RELATION | 17 | 1 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 4 | 0 |
| Table 50031 — Penerimaan Barang Header | RELATION | 1 | 1 |
| Table 5401 — Item Variant | RELATION | 6 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 5 | 0 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5407 — Prod. Order Component | RELATION | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | RELATION | 1 | 0 |
| Table 5700 — Stockkeeping Unit | RELATION | 1 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 3 | 1 |
| Table 5723 — Product Group | RELATION | 3 | 1 |
| Table 5741 — Transfer Line | RELATION | 1 | 0 |
| Table 5744 — Transfer Shipment Header | RELATION | 1 | 0 |
| Table 5746 — Transfer Receipt Header | RELATION | 1 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 1 | 0 |
| Table 7300 — Zone | RELATION | 28 | 0 |
| Table 7301 — Warehouse Employee | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 3 | 0 |
| Table 7303 — Bin Type | RELATION | 2 | 0 |
| Table 7304 — Warehouse Class | RELATION | 2 | 0 |
| Table 7305 — Special Equipment | RELATION | 1 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 31 | 0 |
| Table 7381 — Phys. Invt. Counting Period | RELATION | 1 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 82 — Item Journal Template | RELATION | 2 | 1 |
| Table 91 — User Setup | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 3 | 0 |
| Table 99000750 — Work Shift | RELATION | 1 | 0 |
| Table 99000754 — Work Center | RELATION | 2 | 0 |
| Table 99000756 — Work Center Group | RELATION | 1 | 0 |
| Table 99000758 — Machine Center | RELATION | 1 | 0 |
| Table 99000761 — Stop | RELATION | 1 | 0 |
| Table 99000762 — Scrap | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 99000780 — Capacity Unit of Measure | RELATION | 1 | 0 |
| Table 363 — Analysis View | SOURCE | 1 | 0 |
| Table 5740 — Transfer Header | SOURCE | 1 | 0 |
| Table 7152 — Item Analysis View | SOURCE | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | SOURCE | 1 | 0 |
| Table 83 — Item Journal Line | SOURCE | 2 | 0 |
| Table 1003 — Job Planning Line | VAR | 9 | 0 |
| Table 1020 — Job Usage Link | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 3 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 45 | 0 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 169 — Job Ledger Entry | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 3 | 1 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 210 — Job Journal Line | VAR | 6 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 1 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 233 — Item Journal Batch | VAR | 2 | 1 |
| Table 242 — Source Code Setup | VAR | 6 | 0 |
| Table 246 — Requisition Line | VAR | 13 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 68 | 1 |
| Table 281 — Phys. Inventory Ledger Entry | VAR | 1 | 0 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 8 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 8 | 1 |
| Table 315 — Jobs Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 157 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 44 | 0 |
| Table 337 — Reservation Entry | VAR | 228 | 1 |
| Table 338 — Entry Summary | VAR | 12 | 0 |
| Table 339 — Item Application Entry | VAR | 35 | 0 |
| Table 343 — Item Application Entry History | VAR | 1 | 0 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 9 | 1 |
| Table 363 — Analysis View | VAR | 6 | 0 |
| Table 364 — Analysis View Filter | VAR | 1 | 0 |
| Table 365 — Analysis View Entry | VAR | 1 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 34 | 1 |
| Table 377 — Object Translation | VAR | 3 | 0 |
| Table 38 — Purchase Header | VAR | 7 | 1 |
| Table 39 — Purchase Line | VAR | 24 | 1 |
| Table 4 — Currency | VAR | 3 | 0 |
| Table 46 — Item Register | VAR | 2 | 0 |
| Table 480 — Dimension Set Entry | VAR | 6 | 0 |
| Table 50 — Accounting Period | VAR | 3 | 0 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 50032 — Penerimaan Barang Line | VAR | 3 | 1 |
| Table 50033 — Penerimaan Barang Application | VAR | 3 | 1 |
| Table 50035 — Ownership Ledger Entry | VAR | 2 | 1 |
| Table 50058 — Eliminated Setup Analys. View | VAR | 1 | 1 |
| Table 50063 — Setting Blocked Stocktake | VAR | 4 | 1 |
| Table 5401 — Item Variant | VAR | 3 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 0 |
| Table 5405 — Production Order | VAR | 10 | 0 |
| Table 5406 — Prod. Order Line | VAR | 27 | 0 |
| Table 5407 — Prod. Order Component | VAR | 27 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 10 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 6 | 0 |
| Table 5723 — Product Group | VAR | 2 | 0 |
| Table 5740 — Transfer Header | VAR | 21 | 1 |
| Table 5741 — Transfer Line | VAR | 65 | 1 |
| Table 5742 — Transfer Route | VAR | 3 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 1 |
| Table 5745 — Transfer Shipment Line | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 7 | 0 |
| Table 5747 — Transfer Receipt Line | VAR | 6 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 6 | 1 |
| Table 5765 — Warehouse Request | VAR | 7 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 10 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 23 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 4 | 1 |
| Table 5770 — Warehouse Comment Line | VAR | 3 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 132 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | VAR | 16 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 2 | 0 |
| Table 5811 — Post Value Entry to G/L | VAR | 1 | 0 |
| Table 5813 — Inventory Posting Setup | VAR | 1 | 0 |
| Table 5814 — Inventory Period | VAR | 4 | 0 |
| Table 5820 — Cost Element Buffer | VAR | 23 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 4 | 0 |
| Table 5895 — Inventory Adjustment Buffer | VAR | 1 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 11 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 18 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5991 — Service Shipment Line | VAR | 3 | 0 |
| Table 5993 — Service Invoice Line | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 9 | 0 |
| Table 6504 — Serial No. Information | VAR | 5 | 0 |
| Table 6505 — Lot No. Information | VAR | 5 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 9 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 5 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6651 — Return Shipment Line | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 6661 — Return Receipt Line | VAR | 1 | 0 |
| Table 7134 — Item Budget Entry | VAR | 1 | 0 |
| Table 7152 — Item Analysis View | VAR | 6 | 0 |
| Table 7153 — Item Analysis View Filter | VAR | 1 | 0 |
| Table 7154 — Item Analysis View Entry | VAR | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 2 | 0 |
| Table 7301 — Warehouse Employee | VAR | 8 | 1 |
| Table 7302 — Bin Content | VAR | 15 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 2 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 16 | 0 |
| Table 7312 — Warehouse Entry | VAR | 15 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 20 | 1 |
| Table 7317 — Warehouse Receipt Line | VAR | 21 | 1 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 8 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 14 | 1 |
| Table 7320 — Warehouse Shipment Header | VAR | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 11 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7324 — Whse. Put-away Request | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 11 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 2 | 0 |
| Table 7354 — Bin | VAR | 12 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 82 — Item Journal Template | VAR | 2 | 0 |
| Table 83 — Item Journal Line | VAR | 63 | 0 |
| Table 847 — Cash Flow Forecast Entry | VAR | 1 | 0 |
| Table 900 — Assembly Header | VAR | 16 | 0 |
| Table 901 — Assembly Line | VAR | 18 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 910 — Posted Assembly Header | VAR | 2 | 0 |
| Table 911 — Posted Assembly Line | VAR | 2 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 96 — G/L Budget Entry | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 6 | 0 |
| Table 99000754 — Work Center | VAR | 4 | 0 |
| Table 99000758 — Machine Center | VAR | 3 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 4 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000799 — Order Tracking Entry | VAR | 4 | 0 |
| Table 99000829 — Planning Component | VAR | 10 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 99000849 — Action Message Entry | VAR | 7 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 27 — Item | WRITE | 3 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | WRITE | 1 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 32 — Item Ledger Entry | WRITE | 13 | 0 |
| Table 336 — Tracking Specification | WRITE | 3 | 0 |
| Table 337 — Reservation Entry | WRITE | 85 | 1 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 339 — Item Application Entry | WRITE | 3 | 0 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 36 — Sales Header | WRITE | 1 | 0 |
| Table 363 — Analysis View | WRITE | 2 | 0 |
| Table 365 — Analysis View Entry | WRITE | 3 | 0 |
| Table 366 — Analysis View Budget Entry | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 4 | 1 |
| Table 38 — Purchase Header | WRITE | 1 | 0 |
| Table 39 — Purchase Line | WRITE | 2 | 0 |
| Table 46 — Item Register | WRITE | 2 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 3 | 0 |
| Table 50032 — Penerimaan Barang Line | WRITE | 3 | 1 |
| Table 50033 — Penerimaan Barang Application | WRITE | 3 | 1 |
| Table 50035 — Ownership Ledger Entry | WRITE | 1 | 1 |
| Table 5407 — Prod. Order Component | WRITE | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | WRITE | 1 | 0 |
| Table 5410 — Prod. Order Capacity Need | WRITE | 3 | 0 |
| Table 5740 — Transfer Header | WRITE | 2 | 0 |
| Table 5741 — Transfer Line | WRITE | 8 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5746 — Transfer Receipt Header | WRITE | 1 | 0 |
| Table 5747 — Transfer Receipt Line | WRITE | 2 | 0 |
| Table 5748 — Inventory Comment Line | WRITE | 4 | 1 |
| Table 5765 — Warehouse Request | WRITE | 10 | 0 |
| Table 5767 — Warehouse Activity Line | WRITE | 1 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | WRITE | 1 | 0 |
| Table 5770 — Warehouse Comment Line | WRITE | 2 | 0 |
| Table 5802 — Value Entry | WRITE | 15 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | WRITE | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | WRITE | 2 | 0 |
| Table 5811 — Post Value Entry to G/L | WRITE | 1 | 0 |
| Table 5820 — Cost Element Buffer | WRITE | 8 | 0 |
| Table 5832 — Capacity Ledger Entry | WRITE | 2 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | WRITE | 2 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 2 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6509 — Whse. Item Entry Relation | WRITE | 2 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7152 — Item Analysis View | WRITE | 2 | 0 |
| Table 7154 — Item Analysis View Entry | WRITE | 3 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | WRITE | 3 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 9 | 0 |
| Table 7316 — Warehouse Receipt Header | WRITE | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | WRITE | 6 | 1 |
| Table 7318 — Posted Whse. Receipt Header | WRITE | 1 | 0 |
| Table 7324 — Whse. Put-away Request | WRITE | 1 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 83 — Item Journal Line | WRITE | 3 | 1 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 15 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 22.RunWithCheck | MODIFIED_STANDARD | Codeunit 22.Code | CHANGED |
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 408.CheckDimValuePosting | CHANGED | Codeunit 408.CheckBlockedDimAndValues | MODIFIED_STANDARD |
| Codeunit 408.CheckDimValuePosting | CHANGED | Table 377.TranslateObject | STANDARD_UNCHANGED |
| Codeunit 410.UpdateAll | MODIFIED_STANDARD | Codeunit 410.UpdateOne | CHANGED |
| Codeunit 5705.CheckDimValuePosting | MODIFIED_STANDARD | Codeunit 408.CheckDimValuePosting | CHANGED |
| Codeunit 5705.GetDocNo | ADDED | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 5705.InsertRcptEntryRelation | MODIFIED_STANDARD | Table 6507.TransferFieldsTransRcptLine | STANDARD_UNCHANGED |
| Codeunit 5705.PostItemJnlLine | CHANGED | Codeunit 22.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 5705.PostItemJnlLine | CHANGED | Codeunit 22.SetPostponeReservationHandling | MODIFIED_STANDARD |
| Codeunit 5705.PostItemJnlLine | CHANGED | Codeunit 5705.WriteDownDerivedLines | MODIFIED_STANDARD |
| Codeunit 5705.PostItemJnlLineNegative | ADDED | Codeunit 5804.CalculateAverageCost | STANDARD_UNCHANGED |
| Codeunit 5705.PostWhseJnlLine | MODIFIED_STANDARD | Codeunit 7302.CreateWhseJnlLine | CHANGED |
| Codeunit 5760.Code | CHANGED | Codeunit 5760.GetLocation | MODIFIED_STANDARD |
| Codeunit 5760.Code | CHANGED | Table 14.RequirePutaway | MODIFIED_STANDARD |
| Codeunit 5760.CreatePostedRcptHeader | MODIFIED_STANDARD | Codeunit 5760.Code | CHANGED |
| Codeunit 5760.GetLocation | MODIFIED_STANDARD | Codeunit 5760.Code | CHANGED |
| Codeunit 5760.PostUpdatePenerimaan | ADDED | Codeunit 5760.Code | CHANGED |
| Codeunit 5760.PostUpdateWhseDocuments | CHANGED | Codeunit 5760.GetLocation | MODIFIED_STANDARD |
| Codeunit 5760.PostUpdateWhseDocuments | CHANGED | Codeunit 5760.PostUpdatePenerimaan | ADDED |
| Codeunit 5760.PostUpdateWhseDocuments | CHANGED | Table 7316.GetHeaderStatus | MODIFIED_STANDARD |
| Codeunit 5760.PostUpdateWhseDocuments | CHANGED | Table 7317.GetLineStatus | MODIFIED_STANDARD |
| Codeunit 5773.Release | STANDARD_UNCHANGED | Table 14.RequirePicking | MODIFIED_STANDARD |
| Codeunit 5773.Release | STANDARD_UNCHANGED | Table 14.RequirePutaway | MODIFIED_STANDARD |
| Codeunit 5773.Release | STANDARD_UNCHANGED | Table 14.RequireReceive | MODIFIED_STANDARD |
| Codeunit 5773.Release | STANDARD_UNCHANGED | Table 14.RequireShipment | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 7302.CalcCubageAndWeight | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 7302.GetBaseUOM | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 7302.GetBin | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 7302.GetLocation | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 7302.GetWhseJnlLineBinCode | MODIFIED_STANDARD |
| Codeunit 7302.CreateWhseJnlLine | CHANGED | Codeunit 7302.TransferWhseItemTrkg | MODIFIED_STANDARD |
| Codeunit 7302.SetTransferLine | MODIFIED_STANDARD | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 99000830.TransferReservEntry | STANDARD_UNCHANGED | Codeunit 6500.CheckWhseItemTrkgSetup | MODIFIED_STANDARD |
| Codeunit 99000830.TransferReservEntry | STANDARD_UNCHANGED | Table 14.RequireShipment | MODIFIED_STANDARD |
| Codeunit 99000836.FindReservEntry | MODIFIED_STANDARD | Codeunit 99000831.InitFilterAndSortingLookupFor | STANDARD_UNCHANGED |
| Codeunit 99000836.TransferTransferToItemJnlLine | MODIFIED_STANDARD | Codeunit 99000830.TransferReservEntry | STANDARD_UNCHANGED |
| Codeunit 99000836.TransferTransferToItemJnlLine | MODIFIED_STANDARD | Codeunit 99000831.InitRecordSet | STANDARD_UNCHANGED |
| Codeunit 99000836.TransferTransferToItemJnlLine | MODIFIED_STANDARD | Codeunit 99000831.NEXTRecord | STANDARD_UNCHANGED |
| Codeunit 99000836.UpdateItemTrackingAfterPosting | MODIFIED_STANDARD | Codeunit 99000830.UpdateItemTrackingAfterPosting | STANDARD_UNCHANGED |
| Codeunit 99000836.UpdateItemTrackingAfterPosting | MODIFIED_STANDARD | Codeunit 99000831.InitFilterAndSortingLookupFor | STANDARD_UNCHANGED |
| Codeunit 99000845.AutoTrack | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 99000845.DeleteReservEntries2 | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |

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

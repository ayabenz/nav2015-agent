# NAV Business Process: Codeunit 50051

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50051`
- Maximum call depth: `5`
- Procedures discovered: `25`
- CALL edges: `12`
- Procedures with condition analysis: `25`
- Table metadata loaded: `29`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 25 |
| Call edges | 12 |
| Tables referenced | 28 |
| Unresolved call targets | 0 |
| Table usage INSERT | 3 |
| Table usage MODIFY | 5 |
| Table usage READ | 142 |
| Table usage VALIDATE | 2 |
| Table usage VAR | 57 |
| Table usage WRITE | 8 |
| Source effect error | 17 |
| Source effect exit | 12 |
| Source effect message | 1 |
| Source effect record_calculation | 5 |
| Source effect record_filter | 92 |
| Source effect record_lookup | 18 |
| Source effect record_validation | 4 |
| Source effect record_write | 52 |

## 3. Procedure call paths

### Codeunit 50051.AddWmsLog

- Depth: 0
- Call path: Codeunit 50051.AddWmsLog
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50023 | INSERT | 1 |
| Table 50023 | READ | 3 |
| Table 50023 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:627` — `AllPurpTbl.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:628` — `AllPurpTbl.SETRANGE(Table_Type, Tipe);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:629` — `AllPurpTbl.SETRANGE(Text50_1, DocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:635` — `AllPurpTbl.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:648` — `AllPurpTbl.INSERT;`

---

### Codeunit 50051.BatchSelection

- Depth: 0
- Call path: Codeunit 50051.BatchSelection
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50036 | READ | 2 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:42` — `Rec_US.GET(USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:44` — `Rec_OJB.RESET;`
- **record_filter** — IF ((Rec_US."Journal Template Filter" <> Rec_US."Journal Template Filter"::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:48` — `Rec_OJB.SETRANGE("Journal Template Filter" ,Rec_US."Journal Template Filter");`

---

### Codeunit 50051.CekPostOwnTransfer

- Depth: 0
- Call path: Codeunit 50051.CekPostOwnTransfer
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 50035 | READ | 3 |
| Table 50037 | READ | 13 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:166` — `Rec_Location.GET("Location Code");`
- **record_validation** — IF (Rec_Location.Ownership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:168` — `Rec_Location.TESTFIELD(Ownership,TRUE);`
- **error** — IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:176` — `ERROR('Transfer-from Owner dan Transfer-to Owner hanya boleh diisi salah satu.');`
- **record_filter** — IF ("P2B Document No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:180` — `Rec_OLE.RESET;`
- **record_filter** — IF ("P2B Document No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:181` — `Rec_OLE.SETCURRENTKEY("P2B Doc No.");`
- **record_filter** — IF ("P2B Document No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:182` — `Rec_OLE.SETRANGE("P2B Doc No.", "P2B Document No.");`
- **error** — IF ("P2B Document No." <> '') THEN → IF (Rec_OLE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:184` — `ERROR('Ownership Ledger Entry dengan No. P2B %1 sudah pernah diposting.', "P2B Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:195` — `Rec_OwnershipTrans.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:196` — `Rec_OwnershipTrans.SETRANGE("Journal Batch Name", "Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:197` — `Rec_OwnershipTrans.SETFILTER("Line No.", '<>%1', "Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:198` — `Rec_OwnershipTrans.SETRANGE("Item No.", "Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:199` — `Rec_OwnershipTrans.SETRANGE("Document No.", "Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:200` — `Rec_OwnershipTrans.SETRANGE("Posting Date", "Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:201` — `Rec_OwnershipTrans.SETFILTER("Transfer-from Owner", '<>%1', '');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:202` — `Rec_OwnershipTrans.SETRANGE("Transfer-to Owner", '');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:208` — `Rec_OwnershipTrans.SETRANGE("Transfer-from Owner", '');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:209` — `Rec_OwnershipTrans.SETFILTER("Transfer-to Owner", '<>%1', '');`
- **error** — IF (Dec_QtyFrom <> Dec_QtyTo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:216-217` — `ERROR('Quantity must be Balance for Item %1 Doc No. %2 Posting Date %3',Rec_OwnershipTrans."Item No.",
              Rec_OwnershipTrans."Document No.",Rec_OwnershipTrans."Posting Date");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:221` — `EXIT(TRUE);`

---

### Codeunit 50051.CekQuantity

- Depth: 0
- Call path: Codeunit 50051.CekQuantity
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 27

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 27 | READ | 8 |
| Table 5404 | READ | 6 |
| Table 83 | READ | 9 |

**Source-level effects by branch**

- **error** — IF (IsLocOwnership
        AND (pOwner = '' )
        AND NOT SkipBlankOwner) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:379` — `ERROR('Owner cannot be blank');`
- **record_filter** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:385` — `tItem.RESET;`
- **record_lookup** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:386` — `tItem.GET(pItemNo);`
- **record_filter** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:387` — `tItem.SETRANGE("Location Filter", pLocationCode);`
- **record_calculation** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:388-396` — `tItem.CALCFIELDS(
          Inventory
          ,"Qty. on Sales Order"
          ,"Trans. Ord. Shipment (Qty.)"
          ,"Qty. On Purchase Return"
          ,"Qty P2B Line (Item Journal)"
          ,"Qty P2B Line (Other)"
          ,"Qty. On Ownshp. Transfer"
          );`
- **record_filter** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:404` — `tItem.RESET;`
- **record_lookup** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:405` — `tItem.GET(pItemNo);`
- **record_filter** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:406` — `tItem.SETRANGE("Location Filter", pLocationCode);`
- **record_filter** — IF (NOT IsLocOwnership) ELSE → IF (NOT SkipBlankOwner) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:408` — `tItem.SETRANGE("Owner Filter", pOwner);`
- **record_calculation** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:410-418` — `tItem.CALCFIELDS(
          "Qty. On Ownshp. Ledg. Entry"
          ,"Qty. on Sales Order"
          ,"Trans. Ord. Shipment (Qty.)"
          ,"Qty. On Purchase Return"
          ,"Qty P2B Line (Item Journal)"
          ,"Qty P2B Line (Other)"
          ,"Qty. On Ownshp. Transfer"
          );`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:445` — `tIJL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:446` — `tIJL.SETCURRENTKEY("Journal Template Name","Entry Type","Item No.","Location Code",Owner,"Quantity (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:447` — `tIJL.SETFILTER("Journal Template Name",'<>%1&<>%2', 'PHYS. INVE', 'REVALUATIO');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:448` — `tIJL.SETRANGE("Entry Type", tIJL."Entry Type"::"Negative Adjmt.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:449` — `tIJL.SETRANGE("Item No.", pItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:450` — `tIJL.SETRANGE("Location Code", pLocationCode);`
- **record_filter** — IF (IsLocOwnership) THEN → IF (NOT SkipBlankOwner) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:453` — `tIJL.SETRANGE(Owner, pOwner);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:459` — `tIJL.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:485` — `tIUoM.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:486` — `tIUoM.SETRANGE("Item No.", pItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:487` — `tIUoM.SETRANGE(Code, pUoMCode);`
- **error** — IF (tIUoM.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:491` — `ERROR('Unit of Measure Code invalid ...');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:494` — `tIUoM.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:495` — `tIUoM.SETRANGE("Item No.", pItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:496` — `tIUoM.SETRANGE(Code, pxUoMCode);`
- **error** — IF (tIUoM.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:500` — `ERROR('Unit of Measure Code invalid ...');`
- **record_calculation** — IF ((tItem."Allow Negative Availability") AND (pTransType = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:577` — `tItem.CALCFIELDS("Qty. on Purch. Order");`

---

### Codeunit 50051.CheckName

- Depth: 0
- Call path: Codeunit 50051.CheckName
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50036 | READ | 3 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1458` — `Rec_UserSetup.GET(USERID);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1460` — `Rec_OwnJnlBatch.GET(CurrentOwnBatchName);`
- **record_filter** — IF ((Rec_UserSetup."Journal Template Filter" <> Rec_UserSetup."Journal Template Filter"::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1462` — `Rec_OwnJnlBatch.SETRANGE("Journal Template Filter", Rec_UserSetup."Journal Template Filter");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1463` — `Rec_OwnJnlBatch.FINDFIRST;`

---

### Codeunit 50051.CreateBarcodeDetail

- Depth: 0
- Call path: Codeunit 50051.CreateBarcodeDetail
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50051.CreateBMPHeader

- Depth: 0
- Call path: Codeunit 50051.CreateBMPHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50051.EncodeCode39

- Depth: 0
- Call path: Codeunit 50051.EncodeCode39
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:666` — `lrecTmpAPT.DELETEALL;`
- **error** — IF (NOT (pintSize IN [1,2,3,4,5])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:671` — `ERROR(txcErrorSize);`
- **record_filter** — IF (pblnCheckDigit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:677-679` — `FOR lintCount1 := 1 TO STRLEN(pcodBarcode) DO
        BEGIN
          lrecTmpAPT.RESET;`
- **record_filter** — IF (pblnCheckDigit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:680` — `lrecTmpAPT.SETRANGE(Code10_1, FORMAT(pcodBarcode[lintCount1]));`
- **record_lookup** — IF (pblnCheckDigit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:681` — `lrecTmpAPT.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:692` — `lrecTmpAPT.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:693` — `lrecTmpAPT.SETRANGE(Code10_1, '*');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:694` — `lrecTmpAPT.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:705` — `lrecTmpAPT.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:707` — `lrecTmpAPT.SETFILTER(Code10_1, '=%1', FORMAT(pcodBarcode[lintCount1]));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:708` — `lrecTmpAPT.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:717` — `lrecTmpAPT.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:718` — `lrecTmpAPT.SETRANGE(Code10_1, '*');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:719` — `lrecTmpAPT.FIND('-');`

---

### Codeunit 50051.GetLocFilterFromWhseEmployee

- Depth: 0
- Call path: Codeunit 50051.GetLocFilterFromWhseEmployee
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7301 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:311` — `WhsEmply.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:312` — `WhsEmply.SETRANGE("User ID", CurrUserID);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:323` — `EXIT(tempText);`

---

### Codeunit 50051.InitCode39

- Depth: 0
- Call path: Codeunit 50051.InitCode39
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 44

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:842` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:851` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:860` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:869` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:878` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:887` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:896` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:905` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:914` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:923` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:932` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:941` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:950` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:959` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:968` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:977` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:986` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:995` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1004` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1013` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1022` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1031` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1040` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1049` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1058` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1067` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1076` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1085` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1094` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1103` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1112` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1121` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1130` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1139` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1148` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1157` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1166` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1175` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1184` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1193` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1202` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1211` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1220` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1229` — `_tmpAPT.INSERT;`

---

### Codeunit 50051.LookUpOwnerGlobal

- Depth: 0
- Call path: Codeunit 50051.LookUpOwnerGlobal
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 349 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:598` — `tDV.SETRANGE("Dimension Code",'OWNERSHIP');`

---

### Codeunit 50051.NewCekQuantity

- Depth: 0
- Call path: Codeunit 50051.NewCekQuantity
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 27

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 27 | READ | 7 |
| Table 5404 | READ | 6 |
| Table 83 | READ | 9 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1277` — `tLocation.GET(pLocationCode);`
- **error** — IF (IsLocOwnership
        AND (pOwner = '' )
        AND NOT SkipBlankOwner) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1284` — `ERROR('Owner cannot be blank');`
- **record_filter** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1290` — `tItem.RESET;`
- **record_lookup** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1291` — `tItem.GET(pItemNo);`
- **record_filter** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1292` — `tItem.SETRANGE("Location Filter", pLocationCode);`
- **record_calculation** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1293-1301` — `tItem.CALCFIELDS(
          Inventory
          ,"Qty. on Sales Order"
          ,"Trans. Ord. Shipment (Qty.)"
          ,"Qty. On Purchase Return"
          ,"Qty P2B Line (Item Journal)"
          ,"Qty P2B Line (Other)"
          ,"Qty. On Ownshp. Transfer"
          );`
- **record_filter** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1309` — `tItem.RESET;`
- **record_lookup** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1310` — `tItem.GET(pItemNo);`
- **record_filter** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1311` — `tItem.SETRANGE("Location Filter", pLocationCode);`
- **record_filter** — IF (NOT IsLocOwnership) ELSE → IF (NOT SkipBlankOwner) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1313` — `tItem.SETRANGE("Owner Filter", pOwner);`
- **record_calculation** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1315-1323` — `tItem.CALCFIELDS(
          "Qty. On Ownshp. Ledg. Entry"
          ,"Qty. on Sales Order"
          ,"Trans. Ord. Shipment (Qty.)"
          ,"Qty. On Purchase Return"
          ,"Qty P2B Line (Item Journal)"
          ,"Qty P2B Line (Other)"
          ,"Qty. On Ownshp. Transfer"
          );`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1341` — `tIJL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1342` — `tIJL.SETCURRENTKEY("Journal Template Name","Entry Type","Item No.","Location Code",Owner,"Quantity (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1343` — `tIJL.SETFILTER("Journal Template Name",'<>%1&<>%2', 'PHYS. INVE', 'REVALUATIO');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1344` — `tIJL.SETRANGE("Entry Type", tIJL."Entry Type"::"Negative Adjmt.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1345` — `tIJL.SETRANGE("Item No.", pItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1346` — `tIJL.SETRANGE("Location Code", pLocationCode);`
- **record_filter** — IF (IsLocOwnership) THEN → IF (NOT SkipBlankOwner) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1349` — `tIJL.SETRANGE(Owner, pOwner);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1354` — `tIJL.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1366` — `tIUoM.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1367` — `tIUoM.SETRANGE("Item No.", pItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1368` — `tIUoM.SETRANGE(Code, pUoMCode);`
- **error** — IF (tIUoM.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1372` — `ERROR('Unit of Measure Code invalid ...');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1375` — `tIUoM.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1376` — `tIUoM.SETRANGE("Item No.", pItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1377` — `tIUoM.SETRANGE(Code, pxUoMCode);`
- **error** — IF (tIUoM.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1381` — `ERROR('Unit of Measure Code invalid ...');`

---

### Codeunit 50051.OpenJnl

- Depth: 0
- Call path: Codeunit 50051.OpenJnl
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50037 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:30` — `Rec_OwnTransfer.SETRANGE("Journal Batch Name", Cod_CurrentOwnBatchName);`

---

### Codeunit 50051.PostingOwnershipTransfer

- Depth: 0
- Call path: Codeunit 50051.PostingOwnershipTransfer
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50035 | INSERT | 2 |
| Table 50035 | READ | 1 |
| Table 50036 | READ | 1 |
| Table 50035 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:70` — `EXIT;`
- **exit** — IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:73` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:78` — `Rec_OLE.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:87-90` — `REPEAT
          IF Quantity <> 0 THEN
          BEGIN
            Rec_OJB.GET("Journal Batch Name");`
- **record_write** — IF ("Transfer-from Owner" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:116` — `Rec_OLE.INSERT;`
- **record_write** — IF ("Transfer-from Owner" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:135` — `Rec_OLE.INSERT;`

---

### Codeunit 50051.SetName

- Depth: 0
- Call path: Codeunit 50051.SetName
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50037 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:1471` — `tOwnTransfer.SETRANGE("Journal Batch Name", CurrentOwnBatchName);`

---

### Codeunit 50051.TempUpdateItemTracking

- Depth: 0
- Call path: Codeunit 50051.TempUpdateItemTracking
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | MODIFY | 1 |
| Table 337 | MODIFY | 1 |
| Table 27 | READ | 1 |
| Table 32 | READ | 2 |
| Table 337 | READ | 5 |
| Table 37 | READ | 4 |
| Table 7317 | READ | 3 |
| Table 32 | WRITE | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:252` — `tWRL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:253` — `tWRL.SETRANGE("No.", tWRH."No.");`
- **record_filter** — IF (tWRL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:255-258` — `REPEAT
        IF (tWRL."Source Type" = 37) THEN //SALES LINE - RETURN RECEIPT
        BEGIN
          tSL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:259` — `tSL.SETRANGE("Document Type", tWRL."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:260` — `tSL.SETRANGE("Document No.", tWRL."Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:261` — `tSL.SETRANGE("Line No.", tWRL."Source Line No.");`
- **record_lookup** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:266` — `tItem.GET(tWRL."Item No.");`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:269` — `tILE.RESET;`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:270` — `tILE.SETRANGE("Entry No.", tSL."Appl.-from Item Entry");`
- **record_write** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN → IF ((tILE."Lot No." = '') AND (tILE."Expiration Date" = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:277` — `tILE.MODIFY;`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:280` — `tRE.RESET;`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:281` — `tRE.SETRANGE("Source Type", tWRL."Source Type");`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:282` — `tRE.SETRANGE("Source Subtype", tWRL."Source Subtype");`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:283` — `tRE.SETRANGE("Source ID", tWRL."Source No.");`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:284` — `tRE.SETRANGE("Source Ref. No.", tWRL."Source Line No.");`
- **record_write** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN → IF (tRE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:290` — `tRE.MODIFY;`

---

### Codeunit 50051.ValidateOwnerField

- Depth: 0
- Call path: Codeunit 50051.ValidateOwnerField
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **error** — IF (pLocationCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:231` — `ERROR('Location Code cannot be blank');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:233` — `tLoc.GET(pLocationCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:234` — `tLoc.TESTFIELD(Ownership,TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:235` — `EXIT(TRUE);`

---

### Codeunit 50051.ValidateOwnerTransferField

- Depth: 0
- Call path: Codeunit 50051.ValidateOwnerTransferField
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT (tLoc[1].Ownership OR tLoc[2].Ownership)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50051.txt:613` — `ERROR(FORMAT(TxtErr001),pFromLocation, pToLocation);`

---

### Codeunit 396.GetNextNo

- Depth: 1
- Call path: Codeunit 50051.PostingOwnershipTransfer → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 396.SaveNoSeries

- Depth: 1
- Call path: Codeunit 50051.PostingOwnershipTransfer → Codeunit 396.SaveNoSeries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | MODIFY | 1 |
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (LastNoSeriesLine."Series Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:336` — `LastNoSeriesLine.MODIFY;`

---

### Codeunit 396.GetNextNo3

- Depth: 2
- Call path: Codeunit 50051.PostingOwnershipTransfer → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | MODIFY | 1 |
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | VALIDATE | 1 |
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

### Codeunit 396.IncrementNoText

- Depth: 3
- Call path: Codeunit 50051.PostingOwnershipTransfer → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.SetNoSeriesLineFilter

- Depth: 3
- Call path: Codeunit 50051.PostingOwnershipTransfer → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.SetNoSeriesLineFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:343` — `NoSeriesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:344` — `NoSeriesLine.SETCURRENTKEY("Series Code","Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:345` — `NoSeriesLine.SETRANGE("Series Code",NoSeriesCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:346` — `NoSeriesLine.SETRANGE("Starting Date",0D,StartDate);`
- **record_filter** — IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:348` — `NoSeriesLine.SETRANGE("Starting Date",NoSeriesLine."Starting Date");`
- **record_filter** — IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:349` — `NoSeriesLine.SETRANGE(Open,TRUE);`

---

### Codeunit 396.GetIntegerPos

- Depth: 4
- Call path: Codeunit 50051.PostingOwnershipTransfer → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.GetIntegerPos
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.ReplaceNoText

- Depth: 4
- Call path: Codeunit 50051.PostingOwnershipTransfer → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.ReplaceNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo) > 20) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:445-447` — `ERROR(
          Text010,
          No);`

---

## 4. Condition-to-data lineage

### Codeunit 50051.AddWmsLog

IF condition: AllPurpTbl.FINDLAST
- Source: Codeunit50051.txt:630
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AllPurpTbl.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.BatchSelection

IF condition: (Rec_US."Journal Template Filter" <> Rec_US."Journal Template Filter"::" ")
- Source: Codeunit50051.txt:45
- Table field references:
  - Rec_US -> Table 91 (User Setup).Journal Template Filter [Field 50006, Option]
- Option member: Journal Template Filter:: - unverified; allowed values: [, ACCOUNTING, SALES ADMIN, WAREHOUSE, PURCHASING]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_US."Journal Template Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_OJB.FINDFIRST
- Source: Codeunit50051.txt:52
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Rec_US."Journal Template Filter" <> Rec_US."Journal Template Filter"::" ")) = True
    - Unresolved incoming values: Rec_OJB.FINDFIRST
  - Incoming path 2: IF ((Rec_US."Journal Template Filter" <> Rec_US."Journal Template Filter"::" ")) = False
    - Unresolved incoming values: Rec_OJB.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.CekPostOwnTransfer

IF condition: Rec_Location.Ownership
- Source: Codeunit50051.txt:167
- Table field references:
  - Rec_Location -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_Location.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')
- Source: Codeunit50051.txt:175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Location.Ownership) = True
  - Incoming path 2: IF (Rec_Location.Ownership) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "P2B Document No." <> ''
- Source: Codeunit50051.txt:179
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True
  - Incoming path 2: IF (Rec_Location.Ownership) = False -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True
  - Incoming path 3: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_OLE.FINDFIRST
- Source: Codeunit50051.txt:183
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True
    - Unresolved incoming values: Rec_OLE.FINDFIRST
  - Incoming path 2: IF (Rec_Location.Ownership) = False -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True
    - Unresolved incoming values: Rec_OLE.FINDFIRST
  - Incoming path 3: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = False -> IF ("P2B Document No." <> '') = True
    - Unresolved incoming values: Rec_OLE.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Transfer-from Owner" <> ''
- Source: Codeunit50051.txt:190
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True
  - Incoming path 2: IF (Rec_Location.Ownership) = False -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True
  - Incoming path 3: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = False -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Transfer-to Owner" <> ''
- Source: Codeunit50051.txt:192
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True -> IF ("Transfer-from Owner" <> '') = False
  - Incoming path 2: IF (Rec_Location.Ownership) = False -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True -> IF ("Transfer-from Owner" <> '') = False
  - Incoming path 3: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = False -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True -> IF ("Transfer-from Owner" <> '') = False
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_OwnershipTrans.FINDSET
- Source: Codeunit50051.txt:203
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True -> IF ("Transfer-from Owner" <> '') = True
    - Unresolved incoming values: Rec_OwnershipTrans.FINDSET
  - Incoming path 2: IF (Rec_Location.Ownership) = False -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True -> IF ("Transfer-from Owner" <> '') = True
    - Unresolved incoming values: Rec_OwnershipTrans.FINDSET
  - Incoming path 3: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = False -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True -> IF ("Transfer-from Owner" <> '') = True
    - Unresolved incoming values: Rec_OwnershipTrans.FINDSET
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_OwnershipTrans.FINDSET
- Source: Codeunit50051.txt:210
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True -> IF ("Transfer-from Owner" <> '') = True -> IF (Rec_OwnershipTrans.FINDSET) = True
    - Unresolved incoming values: Rec_OwnershipTrans.FINDSET
  - Incoming path 2: IF (Rec_Location.Ownership) = False -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True -> IF ("Transfer-from Owner" <> '') = True -> IF (Rec_OwnershipTrans.FINDSET) = True
    - Unresolved incoming values: Rec_OwnershipTrans.FINDSET
  - Incoming path 3: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = False -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True -> IF ("Transfer-from Owner" <> '') = True -> IF (Rec_OwnershipTrans.FINDSET) = True
    - Unresolved incoming values: Rec_OwnershipTrans.FINDSET
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dec_QtyFrom <> Dec_QtyTo
- Source: Codeunit50051.txt:215
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Dec_QtyFrom := Quantity (source line 191)
      - Upstream Quantity has no tracked assignment on this path
    - Dec_QtyTo := 0 (source line 189)
  - Incoming path 2: CASE 
    - Dec_QtyFrom := Quantity (source line 191)
      - Upstream Quantity has no tracked assignment on this path
    - Dec_QtyTo := 0 (source line 189)
  - Incoming path 3: CASE 
    - Dec_QtyFrom := Quantity (source line 191)
      - Upstream Quantity has no tracked assignment on this path
    - Dec_QtyTo := 0 (source line 189)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.CekQuantity

IF condition: tLocation.GET(pLocationCode)
- Source: Codeunit50051.txt:372
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner
- Source: Codeunit50051.txt:375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tLocation.GET(pLocationCode)) = True
    - IsLocOwnership := tLocation.Ownership (source line 373)
      - Upstream tLocation.Ownership has no tracked assignment on this path
    - Unresolved incoming values: pOwner, SkipBlankOwner
  - Incoming path 2: IF (tLocation.GET(pLocationCode)) = False
    - IsLocOwnership := tLocation.Ownership (source line 373)
      - Upstream tLocation.Ownership has no tracked assignment on this path
    - Unresolved incoming values: pOwner, SkipBlankOwner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsLocOwnership
- Source: Codeunit50051.txt:381
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True
    - Unresolved incoming values: IsLocOwnership
  - Incoming path 2: IF (tLocation.GET(pLocationCode)) = False -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True
    - Unresolved incoming values: IsLocOwnership
  - Incoming path 3: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False
    - IsLocOwnership := tLocation.Ownership (source line 373)
      - Upstream tLocation.Ownership has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SkipBlankOwner
- Source: Codeunit50051.txt:407
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = False
    - Unresolved incoming values: SkipBlankOwner
  - Incoming path 2: IF (tLocation.GET(pLocationCode)) = False -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = False
    - Unresolved incoming values: SkipBlankOwner
  - Incoming path 3: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = False
    - Unresolved incoming values: SkipBlankOwner
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (pTransType = 1)
- Source: Codeunit50051.txt:425
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True
    - Unresolved incoming values: pTransType
  - Incoming path 2: IF (tLocation.GET(pLocationCode)) = False -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True
    - Unresolved incoming values: pTransType
  - Incoming path 3: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True
    - Unresolved incoming values: pTransType
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (pTransType = 2)
- Source: Codeunit50051.txt:431
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF ((pTransType = 1)) = True
    - Unresolved incoming values: pTransType
  - Incoming path 2: IF (tLocation.GET(pLocationCode)) = False -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF ((pTransType = 1)) = True
    - Unresolved incoming values: pTransType
  - Incoming path 3: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True -> IF ((pTransType = 1)) = True
    - Unresolved incoming values: pTransType
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (pTransType = 3)
- Source: Codeunit50051.txt:440
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF ((pTransType = 1)) = True -> IF ((pTransType = 2)) = True
    - Unresolved incoming values: pTransType
  - Incoming path 2: IF (tLocation.GET(pLocationCode)) = False -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF ((pTransType = 1)) = True -> IF ((pTransType = 2)) = True
    - Unresolved incoming values: pTransType
  - Incoming path 3: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True -> IF ((pTransType = 1)) = True -> IF ((pTransType = 2)) = True
    - Unresolved incoming values: pTransType
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsLocOwnership
- Source: Codeunit50051.txt:451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF ((pTransType = 1)) = True -> IF ((pTransType = 2)) = True -> IF ((pTransType = 3)) = True
    - Unresolved incoming values: IsLocOwnership
  - Incoming path 2: IF (tLocation.GET(pLocationCode)) = False -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF ((pTransType = 1)) = True -> IF ((pTransType = 2)) = True -> IF ((pTransType = 3)) = True
    - Unresolved incoming values: IsLocOwnership
  - Incoming path 3: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True -> IF ((pTransType = 1)) = True -> IF ((pTransType = 2)) = True -> IF ((pTransType = 3)) = True
    - Unresolved incoming values: IsLocOwnership
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SkipBlankOwner
- Source: Codeunit50051.txt:452
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF ((pTransType = 1)) = True -> IF ((pTransType = 2)) = True -> IF ((pTransType = 3)) = True -> IF (IsLocOwnership) = True
    - Unresolved incoming values: SkipBlankOwner
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF ((pTransType = 1)) = True -> IF ((pTransType = 2)) = True -> IF ((pTransType = 3)) = True -> IF (IsLocOwnership) = True
    - Unresolved incoming values: SkipBlankOwner
  - Incoming path 3: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True -> IF ((pTransType = 1)) = True -> IF ((pTransType = 2)) = True -> IF ((pTransType = 3)) = True -> IF (IsLocOwnership) = True
    - Unresolved incoming values: SkipBlankOwner
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tIJL.FINDFIRST
- Source: Codeunit50051.txt:462
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: tIJL.FINDFIRST
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: tIJL.FINDFIRST
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: tIJL.FINDFIRST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tIJL.CALCSUMS("Quantity (Base)")
- Source: Codeunit50051.txt:464
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (tIJL.FINDFIRST) = True
  - Incoming path 2: CASE  -> CASE  -> IF (tIJL.FINDFIRST) = True
  - Incoming path 3: CASE  -> CASE  -> IF (tIJL.FINDFIRST) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (pTransType = 4)
- Source: Codeunit50051.txt:468
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (tIJL.FINDFIRST) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True -> CASE  -> CASE 
    - Unresolved incoming values: pTransType
  - Incoming path 2: CASE  -> CASE  -> IF (tIJL.FINDFIRST) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True -> CASE  -> CASE 
    - Unresolved incoming values: pTransType
  - Incoming path 3: CASE  -> CASE  -> IF (tIJL.FINDFIRST) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True -> CASE  -> CASE 
    - Unresolved incoming values: pTransType
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (pTransType = 5)
- Source: Codeunit50051.txt:477
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tIJL.FINDFIRST) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True -> CASE  -> CASE  -> IF ((pTransType = 4)) = True -> CASE 
    - Unresolved incoming values: pTransType
  - Incoming path 2: IF (tIJL.FINDFIRST) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True -> CASE  -> CASE  -> IF ((pTransType = 4)) = True -> CASE 
    - Unresolved incoming values: pTransType
  - Incoming path 3: IF (tIJL.FINDFIRST) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True -> CASE  -> CASE  -> IF ((pTransType = 4)) = True -> CASE 
    - Unresolved incoming values: pTransType
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tIUoM.FINDFIRST
- Source: Codeunit50051.txt:488
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((pTransType = 4)) = True -> CASE  -> IF ((pTransType = 5)) = True -> CASE 
    - Unresolved incoming values: tIUoM.FINDFIRST
  - Incoming path 2: CASE  -> CASE  -> IF ((pTransType = 4)) = True -> CASE  -> IF ((pTransType = 5)) = True -> CASE 
    - Unresolved incoming values: tIUoM.FINDFIRST
  - Incoming path 3: CASE  -> CASE  -> IF ((pTransType = 4)) = True -> CASE  -> IF ((pTransType = 5)) = True -> CASE 
    - Unresolved incoming values: tIUoM.FINDFIRST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tIUoM.FINDFIRST
- Source: Codeunit50051.txt:497
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((pTransType = 4)) = True -> CASE  -> IF ((pTransType = 5)) = True -> CASE  -> IF (tIUoM.FINDFIRST) = True -> CASE 
    - Unresolved incoming values: tIUoM.FINDFIRST
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: tIUoM.FINDFIRST
  - Incoming path 3: IF ((pTransType = 4)) = True -> CASE  -> IF ((pTransType = 5)) = True -> CASE  -> IF (tIUoM.FINDFIRST) = True -> CASE 
    - Unresolved incoming values: tIUoM.FINDFIRST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (pTransType = 6)
- Source: Codeunit50051.txt:506
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: pTransType
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: pTransType
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: pTransType
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Q_Base - Q_xBase) <= 0)
- Source: Codeunit50051.txt:517
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 489)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 498)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
  - Incoming path 2: CASE  -> CASE 
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 489)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 498)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE 
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 489)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 498)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Q_Base - Q_xBase) > 0)           AND ((Q_ItemLedgerEntry             + Q_OwnershipLedgerEntry             - Q_SalesLine             - Q_PurchaseLine             - Q_TransferLine             - Q_ItemJournalLine             - Q_P2BLine    …
- Source: Codeunit50051.txt:531
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (((Q_Base - Q_xBase) <= 0)) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 489)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 498)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_P2BLine := Q_P2BLine - pxQuantity (source line 481)
      - Depends on Q_P2BLine assigned Q_P2BLine - pxQuantity at line 481
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_OwnershipTransfer := Q_OwnershipTransfer - pxQuantity (source line 510)
      - Depends on Q_OwnershipTransfer assigned Q_OwnershipTransfer - pxQuantity at line 510
      - Upstream pxQuantity has no tracked assignment on this path
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 2: CASE  -> CASE  -> IF (((Q_Base - Q_xBase) <= 0)) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 489)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 498)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_P2BLine := Q_P2BLine - pxQuantity (source line 481)
      - Depends on Q_P2BLine assigned Q_P2BLine - pxQuantity at line 481
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_OwnershipTransfer := Q_OwnershipTransfer - pxQuantity (source line 510)
      - Depends on Q_OwnershipTransfer assigned Q_OwnershipTransfer - pxQuantity at line 510
      - Upstream pxQuantity has no tracked assignment on this path
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 3: CASE  -> CASE  -> IF (((Q_Base - Q_xBase) <= 0)) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 489)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 498)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_P2BLine := Q_P2BLine - pxQuantity (source line 481)
      - Depends on Q_P2BLine assigned Q_P2BLine - pxQuantity at line 481
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_OwnershipTransfer := Q_OwnershipTransfer - pxQuantity (source line 510)
      - Depends on Q_OwnershipTransfer assigned Q_OwnershipTransfer - pxQuantity at line 510
      - Upstream pxQuantity has no tracked assignment on this path
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Q_Base - Q_xBase) > 0)             AND ((Q_ItemLedgerEntry               + Q_OwnershipLedgerEntry               - Q_SalesLine               - Q_PurchaseLine               - Q_TransferLine               - Q_ItemJournalLine               -…
- Source: Codeunit50051.txt:544
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (((Q_Base - Q_xBase) <= 0)) = False -> IF (((Q_Base - Q_xBase) > 0)           AND ((Q_ItemLedgerEntry             + Q_OwnershipLedgerEntry    …) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 489)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 498)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_P2BLine := Q_P2BLine - pxQuantity (source line 481)
      - Depends on Q_P2BLine assigned Q_P2BLine - pxQuantity at line 481
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_OwnershipTransfer := Q_OwnershipTransfer - pxQuantity (source line 510)
      - Depends on Q_OwnershipTransfer assigned Q_OwnershipTransfer - pxQuantity at line 510
      - Upstream pxQuantity has no tracked assignment on this path
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 2: CASE  -> CASE  -> IF (((Q_Base - Q_xBase) <= 0)) = False -> IF (((Q_Base - Q_xBase) > 0)           AND ((Q_ItemLedgerEntry             + Q_OwnershipLedgerEntry    …) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 489)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 498)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_P2BLine := Q_P2BLine - pxQuantity (source line 481)
      - Depends on Q_P2BLine assigned Q_P2BLine - pxQuantity at line 481
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_OwnershipTransfer := Q_OwnershipTransfer - pxQuantity (source line 510)
      - Depends on Q_OwnershipTransfer assigned Q_OwnershipTransfer - pxQuantity at line 510
      - Upstream pxQuantity has no tracked assignment on this path
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 3: CASE  -> CASE  -> IF (((Q_Base - Q_xBase) <= 0)) = False -> IF (((Q_Base - Q_xBase) > 0)           AND ((Q_ItemLedgerEntry             + Q_OwnershipLedgerEntry    …) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 489)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 498)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_P2BLine := Q_P2BLine - pxQuantity (source line 481)
      - Depends on Q_P2BLine assigned Q_P2BLine - pxQuantity at line 481
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_OwnershipTransfer := Q_OwnershipTransfer - pxQuantity (source line 510)
      - Depends on Q_OwnershipTransfer assigned Q_OwnershipTransfer - pxQuantity at line 510
      - Upstream pxQuantity has no tracked assignment on this path
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tItem."Allow Negative Availability") AND (pTransType = 1)
- Source: Codeunit50051.txt:568
- Table field references:
  - tItem -> Table 27 (Item).Allow Negative Availability [Field 50051, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: tItem."Allow Negative Availability", pTransType
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: tItem."Allow Negative Availability", pTransType
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: tItem."Allow Negative Availability", pTransType
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: vQtyAvailable >= 0
- Source: Codeunit50051.txt:580
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((tItem."Allow Negative Availability") AND (pTransType = 1)) = True
    - vQtyAvailable := Q_ItemLedgerEntry         + Q_OwnershipLedgerEntry         - Q_SalesLine         - Q_PurchaseLine         - ABS(Q_TransferLine)         - Q_ItemJournalLine         - Q_P2BLine         - Q_OwnershipTransfer (source line 557)
      - Upstream Q_ItemLedgerEntry has no tracked assignment on this path
      - Upstream Q_OwnershipLedgerEntry has no tracked assignment on this path
  - Incoming path 2: CASE  -> CASE  -> IF ((tItem."Allow Negative Availability") AND (pTransType = 1)) = True
    - vQtyAvailable := Q_ItemLedgerEntry         + Q_OwnershipLedgerEntry         - Q_SalesLine         - Q_PurchaseLine         - ABS(Q_TransferLine)         - Q_ItemJournalLine         - Q_P2BLine         - Q_OwnershipTransfer (source line 557)
      - Upstream Q_ItemLedgerEntry has no tracked assignment on this path
      - Upstream Q_OwnershipLedgerEntry has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE  -> IF ((tItem."Allow Negative Availability") AND (pTransType = 1)) = True
    - vQtyAvailable := Q_ItemLedgerEntry         + Q_OwnershipLedgerEntry         - Q_SalesLine         - Q_PurchaseLine         - ABS(Q_TransferLine)         - Q_ItemJournalLine         - Q_P2BLine         - Q_OwnershipTransfer (source line 557)
      - Upstream Q_ItemLedgerEntry has no tracked assignment on this path
      - Upstream Q_OwnershipLedgerEntry has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.CheckName

IF condition: (Rec_UserSetup."Journal Template Filter" <> Rec_UserSetup."Journal Template Filter"::" ")
- Source: Codeunit50051.txt:1461
- Table field references:
  - Rec_UserSetup -> Table 91 (User Setup).Journal Template Filter [Field 50006, Option]
- Option member: Journal Template Filter:: - unverified; allowed values: [, ACCOUNTING, SALES ADMIN, WAREHOUSE, PURCHASING]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_UserSetup."Journal Template Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.CreateBarcodeDetail

IF condition: pblnVertical
- Source: Codeunit50051.txt:782
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pblnVertical
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ltxtByte = '1'
- Source: Codeunit50051.txt:788
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (pblnVertical) = True
    - Unresolved incoming values: ltxtByte
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ltxtByte = '1'
- Source: Codeunit50051.txt:809
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (pblnVertical) = True -> IF (ltxtByte = '1') = True
    - Unresolved incoming values: ltxtByte
  - Incoming path 2: IF (pblnVertical) = True -> IF (ltxtByte = '1') = False
    - Unresolved incoming values: ltxtByte
  - Incoming path 3: IF (pblnVertical) = False
    - Unresolved incoming values: ltxtByte
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.CreateBMPHeader

IF condition: pblnVertical
- Source: Codeunit50051.txt:745
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pblnVertical
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.EncodeCode39

IF condition: NOT (pintSize IN [1,2,3,4,5])
- Source: Codeunit50051.txt:670
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pintSize
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: pblnCheckDigit
- Source: Codeunit50051.txt:676
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (pintSize IN [1,2,3,4,5])) = True
    - Unresolved incoming values: pblnCheckDigit
  - Incoming path 2: IF (NOT (pintSize IN [1,2,3,4,5])) = False
    - Unresolved incoming values: pblnCheckDigit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.GetLocFilterFromWhseEmployee

IF condition: WhsEmply.FINDSET(FALSE,FALSE)
- Source: Codeunit50051.txt:313
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.LookUpOwnerGlobal

IF condition: PAGE.RUNMODAL(0,tDV) = ACTION::LookupOK
- Source: Codeunit50051.txt:599
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tDV, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.NewCekQuantity

IF condition: IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner
- Source: Codeunit50051.txt:1280
- Assignment provenance: path_specific; symbolic only, not evaluated
    - IsLocOwnership := tLocation.Ownership (source line 1278)
      - Upstream tLocation.Ownership has no tracked assignment on this path
    - Unresolved incoming values: pOwner, SkipBlankOwner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsLocOwnership
- Source: Codeunit50051.txt:1286
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True
    - Unresolved incoming values: IsLocOwnership
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False
    - IsLocOwnership := tLocation.Ownership (source line 1278)
      - Upstream tLocation.Ownership has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SkipBlankOwner
- Source: Codeunit50051.txt:1312
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = False
    - Unresolved incoming values: SkipBlankOwner
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = False
    - Unresolved incoming values: SkipBlankOwner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsLocOwnership
- Source: Codeunit50051.txt:1347
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True
    - Unresolved incoming values: IsLocOwnership
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True
    - Unresolved incoming values: IsLocOwnership
  - Incoming path 3: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = False -> IF (NOT SkipBlankOwner) = True
    - Unresolved incoming values: IsLocOwnership
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SkipBlankOwner
- Source: Codeunit50051.txt:1348
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True
    - Unresolved incoming values: SkipBlankOwner
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True
    - Unresolved incoming values: SkipBlankOwner
  - Incoming path 3: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = False -> IF (NOT SkipBlankOwner) = True -> IF (IsLocOwnership) = True
    - Unresolved incoming values: SkipBlankOwner
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tIJL.FIND('-')
- Source: Codeunit50051.txt:1356
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True
  - Incoming path 3: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = False -> IF (NOT SkipBlankOwner) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tIJL.CALCSUMS("Quantity (Base)")
- Source: Codeunit50051.txt:1358
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True
  - Incoming path 3: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = False -> IF (NOT SkipBlankOwner) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tIUoM.FIND('-')
- Source: Codeunit50051.txt:1369
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True
  - Incoming path 3: IF (NOT IsLocOwnership) = False -> IF (NOT SkipBlankOwner) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tIUoM.FIND('-')
- Source: Codeunit50051.txt:1378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True -> IF (tIUoM.FIND('-')) = True
  - Incoming path 2: IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True -> IF (tIUoM.FIND('-')) = True
  - Incoming path 3: IF (NOT SkipBlankOwner) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True -> IF (tIUoM.FIND('-')) = True
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (pxLocationCode=pLocationCode) AND (pxOwner=pOwner)
- Source: Codeunit50051.txt:1387
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: pxLocationCode, pLocationCode, pxOwner, pOwner
  - Incoming path 2: CASE 
    - Unresolved incoming values: pxLocationCode, pLocationCode, pxOwner, pOwner
  - Incoming path 3: CASE 
    - Unresolved incoming values: pxLocationCode, pLocationCode, pxOwner, pOwner
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))
- Source: Codeunit50051.txt:1395
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE 
    - Unresolved incoming values: pxLocationCode, pLocationCode, pxOwner, pOwner
  - Incoming path 2: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE 
    - Unresolved incoming values: pxLocationCode, pLocationCode, pxOwner, pOwner
  - Incoming path 3: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE 
    - Unresolved incoming values: pxLocationCode, pLocationCode, pxOwner, pOwner
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Q_Base - Q_xBase) <= 0)
- Source: Codeunit50051.txt:1397
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 1370)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 1379)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 1370)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 1379)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 1370)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 1379)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Q_Base - Q_xBase) > 0)             AND ((               //xTmpQty +                 Q_ItemLedgerEntry               + Q_OwnershipLedgerEntry               - Q_SalesLine               - Q_PurchaseLine               - Q_TransferLine       …
- Source: Codeunit50051.txt:1400
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True -> IF (((Q_Base - Q_xBase) <= 0)) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 1370)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 1379)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - xTmpQty := pxQuantity (source line 1388)
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_P2BLine := tItem."Qty P2B Line (Item Journal)" + tItem."Qty P2B Line (Other)" (source line 1363)
      - Upstream tItem."Qty P2B Line (Item Journal)" has no tracked assignment on this path
      - Upstream tItem."Qty P2B Line (Other)" has no tracked assignment on this path
    - 1 additional assignments omitted.
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 2: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True -> IF (((Q_Base - Q_xBase) <= 0)) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 1370)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 1379)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - xTmpQty := pxQuantity (source line 1388)
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_P2BLine := tItem."Qty P2B Line (Item Journal)" + tItem."Qty P2B Line (Other)" (source line 1363)
      - Upstream tItem."Qty P2B Line (Item Journal)" has no tracked assignment on this path
      - Upstream tItem."Qty P2B Line (Other)" has no tracked assignment on this path
    - 1 additional assignments omitted.
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 3: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True -> IF (((Q_Base - Q_xBase) <= 0)) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 1370)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 1379)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - xTmpQty := pxQuantity (source line 1388)
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_P2BLine := tItem."Qty P2B Line (Item Journal)" + tItem."Qty P2B Line (Other)" (source line 1363)
      - Upstream tItem."Qty P2B Line (Item Journal)" has no tracked assignment on this path
      - Upstream tItem."Qty P2B Line (Other)" has no tracked assignment on this path
    - 1 additional assignments omitted.
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Q_Base - Q_xBase) > 0)               AND ((                 //xTmpQty +                   Q_ItemLedgerEntry                 + Q_OwnershipLedgerEntry                 - Q_SalesLine                 - Q_PurchaseLine                 - Q_Trans…
- Source: Codeunit50051.txt:1415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True -> IF (((Q_Base - Q_xBase) <= 0)) = False -> IF (((Q_Base - Q_xBase) > 0)             AND ((               //xTmpQty +                 Q_ItemLedgerE…) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 1370)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 1379)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - xTmpQty := pxQuantity (source line 1388)
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_P2BLine := tItem."Qty P2B Line (Item Journal)" + tItem."Qty P2B Line (Other)" (source line 1363)
      - Upstream tItem."Qty P2B Line (Item Journal)" has no tracked assignment on this path
      - Upstream tItem."Qty P2B Line (Other)" has no tracked assignment on this path
    - 1 additional assignments omitted.
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 2: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True -> IF (((Q_Base - Q_xBase) <= 0)) = False -> IF (((Q_Base - Q_xBase) > 0)             AND ((               //xTmpQty +                 Q_ItemLedgerE…) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 1370)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 1379)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - xTmpQty := pxQuantity (source line 1388)
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_P2BLine := tItem."Qty P2B Line (Item Journal)" + tItem."Qty P2B Line (Other)" (source line 1363)
      - Upstream tItem."Qty P2B Line (Item Journal)" has no tracked assignment on this path
      - Upstream tItem."Qty P2B Line (Other)" has no tracked assignment on this path
    - 1 additional assignments omitted.
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 3: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True -> IF (((Q_Base - Q_xBase) <= 0)) = False -> IF (((Q_Base - Q_xBase) > 0)             AND ((               //xTmpQty +                 Q_ItemLedgerE…) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 1370)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 1379)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - xTmpQty := pxQuantity (source line 1388)
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_P2BLine := tItem."Qty P2B Line (Item Journal)" + tItem."Qty P2B Line (Other)" (source line 1363)
      - Upstream tItem."Qty P2B Line (Item Journal)" has no tracked assignment on this path
      - Upstream tItem."Qty P2B Line (Other)" has no tracked assignment on this path
    - 1 additional assignments omitted.
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.PostingOwnershipTransfer

IF condition: NOT CekPostOwnTransfer(Rec_OwnershipTransfer)
- Source: Codeunit50051.txt:69
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_OwnershipTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DIALOG.CONFIRM(Text50000, TRUE)
- Source: Codeunit50051.txt:72
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True
    - Unresolved incoming values: Text50000
  - Incoming path 2: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = False
    - Unresolved incoming values: Text50000
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_OLE.FINDLAST
- Source: Codeunit50051.txt:79
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True
    - Unresolved incoming values: Rec_OLE.FINDLAST
  - Incoming path 2: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = False -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True
    - Unresolved incoming values: Rec_OLE.FINDLAST
  - Incoming path 3: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = False
    - Unresolved incoming values: Rec_OLE.FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Txt_DocNo <> "Document No.")
- Source: Codeunit50051.txt:91
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True -> IF (Rec_OLE.FINDLAST) = True
    - Txt_DocNo := '' (source line 84)
  - Incoming path 2: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = False -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True -> IF (Rec_OLE.FINDLAST) = True
    - Txt_DocNo := '' (source line 84)
  - Incoming path 3: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = False -> IF (Rec_OLE.FINDLAST) = True
    - Txt_DocNo := '' (source line 84)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_OJB."No. Series" <> '')
- Source: Codeunit50051.txt:94
- Table field references:
  - Rec_OJB -> Table 50036 (Ownership Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True -> IF (Rec_OLE.FINDLAST) = True -> IF ((Txt_DocNo <> "Document No.")) = True
    - Unresolved incoming values: Rec_OJB."No. Series"
  - Incoming path 2: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = False -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True -> IF (Rec_OLE.FINDLAST) = True -> IF ((Txt_DocNo <> "Document No.")) = True
    - Unresolved incoming values: Rec_OJB."No. Series"
  - Incoming path 3: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = False -> IF (Rec_OLE.FINDLAST) = True -> IF ((Txt_DocNo <> "Document No.")) = True
    - Unresolved incoming values: Rec_OJB."No. Series"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Transfer-from Owner" <> ''
- Source: Codeunit50051.txt:98
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True -> IF (Rec_OLE.FINDLAST) = True -> IF ((Txt_DocNo <> "Document No.")) = True -> IF ((Rec_OJB."No. Series" <> '')) = True
  - Incoming path 2: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = False -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True -> IF (Rec_OLE.FINDLAST) = True -> IF ((Txt_DocNo <> "Document No.")) = True -> IF ((Rec_OJB."No. Series" <> '')) = True
  - Incoming path 3: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = False -> IF (Rec_OLE.FINDLAST) = True -> IF ((Txt_DocNo <> "Document No.")) = True -> IF ((Rec_OJB."No. Series" <> '')) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_OJB."No. Series" <> '')
- Source: Codeunit50051.txt:137
- Table field references:
  - Rec_OJB -> Table 50036 (Ownership Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True -> IF (Rec_OLE.FINDLAST) = True -> IF ((Txt_DocNo <> "Document No.")) = True -> IF ((Rec_OJB."No. Series" <> '')) = True -> IF ("Transfer-from Owner" <> '') = True
    - Unresolved incoming values: Rec_OJB."No. Series"
  - Incoming path 2: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = False -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True -> IF (Rec_OLE.FINDLAST) = True -> IF ((Txt_DocNo <> "Document No.")) = True -> IF ((Rec_OJB."No. Series" <> '')) = True -> IF ("Transfer-from Owner" <> '') = True
    - Unresolved incoming values: Rec_OJB."No. Series"
  - Incoming path 3: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = False -> IF (Rec_OLE.FINDLAST) = True -> IF ((Txt_DocNo <> "Document No.")) = True -> IF ((Rec_OJB."No. Series" <> '')) = True -> IF ("Transfer-from Owner" <> '') = True
    - Unresolved incoming values: Rec_OJB."No. Series"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.SetName

IF condition: tOwnTransfer.FINDFIRST
- Source: Codeunit50051.txt:1473
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tOwnTransfer.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.TempUpdateItemTracking

IF condition: tWRL.FIND('-')
- Source: Codeunit50051.txt:254
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FIND('-')
- Source: Codeunit50051.txt:262
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tWRL.FIND('-')) = True
  - Incoming path 2: IF (tWRL.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tSL."Appl.-from Item Entry" <> 0)
- Source: Codeunit50051.txt:264
- Table field references:
  - tSL -> Table 37 (Sales Line).Appl.-from Item Entry [Field 5811, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tWRL.FIND('-')) = True -> IF (tSL.FIND('-')) = True
    - Unresolved incoming values: tSL."Appl.-from Item Entry"
  - Incoming path 2: IF (tWRL.FIND('-')) = False -> IF (tSL.FIND('-')) = True
    - Unresolved incoming values: tSL."Appl.-from Item Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tItem."Item Tracking Code" <> '')
- Source: Codeunit50051.txt:267
- Table field references:
  - tItem -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tWRL.FIND('-')) = True -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True
    - Unresolved incoming values: tItem."Item Tracking Code"
  - Incoming path 2: IF (tWRL.FIND('-')) = False -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True
    - Unresolved incoming values: tItem."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tILE.FIND('-')
- Source: Codeunit50051.txt:271
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tWRL.FIND('-')) = True -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True -> IF ((tItem."Item Tracking Code" <> '')) = True
  - Incoming path 2: IF (tWRL.FIND('-')) = False -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True -> IF ((tItem."Item Tracking Code" <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tILE."Lot No." = '') AND (tILE."Expiration Date" = 0D)
- Source: Codeunit50051.txt:273
- Table field references:
  - tILE -> Table 32 (Item Ledger Entry).Lot No. [Field 6501, Code20]
  - tILE -> Table 32 (Item Ledger Entry).Expiration Date [Field 6503, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tWRL.FIND('-')) = True -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True -> IF ((tItem."Item Tracking Code" <> '')) = True -> IF (tILE.FIND('-')) = True
    - Unresolved incoming values: tILE."Lot No.", tILE."Expiration Date"
  - Incoming path 2: IF (tWRL.FIND('-')) = False -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True -> IF ((tItem."Item Tracking Code" <> '')) = True -> IF (tILE.FIND('-')) = True
    - Unresolved incoming values: tILE."Lot No.", tILE."Expiration Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tRE.FIND('-')
- Source: Codeunit50051.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tWRL.FIND('-')) = True -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True -> IF ((tItem."Item Tracking Code" <> '')) = True -> IF (tILE.FIND('-')) = True -> IF ((tILE."Lot No." = '') AND (tILE."Expiration Date" = 0D)) = True
  - Incoming path 2: IF (tWRL.FIND('-')) = False -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True -> IF ((tItem."Item Tracking Code" <> '')) = True -> IF (tILE.FIND('-')) = True -> IF ((tILE."Lot No." = '') AND (tILE."Expiration Date" = 0D)) = True
  - Incoming path 3: IF (tWRL.FIND('-')) = True -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True -> IF ((tItem."Item Tracking Code" <> '')) = True -> IF (tILE.FIND('-')) = True -> IF ((tILE."Lot No." = '') AND (tILE."Expiration Date" = 0D)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.ValidateOwnerField

IF condition: pLocationCode = ''
- Source: Codeunit50051.txt:230
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.ValidateOwnerTransferField

IF condition: NOT (tLoc[1].Ownership OR tLoc[2].Ownership)
- Source: Codeunit50051.txt:612
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tLoc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.SaveNoSeries

IF condition: LastNoSeriesLine."Series Code" <> ''
- Source: Codeunit396.txt:335
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastNoSeriesLine."Series Code"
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

### Codeunit 396.SetNoSeriesLineFilter

IF condition: StartDate = 0D
- Source: Codeunit396.txt:341
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine.FINDLAST
- Source: Codeunit396.txt:347
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate = 0D) = True
    - Unresolved incoming values: NoSeriesLine.FINDLAST
  - Incoming path 2: IF (StartDate = 0D) = False
    - Unresolved incoming values: NoSeriesLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetIntegerPos

IF condition: No <> ''
- Source: Codeunit396.txt:468
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsDigit
- Source: Codeunit396.txt:472
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True
    - Unresolved incoming values: IsDigit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndPos = 0
- Source: Codeunit396.txt:473
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True -> IF (IsDigit) = True
    - Unresolved incoming values: EndPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.ReplaceNoText

IF condition: StartPos > 1
- Source: Codeunit396.txt:434
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndPos < STRLEN(No)
- Source: Codeunit396.txt:436
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True
    - Unresolved incoming values: EndPos, No
  - Incoming path 2: IF (StartPos > 1) = False
    - Unresolved incoming values: EndPos, No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FixedLength > OldLength
- Source: Codeunit396.txt:440
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldLength > NewLength
- Source: Codeunit396.txt:442
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo) > 20
- Source: Codeunit396.txt:444
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 50023 — All_Purpose_Table | INSERT | 1 | 1 |
| Table 50035 — Ownership Ledger Entry | INSERT | 2 | 1 |
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 32 — Item Ledger Entry | MODIFY | 1 | 1 |
| Table 337 — Reservation Entry | MODIFY | 1 | 1 |
| Table 14 — Location | READ | 4 | 1 |
| Table 27 — Item | READ | 16 | 1 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 1 |
| Table 32 — Item Ledger Entry | READ | 2 | 1 |
| Table 337 — Reservation Entry | READ | 5 | 1 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 37 — Sales Line | READ | 4 | 1 |
| Table 50023 — All_Purpose_Table | READ | 3 | 1 |
| Table 50035 — Ownership Ledger Entry | READ | 4 | 1 |
| Table 50036 — Ownership Journal Batch | READ | 6 | 1 |
| Table 50037 — Ownership Transfer | READ | 16 | 1 |
| Table 5404 — Item Unit of Measure | READ | 12 | 1 |
| Table 5769 — Warehouse Setup | READ | 1 | 1 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 7301 — Warehouse Employee | READ | 6 | 1 |
| Table 7317 — Warehouse Receipt Line | READ | 3 | 1 |
| Table 83 — Item Journal Line | READ | 18 | 1 |
| Table 91 — User Setup | READ | 4 | 1 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 14 — Location | VAR | 5 | 1 |
| Table 27 — Item | VAR | 3 | 1 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 1 | 1 |
| Table 337 — Reservation Entry | VAR | 1 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 37 — Sales Line | VAR | 3 | 1 |
| Table 39 — Purchase Line | VAR | 2 | 1 |
| Table 50013 — P2B Header | VAR | 2 | 1 |
| Table 50014 — P2B Line | VAR | 2 | 1 |
| Table 50023 — All_Purpose_Table | VAR | 1 | 1 |
| Table 50035 — Ownership Ledger Entry | VAR | 2 | 1 |
| Table 50036 — Ownership Journal Batch | VAR | 3 | 1 |
| Table 50037 — Ownership Transfer | VAR | 5 | 1 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 1 |
| Table 5741 — Transfer Line | VAR | 2 | 1 |
| Table 5769 — Warehouse Setup | VAR | 1 | 1 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 7301 — Warehouse Employee | VAR | 2 | 1 |
| Table 7316 — Warehouse Receipt Header | VAR | 1 | 1 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 1 |
| Table 83 — Item Journal Line | VAR | 2 | 1 |
| Table 91 — User Setup | VAR | 3 | 1 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 32 — Item Ledger Entry | WRITE | 1 | 1 |
| Table 337 — Reservation Entry | WRITE | 1 | 1 |
| Table 50023 — All_Purpose_Table | WRITE | 1 | 1 |
| Table 50035 — Ownership Ledger Entry | WRITE | 2 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 50051.PostingOwnershipTransfer | CUSTOM | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 50051.PostingOwnershipTransfer | CUSTOM | Codeunit 396.SaveNoSeries | MODIFIED_STANDARD |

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

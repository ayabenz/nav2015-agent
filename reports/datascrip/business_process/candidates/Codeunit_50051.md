# NAV Business Process: Codeunit 50051

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50051`
- Maximum call depth: `2`
- Procedures discovered: `21`
- CALL edges: `8`
- Procedures with condition analysis: `21`
- Table metadata loaded: `29`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 21 |
| Call edges | 8 |
| Tables referenced | 28 |
| Unresolved call targets | 0 |
| Table usage READ | 142 |
| Table usage VAR | 57 |
| Table usage WRITE | 8 |
| Source effect error | 16 |
| Source effect exit | 12 |
| Source effect message | 1 |
| Source effect record_calculation | 5 |
| Source effect record_filter | 86 |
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
| Table 50023 | READ | 3 |
| Table 50023 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980756` — `AllPurpTbl.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980757` — `AllPurpTbl.SETRANGE(Table_Type, Tipe);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980758` — `AllPurpTbl.SETRANGE(Text50_1, DocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980764` — `AllPurpTbl.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980777` — `AllPurpTbl.INSERT;`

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
  - Evidence: `AllObjects.txt:2980171` — `Rec_US.GET(USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980173` — `Rec_OJB.RESET;`
- **record_filter** — IF ((Rec_US."Journal Template Filter" <> Rec_US."Journal Template Filter"::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980177` — `Rec_OJB.SETRANGE("Journal Template Filter" ,Rec_US."Journal Template Filter");`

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
  - Evidence: `AllObjects.txt:2980295` — `Rec_Location.GET("Location Code");`
- **record_validation** — IF (Rec_Location.Ownership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980297` — `Rec_Location.TESTFIELD(Ownership,TRUE);`
- **error** — IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980305` — `ERROR('Transfer-from Owner dan Transfer-to Owner hanya boleh diisi salah satu.');`
- **record_filter** — IF ("P2B Document No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980309` — `Rec_OLE.RESET;`
- **record_filter** — IF ("P2B Document No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980310` — `Rec_OLE.SETCURRENTKEY("P2B Doc No.");`
- **record_filter** — IF ("P2B Document No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980311` — `Rec_OLE.SETRANGE("P2B Doc No.", "P2B Document No.");`
- **error** — IF ("P2B Document No." <> '') THEN → IF (Rec_OLE.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980313` — `ERROR('Ownership Ledger Entry dengan No. P2B %1 sudah pernah diposting.', "P2B Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980324` — `Rec_OwnershipTrans.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980325` — `Rec_OwnershipTrans.SETRANGE("Journal Batch Name", "Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980326` — `Rec_OwnershipTrans.SETFILTER("Line No.", '<>%1', "Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980327` — `Rec_OwnershipTrans.SETRANGE("Item No.", "Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980328` — `Rec_OwnershipTrans.SETRANGE("Document No.", "Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980329` — `Rec_OwnershipTrans.SETRANGE("Posting Date", "Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980330` — `Rec_OwnershipTrans.SETFILTER("Transfer-from Owner", '<>%1', '');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980331` — `Rec_OwnershipTrans.SETRANGE("Transfer-to Owner", '');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980337` — `Rec_OwnershipTrans.SETRANGE("Transfer-from Owner", '');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980338` — `Rec_OwnershipTrans.SETFILTER("Transfer-to Owner", '<>%1', '');`
- **error** — IF (Dec_QtyFrom <> Dec_QtyTo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980345-2980346` — `ERROR('Quantity must be Balance for Item %1 Doc No. %2 Posting Date %3',Rec_OwnershipTrans."Item No.",
              Rec_OwnershipTrans."Document No.",Rec_OwnershipTrans."Posting Date");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980350` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2980508` — `ERROR('Owner cannot be blank');`
- **record_filter** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980514` — `tItem.RESET;`
- **record_lookup** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980515` — `tItem.GET(pItemNo);`
- **record_filter** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980516` — `tItem.SETRANGE("Location Filter", pLocationCode);`
- **record_calculation** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980517-2980525` — `tItem.CALCFIELDS(
          Inventory
          ,"Qty. on Sales Order"
          ,"Trans. Ord. Shipment (Qty.)"
          ,"Qty. On Purchase Return"
          ,"Qty P2B Line (Item Journal)"
          ,"Qty P2B Line (Other)"
          ,"Qty. On Ownshp. Transfer"
          );`
- **record_filter** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980533` — `tItem.RESET;`
- **record_lookup** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980534` — `tItem.GET(pItemNo);`
- **record_filter** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980535` — `tItem.SETRANGE("Location Filter", pLocationCode);`
- **record_filter** — IF (NOT IsLocOwnership) ELSE → IF (NOT SkipBlankOwner) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980537` — `tItem.SETRANGE("Owner Filter", pOwner);`
- **record_calculation** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980539-2980547` — `tItem.CALCFIELDS(
          "Qty. On Ownshp. Ledg. Entry"
          ,"Qty. on Sales Order"
          ,"Trans. Ord. Shipment (Qty.)"
          ,"Qty. On Purchase Return"
          ,"Qty P2B Line (Item Journal)"
          ,"Qty P2B Line (Other)"
          ,"Qty. On Ownshp. Transfer"
          );`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980574` — `tIJL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980575` — `tIJL.SETCURRENTKEY("Journal Template Name","Entry Type","Item No.","Location Code",Owner,"Quantity (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980576` — `tIJL.SETFILTER("Journal Template Name",'<>%1&<>%2', 'PHYS. INVE', 'REVALUATIO');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980577` — `tIJL.SETRANGE("Entry Type", tIJL."Entry Type"::"Negative Adjmt.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980578` — `tIJL.SETRANGE("Item No.", pItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980579` — `tIJL.SETRANGE("Location Code", pLocationCode);`
- **record_filter** — IF (IsLocOwnership) THEN → IF (NOT SkipBlankOwner) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980582` — `tIJL.SETRANGE(Owner, pOwner);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980588` — `tIJL.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980614` — `tIUoM.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980615` — `tIUoM.SETRANGE("Item No.", pItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980616` — `tIUoM.SETRANGE(Code, pUoMCode);`
- **error** — IF (tIUoM.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980620` — `ERROR('Unit of Measure Code invalid ...');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980623` — `tIUoM.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980624` — `tIUoM.SETRANGE("Item No.", pItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980625` — `tIUoM.SETRANGE(Code, pxUoMCode);`
- **error** — IF (tIUoM.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980629` — `ERROR('Unit of Measure Code invalid ...');`
- **record_calculation** — IF ((tItem."Allow Negative Availability") AND (pTransType = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980706` — `tItem.CALCFIELDS("Qty. on Purch. Order");`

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
  - Evidence: `AllObjects.txt:2981587` — `Rec_UserSetup.GET(USERID);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981589` — `Rec_OwnJnlBatch.GET(CurrentOwnBatchName);`
- **record_filter** — IF ((Rec_UserSetup."Journal Template Filter" <> Rec_UserSetup."Journal Template Filter"::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981591` — `Rec_OwnJnlBatch.SETRANGE("Journal Template Filter", Rec_UserSetup."Journal Template Filter");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981592` — `Rec_OwnJnlBatch.FINDFIRST;`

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
  - Evidence: `AllObjects.txt:2980795` — `lrecTmpAPT.DELETEALL;`
- **error** — IF (NOT (pintSize IN [1,2,3,4,5])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980800` — `ERROR(txcErrorSize);`
- **record_filter** — IF (pblnCheckDigit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980806-2980808` — `FOR lintCount1 := 1 TO STRLEN(pcodBarcode) DO
        BEGIN
          lrecTmpAPT.RESET;`
- **record_filter** — IF (pblnCheckDigit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980809` — `lrecTmpAPT.SETRANGE(Code10_1, FORMAT(pcodBarcode[lintCount1]));`
- **record_lookup** — IF (pblnCheckDigit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980810` — `lrecTmpAPT.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980821` — `lrecTmpAPT.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980822` — `lrecTmpAPT.SETRANGE(Code10_1, '*');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980823` — `lrecTmpAPT.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980834` — `lrecTmpAPT.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980836` — `lrecTmpAPT.SETFILTER(Code10_1, '=%1', FORMAT(pcodBarcode[lintCount1]));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980837` — `lrecTmpAPT.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980846` — `lrecTmpAPT.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980847` — `lrecTmpAPT.SETRANGE(Code10_1, '*');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980848` — `lrecTmpAPT.FIND('-');`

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
  - Evidence: `AllObjects.txt:2980440` — `WhsEmply.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980441` — `WhsEmply.SETRANGE("User ID", CurrUserID);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980452` — `EXIT(tempText);`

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
  - Evidence: `AllObjects.txt:2980971` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980980` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980989` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980998` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981007` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981016` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981025` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981034` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981043` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981052` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981061` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981070` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981079` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981088` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981097` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981106` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981115` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981124` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981133` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981142` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981151` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981160` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981169` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981178` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981187` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981196` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981205` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981214` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981223` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981232` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981241` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981250` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981259` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981268` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981277` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981286` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981295` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981304` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981313` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981322` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981331` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981340` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981349` — `_tmpAPT.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981358` — `_tmpAPT.INSERT;`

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
  - Evidence: `AllObjects.txt:2980727` — `tDV.SETRANGE("Dimension Code",'OWNERSHIP');`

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
  - Evidence: `AllObjects.txt:2981406` — `tLocation.GET(pLocationCode);`
- **error** — IF (IsLocOwnership
        AND (pOwner = '' )
        AND NOT SkipBlankOwner) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981413` — `ERROR('Owner cannot be blank');`
- **record_filter** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981419` — `tItem.RESET;`
- **record_lookup** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981420` — `tItem.GET(pItemNo);`
- **record_filter** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981421` — `tItem.SETRANGE("Location Filter", pLocationCode);`
- **record_calculation** — IF (NOT IsLocOwnership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981422-2981430` — `tItem.CALCFIELDS(
          Inventory
          ,"Qty. on Sales Order"
          ,"Trans. Ord. Shipment (Qty.)"
          ,"Qty. On Purchase Return"
          ,"Qty P2B Line (Item Journal)"
          ,"Qty P2B Line (Other)"
          ,"Qty. On Ownshp. Transfer"
          );`
- **record_filter** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981438` — `tItem.RESET;`
- **record_lookup** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981439` — `tItem.GET(pItemNo);`
- **record_filter** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981440` — `tItem.SETRANGE("Location Filter", pLocationCode);`
- **record_filter** — IF (NOT IsLocOwnership) ELSE → IF (NOT SkipBlankOwner) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981442` — `tItem.SETRANGE("Owner Filter", pOwner);`
- **record_calculation** — IF (NOT IsLocOwnership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981444-2981452` — `tItem.CALCFIELDS(
          "Qty. On Ownshp. Ledg. Entry"
          ,"Qty. on Sales Order"
          ,"Trans. Ord. Shipment (Qty.)"
          ,"Qty. On Purchase Return"
          ,"Qty P2B Line (Item Journal)"
          ,"Qty P2B Line (Other)"
          ,"Qty. On Ownshp. Transfer"
          );`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981470` — `tIJL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981471` — `tIJL.SETCURRENTKEY("Journal Template Name","Entry Type","Item No.","Location Code",Owner,"Quantity (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981472` — `tIJL.SETFILTER("Journal Template Name",'<>%1&<>%2', 'PHYS. INVE', 'REVALUATIO');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981473` — `tIJL.SETRANGE("Entry Type", tIJL."Entry Type"::"Negative Adjmt.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981474` — `tIJL.SETRANGE("Item No.", pItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981475` — `tIJL.SETRANGE("Location Code", pLocationCode);`
- **record_filter** — IF (IsLocOwnership) THEN → IF (NOT SkipBlankOwner) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981478` — `tIJL.SETRANGE(Owner, pOwner);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981483` — `tIJL.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981495` — `tIUoM.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981496` — `tIUoM.SETRANGE("Item No.", pItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981497` — `tIUoM.SETRANGE(Code, pUoMCode);`
- **error** — IF (tIUoM.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981501` — `ERROR('Unit of Measure Code invalid ...');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981504` — `tIUoM.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981505` — `tIUoM.SETRANGE("Item No.", pItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981506` — `tIUoM.SETRANGE(Code, pxUoMCode);`
- **error** — IF (tIUoM.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981510` — `ERROR('Unit of Measure Code invalid ...');`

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
  - Evidence: `AllObjects.txt:2980159` — `Rec_OwnTransfer.SETRANGE("Journal Batch Name", Cod_CurrentOwnBatchName);`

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
| Table 50035 | READ | 1 |
| Table 50036 | READ | 1 |
| Table 50035 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980199` — `EXIT;`
- **exit** — IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980202` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980207` — `Rec_OLE.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980216-2980219` — `REPEAT
          IF Quantity <> 0 THEN
          BEGIN
            Rec_OJB.GET("Journal Batch Name");`
- **record_write** — IF ("Transfer-from Owner" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980245` — `Rec_OLE.INSERT;`
- **record_write** — IF ("Transfer-from Owner" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980264` — `Rec_OLE.INSERT;`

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
  - Evidence: `AllObjects.txt:2981600` — `tOwnTransfer.SETRANGE("Journal Batch Name", CurrentOwnBatchName);`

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
| Table 27 | READ | 1 |
| Table 32 | READ | 2 |
| Table 337 | READ | 5 |
| Table 37 | READ | 4 |
| Table 7317 | READ | 3 |
| Table 32 | WRITE | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980381` — `tWRL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980382` — `tWRL.SETRANGE("No.", tWRH."No.");`
- **record_filter** — IF (tWRL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980384-2980387` — `REPEAT
        IF (tWRL."Source Type" = 37) THEN //SALES LINE - RETURN RECEIPT
        BEGIN
          tSL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980388` — `tSL.SETRANGE("Document Type", tWRL."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980389` — `tSL.SETRANGE("Document No.", tWRL."Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980390` — `tSL.SETRANGE("Line No.", tWRL."Source Line No.");`
- **record_lookup** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980395` — `tItem.GET(tWRL."Item No.");`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980398` — `tILE.RESET;`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980399` — `tILE.SETRANGE("Entry No.", tSL."Appl.-from Item Entry");`
- **record_write** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN → IF ((tILE."Lot No." = '') AND (tILE."Expiration Date" = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980406` — `tILE.MODIFY;`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980409` — `tRE.RESET;`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980410` — `tRE.SETRANGE("Source Type", tWRL."Source Type");`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980411` — `tRE.SETRANGE("Source Subtype", tWRL."Source Subtype");`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980412` — `tRE.SETRANGE("Source ID", tWRL."Source No.");`
- **record_filter** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980413` — `tRE.SETRANGE("Source Ref. No.", tWRL."Source Line No.");`
- **record_write** — IF (tSL.FIND('-')) THEN → IF ((tSL."Appl.-from Item Entry" <> 0)) THEN → IF ((tItem."Item Tracking Code" <> '')) THEN → IF (tILE.FIND('-')) THEN → IF (tRE.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980419` — `tRE.MODIFY;`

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
  - Evidence: `AllObjects.txt:2980360` — `ERROR('Location Code cannot be blank');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980362` — `tLoc.GET(pLocationCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980363` — `tLoc.TESTFIELD(Ownership,TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2980364` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2980742` — `ERROR(FORMAT(TxtErr001),pFromLocation, pToLocation);`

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
  - Evidence: `AllObjects.txt:2797038` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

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
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (LastNoSeriesLine."Series Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797140` — `LastNoSeriesLine.MODIFY;`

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
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797051` — `NoSeries.GET(NoSeriesCode);`
- **exit** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797055` — `EXIT('');`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797056` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NOT NoSeriesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797058-2797060` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797061-2797063` — `ERROR(
            Text005,
            NoSeriesCode);`
- **exit** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797070` — `EXIT('');`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797071-2797073` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **exit** — IF (NoSeriesLine."Last No. Used" = '') THEN → IF (NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797078` — `EXIT('');`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797079` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797090` — `EXIT('');`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797091-2797093` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797102` — `EXIT('');`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797104-2797106` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797108` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797111` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797114` — `EXIT(NoSeriesLine."Last No. Used");`

---

## 4. Condition-to-data lineage

### Codeunit 50051.AddWmsLog

IF condition: AllPurpTbl.FINDLAST
- Source: AllObjects.txt:2980759
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AllPurpTbl.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.BatchSelection

IF condition: (Rec_US."Journal Template Filter" <> Rec_US."Journal Template Filter"::" ")
- Source: AllObjects.txt:2980174
- Table field references:
  - Rec_US -> Table 91 (User Setup).Journal Template Filter [Field 50006, Option]
- Option member: Journal Template Filter:: - unverified; allowed values: [, ACCOUNTING, SALES ADMIN, WAREHOUSE, PURCHASING]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_US."Journal Template Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_OJB.FINDFIRST
- Source: AllObjects.txt:2980181
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Rec_US."Journal Template Filter" <> Rec_US."Journal Template Filter"::" ")) = True
    - Unresolved incoming values: Rec_OJB.FINDFIRST
  - Incoming path 2: IF ((Rec_US."Journal Template Filter" <> Rec_US."Journal Template Filter"::" ")) = False
    - Unresolved incoming values: Rec_OJB.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.CekPostOwnTransfer

IF condition: Rec_Location.Ownership
- Source: AllObjects.txt:2980296
- Table field references:
  - Rec_Location -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_Location.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')
- Source: AllObjects.txt:2980304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Location.Ownership) = True
  - Incoming path 2: IF (Rec_Location.Ownership) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "P2B Document No." <> ''
- Source: AllObjects.txt:2980308
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True
  - Incoming path 2: IF (Rec_Location.Ownership) = False -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True
  - Incoming path 3: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_OLE.FINDFIRST
- Source: AllObjects.txt:2980312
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
- Source: AllObjects.txt:2980319
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True
  - Incoming path 2: IF (Rec_Location.Ownership) = False -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True
  - Incoming path 3: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = False -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Transfer-to Owner" <> ''
- Source: AllObjects.txt:2980321
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True -> IF ("Transfer-from Owner" <> '') = False
  - Incoming path 2: IF (Rec_Location.Ownership) = False -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = True -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True -> IF ("Transfer-from Owner" <> '') = False
  - Incoming path 3: IF (Rec_Location.Ownership) = True -> IF (("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '')) = False -> IF ("P2B Document No." <> '') = True -> IF (Rec_OLE.FINDFIRST) = True -> IF ("Transfer-from Owner" <> '') = False
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_OwnershipTrans.FINDSET
- Source: AllObjects.txt:2980332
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
- Source: AllObjects.txt:2980339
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
- Source: AllObjects.txt:2980344
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Dec_QtyFrom := Quantity (source line 2980320)
      - Upstream Quantity has no tracked assignment on this path
    - Dec_QtyTo := 0 (source line 2980318)
  - Incoming path 2: CASE 
    - Dec_QtyFrom := Quantity (source line 2980320)
      - Upstream Quantity has no tracked assignment on this path
    - Dec_QtyTo := 0 (source line 2980318)
  - Incoming path 3: CASE 
    - Dec_QtyFrom := Quantity (source line 2980320)
      - Upstream Quantity has no tracked assignment on this path
    - Dec_QtyTo := 0 (source line 2980318)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.CekQuantity

IF condition: tLocation.GET(pLocationCode)
- Source: AllObjects.txt:2980501
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner
- Source: AllObjects.txt:2980504
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tLocation.GET(pLocationCode)) = True
    - IsLocOwnership := tLocation.Ownership (source line 2980502)
      - Upstream tLocation.Ownership has no tracked assignment on this path
    - Unresolved incoming values: pOwner, SkipBlankOwner
  - Incoming path 2: IF (tLocation.GET(pLocationCode)) = False
    - IsLocOwnership := tLocation.Ownership (source line 2980502)
      - Upstream tLocation.Ownership has no tracked assignment on this path
    - Unresolved incoming values: pOwner, SkipBlankOwner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsLocOwnership
- Source: AllObjects.txt:2980510
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True
    - Unresolved incoming values: IsLocOwnership
  - Incoming path 2: IF (tLocation.GET(pLocationCode)) = False -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True
    - Unresolved incoming values: IsLocOwnership
  - Incoming path 3: IF (tLocation.GET(pLocationCode)) = True -> IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False
    - IsLocOwnership := tLocation.Ownership (source line 2980502)
      - Upstream tLocation.Ownership has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SkipBlankOwner
- Source: AllObjects.txt:2980536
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
- Source: AllObjects.txt:2980554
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
- Source: AllObjects.txt:2980560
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
- Source: AllObjects.txt:2980569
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
- Source: AllObjects.txt:2980580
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
- Source: AllObjects.txt:2980581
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
- Source: AllObjects.txt:2980591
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
- Source: AllObjects.txt:2980593
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (tIJL.FINDFIRST) = True
  - Incoming path 2: CASE  -> CASE  -> IF (tIJL.FINDFIRST) = True
  - Incoming path 3: CASE  -> CASE  -> IF (tIJL.FINDFIRST) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (pTransType = 4)
- Source: AllObjects.txt:2980597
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
- Source: AllObjects.txt:2980606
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
- Source: AllObjects.txt:2980617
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
- Source: AllObjects.txt:2980626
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
- Source: AllObjects.txt:2980635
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
- Source: AllObjects.txt:2980646
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980618)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980627)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
  - Incoming path 2: CASE  -> CASE 
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980618)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980627)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE 
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980618)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980627)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Q_Base - Q_xBase) > 0)           AND ((Q_ItemLedgerEntry             + Q_OwnershipLedgerEntry             - Q_SalesLine             - Q_PurchaseLine             - Q_TransferLine             - Q_ItemJournalLine             - Q_P2BLine    …
- Source: AllObjects.txt:2980660
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (((Q_Base - Q_xBase) <= 0)) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980618)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980627)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_P2BLine := Q_P2BLine - pxQuantity (source line 2980610)
      - Depends on Q_P2BLine assigned Q_P2BLine - pxQuantity at line 2980610
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_OwnershipTransfer := Q_OwnershipTransfer - pxQuantity (source line 2980639)
      - Depends on Q_OwnershipTransfer assigned Q_OwnershipTransfer - pxQuantity at line 2980639
      - Upstream pxQuantity has no tracked assignment on this path
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 2: CASE  -> CASE  -> IF (((Q_Base - Q_xBase) <= 0)) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980618)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980627)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_P2BLine := Q_P2BLine - pxQuantity (source line 2980610)
      - Depends on Q_P2BLine assigned Q_P2BLine - pxQuantity at line 2980610
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_OwnershipTransfer := Q_OwnershipTransfer - pxQuantity (source line 2980639)
      - Depends on Q_OwnershipTransfer assigned Q_OwnershipTransfer - pxQuantity at line 2980639
      - Upstream pxQuantity has no tracked assignment on this path
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 3: CASE  -> CASE  -> IF (((Q_Base - Q_xBase) <= 0)) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980618)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980627)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_P2BLine := Q_P2BLine - pxQuantity (source line 2980610)
      - Depends on Q_P2BLine assigned Q_P2BLine - pxQuantity at line 2980610
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_OwnershipTransfer := Q_OwnershipTransfer - pxQuantity (source line 2980639)
      - Depends on Q_OwnershipTransfer assigned Q_OwnershipTransfer - pxQuantity at line 2980639
      - Upstream pxQuantity has no tracked assignment on this path
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Q_Base - Q_xBase) > 0)             AND ((Q_ItemLedgerEntry               + Q_OwnershipLedgerEntry               - Q_SalesLine               - Q_PurchaseLine               - Q_TransferLine               - Q_ItemJournalLine               -…
- Source: AllObjects.txt:2980673
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (((Q_Base - Q_xBase) <= 0)) = False -> IF (((Q_Base - Q_xBase) > 0)           AND ((Q_ItemLedgerEntry             + Q_OwnershipLedgerEntry    …) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980618)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980627)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_P2BLine := Q_P2BLine - pxQuantity (source line 2980610)
      - Depends on Q_P2BLine assigned Q_P2BLine - pxQuantity at line 2980610
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_OwnershipTransfer := Q_OwnershipTransfer - pxQuantity (source line 2980639)
      - Depends on Q_OwnershipTransfer assigned Q_OwnershipTransfer - pxQuantity at line 2980639
      - Upstream pxQuantity has no tracked assignment on this path
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 2: CASE  -> CASE  -> IF (((Q_Base - Q_xBase) <= 0)) = False -> IF (((Q_Base - Q_xBase) > 0)           AND ((Q_ItemLedgerEntry             + Q_OwnershipLedgerEntry    …) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980618)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980627)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_P2BLine := Q_P2BLine - pxQuantity (source line 2980610)
      - Depends on Q_P2BLine assigned Q_P2BLine - pxQuantity at line 2980610
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_OwnershipTransfer := Q_OwnershipTransfer - pxQuantity (source line 2980639)
      - Depends on Q_OwnershipTransfer assigned Q_OwnershipTransfer - pxQuantity at line 2980639
      - Upstream pxQuantity has no tracked assignment on this path
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 3: CASE  -> CASE  -> IF (((Q_Base - Q_xBase) <= 0)) = False -> IF (((Q_Base - Q_xBase) > 0)           AND ((Q_ItemLedgerEntry             + Q_OwnershipLedgerEntry    …) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980618)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2980627)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_P2BLine := Q_P2BLine - pxQuantity (source line 2980610)
      - Depends on Q_P2BLine assigned Q_P2BLine - pxQuantity at line 2980610
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_OwnershipTransfer := Q_OwnershipTransfer - pxQuantity (source line 2980639)
      - Depends on Q_OwnershipTransfer assigned Q_OwnershipTransfer - pxQuantity at line 2980639
      - Upstream pxQuantity has no tracked assignment on this path
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tItem."Allow Negative Availability") AND (pTransType = 1)
- Source: AllObjects.txt:2980697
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
- Source: AllObjects.txt:2980709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((tItem."Allow Negative Availability") AND (pTransType = 1)) = True
    - vQtyAvailable := Q_ItemLedgerEntry         + Q_OwnershipLedgerEntry         - Q_SalesLine         - Q_PurchaseLine         - ABS(Q_TransferLine)         - Q_ItemJournalLine         - Q_P2BLine         - Q_OwnershipTransfer (source line 2980686)
      - Upstream Q_ItemLedgerEntry has no tracked assignment on this path
      - Upstream Q_OwnershipLedgerEntry has no tracked assignment on this path
  - Incoming path 2: CASE  -> CASE  -> IF ((tItem."Allow Negative Availability") AND (pTransType = 1)) = True
    - vQtyAvailable := Q_ItemLedgerEntry         + Q_OwnershipLedgerEntry         - Q_SalesLine         - Q_PurchaseLine         - ABS(Q_TransferLine)         - Q_ItemJournalLine         - Q_P2BLine         - Q_OwnershipTransfer (source line 2980686)
      - Upstream Q_ItemLedgerEntry has no tracked assignment on this path
      - Upstream Q_OwnershipLedgerEntry has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE  -> IF ((tItem."Allow Negative Availability") AND (pTransType = 1)) = True
    - vQtyAvailable := Q_ItemLedgerEntry         + Q_OwnershipLedgerEntry         - Q_SalesLine         - Q_PurchaseLine         - ABS(Q_TransferLine)         - Q_ItemJournalLine         - Q_P2BLine         - Q_OwnershipTransfer (source line 2980686)
      - Upstream Q_ItemLedgerEntry has no tracked assignment on this path
      - Upstream Q_OwnershipLedgerEntry has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.CheckName

IF condition: (Rec_UserSetup."Journal Template Filter" <> Rec_UserSetup."Journal Template Filter"::" ")
- Source: AllObjects.txt:2981590
- Table field references:
  - Rec_UserSetup -> Table 91 (User Setup).Journal Template Filter [Field 50006, Option]
- Option member: Journal Template Filter:: - unverified; allowed values: [, ACCOUNTING, SALES ADMIN, WAREHOUSE, PURCHASING]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_UserSetup."Journal Template Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.CreateBarcodeDetail

IF condition: pblnVertical
- Source: AllObjects.txt:2980911
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pblnVertical
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ltxtByte = '1'
- Source: AllObjects.txt:2980917
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (pblnVertical) = True
    - Unresolved incoming values: ltxtByte
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ltxtByte = '1'
- Source: AllObjects.txt:2980938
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
- Source: AllObjects.txt:2980874
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pblnVertical
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.EncodeCode39

IF condition: NOT (pintSize IN [1,2,3,4,5])
- Source: AllObjects.txt:2980799
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pintSize
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: pblnCheckDigit
- Source: AllObjects.txt:2980805
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (pintSize IN [1,2,3,4,5])) = True
    - Unresolved incoming values: pblnCheckDigit
  - Incoming path 2: IF (NOT (pintSize IN [1,2,3,4,5])) = False
    - Unresolved incoming values: pblnCheckDigit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.GetLocFilterFromWhseEmployee

IF condition: WhsEmply.FINDSET(FALSE,FALSE)
- Source: AllObjects.txt:2980442
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.LookUpOwnerGlobal

IF condition: PAGE.RUNMODAL(0,tDV) = ACTION::LookupOK
- Source: AllObjects.txt:2980728
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tDV, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.NewCekQuantity

IF condition: IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner
- Source: AllObjects.txt:2981409
- Assignment provenance: path_specific; symbolic only, not evaluated
    - IsLocOwnership := tLocation.Ownership (source line 2981407)
      - Upstream tLocation.Ownership has no tracked assignment on this path
    - Unresolved incoming values: pOwner, SkipBlankOwner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsLocOwnership
- Source: AllObjects.txt:2981415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True
    - Unresolved incoming values: IsLocOwnership
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False
    - IsLocOwnership := tLocation.Ownership (source line 2981407)
      - Upstream tLocation.Ownership has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SkipBlankOwner
- Source: AllObjects.txt:2981441
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = False
    - Unresolved incoming values: SkipBlankOwner
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = False
    - Unresolved incoming values: SkipBlankOwner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsLocOwnership
- Source: AllObjects.txt:2981476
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
- Source: AllObjects.txt:2981477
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
- Source: AllObjects.txt:2981485
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True
  - Incoming path 3: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = False -> IF (NOT SkipBlankOwner) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tIJL.CALCSUMS("Quantity (Base)")
- Source: AllObjects.txt:2981487
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True
  - Incoming path 3: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = False -> IF (NOT SkipBlankOwner) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tIUoM.FIND('-')
- Source: AllObjects.txt:2981498
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = True -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True
  - Incoming path 2: IF (IsLocOwnership         AND (pOwner = '' )         AND NOT SkipBlankOwner) = False -> IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True
  - Incoming path 3: IF (NOT IsLocOwnership) = False -> IF (NOT SkipBlankOwner) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tIUoM.FIND('-')
- Source: AllObjects.txt:2981507
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True -> IF (tIUoM.FIND('-')) = True
  - Incoming path 2: IF (NOT IsLocOwnership) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True -> IF (tIUoM.FIND('-')) = True
  - Incoming path 3: IF (NOT SkipBlankOwner) = True -> IF (IsLocOwnership) = True -> IF (NOT SkipBlankOwner) = True -> IF (tIJL.FIND('-')) = True -> IF (tIJL.CALCSUMS("Quantity (Base)")) = True -> IF (tIUoM.FIND('-')) = True
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (pxLocationCode=pLocationCode) AND (pxOwner=pOwner)
- Source: AllObjects.txt:2981516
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
- Source: AllObjects.txt:2981524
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
- Source: AllObjects.txt:2981526
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981499)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981508)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981499)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981508)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981499)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981508)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Q_Base - Q_xBase) > 0)             AND ((               //xTmpQty +                 Q_ItemLedgerEntry               + Q_OwnershipLedgerEntry               - Q_SalesLine               - Q_PurchaseLine               - Q_TransferLine       …
- Source: AllObjects.txt:2981529
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True -> IF (((Q_Base - Q_xBase) <= 0)) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981499)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981508)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - xTmpQty := pxQuantity (source line 2981517)
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_P2BLine := tItem."Qty P2B Line (Item Journal)" + tItem."Qty P2B Line (Other)" (source line 2981492)
      - Upstream tItem."Qty P2B Line (Item Journal)" has no tracked assignment on this path
      - Upstream tItem."Qty P2B Line (Other)" has no tracked assignment on this path
    - 1 additional assignments omitted.
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 2: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True -> IF (((Q_Base - Q_xBase) <= 0)) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981499)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981508)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - xTmpQty := pxQuantity (source line 2981517)
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_P2BLine := tItem."Qty P2B Line (Item Journal)" + tItem."Qty P2B Line (Other)" (source line 2981492)
      - Upstream tItem."Qty P2B Line (Item Journal)" has no tracked assignment on this path
      - Upstream tItem."Qty P2B Line (Other)" has no tracked assignment on this path
    - 1 additional assignments omitted.
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 3: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True -> IF (((Q_Base - Q_xBase) <= 0)) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981499)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981508)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - xTmpQty := pxQuantity (source line 2981517)
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_P2BLine := tItem."Qty P2B Line (Item Journal)" + tItem."Qty P2B Line (Other)" (source line 2981492)
      - Upstream tItem."Qty P2B Line (Item Journal)" has no tracked assignment on this path
      - Upstream tItem."Qty P2B Line (Other)" has no tracked assignment on this path
    - 1 additional assignments omitted.
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Q_Base - Q_xBase) > 0)               AND ((                 //xTmpQty +                   Q_ItemLedgerEntry                 + Q_OwnershipLedgerEntry                 - Q_SalesLine                 - Q_PurchaseLine                 - Q_Trans…
- Source: AllObjects.txt:2981544
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True -> IF (((Q_Base - Q_xBase) <= 0)) = False -> IF (((Q_Base - Q_xBase) > 0)             AND ((               //xTmpQty +                 Q_ItemLedgerE…) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981499)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981508)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - xTmpQty := pxQuantity (source line 2981517)
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_P2BLine := tItem."Qty P2B Line (Item Journal)" + tItem."Qty P2B Line (Other)" (source line 2981492)
      - Upstream tItem."Qty P2B Line (Item Journal)" has no tracked assignment on this path
      - Upstream tItem."Qty P2B Line (Other)" has no tracked assignment on this path
    - 1 additional assignments omitted.
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 2: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True -> IF (((Q_Base - Q_xBase) <= 0)) = False -> IF (((Q_Base - Q_xBase) > 0)             AND ((               //xTmpQty +                 Q_ItemLedgerE…) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981499)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981508)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - xTmpQty := pxQuantity (source line 2981517)
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_P2BLine := tItem."Qty P2B Line (Item Journal)" + tItem."Qty P2B Line (Other)" (source line 2981492)
      - Upstream tItem."Qty P2B Line (Item Journal)" has no tracked assignment on this path
      - Upstream tItem."Qty P2B Line (Other)" has no tracked assignment on this path
    - 1 additional assignments omitted.
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - Incoming path 3: CASE  -> IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) = True -> CASE  -> IF (((pxLocationCode=pLocationCode) AND (pxOwner=pOwner))) = True -> IF (((Q_Base - Q_xBase) <= 0)) = False -> IF (((Q_Base - Q_xBase) > 0)             AND ((               //xTmpQty +                 Q_ItemLedgerE…) = False
    - Q_Base := (pQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981499)
      - Upstream pQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - Q_xBase := (pxQuantity * tIUoM."Qty. per Unit of Measure") (source line 2981508)
      - Upstream pxQuantity has no tracked assignment on this path
      - Upstream tIUoM."Qty. per Unit of Measure" has no tracked assignment on this path
    - xTmpQty := pxQuantity (source line 2981517)
      - Upstream pxQuantity has no tracked assignment on this path
    - Q_P2BLine := tItem."Qty P2B Line (Item Journal)" + tItem."Qty P2B Line (Other)" (source line 2981492)
      - Upstream tItem."Qty P2B Line (Item Journal)" has no tracked assignment on this path
      - Upstream tItem."Qty P2B Line (Other)" has no tracked assignment on this path
    - 1 additional assignments omitted.
    - Unresolved incoming values: Q_ItemLedgerEntry, Q_OwnershipLedgerEntry, Q_SalesLine, Q_PurchaseLine, Q_TransferLine, Q_ItemJournalLine
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.PostingOwnershipTransfer

IF condition: NOT CekPostOwnTransfer(Rec_OwnershipTransfer)
- Source: AllObjects.txt:2980198
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_OwnershipTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DIALOG.CONFIRM(Text50000, TRUE)
- Source: AllObjects.txt:2980201
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True
    - Unresolved incoming values: Text50000
  - Incoming path 2: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = False
    - Unresolved incoming values: Text50000
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_OLE.FINDLAST
- Source: AllObjects.txt:2980208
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
- Source: AllObjects.txt:2980220
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True -> IF (Rec_OLE.FINDLAST) = True
    - Txt_DocNo := '' (source line 2980213)
  - Incoming path 2: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = False -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True -> IF (Rec_OLE.FINDLAST) = True
    - Txt_DocNo := '' (source line 2980213)
  - Incoming path 3: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = False -> IF (Rec_OLE.FINDLAST) = True
    - Txt_DocNo := '' (source line 2980213)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_OJB."No. Series" <> '')
- Source: AllObjects.txt:2980223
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
- Source: AllObjects.txt:2980227
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True -> IF (Rec_OLE.FINDLAST) = True -> IF ((Txt_DocNo <> "Document No.")) = True -> IF ((Rec_OJB."No. Series" <> '')) = True
  - Incoming path 2: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = False -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = True -> IF (Rec_OLE.FINDLAST) = True -> IF ((Txt_DocNo <> "Document No.")) = True -> IF ((Rec_OJB."No. Series" <> '')) = True
  - Incoming path 3: IF (NOT CekPostOwnTransfer(Rec_OwnershipTransfer)) = True -> IF (NOT DIALOG.CONFIRM(Text50000, TRUE)) = False -> IF (Rec_OLE.FINDLAST) = True -> IF ((Txt_DocNo <> "Document No.")) = True -> IF ((Rec_OJB."No. Series" <> '')) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_OJB."No. Series" <> '')
- Source: AllObjects.txt:2980266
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
- Source: AllObjects.txt:2981602
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tOwnTransfer.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.TempUpdateItemTracking

IF condition: tWRL.FIND('-')
- Source: AllObjects.txt:2980383
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FIND('-')
- Source: AllObjects.txt:2980391
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tWRL.FIND('-')) = True
  - Incoming path 2: IF (tWRL.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tSL."Appl.-from Item Entry" <> 0)
- Source: AllObjects.txt:2980393
- Table field references:
  - tSL -> Table 37 (Sales Line).Appl.-from Item Entry [Field 5811, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tWRL.FIND('-')) = True -> IF (tSL.FIND('-')) = True
    - Unresolved incoming values: tSL."Appl.-from Item Entry"
  - Incoming path 2: IF (tWRL.FIND('-')) = False -> IF (tSL.FIND('-')) = True
    - Unresolved incoming values: tSL."Appl.-from Item Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tItem."Item Tracking Code" <> '')
- Source: AllObjects.txt:2980396
- Table field references:
  - tItem -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tWRL.FIND('-')) = True -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True
    - Unresolved incoming values: tItem."Item Tracking Code"
  - Incoming path 2: IF (tWRL.FIND('-')) = False -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True
    - Unresolved incoming values: tItem."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tILE.FIND('-')
- Source: AllObjects.txt:2980400
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tWRL.FIND('-')) = True -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True -> IF ((tItem."Item Tracking Code" <> '')) = True
  - Incoming path 2: IF (tWRL.FIND('-')) = False -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True -> IF ((tItem."Item Tracking Code" <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tILE."Lot No." = '') AND (tILE."Expiration Date" = 0D)
- Source: AllObjects.txt:2980402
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
- Source: AllObjects.txt:2980414
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tWRL.FIND('-')) = True -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True -> IF ((tItem."Item Tracking Code" <> '')) = True -> IF (tILE.FIND('-')) = True -> IF ((tILE."Lot No." = '') AND (tILE."Expiration Date" = 0D)) = True
  - Incoming path 2: IF (tWRL.FIND('-')) = False -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True -> IF ((tItem."Item Tracking Code" <> '')) = True -> IF (tILE.FIND('-')) = True -> IF ((tILE."Lot No." = '') AND (tILE."Expiration Date" = 0D)) = True
  - Incoming path 3: IF (tWRL.FIND('-')) = True -> IF (tSL.FIND('-')) = True -> IF ((tSL."Appl.-from Item Entry" <> 0)) = True -> IF ((tItem."Item Tracking Code" <> '')) = True -> IF (tILE.FIND('-')) = True -> IF ((tILE."Lot No." = '') AND (tILE."Expiration Date" = 0D)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.ValidateOwnerField

IF condition: pLocationCode = ''
- Source: AllObjects.txt:2980359
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: pLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50051.ValidateOwnerTransferField

IF condition: NOT (tLoc[1].Ownership OR tLoc[2].Ownership)
- Source: AllObjects.txt:2980741
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tLoc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.SaveNoSeries

IF condition: LastNoSeriesLine."Series Code" <> ''
- Source: AllObjects.txt:2797139
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetNextNo3

IF condition: SeriesDate = 0D
- Source: AllObjects.txt:2797045
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: AllObjects.txt:2797048
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: AllObjects.txt:2797049
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FINDFIRST
- Source: AllObjects.txt:2797053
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
- Source: AllObjects.txt:2797054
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
- Source: AllObjects.txt:2797057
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
- Source: AllObjects.txt:2797068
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
- Source: AllObjects.txt:2797069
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
- Source: AllObjects.txt:2797076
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
- Source: AllObjects.txt:2797077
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
- Source: AllObjects.txt:2797082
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
- Source: AllObjects.txt:2797086
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 2797080)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 2797080)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 2797080)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: AllObjects.txt:2797089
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
- Source: AllObjects.txt:2797095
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
- Source: AllObjects.txt:2797101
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
- Source: AllObjects.txt:2797110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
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

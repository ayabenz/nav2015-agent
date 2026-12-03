# NAV Business Process: Codeunit 50053

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50053`
- Maximum call depth: `2`
- Procedures discovered: `49`
- CALL edges: `40`
- Procedures with condition analysis: `49`
- Table metadata loaded: `82`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 49 |
| Call edges | 40 |
| Tables referenced | 94 |
| Unresolved call targets | 4 |
| Table usage READ | 998 |
| Table usage REF | 59 |
| Table usage RELATION | 50 |
| Table usage SOURCE | 2 |
| Table usage VAR | 430 |
| Table usage WRITE | 94 |
| Source effect commit | 2 |
| Source effect error | 33 |
| Source effect exit | 35 |
| Source effect message | 1 |
| Source effect object_run | 3 |
| Source effect record_filter | 179 |
| Source effect record_lookup | 10 |
| Source effect record_validation | 32 |
| Source effect record_write | 33 |

## 3. Procedure call paths

### Codeunit 50053.CallApi

- Depth: 0
- Call path: Codeunit 50053.CallApi
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982480` — `EXIT(responseText);`

---

### Codeunit 50053.CallWebRequest

- Depth: 0
- Call path: Codeunit 50053.CallWebRequest
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50053.CheckHHVersion

- Depth: 0
- Call path: Codeunit 50053.CheckHHVersion
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982191` — `lRec_GLSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982192` — `lRec_GLSetup.TESTFIELD("Handheld Version");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982193` — `EXIT(lRec_GLSetup."Handheld Version");`

---

### Codeunit 50053.CheckItemTrackPenerimaanBrg

- Depth: 0
- Call path: Codeunit 50053.CheckItemTrackPenerimaanBrg
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 2 |
| Table 50032 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982165` — `PenerimaanBrgLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982166` — `PenerimaanBrgLine.SETFILTER(PenerimaanBrgLine."No.", DocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982167` — `PenerimaanBrgLine.SETRANGE(PenerimaanBrgLine."Line No.", LineNo);`
- **record_filter** — IF (PenerimaanBrgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982170` — `ItemRec.RESET;`
- **record_filter** — IF (PenerimaanBrgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982171` — `ItemRec.SETFILTER(ItemRec."No.", PenerimaanBrgLine."Item No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982182` — `EXIT(InsertExpDate);`

---

### Codeunit 50053.CheckKartonSuggestion

- Depth: 0
- Call path: Codeunit 50053.CheckKartonSuggestion
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982507` — `EXIT(JObject.GetValue('status').ToString() = 'success');`

---

### Codeunit 50053.CheckProcessedBeforeRegWhsePick

- Depth: 0
- Call path: Codeunit 50053.CheckProcessedBeforeRegWhsePick
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981939` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981940` — `lRec_WhseActHeader.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981941` — `lRec_WhseActHeader.SETRANGE("Shipment/Receipt No.",par_ShipmNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981947` — `EXIT(lVar_Processed);`

---

### Codeunit 50053.CheckProcessedBeforeRegWhsePut

- Depth: 0
- Call path: Codeunit 50053.CheckProcessedBeforeRegWhsePut
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981870` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981871` — `lRec_WhseActHeader.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981872` — `lRec_WhseActHeader.SETRANGE("No.",par_No);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981877` — `EXIT(lVar_Processed);`

---

### Codeunit 50053.CommentLinePenerimaanBarang

- Depth: 0
- Call path: Codeunit 50053.CommentLinePenerimaanBarang
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 97 | READ | 3 |
| Table 97 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981798` — `lRec_CommentLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981799` — `lRec_CommentLine.SETRANGE("Table Name",lRec_CommentLine."Table Name"::"Penerimaan Barang");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981800` — `lRec_CommentLine.SETRANGE("No.",par_No);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981814` — `lRec_CommentLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981816` — `EXIT(lRec_CommentLine."Line No.");`

---

### Codeunit 50053.CreateItemIdentifier

- Depth: 0
- Call path: Codeunit 50053.CreateItemIdentifier
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7704 | READ | 1 |
| Table 7704 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (ID_CODE = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982062` — `ERROR('NAV ERROR : CODE Must Not Be Blank.');`
- **error** — IF (ITEM_CODE = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982065` — `ERROR('NAV ERROR : Item Code Must Not Be Blank.');`
- **error** — IF (UOM = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982068` — `ERROR('NAV ERROR : UoM Must Not Be Blank.');`
- **error** — IF (lRec_ItemID.GET(ID_CODE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982071` — `ERROR('NAV ERROR : Item Identifier Already Exist.');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982077` — `lRec_ItemID.INSERT(TRUE);`

---

### Codeunit 50053.DeleteItemIdentifier

- Depth: 0
- Call path: Codeunit 50053.DeleteItemIdentifier
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7704 | READ | 1 |
| Table 7704 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (ID_CODE = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982085` — `ERROR('NAV ERROR : CODE Must Not Be Blank.');`
- **error** — IF (NOT lRec_ItemID.GET(ID_CODE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982088` — `ERROR('NAV ERROR : Item Identifier Not Found.');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982090` — `lRec_ItemID.DELETE(TRUE);`

---

### Codeunit 50053.FinishRegisteredWhsePick

- Depth: 0
- Call path: Codeunit 50053.FinishRegisteredWhsePick
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5772 | READ | 4 |
| Table 5772 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981968` — `lRec_RegisteredPick.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981969` — `lRec_RegisteredPick.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981970` — `lRec_RegisteredPick.SETRANGE("Shipment/Receipt No.",par_ShipmNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981972` — `lRec_RegisteredPick.SETRANGE("Location Code", GetDfltWHLocation(par_User));`
- **error** — IF (lRec_RegisteredPick.FINDFIRST) THEN → IF (lRec_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981975` — `ERROR('Can not finish more than once.');`
- **record_write** — IF (lRec_RegisteredPick.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981979` — `lRec_RegisteredPick.MODIFY;`

---

### Codeunit 50053.GetDfltWHLocation

- Depth: 0
- Call path: Codeunit 50053.GetDfltWHLocation
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7301 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982262` — `Rec_WHEmployee.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982263` — `Rec_WHEmployee.SETRANGE("User ID", Cod_UserID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982264` — `Rec_WHEmployee.SETRANGE(Default, TRUE);`
- **exit** — IF (Rec_WHEmployee.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982266` — `EXIT(Rec_WHEmployee."Location Code")`
- **error** — IF (Rec_WHEmployee.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982268` — `ERROR('Default Location for User %1 not found.', Cod_UserID);`

---

### Codeunit 50053.GetItemByReffcode

- Depth: 0
- Call path: Codeunit 50053.GetItemByReffcode
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 2 |
| Table 7704 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (ItemRec.GET(SearchCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982525` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982529` — `ItemIdentifierRec.SETRANGE(Code, SearchCode);`
- **exit** — IF (ItemIdentifierRec.FINDFIRST) THEN → IF (ItemRec.GET(ItemIdentifierRec."Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982536` — `EXIT;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982539` — `ERROR('Item/Reffcode tidak ditemukan.');`

---

### Codeunit 50053.GetKartonSuggestion

- Depth: 0
- Call path: Codeunit 50053.GetKartonSuggestion
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982495` — `EXIT(apiResponse);`

---

### Codeunit 50053.GetNoSeries

- Depth: 0
- Call path: Codeunit 50053.GetNoSeries
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 2 |
| Table 310 | READ | 6 |
| Table 5769 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982213` — `lRec_NoSeriesRel.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982214` — `lRec_NoSeries.RESET;`
- **record_lookup** — CASE (par_Type) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982220` — `lRec_WhseSetup.GET;`
- **record_validation** — CASE (par_Type) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982221` — `lRec_WhseSetup.TESTFIELD("Penerimaan Barang Nos.");`
- **record_filter** — CASE (par_Type) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982222` — `lRec_NoSeriesRel.SETRANGE(Code,lRec_WhseSetup."Penerimaan Barang Nos.");`
- **record_filter** — CASE (par_Type) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982223` — `lRec_NoSeriesRel.SETRANGE("Location Code",par_LocationCode);`
- **record_lookup** — CASE (par_Type) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982236` — `lRec_WhseSetup.GET;`
- **record_validation** — CASE (par_Type) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982237` — `lRec_WhseSetup.TESTFIELD("Packing List Nos.");`
- **record_filter** — CASE (par_Type) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982238` — `lRec_NoSeriesRel.SETRANGE(Code,lRec_WhseSetup."Packing List Nos.");`
- **record_filter** — CASE (par_Type) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982239` — `lRec_NoSeriesRel.SETRANGE("Location Code",par_LocationCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982253` — `EXIT(lVar_NewNo);`

---

### Codeunit 50053.GetRegisteredPickNo

- Depth: 0
- Call path: Codeunit 50053.GetRegisteredPickNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5772 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981954` — `lRec_RegisteredPick.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981955` — `lRec_RegisteredPick.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981956` — `lRec_RegisteredPick.SETRANGE("Shipment/Receipt No.",par_ShipmNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981957` — `lRec_RegisteredPick.SETRANGE("Location Code",par_LocCode);`
- **exit** — IF (lRec_RegisteredPick.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981959` — `EXIT(lRec_RegisteredPick."No.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981960` — `ERROR('Shipment No. %1 not found.',par_ShipmNo);`

---

### Codeunit 50053.GetReportID

- Depth: 0
- Call path: Codeunit 50053.GetReportID
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50049 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982277` — `lRec_UserHH.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982278` — `lRec_UserHH.SETRANGE("NAV UserID",par_UserID);`
- **exit** — IF (lRec_UserHH.FINDFIRST) THEN → CASE (par_Type) = par_Type::PenerimaanBarang (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982282` — `EXIT(lRec_UserHH."Penerimaan Barang Report ID");`
- **exit** — IF (lRec_UserHH.FINDFIRST) THEN → CASE (par_Type) = par_Type::PackingList (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982284` — `EXIT(lRec_UserHH."Packing List Report ID");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982287` — `EXIT(0);`

---

### Codeunit 50053.GetUserRole

- Depth: 0
- Call path: Codeunit 50053.GetUserRole
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7301 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982097` — `lRec_WhseEmp.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982098` — `lRec_WhseEmp.SETFILTER("User ID",par_User);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982099` — `lRec_WhseEmp.SETRANGE(Default,TRUE);`
- **exit** — IF (lRec_WhseEmp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982102` — `EXIT(FORMAT(lRec_WhseEmp."User Whse. Type"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982103` — `EXIT('false');`

---

### Codeunit 50053.InboundLOTReq

- Depth: 0
- Call path: Codeunit 50053.InboundLOTReq
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982112` — `lRec_Item.GET(ITEM_NO);`
- **exit** — IF (lRec_Item."Item Tracking Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982115` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982117` — `lRec_ItemTrack.GET(lRec_Item."Item Tracking Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982119-2982122` — `EXIT(lRec_ItemTrack."Lot Purchase Inbound Tracking" OR
           lRec_ItemTrack."Lot Sales Inbound Tracking" OR
           lRec_ItemTrack."Lot Pos. Adjmt. Inb. Tracking" OR
           lRec_ItemTrack."Lot Transfer Tracking");`

---

### Codeunit 50053.PrintPackingList

- Depth: 0
- Call path: Codeunit 50053.PrintPackingList
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50025 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982025` — `lRec_PackingList.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982026` — `lRec_PackingList.SETRANGE("No.", par_No);`
- **object_run** — IF (lRec_PackingList.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982029` — `REPORT.RUN(GetReportID(par_User,lVar_Type::PackingList),FALSE,FALSE,lRec_PackingList)`
- **error** — IF (lRec_PackingList.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982031` — `ERROR('Nothing to Print');`

---

### Codeunit 50053.RegisterFinishWhsePick

- Depth: 0
- Call path: Codeunit 50053.RegisterFinishWhsePick
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 4 |
| Table 5767 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981912` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981913` — `lRec_WhseActHeader.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981914` — `lRec_WhseActHeader.SETRANGE("Shipment/Receipt No.",par_ShipmNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981916` — `lRec_WhseActHeader.SETRANGE("Location Code", GetDfltWHLocation(par_User));`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981918` — `lRec_WhseActLine.RESET;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981919` — `lRec_WhseActLine.SETRANGE("Activity Type",lRec_WhseActHeader.Type);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981920` — `lRec_WhseActLine.SETRANGE("No.",lRec_WhseActHeader."No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981921` — `lRec_WhseActLine.SETRANGE(Breakbulk);`
- **error** — IF (lRec_WhseActHeader.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981929` — `ERROR('Record does not exist.');`

---

### Codeunit 50053.RegisterPackingList

- Depth: 0
- Call path: Codeunit 50053.RegisterPackingList
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50025 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981999` — `lRec_PackingList.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982000` — `lRec_PackingList.SETRANGE("No.",par_No);`

---

### Codeunit 50053.RegisterPenerimaanBarang

- Depth: 0
- Call path: Codeunit 50053.RegisterPenerimaanBarang
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50031 | READ | 2 |
| Table 50032 | READ | 7 |
| Table 50031 | WRITE | 1 |
| Table 50032 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981724` — `lRec_PBHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981725` — `lRec_PBHeader.SETRANGE("No.", par_No);`
- **error** — IF (lRec_PBHeader.FIND('-')) THEN → IF ((NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981729` — `ERROR('Pilih Administrative atau Real Transaction');`
- **record_filter** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981731` — `tPL.SETRANGE("No.", par_No);`
- **record_filter** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981732` — `tPL.SETFILTER("Item No.", '=%1', '');`
- **record_write** — IF (lRec_PBHeader.FIND('-')) THEN → IF (tPL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981734` — `tPL.DELETEALL;`
- **record_filter** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981737` — `tPL.SETRANGE("No.", lRec_PBHeader."No.");`
- **record_filter** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981738` — `tPL.SETFILTER("Item No.", '<>%1', '');`
- **record_filter** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981739` — `tPL.SETRANGE(Quantity, 0);`
- **error** — IF (lRec_PBHeader.FIND('-')) THEN → IF (tPL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981741` — `ERROR('Tidak bisa register karena ada quantity nol');`
- **record_write** — IF (lRec_PBHeader.FIND('-')) THEN → IF (lRec_PBHeader."Assigned User ID" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981757` — `lRec_PBHeader.MODIFY;`
- **commit** — IF (lRec_PBHeader.FIND('-')) THEN → IF (lRec_PBHeader."Assigned User ID" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981758` — `COMMIT;`

---

### Codeunit 50053.RegisterPrintPackingList

- Depth: 0
- Call path: Codeunit 50053.RegisterPrintPackingList
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50025 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982012` — `lRec_PackingList.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982013` — `lRec_PackingList.SETRANGE("No.", par_No);`
- **object_run** — IF (lRec_PackingList.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982016` — `REPORT.RUN(GetReportID(par_User,lVar_Type::PackingList),FALSE,FALSE,lRec_PackingList)`
- **error** — IF (lRec_PackingList.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982018` — `ERROR('Nothing to Print');`

---

### Codeunit 50053.RegisterPrintPenerimaanBarang

- Depth: 0
- Call path: Codeunit 50053.RegisterPrintPenerimaanBarang
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50031 | READ | 2 |
| Table 50031 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981775` — `lRec_PBHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981776` — `lRec_PBHeader.SETRANGE("No.", par_No);`
- **record_write** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981779` — `lRec_PBHeader.MODIFY;`
- **object_run** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981784` — `REPORT.RUN(GetReportID(par_User,lVar_Type::PenerimaanBarang),FALSE,TRUE,lRec_PBHeader);`
- **error** — IF (lRec_PBHeader.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981787` — `ERROR('Nothing to Print');`

---

### Codeunit 50053.RegisterWarehouseMovement

- Depth: 0
- Call path: Codeunit 50053.RegisterWarehouseMovement
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 3 |
| Table 5767 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982040` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982041` — `lRec_WhseActHeader.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982042` — `lRec_WhseActHeader.SETRANGE("No.",par_No);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982044` — `lRec_WhseActLine.RESET;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982045` — `lRec_WhseActLine.SETRANGE("Activity Type",lRec_WhseActHeader.Type);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982046` — `lRec_WhseActLine.SETRANGE("No.",lRec_WhseActHeader."No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982047` — `lRec_WhseActLine.SETRANGE(Breakbulk);`
- **error** — IF (lRec_WhseActHeader.FINDFIRST) THEN → IF (lRec_WhseActLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982053` — `ERROR('Record does not exist.');`

---

### Codeunit 50053.RegisterWhsePick

- Depth: 0
- Call path: Codeunit 50053.RegisterWhsePick
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 4 |
| Table 5767 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981886` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981887` — `lRec_WhseActHeader.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981888` — `lRec_WhseActHeader.SETRANGE("Shipment/Receipt No.",par_ShipmNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981891` — `lRec_WhseActHeader.SETRANGE("Location Code", GetDfltWHLocation(par_User));`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981893` — `lRec_WhseActLine.RESET;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981894` — `lRec_WhseActLine.SETRANGE("Activity Type",lRec_WhseActHeader.Type);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981895` — `lRec_WhseActLine.SETRANGE("No.",lRec_WhseActHeader."No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981896` — `lRec_WhseActLine.SETRANGE(Breakbulk);`
- **error** — IF (lRec_WhseActHeader.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981903` — `ERROR('Record does not exist.');`

---

### Codeunit 50053.RegisterWhsePutAway

- Depth: 0
- Call path: Codeunit 50053.RegisterWhsePutAway
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 4 |
| Table 5767 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981845` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981846` — `lRec_WhseActHeader.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981847` — `lRec_WhseActHeader.SETRANGE("No.",par_No);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981848` — `lRec_WhseActHeader.SETRANGE("Location Code", GetDfltWHLocation(par_User));`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981850` — `lRec_WhseActLine.RESET;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981851` — `lRec_WhseActLine.SETRANGE("Activity Type",lRec_WhseActHeader.Type);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981852` — `lRec_WhseActLine.SETRANGE("No.",lRec_WhseActHeader."No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981853` — `lRec_WhseActLine.SETRANGE(Breakbulk);`
- **error** — IF (lRec_WhseActHeader.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981860` — `ERROR('Record does not exist.');`

---

### Codeunit 50053.SetItemSpecDalamKota

- Depth: 0
- Call path: Codeunit 50053.SetItemSpecDalamKota
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50025 | READ | 1 |
| Table 50026 | READ | 1 |
| Table 5404 | READ | 1 |
| Table 50026 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982131` — `lRec_PackingListHeader.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982134` — `lRec_PackingListLine.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN → IF (lRec_PackingListLine.GET(par_No,par_LineNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982136` — `lRec_ItemUOM.RESET;`
- **record_write** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN → IF (lRec_PackingListLine.GET(par_No,par_LineNo)) THEN → IF (lRec_ItemUOM.GET(lRec_PackingListLine."Item No.",lRec_PackingListLine."Unit Of Measure Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982143` — `lRec_PackingListLine.MODIFY;`
- **record_write** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (lRec_PackingListHeader."Dalam Kota") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982152` — `lRec_PackingListLine.MODIFY;`

---

### Codeunit 50053.SplitLine

- Depth: 0
- Call path: Codeunit 50053.SplitLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981987` — `lRec_WhseActLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981988` — `lRec_WhseActLine.SETRANGE("Activity Type",par_ActType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981989` — `lRec_WhseActLine.SETRANGE("No.",par_No);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2981990` — `lRec_WhseActLine.SETRANGE("Line No.",par_LineNo);`

---

### Codeunit 50053.ValidateItemPackingList

- Depth: 0
- Call path: Codeunit 50053.ValidateItemPackingList
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 28

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 2 |
| Table 50025 | READ | 1 |
| Table 50026 | READ | 5 |
| Table 5404 | READ | 2 |
| Table 7704 | READ | 1 |
| Table 50026 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982305` — `lRec_PackingListHeader.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982310` — `lRec_Item.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (lRec_Item.GET(lVar_ItemNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982314` — `lRec_ItemIdentifier.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982319` — `lRec_Item.RESET;`
- **record_lookup** — IF (lRec_PackingListHeader.GET(par_No)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982320` — `lRec_Item.GET(lVar_ItemNo);`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982322` — `lRec_PackingListLine.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982323` — `lRec_PackingListLine.SETRANGE("No.",lRec_PackingListHeader."No.");`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982333` — `lRec_PackingListLineNew.VALIDATE("Item No.",lRec_Item."No.");`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982334` — `lRec_PackingListLineNew.VALIDATE("No. Karton",par_NoKarton);`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982338` — `lRec_ItemUOM.RESET;`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN → IF (lRec_ItemUOM.GET(lRec_PackingListLineNew."Item No.",lRec_PackingListLineNew."Unit Of Measure Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982344` — `lRec_PackingListLineNew.VALIDATE("Berat per Karton",lRec_ItemUOM.Weight);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN → IF (lRec_PackingListHeader."Dalam Kota") ELSE → IF (par_beratPerCtn <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982362` — `lRec_PackingListLineNew.VALIDATE("Berat per Karton",par_beratPerCtn);`
- **record_write** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982365` — `lRec_PackingListLineNew.INSERT(TRUE);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982370` — `lRec_PackingListLineNew.VALIDATE(Quantity,par_Qty);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN → IF (par_JmlKarton <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982372` — `lRec_PackingListLineNew.VALIDATE("Jumlah Karton",par_JmlKarton);`
- **record_write** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982373` — `lRec_PackingListLineNew.MODIFY(TRUE);`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982376` — `lRec_PackingListLine.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982377` — `lRec_PackingListLine.SETRANGE("No.",lRec_PackingListHeader."No.");`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982378` — `lRec_PackingListLine.SETRANGE("Line No.",par_LineNo);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982381` — `lRec_PackingListLine.VALIDATE("Item No.",lRec_Item."No.");`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982382` — `lRec_PackingListLine.VALIDATE("No. Karton",par_NoKarton);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982383` — `lRec_PackingListLine.VALIDATE(Quantity,par_Qty);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN → IF (par_JmlKarton <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982385` — `lRec_PackingListLine.VALIDATE("Jumlah Karton",par_JmlKarton);`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982389` — `lRec_ItemUOM.RESET;`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN → IF (lRec_ItemUOM.GET(lRec_PackingListLine."Item No.",lRec_PackingListLine."Unit Of Measure Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982395` — `lRec_PackingListLine.VALIDATE("Berat per Karton",lRec_ItemUOM.Weight);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN → IF (lRec_PackingListHeader."Dalam Kota") ELSE → IF (par_beratPerCtn <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982413` — `lRec_PackingListLine.VALIDATE("Berat per Karton",par_beratPerCtn);`
- **record_write** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982415` — `lRec_PackingListLine.MODIFY(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2982424` — `EXIT(lVar_LineNo);`

---

### Codeunit 396.GetNextNo

- Depth: 1
- Call path: Codeunit 50053.GetNoSeries → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797038` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 7306.CheckAllLineProcessed

- Depth: 1
- Call path: Codeunit 50053.CheckProcessedBeforeRegWhsePick → Codeunit 7306.CheckAllLineProcessed
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949144` — `lVar_WhseAvtLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949145` — `lVar_WhseAvtLine.SETRANGE("Activity Type",par_WhseActHeader.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949146` — `lVar_WhseAvtLine.SETRANGE("No.",par_WhseActHeader."No.");`
- **record_filter** — IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949148` — `lVar_WhseAvtLine.SETRANGE("Action Type",lVar_WhseAvtLine."Action Type"::Take)`
- **record_filter** — IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) ELSE → IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949150` — `lVar_WhseAvtLine.SETRANGE("Action Type",lVar_WhseAvtLine."Action Type"::Place);`
- **exit** — IF (lVar_WhseAvtLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949152-2949154` — `REPEAT
          IF NOT lVar_WhseAvtLine.Processed THEN
            EXIT(FALSE);`
- **exit** — IF (gVar_FromHH AND (lVar_WhseAvtLine."Confirmed Item No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949158` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949162` — `EXIT(TRUE);`

---

### Codeunit 7306.SetFinish

- Depth: 1
- Call path: Codeunit 50053.RegisterFinishWhsePick → Codeunit 7306.SetFinish
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7306.setFromHH

- Depth: 1
- Call path: Codeunit 50053.CheckProcessedBeforeRegWhsePick → Codeunit 7306.setFromHH
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7307.PickFinishedFromRegisteredPick

- Depth: 1
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5773 | READ | 6 |
| Table 7320 | READ | 2 |
| Table 5773 | WRITE | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950984-2950985` — `WITH par_RegisteredPick DO BEGIN
          lRec_RegWhseActLine.RESET;`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950986` — `lRec_RegWhseActLine.SETRANGE("Activity Type", Type);`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950987` — `lRec_RegWhseActLine.SETRANGE("No.", "No.");`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950988` — `lRec_RegWhseActLine.SETRANGE("Action Type", lRec_RegWhseActLine."Action Type"::Take);`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950989` — `lRec_RegWhseActLine.SETRANGE(Processed, FALSE);`
- **record_write** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950992` — `lRec_RegWhseActLine.MODIFY;`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950995` — `lRec_WhseShipmHeader.SETRANGE(lRec_WhseShipmHeader."No.","Shipment/Receipt No.");`
- **record_write** — IF (NOT par_RegisteredPick.Finished) THEN → IF (lRec_WhseShipmHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951000` — `lRec_WhseShipmHeader.MODIFY;`

---

### Codeunit 7307.setFromHH

- Depth: 1
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.setFromHH
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 50025.Register

- Depth: 1
- Call path: Codeunit 50053.RegisterPackingList → Table 50025.Register
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 30

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50026 | READ | 16 |
| Table 5404 | READ | 1 |
| Table 5773 | READ | 9 |
| Table 50025 | WRITE | 1 |
| Table 50026 | WRITE | 2 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217690` — `tRec.TESTFIELD(Status, Status::Open);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217693` — `tPLL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217694` — `tPLL.SETRANGE("No.", tRec."No.");`
- **record_write** — IF (tPLL.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217696-217699` — `REPEAT
        IF tPLL.Quantity = 0 THEN BEGIN
          IF tPLL."Item No." = '' THEN
            tPLL.DELETE`
- **error** — IF (tPLL.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217701` — `ERROR(Text50001,tPLL."Item No.");`
- **exit** — IF (GUIALLOWED) THEN → IF (NOT CONFIRM(Text50000,FALSE,"No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217708` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217713` — `tRec.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217717` — `tPLL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217718` — `tPLL.SETCURRENTKEY("No.","Source Pick No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217719` — `tPLL.SETRANGE("No.", tRec."No.");`
- **record_lookup** — IF (tPLL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217721-217726` — `REPEAT
        //T14.06 nInt += 1;
        IF tRec."Dalam Kota" THEN
          IF tIUoM.GET(tPLL."Item No.", tPLL."Unit Of Measure Code") THEN
          BEGIN
            tPLL.Panjang := tIUoM.Length;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217735` — `tPLL.MODIFY;`
- **error** — IF ((tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217738` — `ERROR(Text50002,tPLL."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217743` — `tPLL2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217744` — `tPLL2.SETCURRENTKEY("No.","Source Pick No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217745` — `tPLL2.SETRANGE("No.", "No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217746` — `tPLL2.SETRANGE("Source Pick No.", tPLL."Source Pick No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217748` — `tPLL2.SETRANGE("Item No.", tPLL."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217754` — `tRWAL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217755` — `tRWAL.SETRANGE("No.", tPLL."Source Pick No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217757` — `tRWAL.SETRANGE("Item No.",tPLL."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217758` — `tRWAL.SETRANGE("Action Type", tRWAL."Action Type"::Place);`
- **error** — IF ((lVar_TotQtyBase <> tmpDec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217766` — `ERROR('Packing List Quantity harus sama dengan Qty To Ship untuk item %1', tPLL."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217782` — `tRWAL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217783` — `tRWAL.SETRANGE("No.", "Pick No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217784` — `tRWAL.SETRANGE("Action Type", tRWAL."Action Type"::Place);`
- **record_filter** — IF (tRWAL.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217786-217787` — `REPEAT
          tPLL2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217788` — `tPLL2.SETRANGE("No.", "No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217789` — `tPLL2.SETRANGE("Item No.", tRWAL."Item No.");`
- **error** — IF (NOT tPLL2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:217791` — `ERROR(Text50003,tRWAL."Item No.");`

---

### Table 50026.ModifyLineRecord

- Depth: 1
- Call path: Codeunit 50053.ValidateItemPackingList → Table 50026.ModifyLineRecord
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50025 | READ | 2 |
| Table 50026 | READ | 5 |
| Table 50026 | WRITE | 6 |

**Source-level effects by branch**

- **exit** — IF ("No. Karton" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218507` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218510` — `tPH.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218511` — `tPH.SETRANGE("No.","No.");`
- **exit** — IF (tPH.FINDFIRST) THEN → IF (tPH."Dalam Kota") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218514` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218517` — `tPL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218518` — `tPL.SETRANGE("No.", "No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218519` — `tPL.SETFILTER("Line No.", '<> %1',"Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218520` — `tPL.SETRANGE("No. Karton", "No. Karton");`
- **record_write** — IF (tPL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218529` — `tPL.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218535` — `tPL.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218541` — `tPL.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218548` — `tPL.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218555` — `tPL.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218562` — `tPL.MODIFY;`

---

### Table 50026.SumCubage

- Depth: 1
- Call path: Codeunit 50053.ValidateItemPackingList → Table 50026.SumCubage
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50025 | READ | 2 |
| Table 50026 | READ | 4 |
| Table 50025 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218659` — `lRec_PackingListHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218660` — `lRec_PackingListHeader.SETRANGE("No.","No.");`
- **record_filter** — IF (lRec_PackingListHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218662` — `lRec_PackingListLine.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218663` — `lRec_PackingListLine.SETRANGE("No.",lRec_PackingListHeader."No.");`
- **record_filter** — IF (lRec_PackingListHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218664` — `lRec_PackingListLine.SETFILTER("Line No.",'<>%1',lRec_CurrLine."Line No.");`
- **record_write** — IF (lRec_PackingListHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218681` — `lRec_PackingListHeader.MODIFY;`

---

### Table 50031.RegisterPenerimaanBarang

- Depth: 1
- Call path: Codeunit 50053.RegisterPenerimaanBarang → Table 50031.RegisterPenerimaanBarang
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 23

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 4 |
| Table 50032 | READ | 9 |
| Table 6502 | READ | 2 |
| Table 50031 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219316` — `tPBH.TESTFIELD("Source Document");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219317` — `tPBH.TESTFIELD("Doc. Status","Doc. Status"::Open);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219318` — `tPBH.TESTFIELD("No. Surat Jalan");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219338` — `tPL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219339` — `tPL.SETFILTER("No.", tPBH."No.");`
- **record_validation** — IF (tPL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219342-219343` — `REPEAT
          tPL.TESTFIELD("Item No.");`
- **record_filter** — IF (tPL.FIND('-')) THEN → IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219346` — `tItem.RESET;`
- **record_filter** — IF (tPL.FIND('-')) THEN → IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219347` — `tItem.SETFILTER(tItem."No.", tPL."Item No.");`
- **error** — IF (tPL.FIND('-')) THEN → IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) THEN → IF (tItem.FINDFIRST) THEN → IF (tItem."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219351` — `ERROR('%1 - %2, Lot No. Cannot Be Empty',tPL."Item No.",tPL.Description);`
- **error** — IF (tPL.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219357` — `ERROR('Cannot Register Document Because There Is No Line Item');`
- **record_filter** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219363` — `tPL.RESET;`
- **record_filter** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219364` — `tPL.SETRANGE("No.", "No.");`
- **record_filter** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN → IF (tPL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219366-219369` — `REPEAT
          IF tPL."Expiration Date" = 0D THEN
          BEGIN
            tItem.RESET;`
- **record_filter** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219370` — `tItem.SETRANGE("No.", tPL."Item No.");`
- **record_filter** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN → IF (tItem.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219373` — `tITC.RESET;`
- **record_filter** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN → IF (tItem.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219374` — `tITC.SETRANGE(Code, tItem."Item Tracking Code");`
- **error** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN → IF (tItem.FIND('-')) THEN → IF ((tITC.FIND('-')) AND (tITC."Man. Expir. Date Entry Reqd.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219376` — `ERROR('Line No. %1, Item No. %2 Expiration Date Cannot Be Empty', tPL."Line No.", tPL."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219387` — `tPL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219388` — `tPL.SETRANGE("No.", "No.");`
- **record_validation** — CASE (TRUE) = (qtyOutstanding = qtyPenerimaan) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219396` — `tPBH.VALIDATE("Applied Status", tPBH."Applied Status"::Open);`
- **record_validation** — CASE (TRUE) = (qtyOutstanding = 0) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219398` — `tPBH.VALIDATE("Applied Status", tPBH."Applied Status"::"Completely Applied");`
- **record_validation** — CASE (TRUE) = (qtyOutstanding <> qtyPenerimaan) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219400` — `tPBH.VALIDATE("Applied Status", tPBH."Applied Status"::"Partially Applied");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:219404` — `tPBH.MODIFY;`

---

### Table 5767.SplitLine

- Depth: 1
- Call path: Codeunit 50053.SplitLine → Table 5767.SplitLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 2 |
| Table 5767 | WRITE | 2 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:154053` — `WhseActivLine.TESTFIELD("Qty. to Handle");`
- **error** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") THEN → IF (WhseActivLine."Breakbulk No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:154056` — `ERROR(Text007);`
- **record_validation** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:154057` — `WhseActivLine.TESTFIELD("Action Type",WhseActivLine."Action Type"::Place);`
- **record_validation** — IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:154060-154061` — `WhseActivLine.FIELDERROR(
          "Qty. to Handle",STRSUBSTNO(Text003,WhseActivLine.FIELDCAPTION("Qty. Outstanding")));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:154063` — `NewWhseActivLine.SETRANGE("No.",WhseActivLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:154070` — `NewWhseActivLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:154101` — `NewWhseActivLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:154112` — `WhseActivLine.MODIFY;`

---

### Codeunit 396.GetNextNo3

- Depth: 2
- Call path: Codeunit 50053.GetNoSeries → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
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

### Codeunit 7302.CalcCubageAndWeight

- Depth: 2
- Call path: Codeunit 50053.SplitLine → Table 5767.SplitLine → Codeunit 7302.CalcCubageAndWeight
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7306.Code

- Depth: 2
- Call path: Codeunit 50053.CheckProcessedBeforeRegWhsePick → Codeunit 7306.setFromHH → Codeunit 7306.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 3 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949059-2949065` — `WITH WhseActivLine DO BEGIN
        IF ("Activity Type" = "Activity Type"::"Invt. Movement") AND
           NOT ("Source Document" IN ["Source Document"::" ",
                                      "Source Document"::"Prod. Consumption",
                                      "Source Document"::"Assembly Consumption"])
        THEN
          ERROR(Text002,"Source Document");`
- **exit** — IF (GUIALLOWED) THEN → IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949072` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949078` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949079` — `lRec_WhseActHeader.SETRANGE(Type,"Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949080` — `lRec_WhseActHeader.SETRANGE("No.","No.");`

---

### Codeunit 7307.Code

- Depth: 2
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 23

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |
| Table 5767 | READ | 18 |
| Table 5767 | WRITE | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949281-2949282` — `WITH WhseActivHeader DO BEGIN
        WhseActivLine.SETRANGE("Activity Type",WhseActivLine."Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949283` — `WhseActivLine.SETRANGE("No.",WhseActivLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949284` — `WhseActivLine.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **error** — IF (NOT WhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949286` — `ERROR(Text003);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949300` — `SourceCodeSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949315-2949316` — `WhseActivLine.SETCURRENTKEY(
          "Activity Type","No.","Whse. Document Type","Whse. Document No.");`
- **record_write** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949322` — `WhseActivLine.DELETE`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949326` — `WhseActivLine.VALIDATE("Qty. Outstanding",QtyDiff);`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949329` — `WhseActivLine.VALIDATE("Qty. to Handle",QtyDiff);`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE → IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949333` — `WhseActivLine.VALIDATE("Qty. to Handle",0);`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949334-2949335` — `WhseActivLine.VALIDATE(
                "Qty. Handled",WhseActivLine.Quantity - WhseActivLine."Qty. Outstanding");`
- **record_write** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949336` — `WhseActivLine.MODIFY;`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949359` — `WhseActivLine.RESET;`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949360-2949361` — `WhseActivLine.SETCURRENTKEY(
            "Activity Type","No.","Whse. Document Type","Whse. Document No.");`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949362` — `WhseActivLine.SETRANGE("Activity Type",Type);`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949363` — `WhseActivLine.SETRANGE("No.","No.");`
- **record_write** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949371` — `OldWhseActivLine.DELETE;`
- **record_write** — IF (LineCount = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949377` — `OldWhseActivLine.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949379` — `WhseActivLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949380` — `WhseActivLine.SETRANGE("Activity Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949381` — `WhseActivLine.SETRANGE("No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949382` — `WhseActivLine.SETFILTER("Qty. Outstanding",'<>%1',0);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949394` — `COMMIT;`

---

### Table 50026.CalcCubage

- Depth: 2
- Call path: Codeunit 50053.ValidateItemPackingList → Table 50026.ModifyLineRecord → Table 50026.CalcCubage
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 50026.UpdateHeaderInfo

- Depth: 2
- Call path: Codeunit 50053.RegisterPackingList → Table 50025.Register → Table 50026.UpdateHeaderInfo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50025 | READ | 2 |
| Table 50026 | READ | 7 |
| Table 50025 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218435` — `tPH.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218436` — `tPH.SETRANGE("No.", vNo);`
- **record_filter** — IF (tPH.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218442` — `tPL.RESET;`
- **record_filter** — IF (tPH.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218443` — `tPL.SETCURRENTKEY("No.", "No. Karton");`
- **record_filter** — IF (tPH.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218444` — `tPL.SETRANGE("No.", vNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218487` — `tPL.SETRANGE("No.", vNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:218498` — `tPH.MODIFY;`

---

### Table 5767.GetLocation

- Depth: 2
- Call path: Codeunit 50053.SplitLine → Table 5767.SplitLine → Table 5767.GetLocation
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
  - Evidence: `AllObjects.txt:154012` — `Location.GET(LocationCode);`

---

## 4. Condition-to-data lineage

### Codeunit 50053.CallApi

CASE condition: restMethod
- Source: AllObjects.txt:2982453
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.CheckItemTrackPenerimaanBrg

IF condition: PenerimaanBrgLine.FINDFIRST
- Source: AllObjects.txt:2982168
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PenerimaanBrgLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemRec.FIND('-')
- Source: AllObjects.txt:2982172
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PenerimaanBrgLine.FINDFIRST) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemRec."Item Tracking Code" <> ''
- Source: AllObjects.txt:2982174
- Table field references:
  - ItemRec -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PenerimaanBrgLine.FINDFIRST) = True -> IF (ItemRec.FIND('-')) = True
    - Unresolved incoming values: ItemRec."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.CheckProcessedBeforeRegWhsePick

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: AllObjects.txt:2981942
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.CheckProcessedBeforeRegWhsePut

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: AllObjects.txt:2981873
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.CommentLinePenerimaanBarang

IF condition: lRec_CommentLine.FINDLAST
- Source: AllObjects.txt:2981801
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_CommentLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.CreateItemIdentifier

IF condition: ID_CODE = ''
- Source: AllObjects.txt:2982061
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ID_CODE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ITEM_CODE = ''
- Source: AllObjects.txt:2982064
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ID_CODE = '') = True
    - Unresolved incoming values: ITEM_CODE
  - Incoming path 2: IF (ID_CODE = '') = False
    - Unresolved incoming values: ITEM_CODE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UOM = ''
- Source: AllObjects.txt:2982067
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ID_CODE = '') = True -> IF (ITEM_CODE = '') = True
    - Unresolved incoming values: UOM
  - Incoming path 2: IF (ID_CODE = '') = False -> IF (ITEM_CODE = '') = True
    - Unresolved incoming values: UOM
  - Incoming path 3: IF (ID_CODE = '') = True -> IF (ITEM_CODE = '') = False
    - Unresolved incoming values: UOM
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_ItemID.GET(ID_CODE)
- Source: AllObjects.txt:2982070
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ID_CODE = '') = True -> IF (ITEM_CODE = '') = True -> IF (UOM = '') = True
    - Unresolved incoming values: ID_CODE
  - Incoming path 2: IF (ID_CODE = '') = False -> IF (ITEM_CODE = '') = True -> IF (UOM = '') = True
    - Unresolved incoming values: ID_CODE
  - Incoming path 3: IF (ID_CODE = '') = True -> IF (ITEM_CODE = '') = False -> IF (UOM = '') = True
    - Unresolved incoming values: ID_CODE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.DeleteItemIdentifier

IF condition: ID_CODE = ''
- Source: AllObjects.txt:2982084
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ID_CODE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT lRec_ItemID.GET(ID_CODE)
- Source: AllObjects.txt:2982087
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ID_CODE = '') = True
    - Unresolved incoming values: ID_CODE
  - Incoming path 2: IF (ID_CODE = '') = False
    - Unresolved incoming values: ID_CODE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.FinishRegisteredWhsePick

IF condition: lRec_RegisteredPick.FINDFIRST
- Source: AllObjects.txt:2981973
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_RegisteredPick.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_RegisteredPick.Finished
- Source: AllObjects.txt:2981974
- Table field references:
  - lRec_RegisteredPick -> Table 5772 (Registered Whse. Activity Hdr.).Finished [Field 50066, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_RegisteredPick.FINDFIRST) = True
    - Unresolved incoming values: lRec_RegisteredPick.Finished
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.GetDfltWHLocation

IF condition: Rec_WHEmployee.FINDFIRST
- Source: AllObjects.txt:2982265
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_WHEmployee.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.GetItemByReffcode

IF condition: ItemRec.GET(SearchCode)
- Source: AllObjects.txt:2982521
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SearchCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemIdentifierRec.FINDFIRST
- Source: AllObjects.txt:2982530
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemRec.GET(SearchCode)) = True
    - Unresolved incoming values: ItemIdentifierRec.FINDFIRST
  - Incoming path 2: IF (ItemRec.GET(SearchCode)) = False
    - Unresolved incoming values: ItemIdentifierRec.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemRec.GET(ItemIdentifierRec."Item No.")
- Source: AllObjects.txt:2982532
- Table field references:
  - ItemIdentifierRec -> Table 7704 (Item Identifier).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemRec.GET(SearchCode)) = True -> IF (ItemIdentifierRec.FINDFIRST) = True
    - Unresolved incoming values: ItemIdentifierRec."Item No."
  - Incoming path 2: IF (ItemRec.GET(SearchCode)) = False -> IF (ItemIdentifierRec.FINDFIRST) = True
    - Unresolved incoming values: ItemIdentifierRec."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.GetNoSeries

CASE condition: par_Type
- Source: AllObjects.txt:2982217
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_NoSeriesRel.FINDFIRST
- Source: AllObjects.txt:2982224
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE par_Type IN (1)
    - Unresolved incoming values: lRec_NoSeriesRel.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_NoSeries.GET(lRec_WhseSetup."Penerimaan Barang Nos.")
- Source: AllObjects.txt:2982228
- Table field references:
  - lRec_WhseSetup -> Table 5769 (Warehouse Setup).Penerimaan Barang Nos. [Field 50000, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE par_Type IN (1) -> IF (lRec_NoSeriesRel.FINDFIRST) = False
    - Unresolved incoming values: lRec_WhseSetup."Penerimaan Barang Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_NoSeriesRel.FINDFIRST
- Source: AllObjects.txt:2982240
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE par_Type IN (2)
    - Unresolved incoming values: lRec_NoSeriesRel.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_NoSeries.GET(lRec_WhseSetup."Packing List Nos.")
- Source: AllObjects.txt:2982244
- Table field references:
  - lRec_WhseSetup -> Table 5769 (Warehouse Setup).Packing List Nos. [Field 50001, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE par_Type IN (2) -> IF (lRec_NoSeriesRel.FINDFIRST) = False
    - Unresolved incoming values: lRec_WhseSetup."Packing List Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.GetRegisteredPickNo

IF condition: lRec_RegisteredPick.FINDFIRST
- Source: AllObjects.txt:2981958
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_RegisteredPick.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.GetReportID

IF condition: lRec_UserHH.FINDFIRST
- Source: AllObjects.txt:2982279
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_UserHH.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: par_Type
- Source: AllObjects.txt:2982280
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.GetUserRole

IF condition: lRec_WhseEmp.FINDFIRST
- Source: AllObjects.txt:2982100
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseEmp.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.InboundLOTReq

IF condition: lRec_Item."Item Tracking Code" = ''
- Source: AllObjects.txt:2982114
- Table field references:
  - lRec_Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.PrintPackingList

IF condition: lRec_PackingList.FIND('-')
- Source: AllObjects.txt:2982027
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterFinishWhsePick

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: AllObjects.txt:2981917
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLine.FINDFIRST
- Source: AllObjects.txt:2981922
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterPackingList

IF condition: lRec_PackingList.FINDFIRST
- Source: AllObjects.txt:2982001
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_PackingList.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterPenerimaanBarang

IF condition: lRec_PBHeader.FIND('-')
- Source: AllObjects.txt:2981726
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")
- Source: AllObjects.txt:2981728
- Table field references:
  - lRec_PBHeader -> Table 50031 (Penerimaan Barang Header).Administrative [Field 47, Boolean]
  - lRec_PBHeader -> Table 50031 (Penerimaan Barang Header).Real Transaction [Field 48, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PBHeader.FIND('-')) = True
    - Unresolved incoming values: lRec_PBHeader.Administrative, lRec_PBHeader."Real Transaction"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FIND('-')
- Source: AllObjects.txt:2981733
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PBHeader.FIND('-')) = True -> IF ((NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")) = True
  - Incoming path 2: IF (lRec_PBHeader.FIND('-')) = True -> IF ((NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FINDFIRST
- Source: AllObjects.txt:2981740
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PBHeader.FIND('-')) = True -> IF ((NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")) = True -> IF (tPL.FIND('-')) = True
    - Unresolved incoming values: tPL.FINDFIRST
  - Incoming path 2: IF (lRec_PBHeader.FIND('-')) = True -> IF ((NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")) = False -> IF (tPL.FIND('-')) = True
    - Unresolved incoming values: tPL.FINDFIRST
  - Incoming path 3: IF (lRec_PBHeader.FIND('-')) = True -> IF ((NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")) = True -> IF (tPL.FIND('-')) = False
    - Unresolved incoming values: tPL.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PBHeader."Assigned User ID" = ''
- Source: AllObjects.txt:2981753
- Table field references:
  - lRec_PBHeader -> Table 50031 (Penerimaan Barang Header).Assigned User ID [Field 10, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PBHeader.FIND('-')) = True -> IF ((NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")) = True -> IF (tPL.FIND('-')) = True -> IF (tPL.FINDFIRST) = True
    - Unresolved incoming values: lRec_PBHeader."Assigned User ID"
  - Incoming path 2: IF (lRec_PBHeader.FIND('-')) = True -> IF ((NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")) = False -> IF (tPL.FIND('-')) = True -> IF (tPL.FINDFIRST) = True
    - Unresolved incoming values: lRec_PBHeader."Assigned User ID"
  - Incoming path 3: IF (lRec_PBHeader.FIND('-')) = True -> IF ((NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")) = True -> IF (tPL.FIND('-')) = False -> IF (tPL.FINDFIRST) = True
    - Unresolved incoming values: lRec_PBHeader."Assigned User ID"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterPrintPackingList

IF condition: lRec_PackingList.FIND('-')
- Source: AllObjects.txt:2982014
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterPrintPenerimaanBarang

IF condition: lRec_PBHeader.FIND('-')
- Source: AllObjects.txt:2981777
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterWarehouseMovement

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: AllObjects.txt:2982043
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLine.FINDFIRST
- Source: AllObjects.txt:2982048
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterWhsePick

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: AllObjects.txt:2981892
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLine.FINDFIRST
- Source: AllObjects.txt:2981897
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterWhsePutAway

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: AllObjects.txt:2981849
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLine.FINDFIRST
- Source: AllObjects.txt:2981854
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.SetItemSpecDalamKota

IF condition: lRec_PackingListHeader.GET(par_No)
- Source: AllObjects.txt:2982132
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListHeader."Dalam Kota"
- Source: AllObjects.txt:2982133
- Table field references:
  - lRec_PackingListHeader -> Table 50025 (Packing List Header).Dalam Kota [Field 25, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListLine.GET(par_No,par_LineNo)
- Source: AllObjects.txt:2982135
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True
    - Unresolved incoming values: par_No, par_LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_ItemUOM.GET(lRec_PackingListLine."Item No.",lRec_PackingListLine."Unit Of Measure Code")
- Source: AllObjects.txt:2982137
- Table field references:
  - lRec_PackingListLine -> Table 50026 (Packing List Line).Item No. [Field 3, Code20]
  - lRec_PackingListLine -> Table 50026 (Packing List Line).Unit Of Measure Code [Field 7, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True -> IF (lRec_PackingListLine.GET(par_No,par_LineNo)) = True
    - Unresolved incoming values: lRec_PackingListLine."Item No.", lRec_PackingListLine."Unit Of Measure Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.SplitLine

IF condition: lRec_WhseActLine.FINDFIRST
- Source: AllObjects.txt:2981991
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.ValidateItemPackingList

IF condition: lRec_PackingListHeader.GET(par_No)
- Source: AllObjects.txt:2982306
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_Item.GET(lVar_ItemNo)
- Source: AllObjects.txt:2982311
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True
    - lVar_ItemNo := par_Code (source line 2982309)
      - Upstream par_Code has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_ItemIdentifier.GET(par_Code)
- Source: AllObjects.txt:2982315
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False
    - Unresolved incoming values: par_Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListLine.FINDLAST
- Source: AllObjects.txt:2982324
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = True
    - Unresolved incoming values: lRec_PackingListLine.FINDLAST
  - Incoming path 2: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = True
    - Unresolved incoming values: lRec_PackingListLine.FINDLAST
  - Incoming path 3: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = False
    - Unresolved incoming values: lRec_PackingListLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_LineNo = 0
- Source: AllObjects.txt:2982327
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = True -> IF (lRec_PackingListLine.FINDLAST) = True
    - Unresolved incoming values: par_LineNo
  - Incoming path 2: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = True -> IF (lRec_PackingListLine.FINDLAST) = True
    - Unresolved incoming values: par_LineNo
  - Incoming path 3: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = False -> IF (lRec_PackingListLine.FINDLAST) = True
    - Unresolved incoming values: par_LineNo
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListHeader."Dalam Kota"
- Source: AllObjects.txt:2982337
- Table field references:
  - lRec_PackingListHeader -> Table 50025 (Packing List Header).Dalam Kota [Field 25, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - Incoming path 2: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - Incoming path 3: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = False -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_ItemUOM.GET(lRec_PackingListLineNew."Item No.",lRec_PackingListLineNew."Unit Of Measure Code")
- Source: AllObjects.txt:2982339
- Table field references:
  - lRec_PackingListLineNew -> Table 50026 (Packing List Line).Item No. [Field 3, Code20]
  - lRec_PackingListLineNew -> Table 50026 (Packing List Line).Unit Of Measure Code [Field 7, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True
    - Unresolved incoming values: lRec_PackingListLineNew."Item No.", lRec_PackingListLineNew."Unit Of Measure Code"
  - Incoming path 2: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True
    - Unresolved incoming values: lRec_PackingListLineNew."Item No.", lRec_PackingListLineNew."Unit Of Measure Code"
  - Incoming path 3: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = False -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True
    - Unresolved incoming values: lRec_PackingListLineNew."Item No.", lRec_PackingListLineNew."Unit Of Measure Code"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_pjg <> 0
- Source: AllObjects.txt:2982347
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False
    - Unresolved incoming values: par_pjg
  - Incoming path 2: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False
    - Unresolved incoming values: par_pjg
  - Incoming path 3: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = False -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False
    - Unresolved incoming values: par_pjg
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_lbr <> 0
- Source: AllObjects.txt:2982351
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True
    - Unresolved incoming values: par_lbr
  - Incoming path 2: IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True
    - Unresolved incoming values: par_lbr
  - Incoming path 3: IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = False -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True
    - Unresolved incoming values: par_lbr
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_tinggi <> 0
- Source: AllObjects.txt:2982355
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_Item.GET(lVar_ItemNo)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True
    - Unresolved incoming values: par_tinggi
  - Incoming path 2: IF (lRec_ItemIdentifier.GET(par_Code)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True
    - Unresolved incoming values: par_tinggi
  - Incoming path 3: IF (lRec_ItemIdentifier.GET(par_Code)) = False -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True
    - Unresolved incoming values: par_tinggi
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (par_pjg <> 0) AND (par_lbr <> 0) AND (par_tinggi <> 0)
- Source: AllObjects.txt:2982359
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True -> IF (par_tinggi <> 0) = True
    - Unresolved incoming values: par_pjg, par_lbr, par_tinggi
  - Incoming path 2: IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True -> IF (par_tinggi <> 0) = True
    - Unresolved incoming values: par_pjg, par_lbr, par_tinggi
  - Incoming path 3: IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True -> IF (par_tinggi <> 0) = True
    - Unresolved incoming values: par_pjg, par_lbr, par_tinggi
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_beratPerCtn <> 0
- Source: AllObjects.txt:2982361
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True -> IF (par_tinggi <> 0) = True -> IF ((par_pjg <> 0) AND (par_lbr <> 0) AND (par_tinggi <> 0)) = True
    - Unresolved incoming values: par_beratPerCtn
  - Incoming path 2: IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True -> IF (par_tinggi <> 0) = True -> IF ((par_pjg <> 0) AND (par_lbr <> 0) AND (par_tinggi <> 0)) = True
    - Unresolved incoming values: par_beratPerCtn
  - Incoming path 3: IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True -> IF (par_tinggi <> 0) = True -> IF ((par_pjg <> 0) AND (par_lbr <> 0) AND (par_tinggi <> 0)) = True
    - Unresolved incoming values: par_beratPerCtn
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListHeader."Dalam Kota"
- Source: AllObjects.txt:2982367
- Table field references:
  - lRec_PackingListHeader -> Table 50025 (Packing List Header).Dalam Kota [Field 25, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True -> IF (lRec_ItemUOM.GET(lRec_PackingListLineNew."Item No.",lRec_PackingListLineNew."Unit Of Measure Code")) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - Incoming path 2: IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True -> IF (lRec_ItemUOM.GET(lRec_PackingListLineNew."Item No.",lRec_PackingListLineNew."Unit Of Measure Code")) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - Incoming path 3: IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = False -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True -> IF (lRec_ItemUOM.GET(lRec_PackingListLineNew."Item No.",lRec_PackingListLineNew."Unit Of Measure Code")) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_JmlKarton <> 0
- Source: AllObjects.txt:2982371
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> CASE 
    - Unresolved incoming values: par_JmlKarton
  - Incoming path 2: IF (lRec_PackingListHeader.GET(par_No)) = True -> CASE 
    - Unresolved incoming values: par_JmlKarton
  - Incoming path 3: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> CASE 
    - Unresolved incoming values: par_JmlKarton
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListLine.FINDFIRST
- Source: AllObjects.txt:2982379
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False
    - Unresolved incoming values: lRec_PackingListLine.FINDFIRST
  - Incoming path 2: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False
    - Unresolved incoming values: lRec_PackingListLine.FINDFIRST
  - Incoming path 3: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = False -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False
    - Unresolved incoming values: lRec_PackingListLine.FINDFIRST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_JmlKarton <> 0
- Source: AllObjects.txt:2982384
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True
    - Unresolved incoming values: par_JmlKarton
  - Incoming path 2: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True
    - Unresolved incoming values: par_JmlKarton
  - Incoming path 3: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = False -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True
    - Unresolved incoming values: par_JmlKarton
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListHeader."Dalam Kota"
- Source: AllObjects.txt:2982388
- Table field references:
  - lRec_PackingListHeader -> Table 50025 (Packing List Header).Dalam Kota [Field 25, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - Incoming path 2: IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - Incoming path 3: IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = False -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_ItemUOM.GET(lRec_PackingListLine."Item No.",lRec_PackingListLine."Unit Of Measure Code")
- Source: AllObjects.txt:2982390
- Table field references:
  - lRec_PackingListLine -> Table 50026 (Packing List Line).Item No. [Field 3, Code20]
  - lRec_PackingListLine -> Table 50026 (Packing List Line).Unit Of Measure Code [Field 7, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_Item.GET(lVar_ItemNo)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True
    - Unresolved incoming values: lRec_PackingListLine."Item No.", lRec_PackingListLine."Unit Of Measure Code"
  - Incoming path 2: IF (lRec_ItemIdentifier.GET(par_Code)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True
    - Unresolved incoming values: lRec_PackingListLine."Item No.", lRec_PackingListLine."Unit Of Measure Code"
  - Incoming path 3: IF (lRec_ItemIdentifier.GET(par_Code)) = False -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True
    - Unresolved incoming values: lRec_PackingListLine."Item No.", lRec_PackingListLine."Unit Of Measure Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_pjg <> 0
- Source: AllObjects.txt:2982398
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_Item.GET(lVar_ItemNo)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False
    - Unresolved incoming values: par_pjg
  - Incoming path 2: IF (lRec_ItemIdentifier.GET(par_Code)) = True -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False
    - Unresolved incoming values: par_pjg
  - Incoming path 3: IF (lRec_ItemIdentifier.GET(par_Code)) = False -> IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False
    - Unresolved incoming values: par_pjg
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_lbr <> 0
- Source: AllObjects.txt:2982402
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True
    - Unresolved incoming values: par_lbr
  - Incoming path 2: IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True
    - Unresolved incoming values: par_lbr
  - Incoming path 3: IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True
    - Unresolved incoming values: par_lbr
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_tinggi <> 0
- Source: AllObjects.txt:2982406
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True
    - Unresolved incoming values: par_tinggi
  - Incoming path 2: IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True
    - Unresolved incoming values: par_tinggi
  - Incoming path 3: IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True
    - Unresolved incoming values: par_tinggi
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (par_pjg <> 0) AND (par_lbr <> 0) AND (par_tinggi <> 0)
- Source: AllObjects.txt:2982410
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True -> IF (par_tinggi <> 0) = True
    - Unresolved incoming values: par_pjg, par_lbr, par_tinggi
  - Incoming path 2: IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True -> IF (par_tinggi <> 0) = True
    - Unresolved incoming values: par_pjg, par_lbr, par_tinggi
  - Incoming path 3: IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = False -> IF (par_pjg <> 0) = True -> IF (par_lbr <> 0) = True -> IF (par_tinggi <> 0) = True
    - Unresolved incoming values: par_pjg, par_lbr, par_tinggi
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_beratPerCtn <> 0
- Source: AllObjects.txt:2982412
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> CASE 
    - Unresolved incoming values: par_beratPerCtn
  - Incoming path 2: IF (lRec_PackingListHeader.GET(par_No)) = True -> CASE 
    - Unresolved incoming values: par_beratPerCtn
  - Incoming path 3: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> CASE 
    - Unresolved incoming values: par_beratPerCtn
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListHeader."Dalam Kota"
- Source: AllObjects.txt:2982417
- Table field references:
  - lRec_PackingListHeader -> Table 50025 (Packing List Header).Dalam Kota [Field 25, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True -> IF (lRec_ItemUOM.GET(lRec_PackingListLine."Item No.",lRec_PackingListLine."Unit Of Measure Code")) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - Incoming path 2: IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True -> IF (lRec_ItemUOM.GET(lRec_PackingListLine."Item No.",lRec_PackingListLine."Unit Of Measure Code")) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - Incoming path 3: IF (lRec_PackingListLine.FINDLAST) = True -> IF (par_LineNo = 0) = False -> IF (lRec_PackingListLine.FINDFIRST) = True -> IF (par_JmlKarton <> 0) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True -> IF (lRec_ItemUOM.GET(lRec_PackingListLine."Item No.",lRec_PackingListLine."Unit Of Measure Code")) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7306.CheckAllLineProcessed

IF condition: par_WhseActHeader.Type = par_WhseActHeader.Type::Pick
- Source: AllObjects.txt:2949147
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Type [Field 1, Option]
- Option member: Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_WhseActHeader.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away"
- Source: AllObjects.txt:2949149
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Type [Field 1, Option]
- Option member: Type::Put-away - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False
    - Unresolved incoming values: par_WhseActHeader.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lVar_WhseAvtLine.FINDSET
- Source: AllObjects.txt:2949151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = True
    - Unresolved incoming values: lVar_WhseAvtLine.FINDSET
  - Incoming path 2: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False -> IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") = True
    - Unresolved incoming values: lVar_WhseAvtLine.FINDSET
  - Incoming path 3: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False -> IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") = False
    - Unresolved incoming values: lVar_WhseAvtLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gVar_FromHH AND (lVar_WhseAvtLine."Confirmed Item No." = '')
- Source: AllObjects.txt:2949157
- Table field references:
  - lVar_WhseAvtLine -> Table 5767 (Warehouse Activity Line).Confirmed Item No. [Field 50051, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = True -> IF (lVar_WhseAvtLine.FINDSET) = True
    - Unresolved incoming values: gVar_FromHH, lVar_WhseAvtLine."Confirmed Item No."
  - Incoming path 2: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False -> IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") = True -> IF (lVar_WhseAvtLine.FINDSET) = True
    - Unresolved incoming values: gVar_FromHH, lVar_WhseAvtLine."Confirmed Item No."
  - Incoming path 3: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False -> IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") = False -> IF (lVar_WhseAvtLine.FINDSET) = True
    - Unresolved incoming values: gVar_FromHH, lVar_WhseAvtLine."Confirmed Item No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.PickFinishedFromRegisteredPick

IF condition: NOT par_RegisteredPick.Finished
- Source: AllObjects.txt:2950970
- Table field references:
  - par_RegisteredPick -> Table 5772 (Registered Whse. Activity Hdr.).Finished [Field 50066, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_RegisteredPick.Finished
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_RegisteredPick."Assigned User ID" = ''
- Source: AllObjects.txt:2950975
- Table field references:
  - par_RegisteredPick -> Table 5772 (Registered Whse. Activity Hdr.).Assigned User ID [Field 4, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT par_RegisteredPick.Finished) = True
    - Unresolved incoming values: par_RegisteredPick."Assigned User ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_RegWhseActLine.FIND('-')
- Source: AllObjects.txt:2950990
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = True
  - Incoming path 2: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseShipmHeader.FIND('-')
- Source: AllObjects.txt:2950996
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = True -> IF (lRec_RegWhseActLine.FIND('-')) = True
  - Incoming path 2: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = False -> IF (lRec_RegWhseActLine.FIND('-')) = True
  - Incoming path 3: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = True -> IF (lRec_RegWhseActLine.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 50025.Register

IF condition: tPLL.FINDSET
- Source: AllObjects.txt:217695
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tPLL.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GUIALLOWED
- Source: AllObjects.txt:217706
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPLL.FINDSET) = True
    - Unresolved incoming values: GUIALLOWED
  - Incoming path 2: IF (tPLL.FINDSET) = False
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text50000,FALSE,"No.")
- Source: AllObjects.txt:217707
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True
    - Unresolved incoming values: Text50000
  - Incoming path 2: IF (tPLL.FINDSET) = False -> IF (GUIALLOWED) = True
    - Unresolved incoming values: Text50000
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPLL.FIND('-')
- Source: AllObjects.txt:217720
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True
  - Incoming path 2: IF (tPLL.FINDSET) = False -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True
  - Incoming path 3: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)
- Source: AllObjects.txt:217737
- Table field references:
  - tPLL -> Table 50026 (Packing List Line).Kubikasi [Field 14, Decimal]
  - tPLL -> Table 50026 (Packing List Line).Berat per Karton [Field 16, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True -> IF (tPLL.FIND('-')) = True
    - tPLL.Kubikasi := tPLL.Panjang * tPLL.Lebar * tPLL.Tinggi (source line 217730)
      - Upstream tPLL.Panjang has no tracked assignment on this path
      - Depends on tPLL.Lebar assigned tIUoM.Width at line 217727
    - tPLL."Berat per Karton" := tIUoM.Weight (source line 217733)
      - Upstream tIUoM.Weight has no tracked assignment on this path
  - Incoming path 2: IF (tPLL.FINDSET) = False -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True -> IF (tPLL.FIND('-')) = True
    - tPLL.Kubikasi := tPLL.Panjang * tPLL.Lebar * tPLL.Tinggi (source line 217730)
      - Upstream tPLL.Panjang has no tracked assignment on this path
      - Depends on tPLL.Lebar assigned tIUoM.Width at line 217727
    - tPLL."Berat per Karton" := tIUoM.Weight (source line 217733)
      - Upstream tIUoM.Weight has no tracked assignment on this path
  - Incoming path 3: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = False -> IF (tPLL.FIND('-')) = True
    - tPLL.Kubikasi := tPLL.Panjang * tPLL.Lebar * tPLL.Tinggi (source line 217730)
      - Upstream tPLL.Panjang has no tracked assignment on this path
      - Depends on tPLL.Lebar assigned tIUoM.Width at line 217727
    - tPLL."Berat per Karton" := tIUoM.Weight (source line 217733)
      - Upstream tIUoM.Weight has no tracked assignment on this path
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPLL2.FINDSET
- Source: AllObjects.txt:217749
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True -> IF (tPLL.FIND('-')) = True -> IF ((tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)) = True
    - Unresolved incoming values: tPLL2.FINDSET
  - Incoming path 2: IF (tPLL.FINDSET) = False -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True -> IF (tPLL.FIND('-')) = True -> IF ((tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)) = True
    - Unresolved incoming values: tPLL2.FINDSET
  - Incoming path 3: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = False -> IF (tPLL.FIND('-')) = True -> IF ((tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)) = True
    - Unresolved incoming values: tPLL2.FINDSET
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tRWAL.FINDSET
- Source: AllObjects.txt:217761
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True -> IF (tPLL.FIND('-')) = True -> IF ((tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)) = True -> IF (tPLL2.FINDSET) = True
    - Unresolved incoming values: tRWAL.FINDSET
  - Incoming path 2: IF (tPLL.FINDSET) = False -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True -> IF (tPLL.FIND('-')) = True -> IF ((tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)) = True -> IF (tPLL2.FINDSET) = True
    - Unresolved incoming values: tRWAL.FINDSET
  - Incoming path 3: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = False -> IF (tPLL.FIND('-')) = True -> IF ((tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)) = True -> IF (tPLL2.FINDSET) = True
    - Unresolved incoming values: tRWAL.FINDSET
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (lVar_TotQtyBase <> tmpDec)
- Source: AllObjects.txt:217765
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True -> IF (tPLL.FIND('-')) = True -> IF ((tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)) = True -> IF (tPLL2.FINDSET) = True -> IF (tRWAL.FINDSET) = True
    - Unresolved incoming values: lVar_TotQtyBase, tmpDec
  - Incoming path 2: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True -> IF (tPLL.FIND('-')) = True -> IF ((tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)) = True -> IF (tPLL2.FINDSET) = True -> IF (tRWAL.FINDSET) = True
    - Unresolved incoming values: lVar_TotQtyBase, tmpDec
  - Incoming path 3: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = False -> IF (tPLL.FIND('-')) = True -> IF ((tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)) = True -> IF (tPLL2.FINDSET) = True -> IF (tRWAL.FINDSET) = True
    - Unresolved incoming values: lVar_TotQtyBase, tmpDec
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tRWAL.FINDSET
- Source: AllObjects.txt:217785
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: tRWAL.FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: tRWAL.FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: tRWAL.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT tPLL2.FINDFIRST
- Source: AllObjects.txt:217790
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (tRWAL.FINDSET) = True -> CASE 
    - Unresolved incoming values: tPLL2.FINDFIRST
  - Incoming path 2: CASE  -> IF (tRWAL.FINDSET) = True -> CASE 
    - Unresolved incoming values: tPLL2.FINDFIRST
  - Incoming path 3: CASE  -> IF (tRWAL.FINDSET) = True -> CASE 
    - Unresolved incoming values: tPLL2.FINDFIRST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 50026.ModifyLineRecord

IF condition: "No. Karton" = ''
- Source: AllObjects.txt:218507
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPH.FINDFIRST
- Source: AllObjects.txt:218512
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No. Karton" = '') = True
    - Unresolved incoming values: tPH.FINDFIRST
  - Incoming path 2: IF ("No. Karton" = '') = False
    - Unresolved incoming values: tPH.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPH."Dalam Kota"
- Source: AllObjects.txt:218513
- Table field references:
  - tPH -> Table 50025 (Packing List Header).Dalam Kota [Field 25, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No. Karton" = '') = True -> IF (tPH.FINDFIRST) = True
    - Unresolved incoming values: tPH."Dalam Kota"
  - Incoming path 2: IF ("No. Karton" = '') = False -> IF (tPH.FINDFIRST) = True
    - Unresolved incoming values: tPH."Dalam Kota"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FIND('-')
- Source: AllObjects.txt:218521
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No. Karton" = '') = True -> IF (tPH.FINDFIRST) = True -> IF (tPH."Dalam Kota") = True
  - Incoming path 2: IF ("No. Karton" = '') = False -> IF (tPH.FINDFIRST) = True -> IF (tPH."Dalam Kota") = True
  - Incoming path 3: IF ("No. Karton" = '') = True -> IF (tPH.FINDFIRST) = True -> IF (tPH."Dalam Kota") = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 50026.SumCubage

IF condition: lRec_PackingListHeader.FINDFIRST
- Source: AllObjects.txt:218661
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_PackingListHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListLine.FINDSET
- Source: AllObjects.txt:218665
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.FINDFIRST) = True
    - Unresolved incoming values: lRec_PackingListLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT onDelete
- Source: AllObjects.txt:218673
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.FINDFIRST) = True -> IF (lRec_PackingListLine.FINDSET) = True
    - Unresolved incoming values: onDelete
  - Incoming path 2: IF (lRec_PackingListHeader.FINDFIRST) = True -> IF (lRec_PackingListLine.FINDSET) = False
    - Unresolved incoming values: onDelete
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListHeader."Dalam Kota"
- Source: AllObjects.txt:218674
- Table field references:
  - lRec_PackingListHeader -> Table 50025 (Packing List Header).Dalam Kota [Field 25, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.FINDFIRST) = True -> IF (lRec_PackingListLine.FINDSET) = True -> IF (NOT onDelete) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
  - Incoming path 2: IF (lRec_PackingListHeader.FINDFIRST) = True -> IF (lRec_PackingListLine.FINDSET) = False -> IF (NOT onDelete) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 50031.RegisterPenerimaanBarang

IF condition: tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order"
- Source: AllObjects.txt:219320
- Table field references:
  - tPBH -> Table 50031 (Penerimaan Barang Header).Source Document [Field 3, Option]
- Option member: Source Document::Sales Return Order - resolved; allowed values: [, Purchase Order, Sales Return Order, Inbound Transfer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tPBH."Source Document"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FIND('-')
- Source: AllObjects.txt:219340
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True
  - Incoming path 2: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")
- Source: AllObjects.txt:219344
- Table field references:
  - tPL -> Table 50032 (Penerimaan Barang Line).Lot No. [Field 10, Text30]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True
    - Unresolved incoming values: tPL."Lot No."
  - Incoming path 2: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = False -> IF (tPL.FIND('-')) = True
    - Unresolved incoming values: tPL."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tItem.FINDFIRST
- Source: AllObjects.txt:219348
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True
    - Unresolved incoming values: tItem.FINDFIRST
  - Incoming path 2: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = False -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True
    - Unresolved incoming values: tItem.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tItem."Item Tracking Code" <> ''
- Source: AllObjects.txt:219350
- Table field references:
  - tItem -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True
    - Unresolved incoming values: tItem."Item Tracking Code"
  - Incoming path 2: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = False -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True
    - Unresolved incoming values: tItem."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Purchase Order"
- Source: AllObjects.txt:219361
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True
  - Incoming path 2: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = False -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True
  - Incoming path 3: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = False
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FIND('-')
- Source: AllObjects.txt:219365
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True
  - Incoming path 2: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = False -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True
  - Incoming path 3: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = False -> IF ("Source Document" = "Source Document"::"Purchase Order") = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tItem.FIND('-')
- Source: AllObjects.txt:219371
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True
  - Incoming path 2: IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True
  - Incoming path 3: IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = False -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tITC.FIND('-')) AND (tITC."Man. Expir. Date Entry Reqd.")
- Source: AllObjects.txt:219375
- Table field references:
  - tITC -> Table 6502 (Item Tracking Code).Man. Expir. Date Entry Reqd. [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True -> IF (tItem.FIND('-')) = True
    - Unresolved incoming values: tITC."Man. Expir. Date Entry Reqd."
  - Incoming path 2: IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True -> IF (tItem.FIND('-')) = True
    - Unresolved incoming values: tITC."Man. Expir. Date Entry Reqd."
  - Incoming path 3: IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = False -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True -> IF (tItem.FIND('-')) = True
    - Unresolved incoming values: tITC."Man. Expir. Date Entry Reqd."
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FIND('-')
- Source: AllObjects.txt:219389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True -> IF (tItem.FIND('-')) = True -> IF ((tITC.FIND('-')) AND (tITC."Man. Expir. Date Entry Reqd.")) = True
  - Incoming path 2: IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True -> IF (tItem.FIND('-')) = True -> IF ((tITC.FIND('-')) AND (tITC."Man. Expir. Date Entry Reqd.")) = True
  - Incoming path 3: IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = False -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True -> IF (tItem.FIND('-')) = True -> IF ((tITC.FIND('-')) AND (tITC."Man. Expir. Date Entry Reqd.")) = True
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:219394
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5767.SplitLine

IF condition: WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away"
- Source: AllObjects.txt:154054
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Put-away - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivLine."Activity Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Breakbulk No." <> 0
- Source: AllObjects.txt:154055
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Breakbulk No. [Field 7314, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True
    - Unresolved incoming values: WhseActivLine."Breakbulk No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding"
- Source: AllObjects.txt:154059
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. to Handle [Field 26, Decimal]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. Outstanding [Field 24, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True -> IF (WhseActivLine."Breakbulk No." <> 0) = True
    - Unresolved incoming values: WhseActivLine."Qty. to Handle", WhseActivLine."Qty. Outstanding"
  - Incoming path 2: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True -> IF (WhseActivLine."Breakbulk No." <> 0) = False
    - Unresolved incoming values: WhseActivLine."Qty. to Handle", WhseActivLine."Qty. Outstanding"
  - Incoming path 3: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = False
    - Unresolved incoming values: WhseActivLine."Qty. to Handle", WhseActivLine."Qty. Outstanding"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewWhseActivLine.FIND('>')
- Source: AllObjects.txt:154064
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True -> IF (WhseActivLine."Breakbulk No." <> 0) = True -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True
  - Incoming path 2: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True -> IF (WhseActivLine."Breakbulk No." <> 0) = False -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True
  - Incoming path 3: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = False -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:154086
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True -> IF (WhseActivLine."Breakbulk No." <> 0) = True -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True -> IF (NewWhseActivLine.FIND('>')) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True -> IF (WhseActivLine."Breakbulk No." <> 0) = False -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True -> IF (NewWhseActivLine.FIND('>')) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = False -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True -> IF (NewWhseActivLine.FIND('>')) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT            (((NewWhseActivLine."Activity Type" = NewWhseActivLine."Activity Type"::"Put-away") AND              (NewWhseActivLine."Action Type" = NewWhseActivLine."Action Type"::Take)) OR             ((NewWhseActivLine."Activity Type" …
- Source: AllObjects.txt:154090
- Table field references:
  - NewWhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
  - NewWhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Activity Type::Put-away - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Action Type::Place - unverified; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True -> IF (WhseActivLine."Breakbulk No." <> 0) = True -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True -> IF (NewWhseActivLine.FIND('>')) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: NewWhseActivLine."Activity Type", NewWhseActivLine."Action Type"
  - Incoming path 2: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True -> IF (WhseActivLine."Breakbulk No." <> 0) = False -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True -> IF (NewWhseActivLine.FIND('>')) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: NewWhseActivLine."Activity Type", NewWhseActivLine."Action Type"
  - Incoming path 3: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = False -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True -> IF (NewWhseActivLine.FIND('>')) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: NewWhseActivLine."Activity Type", NewWhseActivLine."Action Type"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:154108
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True -> IF (WhseActivLine."Breakbulk No." <> 0) = True -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True -> IF (NewWhseActivLine.FIND('>')) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT            (((NewWhseActivLine."Activity Type" = NewWhseActivLine."Activity Type"::"Put-away") …) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True -> IF (WhseActivLine."Breakbulk No." <> 0) = False -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True -> IF (NewWhseActivLine.FIND('>')) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT            (((NewWhseActivLine."Activity Type" = NewWhseActivLine."Activity Type"::"Put-away") …) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = False -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True -> IF (NewWhseActivLine.FIND('>')) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT            (((NewWhseActivLine."Activity Type" = NewWhseActivLine."Activity Type"::"Put-away") …) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 33 additional incoming paths omitted.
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

### Codeunit 7302.CalcCubageAndWeight

IF condition: ItemNo <> ''
- Source: AllObjects.txt:2947222
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7306.Code

IF condition: GUIALLOWED
- Source: AllObjects.txt:2949070
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text001,FALSE,"Activity Type")
- Source: AllObjects.txt:2949071
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GUIALLOWED) = True
    - Unresolved incoming values: Text001
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gVar_Finish
- Source: AllObjects.txt:2949074
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) = True
    - Unresolved incoming values: gVar_Finish
  - Incoming path 2: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) = False
    - Unresolved incoming values: gVar_Finish
  - Incoming path 3: IF (GUIALLOWED) = False
    - Unresolved incoming values: gVar_Finish
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: AllObjects.txt:2949081
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) = True -> IF (gVar_Finish) = True
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
  - Incoming path 2: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) = False -> IF (gVar_Finish) = True
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
  - Incoming path 3: IF (GUIALLOWED) = False -> IF (gVar_Finish) = True
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.Code

IF condition: NOT WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949285
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:2949309
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949317
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle"
- Source: AllObjects.txt:2949321
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. Outstanding [Field 24, Decimal]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. to Handle [Field 26, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding", WhseActivLine."Qty. to Handle"
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding", WhseActivLine."Qty. to Handle"
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding", WhseActivLine."Qty. to Handle"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff
- Source: AllObjects.txt:2949327
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. Outstanding (Base) [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding (Base)", QtyBaseDiff
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding (Base)", QtyBaseDiff
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding (Base)", QtyBaseDiff
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff
- Source: AllObjects.txt:2949330
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. to Handle (Base) [Field 27, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: WhseActivLine."Qty. to Handle (Base)", QtyBaseDiff
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: WhseActivLine."Qty. to Handle (Base)", QtyBaseDiff
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: WhseActivLine."Qty. to Handle (Base)", QtyBaseDiff
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HideDialog
- Source: AllObjects.txt:2949332
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True -> IF (WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True -> IF (WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True -> IF (WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: HideDialog
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLine OR                (OldWhseActivLine."Whse. Document Type" <> WhseActivLine."Whse. Document Type") OR                (OldWhseActivLine."Whse. Document No." <> WhseActivLine."Whse. Document No.") OR                (OldWhseActivLine.…
- Source: AllObjects.txt:2949343
- Table field references:
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = True
    - LastLine := WhseActivLine.NEXT = 0 (source line 2949341)
      - Upstream WhseActivLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: OldWhseActivLine."Whse. Document Type", WhseActivLine."Whse. Document Type", OldWhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document No.", OldWhseActivLine."Action Type", WhseActivLine."Action Type"
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = True
    - LastLine := WhseActivLine.NEXT = 0 (source line 2949341)
      - Upstream WhseActivLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: OldWhseActivLine."Whse. Document Type", WhseActivLine."Whse. Document Type", OldWhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document No.", OldWhseActivLine."Action Type", WhseActivLine."Action Type"
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = True
    - LastLine := WhseActivLine.NEXT = 0 (source line 2949341)
      - Upstream WhseActivLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: OldWhseActivLine."Whse. Document Type", WhseActivLine."Whse. Document Type", OldWhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document No.", OldWhseActivLine."Action Type", WhseActivLine."Action Type"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take
- Source: AllObjects.txt:2949350
- Table field references:
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: OldWhseActivLine."Action Type"
  - Incoming path 2: CASE 
    - Unresolved incoming values: OldWhseActivLine."Action Type"
  - Incoming path 3: CASE 
    - Unresolved incoming values: OldWhseActivLine."Action Type"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:2949356
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineCount = 1
- Source: AllObjects.txt:2949376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE 
    - LineCount := LineCount + 1 (source line 2949374)
      - Depends on LineCount assigned LineCount + 1 at line 2949374
  - Incoming path 2: IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE 
    - LineCount := LineCount + 1 (source line 2949374)
      - Depends on LineCount assigned LineCount + 1 at line 2949374
  - Incoming path 3: IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE 
    - LineCount := LineCount + 1 (source line 2949374)
      - Depends on LineCount assigned LineCount + 1 at line 2949374
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949383
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE 
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE 
  - Incoming path 3: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2949389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: HideDialog
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: HideDialog
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2949392
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: HideDialog
  - Incoming path 2: CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: HideDialog
  - Incoming path 3: CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: HideDialog
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 50026.UpdateHeaderInfo

IF condition: tPH.FIND('-')
- Source: AllObjects.txt:218437
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FIND('-')
- Source: AllObjects.txt:218445
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (tPH.FIND('-')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tmpKartonNo <> tPL."No. Karton"
- Source: AllObjects.txt:218463
- Table field references:
  - tPL -> Table 50026 (Packing List Line).No. Karton [Field 17, Text30]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (tPH.FIND('-')) = True -> IF (tPL.FIND('-')) = False
    - Unresolved incoming values: tmpKartonNo, tPL."No. Karton"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT tPH."Dalam Kota")
- Source: AllObjects.txt:218474
- Table field references:
  - tPH -> Table 50025 (Packing List Header).Dalam Kota [Field 25, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPH.FIND('-')) = True -> IF (tPL.FIND('-')) = True
    - Unresolved incoming values: tPH."Dalam Kota"
  - Incoming path 2: IF (tPH.FIND('-')) = True -> IF (tPL.FIND('-')) = False -> IF (tmpKartonNo <> tPL."No. Karton") = True
    - Unresolved incoming values: tPH."Dalam Kota"
  - Incoming path 3: IF (tPH.FIND('-')) = True -> IF (tPL.FIND('-')) = False -> IF (tmpKartonNo <> tPL."No. Karton") = False
    - Unresolved incoming values: tPH."Dalam Kota"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FINDFIRST
- Source: AllObjects.txt:218488
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPH.FIND('-')) = True -> IF (tPL.FIND('-')) = True -> IF ((NOT tPH."Dalam Kota")) = True
    - Unresolved incoming values: tPL.FINDFIRST
  - Incoming path 2: IF (tPH.FIND('-')) = True -> IF (tPL.FIND('-')) = False -> IF (tmpKartonNo <> tPL."No. Karton") = True -> IF ((NOT tPH."Dalam Kota")) = True
    - Unresolved incoming values: tPL.FINDFIRST
  - Incoming path 3: IF (tPH.FIND('-')) = True -> IF (tPL.FIND('-')) = False -> IF (tmpKartonNo <> tPL."No. Karton") = False -> IF ((NOT tPH."Dalam Kota")) = True
    - Unresolved incoming values: tPL.FINDFIRST
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5767.GetLocation

IF condition: LocationCode = ''
- Source: AllObjects.txt:154008
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:154011
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 9 | 1 |
| Table 18 — Customer | READ | 2 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 27 — Item | READ | 37 | 1 |
| Table 308 — No. Series | READ | 15 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 14 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 1 |
| Table 32 — Item Ledger Entry | READ | 10 | 0 |
| Table 336 — Tracking Specification | READ | 8 | 0 |
| Table 337 — Reservation Entry | READ | 68 | 0 |
| Table 36 — Sales Header | READ | 6 | 0 |
| Table 37 — Sales Line | READ | 4 | 0 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 50025 — Packing List Header | READ | 39 | 1 |
| Table 50026 — Packing List Line | READ | 79 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 18 | 1 |
| Table 50032 — Penerimaan Barang Line | READ | 25 | 1 |
| Table 50049 — Handheld Login | READ | 2 | 1 |
| Table 50064 — Karton | READ | 4 | 1 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 13 | 1 |
| Table 5405 — Production Order | READ | 6 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 12 | 0 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 29 | 1 |
| Table 5767 — Warehouse Activity Line | READ | 163 | 1 |
| Table 5769 — Warehouse Setup | READ | 11 | 1 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 0 |
| Table 5772 — Registered Whse. Activity Hdr. | READ | 25 | 1 |
| Table 5773 — Registered Whse. Activity Line | READ | 64 | 1 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 6502 — Item Tracking Code | READ | 6 | 1 |
| Table 6504 — Serial No. Information | READ | 1 | 0 |
| Table 6505 — Lot No. Information | READ | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 46 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 47 | 1 |
| Table 7302 — Bin Content | READ | 50 | 0 |
| Table 7303 — Bin Type | READ | 1 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 1 | 0 |
| Table 7312 — Warehouse Entry | READ | 11 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 2 | 0 |
| Table 7318 — Posted Whse. Receipt Header | READ | 3 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 7 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 9 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 15 | 1 |
| Table 7323 — Posted Whse. Shipment Line | READ | 7 | 1 |
| Table 7324 — Whse. Put-away Request | READ | 2 | 0 |
| Table 7325 — Whse. Pick Request | READ | 4 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 6 | 0 |
| Table 7330 — Bin Content Buffer | READ | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | READ | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 7 | 0 |
| Table 7333 — Whse. Internal Pick Header | READ | 3 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 7 | 0 |
| Table 7354 — Bin | READ | 14 | 0 |
| Table 7704 — Item Identifier | READ | 7 | 1 |
| Table 900 — Assembly Header | READ | 7 | 0 |
| Table 901 — Assembly Line | READ | 13 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 97 — Comment Line | READ | 3 | 1 |
| Table 98 — General Ledger Setup | READ | 1 | 1 |
| Table 99000754 — Work Center | READ | 1 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 210 — Job Journal Line | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 7 | 0 |
| Table 39 — Purchase Line | REF | 3 | 0 |
| Table 5406 — Prod. Order Line | REF | 1 | 0 |
| Table 5407 — Prod. Order Component | REF | 20 | 0 |
| Table 5741 — Transfer Line | REF | 4 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 2 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 3 | 0 |
| Table 83 — Item Journal Line | REF | 4 | 0 |
| Table 901 — Assembly Line | REF | 9 | 0 |
| Table 10 — Shipment Method | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 8 | 1 |
| Table 18 — Customer | RELATION | 2 | 0 |
| Table 23 — Vendor | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 10 | 1 |
| Table 291 — Shipping Agent | RELATION | 2 | 1 |
| Table 348 — Dimension | RELATION | 1 | 1 |
| Table 349 — Dimension Value | RELATION | 1 | 1 |
| Table 36 — Sales Header | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 1 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 2 | 1 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 1 | 0 |
| Table 7300 — Zone | RELATION | 1 | 0 |
| Table 7301 — Warehouse Employee | RELATION | 1 | 1 |
| Table 7303 — Bin Type | RELATION | 1 | 0 |
| Table 7305 — Special Equipment | RELATION | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | RELATION | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | RELATION | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | RELATION | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | RELATION | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | RELATION | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | RELATION | 1 | 0 |
| Table 7333 — Whse. Internal Pick Header | RELATION | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 901 — Assembly Line | RELATION | 1 | 0 |
| Table 99000773 — Family | RELATION | 2 | 0 |
| Table 5767 — Warehouse Activity Line | SOURCE | 2 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 14 — Location | VAR | 9 | 1 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 27 — Item | VAR | 13 | 1 |
| Table 308 — No. Series | VAR | 2 | 1 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 2 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 4 | 0 |
| Table 337 — Reservation Entry | VAR | 6 | 0 |
| Table 36 — Sales Header | VAR | 5 | 0 |
| Table 37 — Sales Line | VAR | 7 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 50023 — All_Purpose_Table | VAR | 2 | 1 |
| Table 50025 — Packing List Header | VAR | 24 | 1 |
| Table 50026 — Packing List Line | VAR | 18 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 10 | 1 |
| Table 50032 — Penerimaan Barang Line | VAR | 6 | 1 |
| Table 50049 — Handheld Login | VAR | 1 | 1 |
| Table 50064 — Karton | VAR | 1 | 1 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 8 | 1 |
| Table 5405 — Production Order | VAR | 3 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 9 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 1 | 1 |
| Table 5766 — Warehouse Activity Header | VAR | 16 | 1 |
| Table 5767 — Warehouse Activity Line | VAR | 66 | 1 |
| Table 5769 — Warehouse Setup | VAR | 4 | 1 |
| Table 5770 — Warehouse Comment Line | VAR | 2 | 0 |
| Table 5772 — Registered Whse. Activity Hdr. | VAR | 10 | 1 |
| Table 5773 — Registered Whse. Activity Line | VAR | 13 | 1 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 6502 — Item Tracking Code | VAR | 5 | 1 |
| Table 6504 — Serial No. Information | VAR | 1 | 0 |
| Table 6505 — Lot No. Information | VAR | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 9 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 17 | 1 |
| Table 7302 — Bin Content | VAR | 13 | 0 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 9 | 0 |
| Table 7312 — Warehouse Entry | VAR | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 4 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 6 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 12 | 1 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 2 | 1 |
| Table 7324 — Whse. Put-away Request | VAR | 1 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 4 | 0 |
| Table 7330 — Bin Content Buffer | VAR | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | VAR | 2 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 4 | 0 |
| Table 7333 — Whse. Internal Pick Header | VAR | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 5 | 0 |
| Table 7344 — Registered Invt. Movement Hdr. | VAR | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 6 | 0 |
| Table 7704 — Item Identifier | VAR | 5 | 1 |
| Table 83 — Item Journal Line | VAR | 10 | 0 |
| Table 900 — Assembly Header | VAR | 4 | 0 |
| Table 901 — Assembly Line | VAR | 10 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 97 — Comment Line | VAR | 2 | 1 |
| Table 98 — General Ledger Setup | VAR | 1 | 1 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 50023 — All_Purpose_Table | WRITE | 1 | 1 |
| Table 50025 — Packing List Header | WRITE | 8 | 1 |
| Table 50026 — Packing List Line | WRITE | 18 | 1 |
| Table 50031 — Penerimaan Barang Header | WRITE | 7 | 1 |
| Table 50032 — Penerimaan Barang Line | WRITE | 2 | 1 |
| Table 5407 — Prod. Order Component | WRITE | 1 | 0 |
| Table 5766 — Warehouse Activity Header | WRITE | 1 | 1 |
| Table 5767 — Warehouse Activity Line | WRITE | 13 | 1 |
| Table 5770 — Warehouse Comment Line | WRITE | 1 | 0 |
| Table 5772 — Registered Whse. Activity Hdr. | WRITE | 2 | 1 |
| Table 5773 — Registered Whse. Activity Line | WRITE | 3 | 1 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 3 | 0 |
| Table 7302 — Bin Content | WRITE | 2 | 0 |
| Table 7318 — Posted Whse. Receipt Header | WRITE | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | WRITE | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 4 | 1 |
| Table 7321 — Warehouse Shipment Line | WRITE | 1 | 0 |
| Table 7324 — Whse. Put-away Request | WRITE | 1 | 0 |
| Table 7325 — Whse. Pick Request | WRITE | 2 | 0 |
| Table 7330 — Bin Content Buffer | WRITE | 3 | 0 |
| Table 7331 — Whse. Internal Put-away Header | WRITE | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | WRITE | 2 | 0 |
| Table 7333 — Whse. Internal Pick Header | WRITE | 3 | 0 |
| Table 7334 — Whse. Internal Pick Line | WRITE | 2 | 0 |
| Table 7344 — Registered Invt. Movement Hdr. | WRITE | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | WRITE | 1 | 0 |
| Table 7704 — Item Identifier | WRITE | 2 | 1 |
| Table 901 — Assembly Line | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 1 | 1 |

## 6. Unresolved call targets

- `Codeunit 50053.RegisterFinishWhsePick` → `Codeunit 7306`: CALL edge targets an object/non-procedure graph node
- `Codeunit 50053.RegisterWarehouseMovement` → `Codeunit 7306`: CALL edge targets an object/non-procedure graph node
- `Codeunit 50053.RegisterWhsePick` → `Codeunit 7306`: CALL edge targets an object/non-procedure graph node
- `Codeunit 50053.RegisterWhsePutAway` → `Codeunit 7306`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 50053.CheckProcessedBeforeRegWhsePick | CUSTOM | Codeunit 7306.CheckAllLineProcessed | ADDED |
| Codeunit 50053.CheckProcessedBeforeRegWhsePick | CUSTOM | Codeunit 7306.setFromHH | ADDED |
| Codeunit 50053.CheckProcessedBeforeRegWhsePut | CUSTOM | Codeunit 7306.CheckAllLineProcessed | ADDED |
| Codeunit 50053.FinishRegisteredWhsePick | CUSTOM | Codeunit 7307.PickFinishedFromRegisteredPick | ADDED |
| Codeunit 50053.FinishRegisteredWhsePick | CUSTOM | Codeunit 7307.setFromHH | ADDED |
| Codeunit 50053.GetNoSeries | CUSTOM | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 50053.RegisterFinishWhsePick | CUSTOM | Codeunit 7306.SetFinish | ADDED |
| Codeunit 50053.RegisterFinishWhsePick | CUSTOM | Codeunit 7306.setFromHH | ADDED |
| Codeunit 50053.RegisterWarehouseMovement | CUSTOM | Codeunit 7306.setFromHH | ADDED |
| Codeunit 50053.RegisterWhsePick | CUSTOM | Codeunit 7306.SetFinish | ADDED |
| Codeunit 50053.RegisterWhsePick | CUSTOM | Codeunit 7306.setFromHH | ADDED |
| Codeunit 50053.RegisterWhsePutAway | CUSTOM | Codeunit 7306.SetFinish | ADDED |
| Codeunit 50053.RegisterWhsePutAway | CUSTOM | Codeunit 7306.setFromHH | ADDED |
| Codeunit 50053.SplitLine | CUSTOM | Table 5767.SplitLine | CHANGED |
| Codeunit 7306.Code | CHANGED | Codeunit 7307.setFromHH | ADDED |
| Codeunit 7306.SetFinish | ADDED | Codeunit 7306.Code | CHANGED |
| Codeunit 7306.setFromHH | ADDED | Codeunit 7306.Code | CHANGED |
| Codeunit 7307.PickFinishedFromRegisteredPick | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Codeunit 7307.setFromHH | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Table 5767.SplitLine | CHANGED | Codeunit 7302.CalcCubageAndWeight | MODIFIED_STANDARD |
| Table 5767.SplitLine | CHANGED | Table 5767.GetLocation | MODIFIED_STANDARD |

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

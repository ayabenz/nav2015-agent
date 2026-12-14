# NAV Business Process: Codeunit 50053

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50053`
- Maximum call depth: `5`
- Procedures discovered: `154`
- CALL edges: `188`
- Procedures with condition analysis: `154`
- Table metadata loaded: `187`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 154 |
| Call edges | 188 |
| Tables referenced | 185 |
| Unresolved call targets | 0 |
| Table usage DELETE | 28 |
| Table usage DELETEALL | 38 |
| Table usage INSERT | 49 |
| Table usage MODIFY | 118 |
| Table usage MODIFYALL | 18 |
| Table usage READ | 2608 |
| Table usage REF | 276 |
| Table usage RELATION | 334 |
| Table usage SOURCE | 3 |
| Table usage VALIDATE | 86 |
| Table usage VAR | 1196 |
| Table usage WRITE | 251 |
| Source effect commit | 5 |
| Source effect error | 52 |
| Source effect exit | 127 |
| Source effect message | 3 |
| Source effect object_run | 3 |
| Source effect record_calculation | 11 |
| Source effect record_filter | 465 |
| Source effect record_lookup | 65 |
| Source effect record_validation | 59 |
| Source effect record_write | 100 |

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
  - Evidence: `Codeunit50053.txt:792` — `EXIT(responseText);`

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
  - Evidence: `Codeunit50053.txt:503` — `lRec_GLSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:504` — `lRec_GLSetup.TESTFIELD("Handheld Version");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:505` — `EXIT(lRec_GLSetup."Handheld Version");`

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
  - Evidence: `Codeunit50053.txt:477` — `PenerimaanBrgLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:478` — `PenerimaanBrgLine.SETFILTER(PenerimaanBrgLine."No.", DocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:479` — `PenerimaanBrgLine.SETRANGE(PenerimaanBrgLine."Line No.", LineNo);`
- **record_filter** — IF (PenerimaanBrgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:482` — `ItemRec.RESET;`
- **record_filter** — IF (PenerimaanBrgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:483` — `ItemRec.SETFILTER(ItemRec."No.", PenerimaanBrgLine."Item No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:494` — `EXIT(InsertExpDate);`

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
  - Evidence: `Codeunit50053.txt:819` — `EXIT(JObject.GetValue('status').ToString() = 'success');`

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
  - Evidence: `Codeunit50053.txt:251` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:252` — `lRec_WhseActHeader.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:253` — `lRec_WhseActHeader.SETRANGE("Shipment/Receipt No.",par_ShipmNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:259` — `EXIT(lVar_Processed);`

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
  - Evidence: `Codeunit50053.txt:182` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:183` — `lRec_WhseActHeader.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:184` — `lRec_WhseActHeader.SETRANGE("No.",par_No);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:189` — `EXIT(lVar_Processed);`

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
| Table 97 | INSERT | 1 |
| Table 97 | READ | 3 |
| Table 97 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:110` — `lRec_CommentLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:111` — `lRec_CommentLine.SETRANGE("Table Name",lRec_CommentLine."Table Name"::"Penerimaan Barang");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:112` — `lRec_CommentLine.SETRANGE("No.",par_No);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:126` — `lRec_CommentLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:128` — `EXIT(lRec_CommentLine."Line No.");`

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
| Table 7704 | INSERT | 1 |
| Table 7704 | READ | 1 |
| Table 7704 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (ID_CODE = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:374` — `ERROR('NAV ERROR : CODE Must Not Be Blank.');`
- **error** — IF (ITEM_CODE = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:377` — `ERROR('NAV ERROR : Item Code Must Not Be Blank.');`
- **error** — IF (UOM = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:380` — `ERROR('NAV ERROR : UoM Must Not Be Blank.');`
- **error** — IF (lRec_ItemID.GET(ID_CODE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:383` — `ERROR('NAV ERROR : Item Identifier Already Exist.');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:389` — `lRec_ItemID.INSERT(TRUE);`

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
| Table 7704 | DELETE | 1 |
| Table 7704 | READ | 1 |
| Table 7704 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (ID_CODE = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:397` — `ERROR('NAV ERROR : CODE Must Not Be Blank.');`
- **error** — IF (NOT lRec_ItemID.GET(ID_CODE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:400` — `ERROR('NAV ERROR : Item Identifier Not Found.');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:402` — `lRec_ItemID.DELETE(TRUE);`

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
| Table 5772 | MODIFY | 1 |
| Table 5772 | READ | 4 |
| Table 5772 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:280` — `lRec_RegisteredPick.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:281` — `lRec_RegisteredPick.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:282` — `lRec_RegisteredPick.SETRANGE("Shipment/Receipt No.",par_ShipmNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:284` — `lRec_RegisteredPick.SETRANGE("Location Code", GetDfltWHLocation(par_User));`
- **error** — IF (lRec_RegisteredPick.FINDFIRST) THEN → IF (lRec_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:287` — `ERROR('Can not finish more than once.');`
- **record_write** — IF (lRec_RegisteredPick.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:291` — `lRec_RegisteredPick.MODIFY;`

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
  - Evidence: `Codeunit50053.txt:574` — `Rec_WHEmployee.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:575` — `Rec_WHEmployee.SETRANGE("User ID", Cod_UserID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:576` — `Rec_WHEmployee.SETRANGE(Default, TRUE);`
- **exit** — IF (Rec_WHEmployee.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:578` — `EXIT(Rec_WHEmployee."Location Code")`
- **error** — IF (Rec_WHEmployee.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:580` — `ERROR('Default Location for User %1 not found.', Cod_UserID);`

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
  - Evidence: `Codeunit50053.txt:837` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:841` — `ItemIdentifierRec.SETRANGE(Code, SearchCode);`
- **exit** — IF (ItemIdentifierRec.FINDFIRST) THEN → IF (ItemRec.GET(ItemIdentifierRec."Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:848` — `EXIT;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:851` — `ERROR('Item/Reffcode tidak ditemukan.');`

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
  - Evidence: `Codeunit50053.txt:807` — `EXIT(apiResponse);`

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
  - Evidence: `Codeunit50053.txt:525` — `lRec_NoSeriesRel.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:526` — `lRec_NoSeries.RESET;`
- **record_lookup** — CASE (par_Type) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:532` — `lRec_WhseSetup.GET;`
- **record_validation** — CASE (par_Type) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:533` — `lRec_WhseSetup.TESTFIELD("Penerimaan Barang Nos.");`
- **record_filter** — CASE (par_Type) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:534` — `lRec_NoSeriesRel.SETRANGE(Code,lRec_WhseSetup."Penerimaan Barang Nos.");`
- **record_filter** — CASE (par_Type) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:535` — `lRec_NoSeriesRel.SETRANGE("Location Code",par_LocationCode);`
- **record_lookup** — CASE (par_Type) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:548` — `lRec_WhseSetup.GET;`
- **record_validation** — CASE (par_Type) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:549` — `lRec_WhseSetup.TESTFIELD("Packing List Nos.");`
- **record_filter** — CASE (par_Type) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:550` — `lRec_NoSeriesRel.SETRANGE(Code,lRec_WhseSetup."Packing List Nos.");`
- **record_filter** — CASE (par_Type) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:551` — `lRec_NoSeriesRel.SETRANGE("Location Code",par_LocationCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:565` — `EXIT(lVar_NewNo);`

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
  - Evidence: `Codeunit50053.txt:266` — `lRec_RegisteredPick.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:267` — `lRec_RegisteredPick.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:268` — `lRec_RegisteredPick.SETRANGE("Shipment/Receipt No.",par_ShipmNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:269` — `lRec_RegisteredPick.SETRANGE("Location Code",par_LocCode);`
- **exit** — IF (lRec_RegisteredPick.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:271` — `EXIT(lRec_RegisteredPick."No.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:272` — `ERROR('Shipment No. %1 not found.',par_ShipmNo);`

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
  - Evidence: `Codeunit50053.txt:589` — `lRec_UserHH.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:590` — `lRec_UserHH.SETRANGE("NAV UserID",par_UserID);`
- **exit** — IF (lRec_UserHH.FINDFIRST) THEN → CASE (par_Type) = par_Type::PenerimaanBarang (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:594` — `EXIT(lRec_UserHH."Penerimaan Barang Report ID");`
- **exit** — IF (lRec_UserHH.FINDFIRST) THEN → CASE (par_Type) = par_Type::PackingList (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:596` — `EXIT(lRec_UserHH."Packing List Report ID");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:599` — `EXIT(0);`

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
  - Evidence: `Codeunit50053.txt:409` — `lRec_WhseEmp.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:410` — `lRec_WhseEmp.SETFILTER("User ID",par_User);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:411` — `lRec_WhseEmp.SETRANGE(Default,TRUE);`
- **exit** — IF (lRec_WhseEmp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:414` — `EXIT(FORMAT(lRec_WhseEmp."User Whse. Type"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:415` — `EXIT('false');`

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
  - Evidence: `Codeunit50053.txt:424` — `lRec_Item.GET(ITEM_NO);`
- **exit** — IF (lRec_Item."Item Tracking Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:427` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:429` — `lRec_ItemTrack.GET(lRec_Item."Item Tracking Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:431-434` — `EXIT(lRec_ItemTrack."Lot Purchase Inbound Tracking" OR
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
  - Evidence: `Codeunit50053.txt:337` — `lRec_PackingList.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:338` — `lRec_PackingList.SETRANGE("No.", par_No);`
- **object_run** — IF (lRec_PackingList.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:341` — `REPORT.RUN(GetReportID(par_User,lVar_Type::PackingList),FALSE,FALSE,lRec_PackingList)`
- **error** — IF (lRec_PackingList.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:343` — `ERROR('Nothing to Print');`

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
  - Evidence: `Codeunit50053.txt:224` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:225` — `lRec_WhseActHeader.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:226` — `lRec_WhseActHeader.SETRANGE("Shipment/Receipt No.",par_ShipmNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:228` — `lRec_WhseActHeader.SETRANGE("Location Code", GetDfltWHLocation(par_User));`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:230` — `lRec_WhseActLine.RESET;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:231` — `lRec_WhseActLine.SETRANGE("Activity Type",lRec_WhseActHeader.Type);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:232` — `lRec_WhseActLine.SETRANGE("No.",lRec_WhseActHeader."No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:233` — `lRec_WhseActLine.SETRANGE(Breakbulk);`
- **error** — IF (lRec_WhseActHeader.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:241` — `ERROR('Record does not exist.');`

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
  - Evidence: `Codeunit50053.txt:311` — `lRec_PackingList.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:312` — `lRec_PackingList.SETRANGE("No.",par_No);`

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
| Table 50032 | DELETEALL | 1 |
| Table 50031 | MODIFY | 1 |
| Table 50031 | READ | 2 |
| Table 50032 | READ | 7 |
| Table 50031 | WRITE | 1 |
| Table 50032 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:36` — `lRec_PBHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:37` — `lRec_PBHeader.SETRANGE("No.", par_No);`
- **error** — IF (lRec_PBHeader.FIND('-')) THEN → IF ((NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:41` — `ERROR('Pilih Administrative atau Real Transaction');`
- **record_filter** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:43` — `tPL.SETRANGE("No.", par_No);`
- **record_filter** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:44` — `tPL.SETFILTER("Item No.", '=%1', '');`
- **record_write** — IF (lRec_PBHeader.FIND('-')) THEN → IF (tPL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:46` — `tPL.DELETEALL;`
- **record_filter** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:49` — `tPL.SETRANGE("No.", lRec_PBHeader."No.");`
- **record_filter** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:50` — `tPL.SETFILTER("Item No.", '<>%1', '');`
- **record_filter** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:51` — `tPL.SETRANGE(Quantity, 0);`
- **error** — IF (lRec_PBHeader.FIND('-')) THEN → IF (tPL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:53` — `ERROR('Tidak bisa register karena ada quantity nol');`
- **record_write** — IF (lRec_PBHeader.FIND('-')) THEN → IF (lRec_PBHeader."Assigned User ID" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:69` — `lRec_PBHeader.MODIFY;`
- **commit** — IF (lRec_PBHeader.FIND('-')) THEN → IF (lRec_PBHeader."Assigned User ID" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:70` — `COMMIT;`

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
  - Evidence: `Codeunit50053.txt:324` — `lRec_PackingList.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:325` — `lRec_PackingList.SETRANGE("No.", par_No);`
- **object_run** — IF (lRec_PackingList.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:328` — `REPORT.RUN(GetReportID(par_User,lVar_Type::PackingList),FALSE,FALSE,lRec_PackingList)`
- **error** — IF (lRec_PackingList.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:330` — `ERROR('Nothing to Print');`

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
| Table 50031 | MODIFY | 1 |
| Table 50031 | READ | 2 |
| Table 50031 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:87` — `lRec_PBHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:88` — `lRec_PBHeader.SETRANGE("No.", par_No);`
- **record_write** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:91` — `lRec_PBHeader.MODIFY;`
- **object_run** — IF (lRec_PBHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:96` — `REPORT.RUN(GetReportID(par_User,lVar_Type::PenerimaanBarang),FALSE,TRUE,lRec_PBHeader);`
- **error** — IF (lRec_PBHeader.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:99` — `ERROR('Nothing to Print');`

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
  - Evidence: `Codeunit50053.txt:352` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:353` — `lRec_WhseActHeader.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:354` — `lRec_WhseActHeader.SETRANGE("No.",par_No);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:356` — `lRec_WhseActLine.RESET;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:357` — `lRec_WhseActLine.SETRANGE("Activity Type",lRec_WhseActHeader.Type);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:358` — `lRec_WhseActLine.SETRANGE("No.",lRec_WhseActHeader."No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:359` — `lRec_WhseActLine.SETRANGE(Breakbulk);`
- **error** — IF (lRec_WhseActHeader.FINDFIRST) THEN → IF (lRec_WhseActLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:365` — `ERROR('Record does not exist.');`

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
  - Evidence: `Codeunit50053.txt:198` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:199` — `lRec_WhseActHeader.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:200` — `lRec_WhseActHeader.SETRANGE("Shipment/Receipt No.",par_ShipmNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:203` — `lRec_WhseActHeader.SETRANGE("Location Code", GetDfltWHLocation(par_User));`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:205` — `lRec_WhseActLine.RESET;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:206` — `lRec_WhseActLine.SETRANGE("Activity Type",lRec_WhseActHeader.Type);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:207` — `lRec_WhseActLine.SETRANGE("No.",lRec_WhseActHeader."No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:208` — `lRec_WhseActLine.SETRANGE(Breakbulk);`
- **error** — IF (lRec_WhseActHeader.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:215` — `ERROR('Record does not exist.');`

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
  - Evidence: `Codeunit50053.txt:157` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:158` — `lRec_WhseActHeader.SETRANGE(Type,par_Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:159` — `lRec_WhseActHeader.SETRANGE("No.",par_No);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:160` — `lRec_WhseActHeader.SETRANGE("Location Code", GetDfltWHLocation(par_User));`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:162` — `lRec_WhseActLine.RESET;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:163` — `lRec_WhseActLine.SETRANGE("Activity Type",lRec_WhseActHeader.Type);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:164` — `lRec_WhseActLine.SETRANGE("No.",lRec_WhseActHeader."No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:165` — `lRec_WhseActLine.SETRANGE(Breakbulk);`
- **error** — IF (lRec_WhseActHeader.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:172` — `ERROR('Record does not exist.');`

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
| Table 50026 | MODIFY | 2 |
| Table 50025 | READ | 1 |
| Table 50026 | READ | 1 |
| Table 5404 | READ | 1 |
| Table 50026 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:443` — `lRec_PackingListHeader.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:446` — `lRec_PackingListLine.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN → IF (lRec_PackingListLine.GET(par_No,par_LineNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:448` — `lRec_ItemUOM.RESET;`
- **record_write** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN → IF (lRec_PackingListLine.GET(par_No,par_LineNo)) THEN → IF (lRec_ItemUOM.GET(lRec_PackingListLine."Item No.",lRec_PackingListLine."Unit Of Measure Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:455` — `lRec_PackingListLine.MODIFY;`
- **record_write** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (lRec_PackingListHeader."Dalam Kota") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:464` — `lRec_PackingListLine.MODIFY;`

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
  - Evidence: `Codeunit50053.txt:299` — `lRec_WhseActLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:300` — `lRec_WhseActLine.SETRANGE("Activity Type",par_ActType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:301` — `lRec_WhseActLine.SETRANGE("No.",par_No);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:302` — `lRec_WhseActLine.SETRANGE("Line No.",par_LineNo);`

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
| Table 50026 | INSERT | 1 |
| Table 50026 | MODIFY | 2 |
| Table 27 | READ | 2 |
| Table 50025 | READ | 1 |
| Table 50026 | READ | 5 |
| Table 5404 | READ | 2 |
| Table 7704 | READ | 1 |
| Table 50026 | VALIDATE | 12 |
| Table 50026 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:617` — `lRec_PackingListHeader.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:622` — `lRec_Item.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (lRec_Item.GET(lVar_ItemNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:626` — `lRec_ItemIdentifier.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:631` — `lRec_Item.RESET;`
- **record_lookup** — IF (lRec_PackingListHeader.GET(par_No)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:632` — `lRec_Item.GET(lVar_ItemNo);`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:634` — `lRec_PackingListLine.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:635` — `lRec_PackingListLine.SETRANGE("No.",lRec_PackingListHeader."No.");`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:645` — `lRec_PackingListLineNew.VALIDATE("Item No.",lRec_Item."No.");`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:646` — `lRec_PackingListLineNew.VALIDATE("No. Karton",par_NoKarton);`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:650` — `lRec_ItemUOM.RESET;`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN → IF (lRec_ItemUOM.GET(lRec_PackingListLineNew."Item No.",lRec_PackingListLineNew."Unit Of Measure Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:656` — `lRec_PackingListLineNew.VALIDATE("Berat per Karton",lRec_ItemUOM.Weight);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN → IF (lRec_PackingListHeader."Dalam Kota") ELSE → IF (par_beratPerCtn <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:674` — `lRec_PackingListLineNew.VALIDATE("Berat per Karton",par_beratPerCtn);`
- **record_write** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:677` — `lRec_PackingListLineNew.INSERT(TRUE);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:682` — `lRec_PackingListLineNew.VALIDATE(Quantity,par_Qty);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN → IF (par_JmlKarton <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:684` — `lRec_PackingListLineNew.VALIDATE("Jumlah Karton",par_JmlKarton);`
- **record_write** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:685` — `lRec_PackingListLineNew.MODIFY(TRUE);`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:688` — `lRec_PackingListLine.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:689` — `lRec_PackingListLine.SETRANGE("No.",lRec_PackingListHeader."No.");`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:690` — `lRec_PackingListLine.SETRANGE("Line No.",par_LineNo);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:693` — `lRec_PackingListLine.VALIDATE("Item No.",lRec_Item."No.");`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:694` — `lRec_PackingListLine.VALIDATE("No. Karton",par_NoKarton);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:695` — `lRec_PackingListLine.VALIDATE(Quantity,par_Qty);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN → IF (par_JmlKarton <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:697` — `lRec_PackingListLine.VALIDATE("Jumlah Karton",par_JmlKarton);`
- **record_filter** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:701` — `lRec_ItemUOM.RESET;`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN → IF (lRec_PackingListHeader."Dalam Kota") THEN → IF (lRec_ItemUOM.GET(lRec_PackingListLine."Item No.",lRec_PackingListLine."Unit Of Measure Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:707` — `lRec_PackingListLine.VALIDATE("Berat per Karton",lRec_ItemUOM.Weight);`
- **record_validation** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN → IF (lRec_PackingListHeader."Dalam Kota") ELSE → IF (par_beratPerCtn <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:725` — `lRec_PackingListLine.VALIDATE("Berat per Karton",par_beratPerCtn);`
- **record_write** — IF (lRec_PackingListHeader.GET(par_No)) THEN → IF (par_LineNo = 0) ELSE → IF (lRec_PackingListLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:727` — `lRec_PackingListLine.MODIFY(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50053.txt:736` — `EXIT(lVar_LineNo);`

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
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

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
  - Evidence: `Codeunit7306.txt:122` — `lVar_WhseAvtLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:123` — `lVar_WhseAvtLine.SETRANGE("Activity Type",par_WhseActHeader.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:124` — `lVar_WhseAvtLine.SETRANGE("No.",par_WhseActHeader."No.");`
- **record_filter** — IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:126` — `lVar_WhseAvtLine.SETRANGE("Action Type",lVar_WhseAvtLine."Action Type"::Take)`
- **record_filter** — IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) ELSE → IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:128` — `lVar_WhseAvtLine.SETRANGE("Action Type",lVar_WhseAvtLine."Action Type"::Place);`
- **exit** — IF (lVar_WhseAvtLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:130-132` — `REPEAT
          IF NOT lVar_WhseAvtLine.Processed THEN
            EXIT(FALSE);`
- **exit** — IF (gVar_FromHH AND (lVar_WhseAvtLine."Confirmed Item No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:136` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:140` — `EXIT(TRUE);`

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
| Table 5773 | MODIFY | 1 |
| Table 7320 | MODIFY | 1 |
| Table 5773 | READ | 6 |
| Table 7320 | READ | 2 |
| Table 5773 | WRITE | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1783-1784` — `WITH par_RegisteredPick DO BEGIN
          lRec_RegWhseActLine.RESET;`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1785` — `lRec_RegWhseActLine.SETRANGE("Activity Type", Type);`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1786` — `lRec_RegWhseActLine.SETRANGE("No.", "No.");`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1787` — `lRec_RegWhseActLine.SETRANGE("Action Type", lRec_RegWhseActLine."Action Type"::Take);`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1788` — `lRec_RegWhseActLine.SETRANGE(Processed, FALSE);`
- **record_write** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1791` — `lRec_RegWhseActLine.MODIFY;`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1794` — `lRec_WhseShipmHeader.SETRANGE(lRec_WhseShipmHeader."No.","Shipment/Receipt No.");`
- **record_write** — IF (NOT par_RegisteredPick.Finished) THEN → IF (lRec_WhseShipmHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1799` — `lRec_WhseShipmHeader.MODIFY;`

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
| Table 50026 | DELETE | 1 |
| Table 50025 | MODIFY | 1 |
| Table 50026 | MODIFY | 1 |
| Table 50026 | READ | 16 |
| Table 5404 | READ | 1 |
| Table 5773 | READ | 9 |
| Table 50025 | WRITE | 1 |
| Table 50026 | WRITE | 2 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:488` — `tRec.TESTFIELD(Status, Status::Open);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:491` — `tPLL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:492` — `tPLL.SETRANGE("No.", tRec."No.");`
- **record_write** — IF (tPLL.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50025.txt:494-497` — `REPEAT
        IF tPLL.Quantity = 0 THEN BEGIN
          IF tPLL."Item No." = '' THEN
            tPLL.DELETE`
- **error** — IF (tPLL.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50025.txt:499` — `ERROR(Text50001,tPLL."Item No.");`
- **exit** — IF (GUIALLOWED) THEN → IF (NOT CONFIRM(Text50000,FALSE,"No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50025.txt:506` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:511` — `tRec.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:515` — `tPLL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:516` — `tPLL.SETCURRENTKEY("No.","Source Pick No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:517` — `tPLL.SETRANGE("No.", tRec."No.");`
- **record_lookup** — IF (tPLL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50025.txt:519-524` — `REPEAT
        //T14.06 nInt += 1;
        IF tRec."Dalam Kota" THEN
          IF tIUoM.GET(tPLL."Item No.", tPLL."Unit Of Measure Code") THEN
          BEGIN
            tPLL.Panjang := tIUoM.Length;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:533` — `tPLL.MODIFY;`
- **error** — IF ((tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50025.txt:536` — `ERROR(Text50002,tPLL."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:541` — `tPLL2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:542` — `tPLL2.SETCURRENTKEY("No.","Source Pick No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:543` — `tPLL2.SETRANGE("No.", "No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:544` — `tPLL2.SETRANGE("Source Pick No.", tPLL."Source Pick No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:546` — `tPLL2.SETRANGE("Item No.", tPLL."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:552` — `tRWAL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:553` — `tRWAL.SETRANGE("No.", tPLL."Source Pick No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:555` — `tRWAL.SETRANGE("Item No.",tPLL."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:556` — `tRWAL.SETRANGE("Action Type", tRWAL."Action Type"::Place);`
- **error** — IF ((lVar_TotQtyBase <> tmpDec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50025.txt:564` — `ERROR('Packing List Quantity harus sama dengan Qty To Ship untuk item %1', tPLL."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:580` — `tRWAL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:581` — `tRWAL.SETRANGE("No.", "Pick No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:582` — `tRWAL.SETRANGE("Action Type", tRWAL."Action Type"::Place);`
- **record_filter** — IF (tRWAL.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50025.txt:584-585` — `REPEAT
          tPLL2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:586` — `tPLL2.SETRANGE("No.", "No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50025.txt:587` — `tPLL2.SETRANGE("Item No.", tRWAL."Item No.");`
- **error** — IF (NOT tPLL2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50025.txt:589` — `ERROR(Text50003,tRWAL."Item No.");`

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
| Table 50026 | MODIFY | 6 |
| Table 50025 | READ | 2 |
| Table 50026 | READ | 5 |
| Table 50026 | WRITE | 6 |

**Source-level effects by branch**

- **exit** — IF ("No. Karton" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50026.txt:544` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:547` — `tPH.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:548` — `tPH.SETRANGE("No.","No.");`
- **exit** — IF (tPH.FINDFIRST) THEN → IF (tPH."Dalam Kota") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50026.txt:551` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:554` — `tPL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:555` — `tPL.SETRANGE("No.", "No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:556` — `tPL.SETFILTER("Line No.", '<> %1',"Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:557` — `tPL.SETRANGE("No. Karton", "No. Karton");`
- **record_write** — IF (tPL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50026.txt:566` — `tPL.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:572` — `tPL.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:578` — `tPL.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:585` — `tPL.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:592` — `tPL.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:599` — `tPL.MODIFY;`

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
| Table 50025 | MODIFY | 1 |
| Table 50025 | READ | 2 |
| Table 50026 | READ | 4 |
| Table 50025 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:696` — `lRec_PackingListHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:697` — `lRec_PackingListHeader.SETRANGE("No.","No.");`
- **record_filter** — IF (lRec_PackingListHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50026.txt:699` — `lRec_PackingListLine.RESET;`
- **record_filter** — IF (lRec_PackingListHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50026.txt:700` — `lRec_PackingListLine.SETRANGE("No.",lRec_PackingListHeader."No.");`
- **record_filter** — IF (lRec_PackingListHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50026.txt:701` — `lRec_PackingListLine.SETFILTER("Line No.",'<>%1',lRec_CurrLine."Line No.");`
- **record_write** — IF (lRec_PackingListHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50026.txt:718` — `lRec_PackingListHeader.MODIFY;`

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
| Table 50031 | MODIFY | 1 |
| Table 27 | READ | 4 |
| Table 50032 | READ | 9 |
| Table 6502 | READ | 2 |
| Table 50031 | VALIDATE | 3 |
| Table 50031 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50031.txt:427` — `tPBH.TESTFIELD("Source Document");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50031.txt:428` — `tPBH.TESTFIELD("Doc. Status","Doc. Status"::Open);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50031.txt:429` — `tPBH.TESTFIELD("No. Surat Jalan");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50031.txt:449` — `tPL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50031.txt:450` — `tPL.SETFILTER("No.", tPBH."No.");`
- **record_validation** — IF (tPL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:453-454` — `REPEAT
          tPL.TESTFIELD("Item No.");`
- **record_filter** — IF (tPL.FIND('-')) THEN → IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:457` — `tItem.RESET;`
- **record_filter** — IF (tPL.FIND('-')) THEN → IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:458` — `tItem.SETFILTER(tItem."No.", tPL."Item No.");`
- **error** — IF (tPL.FIND('-')) THEN → IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) THEN → IF (tItem.FINDFIRST) THEN → IF (tItem."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:462` — `ERROR('%1 - %2, Lot No. Cannot Be Empty',tPL."Item No.",tPL.Description);`
- **error** — IF (tPL.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:468` — `ERROR('Cannot Register Document Because There Is No Line Item');`
- **record_filter** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:474` — `tPL.RESET;`
- **record_filter** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:475` — `tPL.SETRANGE("No.", "No.");`
- **record_filter** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN → IF (tPL.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:477-480` — `REPEAT
          IF tPL."Expiration Date" = 0D THEN
          BEGIN
            tItem.RESET;`
- **record_filter** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:481` — `tItem.SETRANGE("No.", tPL."Item No.");`
- **record_filter** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN → IF (tItem.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:484` — `tITC.RESET;`
- **record_filter** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN → IF (tItem.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:485` — `tITC.SETRANGE(Code, tItem."Item Tracking Code");`
- **error** — IF ("Source Document" = "Source Document"::"Purchase Order") THEN → IF (tItem.FIND('-')) THEN → IF ((tITC.FIND('-')) AND (tITC."Man. Expir. Date Entry Reqd.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:487` — `ERROR('Line No. %1, Item No. %2 Expiration Date Cannot Be Empty', tPL."Line No.", tPL."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50031.txt:498` — `tPL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50031.txt:499` — `tPL.SETRANGE("No.", "No.");`
- **record_validation** — CASE (TRUE) = (qtyOutstanding = qtyPenerimaan) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:507` — `tPBH.VALIDATE("Applied Status", tPBH."Applied Status"::Open);`
- **record_validation** — CASE (TRUE) = (qtyOutstanding = 0) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:509` — `tPBH.VALIDATE("Applied Status", tPBH."Applied Status"::"Completely Applied");`
- **record_validation** — CASE (TRUE) = (qtyOutstanding <> qtyPenerimaan) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50031.txt:511` — `tPBH.VALIDATE("Applied Status", tPBH."Applied Status"::"Partially Applied");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50031.txt:515` — `tPBH.MODIFY;`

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
| Table 5767 | INSERT | 1 |
| Table 5767 | MODIFY | 1 |
| Table 5767 | READ | 2 |
| Table 5767 | WRITE | 2 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5767.txt:951` — `WhseActivLine.TESTFIELD("Qty. to Handle");`
- **error** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") THEN → IF (WhseActivLine."Breakbulk No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:954` — `ERROR(Text007);`
- **record_validation** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:955` — `WhseActivLine.TESTFIELD("Action Type",WhseActivLine."Action Type"::Place);`
- **record_validation** — IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:958-959` — `WhseActivLine.FIELDERROR(
          "Qty. to Handle",STRSUBSTNO(Text003,WhseActivLine.FIELDCAPTION("Qty. Outstanding")));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5767.txt:961` — `NewWhseActivLine.SETRANGE("No.",WhseActivLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5767.txt:968` — `NewWhseActivLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5767.txt:999` — `NewWhseActivLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5767.txt:1010` — `WhseActivLine.MODIFY;`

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
  - Evidence: `Codeunit7306.txt:37-43` — `WITH WhseActivLine DO BEGIN
        IF ("Activity Type" = "Activity Type"::"Invt. Movement") AND
           NOT ("Source Document" IN ["Source Document"::" ",
                                      "Source Document"::"Prod. Consumption",
                                      "Source Document"::"Assembly Consumption"])
        THEN
          ERROR(Text002,"Source Document");`
- **exit** — IF (GUIALLOWED) THEN → IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:50` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:56` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:57` — `lRec_WhseActHeader.SETRANGE(Type,"Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:58` — `lRec_WhseActHeader.SETRANGE("No.","No.");`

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
| Table 5767 | DELETE | 3 |
| Table 5767 | MODIFY | 1 |
| Table 242 | READ | 1 |
| Table 5767 | READ | 18 |
| Table 5767 | VALIDATE | 4 |
| Table 5767 | WRITE | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:80-81` — `WITH WhseActivHeader DO BEGIN
        WhseActivLine.SETRANGE("Activity Type",WhseActivLine."Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:82` — `WhseActivLine.SETRANGE("No.",WhseActivLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:83` — `WhseActivLine.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **error** — IF (NOT WhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:85` — `ERROR(Text003);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:99` — `SourceCodeSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:114-115` — `WhseActivLine.SETCURRENTKEY(
          "Activity Type","No.","Whse. Document Type","Whse. Document No.");`
- **record_write** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:121` — `WhseActivLine.DELETE`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:125` — `WhseActivLine.VALIDATE("Qty. Outstanding",QtyDiff);`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:128` — `WhseActivLine.VALIDATE("Qty. to Handle",QtyDiff);`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE → IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:132` — `WhseActivLine.VALIDATE("Qty. to Handle",0);`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:133-134` — `WhseActivLine.VALIDATE(
                "Qty. Handled",WhseActivLine.Quantity - WhseActivLine."Qty. Outstanding");`
- **record_write** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:135` — `WhseActivLine.MODIFY;`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:158` — `WhseActivLine.RESET;`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:159-160` — `WhseActivLine.SETCURRENTKEY(
            "Activity Type","No.","Whse. Document Type","Whse. Document No.");`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:161` — `WhseActivLine.SETRANGE("Activity Type",Type);`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:162` — `WhseActivLine.SETRANGE("No.","No.");`
- **record_write** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:170` — `OldWhseActivLine.DELETE;`
- **record_write** — IF (LineCount = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:176` — `OldWhseActivLine.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:178` — `WhseActivLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:179` — `WhseActivLine.SETRANGE("Activity Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:180` — `WhseActivLine.SETRANGE("No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:181` — `WhseActivLine.SETFILTER("Qty. Outstanding",'<>%1',0);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:193` — `COMMIT;`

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
| Table 50025 | MODIFY | 1 |
| Table 50025 | READ | 2 |
| Table 50026 | READ | 7 |
| Table 50025 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:472` — `tPH.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:473` — `tPH.SETRANGE("No.", vNo);`
- **record_filter** — IF (tPH.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50026.txt:479` — `tPL.RESET;`
- **record_filter** — IF (tPH.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50026.txt:480` — `tPL.SETCURRENTKEY("No.", "No. Karton");`
- **record_filter** — IF (tPH.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50026.txt:481` — `tPL.SETRANGE("No.", vNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:524` — `tPL.SETRANGE("No.", vNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50026.txt:535` — `tPH.MODIFY;`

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
  - Evidence: `Table5767.txt:910` — `Location.GET(LocationCode);`

---

### Codeunit 396.IncrementNoText

- Depth: 3
- Call path: Codeunit 50053.GetNoSeries → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.SetNoSeriesLineFilter

- Depth: 3
- Call path: Codeunit 50053.GetNoSeries → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.SetNoSeriesLineFilter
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

### Codeunit 6500.SetPick

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SetPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SynchronizeWhseItemTracking

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 32

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | MODIFY | 2 |
| Table 337 | READ | 13 |
| Table 5773 | READ | 10 |
| Table 7321 | READ | 1 |
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2069-2071` — `RegisteredWhseActLine.SETCURRENTKEY(
                  "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.",
                  "Whse. Document No.","Serial No.","Lot No.","Action Type");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2072` — `RegisteredWhseActLine.SETRANGE("Activity Type",RegisteredWhseActLine."Activity Type"::Pick);`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2073` — `RegisteredWhseActLine.SETRANGE("Source No.",TempTrackingSpecification."Source ID");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2074` — `RegisteredWhseActLine.SETRANGE("Source Line No.",TempTrackingSpecification."Source Ref. No.");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2075` — `RegisteredWhseActLine.SETRANGE("Source Type",TempTrackingSpecification."Source Type");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2076` — `RegisteredWhseActLine.SETRANGE("Source Subtype",TempTrackingSpecification."Source Subtype");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2077` — `RegisteredWhseActLine.SETRANGE("Lot No.",TempTrackingSpecification."Lot No.");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2078` — `RegisteredWhseActLine.SETRANGE("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2079` — `RegisteredWhseActLine.SETFILTER("No.",'<> %1',RegPickNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2094-2096` — `ReservEntry.SETCURRENTKEY(
                "Source ID","Source Ref. No.","Source Type","Source Subtype",
                "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2098` — `ReservEntry.SETRANGE("Source ID",TempTrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2099` — `ReservEntry.SETRANGE("Source Ref. No.",TempTrackingSpecification."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2100` — `ReservEntry.SETRANGE("Source Type",TempTrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2101` — `ReservEntry.SETRANGE("Source Subtype",TempTrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2102` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2103` — `ReservEntry.SETRANGE("Source Prod. Order Line",TempTrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2104` — `ReservEntry.SETRANGE("Lot No.",TempTrackingSpecification."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2105` — `ReservEntry.SETRANGE("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2112` — `ReservEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2132` — `ReservEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2135` — `TempTrackingSpecification.DELETE;`
- **record_filter** — IF (TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2140-2141` — `REPEAT
          TempTrackingSpecification.SETRANGE("Source ID",TempTrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2142` — `TempTrackingSpecification.SETRANGE("Source Type",TempTrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2143` — `TempTrackingSpecification.SETRANGE("Source Subtype",TempTrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2144` — `TempTrackingSpecification.SETRANGE("Source Prod. Order Line",TempTrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2145` — `TempTrackingSpecification.SETRANGE("Source Ref. No.",TempTrackingSpecification."Source Ref. No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2147` — `TempTrackingSpecification.CALCSUMS("Qty. to Handle (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2158` — `TempTrackingSpecification.SETRANGE("Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2159` — `TempTrackingSpecification.SETRANGE("Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2160` — `TempTrackingSpecification.SETRANGE("Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2161` — `TempTrackingSpecification.SETRANGE("Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2162` — `TempTrackingSpecification.SETRANGE("Source Ref. No.");`

---

### Codeunit 7302.CheckBalanceQtyToHandle

- Depth: 3
- Call path: Codeunit 50053.CheckProcessedBeforeRegWhsePick → Codeunit 7306.setFromHH → Codeunit 7306.Code → Codeunit 7302.CheckBalanceQtyToHandle
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 10 |

**Source-level effects by branch**

- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:875-877` — `REPEAT
            IF NOT TempWhseActivLine.GET("Activity Type","No.","Line No.") THEN BEGIN
              WhseActivLine3.COPY(WhseActivLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:879` — `WhseActivLine3.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:880` — `WhseActivLine3.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:881` — `WhseActivLine3.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:882` — `WhseActivLine3.SETRANGE("Lot No.","Lot No.");`
- **record_filter** — IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR
                 (WhseActivLine2.GETFILTER("Action Type") = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:887` — `WhseActivLine3.SETRANGE("Action Type",WhseActivLine3."Action Type"::Take);`
- **record_write** — IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR
                 (WhseActivLine2.GETFILTER("Action Type") = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:892` — `TempWhseActivLine.INSERT;`
- **record_filter** — IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR
                 (WhseActivLine2.GETFILTER("Action Type") = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:899` — `WhseActivLine3.SETRANGE("Action Type",WhseActivLine3."Action Type"::Place);`
- **record_write** — IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR
                 (WhseActivLine2.GETFILTER("Action Type") = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:904` — `TempWhseActivLine.INSERT;`

---

### Codeunit 7302.GetItemUnitOfMeasure

- Depth: 3
- Call path: Codeunit 50053.SplitLine → Table 5767.SplitLine → Codeunit 7302.CalcCubageAndWeight → Codeunit 7302.GetItemUnitOfMeasure
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

---

### Codeunit 7306.UpdateQtyToHandlePlace

- Depth: 3
- Call path: Codeunit 50053.CheckProcessedBeforeRegWhsePick → Codeunit 7306.setFromHH → Codeunit 7306.Code → Codeunit 7306.UpdateQtyToHandlePlace
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | MODIFY | 1 |
| Table 5767 | READ | 15 |
| Table 5767 | VALIDATE | 1 |
| Table 5767 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:87` — `lRec_WhseActLineTake.RESET;`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:88` — `lRec_WhseActLineTake.SETRANGE("Activity Type",par_CurrWhseActLine."Activity Type");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:89` — `lRec_WhseActLineTake.SETRANGE("No.",par_CurrWhseActLine."No.");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:90` — `lRec_WhseActLineTake.SETRANGE("Action Type",par_CurrWhseActLine."Action Type");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:91` — `lRec_WhseActLineTake.SETRANGE("Whse. Document No.",par_CurrWhseActLine."Whse. Document No.");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:92` — `lRec_WhseActLineTake.SETRANGE("Whse. Document Type",par_CurrWhseActLine."Whse. Document Type");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:93` — `lRec_WhseActLineTake.SETRANGE("Whse. Document Line No.",par_CurrWhseActLine."Whse. Document Line No.");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:100` — `lRec_WhseActLinePlace.RESET;`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:101` — `lRec_WhseActLinePlace.SETCURRENTKEY("Whse. Document No.","Whse. Document Type","Activity Type","Whse. Document Line No.","Action Type","Unit of Measure Code","Original Breakbulk","Breakbulk No.","Lot No.","Serial No.","Assemble to Order");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:102` — `lRec_WhseActLinePlace.SETRANGE("Whse. Document No.",par_CurrWhseActLine."Whse. Document No.");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:103` — `lRec_WhseActLinePlace.SETRANGE("Whse. Document Type",par_CurrWhseActLine."Whse. Document Type");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:104` — `lRec_WhseActLinePlace.SETRANGE("Activity Type",par_CurrWhseActLine."Activity Type");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:105` — `lRec_WhseActLinePlace.SETRANGE("Whse. Document Line No.",par_CurrWhseActLine."Whse. Document Line No.");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:106` — `lRec_WhseActLinePlace.SETRANGE("Action Type",par_CurrWhseActLine."Action Type"::Place);`
- **record_validation** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN → IF (lRec_WhseActLinePlace.FINDFIRST) THEN → IF (lRec_WhseActLinePlace."Qty. to Handle (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:109` — `lRec_WhseActLinePlace.VALIDATE("Qty. to Handle (Base)",lVar_TotQtyToHandleTake);`
- **record_write** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN → IF (lRec_WhseActLinePlace.FINDFIRST) THEN → IF (lRec_WhseActLinePlace."Qty. to Handle (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7306.txt:110` — `lRec_WhseActLinePlace.MODIFY;`

---

### Codeunit 7307.CheckLines

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7330 | DELETEALL | 1 |
| Table 18 | READ | 1 |
| Table 5767 | READ | 2 |
| Table 7330 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1617-1618` — `WITH WhseActivHeader DO BEGIN
        TempBinContentBuffer.DELETEALL;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1625` — `WhseActivLine.TESTFIELD("Item No.");`
- **record_validation** — IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND
               (WhseActivLine."Destination Type" = WhseActivLine."Destination Type"::Customer)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1629` — `WhseActivLine.TESTFIELD("Destination No.");`
- **record_lookup** — IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND
               (WhseActivLine."Destination Type" = WhseActivLine."Destination Type"::Customer)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1630` — `Cust.GET(WhseActivLine."Destination No.");`
- **record_validation** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1634` — `WhseActivLine.TESTFIELD("Unit of Measure Code");`
- **record_validation** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1635` — `WhseActivLine.TESTFIELD("Bin Code");`
- **commit** — IF ("Registering No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1658` — `COMMIT;`

---

### Codeunit 7307.CheckWhseItemTrkgLine

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 32

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT
         ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR
          (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:848` — `EXIT;`
- **record_write** — IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:854` — `TempWhseActivLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:857` — `TempWhseActivLine.SETCURRENTKEY("Item No.");`
- **record_filter** — IF (TempWhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:859-860` — `REPEAT
          TempWhseActivLine.SETRANGE("Item No.",TempWhseActivLine."Item No.");`
- **record_validation** — IF (WhseSNRequired OR WhseLNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:863-865` — `REPEAT
              IF WhseSNRequired THEN BEGIN
                TempWhseActivLine.TESTFIELD("Serial No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:866` — `TempWhseActivLine.TESTFIELD("Qty. (Base)",1);`
- **record_validation** — IF (WhseLNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:869` — `TempWhseActivLine.TESTFIELD("Lot No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:872` — `TempWhseActivLine.FIND('+');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:873` — `TempWhseActivLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:875` — `TempWhseActivLine.SETRANGE("Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:878` — `TempWhseActivLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:879-880` — `TempWhseActivLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:881` — `TempWhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:886` — `TempWhseActivLine.SETRANGE("Source Type",TempWhseActivLine."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:887` — `TempWhseActivLine.SETRANGE("Source Subtype",TempWhseActivLine."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:888` — `TempWhseActivLine.SETRANGE("Source No.",TempWhseActivLine."Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:889` — `TempWhseActivLine.SETRANGE("Source Line No.",TempWhseActivLine."Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:890` — `TempWhseActivLine.SETRANGE("Source Subline No.",TempWhseActivLine."Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:891-893` — `REPEAT
            // Per Lot/SN
            TempWhseActivLine.SETRANGE("Item No.",TempWhseActivLine."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:895` — `TempWhseActivLine.SETRANGE("Serial No.",TempWhseActivLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:896` — `TempWhseActivLine.SETRANGE("Lot No.",TempWhseActivLine."Lot No.");`
- **error** — IF (QtyAvailToInsertBase < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:906` — `ERROR(Text004);`
- **error** — IF (TempWhseActivLine."Serial No." <> '') THEN → IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:910` — `ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Serial No."),TempWhseActivLine."Serial No.");`
- **error** — IF (TempWhseActivLine."Lot No." <> '') THEN → IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:913` — `ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Lot No."),TempWhseActivLine."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:916` — `TempWhseActivLine.SETRANGE("Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:917` — `TempWhseActivLine.SETRANGE("Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:918` — `TempWhseActivLine.SETRANGE("Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:921` — `TempWhseActivLine.SETRANGE("Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:922` — `TempWhseActivLine.SETRANGE("Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:923` — `TempWhseActivLine.SETRANGE("Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:924` — `TempWhseActivLine.SETRANGE("Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:925` — `TempWhseActivLine.SETRANGE("Source Subline No.");`

---

### Codeunit 7307.CreateRegActivHeader

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CreateRegActivHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5770 | INSERT | 1 |
| Table 5772 | INSERT | 1 |
| Table 7344 | INSERT | 1 |
| Table 5770 | READ | 5 |
| Table 5770 | WRITE | 1 |
| Table 5772 | WRITE | 1 |
| Table 7344 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:306` — `RegisteredInvtMovementHdr.INSERT;`
- **record_write** — IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:345` — `RegisteredWhseActivHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:352` — `WhseCommentLine.SETRANGE("Table Name",TableNameFrom);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:353` — `WhseCommentLine.SETRANGE(Type,WhseActivHeader.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:354` — `WhseCommentLine.SETRANGE("No.",WhseActivHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:364` — `WhseCommentLine2.INSERT;`

---

### Codeunit 7307.CreateRegActivLine

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CreateRegActivLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5773 | INSERT | 1 |
| Table 7345 | INSERT | 1 |
| Table 7345 | VALIDATE | 1 |
| Table 5773 | WRITE | 1 |
| Table 7345 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:374` — `RegisteredInvtMovementLine.VALIDATE(Quantity,WhseActivLine."Qty. to Handle");`
- **record_write** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:375` — `RegisteredInvtMovementLine.INSERT;`
- **record_write** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:383` — `RegisteredWhseActivLine.INSERT;`

---

### Codeunit 7307.DeleteBinContent

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.DeleteBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | DELETE | 1 |
| Table 7302 | READ | 2 |
| Table 7302 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:820-826` — `WITH WhseActivLine DO
        IF FromBinContent.GET(
             "Location Code","Bin Code","Item No.","Variant Code","Unit of Measure Code")
        THEN
          IF NOT FromBinContent.Fixed THEN BEGIN
            FromBinContent.CALCFIELDS(
              "Quantity (Base)","Positive Adjmt. Qty. (Base)","Put-away Quantity (Base)");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:820-826` — `WITH WhseActivLine DO
        IF FromBinContent.GET(
             "Location Code","Bin Code","Item No.","Variant Code","Unit of Measure Code")
        THEN
          IF NOT FromBinContent.Fixed THEN BEGIN
            FromBinContent.CALCFIELDS(
              "Quantity (Base)","Positive Adjmt. Qty. (Base)","Put-away Quantity (Base)");`
- **record_write** — IF ((FromBinContent."Quantity (Base)" = 0) AND
               (FromBinContent."Positive Adjmt. Qty. (Base)" = 0) AND
               (FromBinContent."Put-away Quantity (Base)" - "Qty. Outstanding (Base)" <= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:831` — `FromBinContent.DELETE;`

---

### Codeunit 7307.EnsureAuthorizationOfSourceDoc

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1528-1531` — `REPEAT
            IF SalesHeader.GET(SalesHeader."Document Type"::Order,"Source No.") THEN
              IF DOPaymentMgt.IsValidPaymentMethod(SalesHeader."Payment Method Code") AND DOPaymentMgt.IsAuthorizationRequired THEN
                DOPaymentMgt.AuthorizeSalesDoc(SalesHeader,0,TRUE);`

---

### Codeunit 7307.LocationGet

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.LocationGet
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
  - Evidence: `Codeunit7307.txt:674` — `Location.GET(LocationCode);`

---

### Codeunit 7307.PickFinished

- Depth: 3
- Call path: Codeunit 50053.CheckProcessedBeforeRegWhsePick → Codeunit 7306.setFromHH → Codeunit 7306.Code → Codeunit 7307.PickFinished
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | MODIFY | 1 |
| Table 7320 | MODIFY | 1 |
| Table 5766 | READ | 3 |
| Table 5767 | READ | 6 |
| Table 7320 | READ | 2 |
| Table 5767 | WRITE | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1707` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1708` — `lRec_WhseActHeader.SETRANGE(Type,par_WhseActLine."Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1709` — `lRec_WhseActHeader.SETRANGE("No.",par_WhseActLine."No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1739` — `lRec_WhseActLine.RESET;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1740` — `lRec_WhseActLine.SETRANGE("Activity Type", Type);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1741` — `lRec_WhseActLine.SETRANGE("No.", "No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1742` — `lRec_WhseActLine.SETRANGE("Action Type", lRec_WhseActLine."Action Type"::Take);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1743` — `lRec_WhseActLine.SETRANGE(Processed, FALSE);`
- **record_write** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1746` — `lRec_WhseActLine.MODIFY;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1749` — `lRec_WhseShipmHeader.SETRANGE(lRec_WhseShipmHeader."No.","Shipment/Receipt No.");`
- **record_write** — IF (lRec_WhseActHeader.FINDFIRST) THEN → IF (lRec_WhseShipmHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1757` — `lRec_WhseShipmHeader.MODIFY;`

---

### Codeunit 7307.RegisterWhseJnlLine

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.RegisterWhseJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7307.SetAssigned

- Depth: 3
- Call path: Codeunit 50053.CheckProcessedBeforeRegWhsePick → Codeunit 7306.setFromHH → Codeunit 7306.Code → Codeunit 7307.SetAssigned
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | MODIFY | 1 |
| Table 5766 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1872` — `par_WhseActHeader.MODIFY;`

---

### Codeunit 7307.UpdateWhseDocHeader

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseDocHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 31

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7331 | DELETE | 2 |
| Table 7333 | DELETE | 2 |
| Table 7324 | DELETEALL | 1 |
| Table 7318 | MODIFY | 1 |
| Table 7320 | MODIFY | 1 |
| Table 7331 | MODIFY | 1 |
| Table 7333 | MODIFY | 1 |
| Table 7325 | MODIFYALL | 2 |
| Table 5405 | READ | 2 |
| Table 7318 | READ | 1 |
| Table 7319 | READ | 2 |
| Table 7320 | READ | 1 |
| Table 7324 | READ | 2 |
| Table 7325 | READ | 4 |
| Table 7331 | READ | 1 |
| Table 7332 | READ | 2 |
| Table 7333 | READ | 1 |
| Table 7334 | READ | 2 |
| Table 900 | READ | 1 |
| Table 5407 | REF | 1 |
| Table 7319 | REF | 1 |
| Table 901 | REF | 1 |
| Table 7320 | VALIDATE | 1 |
| Table 7318 | WRITE | 1 |
| Table 7320 | WRITE | 1 |
| Table 7324 | WRITE | 1 |
| Table 7325 | WRITE | 2 |
| Table 7331 | WRITE | 3 |
| Table 7333 | WRITE | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:453-457` — `WITH WhseActivLine DO
        CASE "Whse. Document Type" OF
          "Whse. Document Type"::Shipment:
            IF "Action Type" <> "Action Type"::Take THEN BEGIN
              WhseShptHeader.GET("Whse. Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:458-459` — `WhseShptHeader.VALIDATE(
                "Document Status",WhseShptHeader.GetDocumentStatus(0));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:460` — `WhseShptHeader.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:462-464` — `"Whse. Document Type"::Receipt:
            IF "Action Type" <> "Action Type"::Place THEN BEGIN
              PostedWhseRcptHeader.GET("Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:465` — `PostedWhseRcptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:466` — `PostedWhseRcptLine.SETRANGE("No.",PostedWhseRcptHeader."No.");`
- **record_write** — IF (PostedWhseRcptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:469` — `PostedWhseRcptHeader.MODIFY;`
- **record_filter** — IF (PostedWhseRcptHeader."Document Status" =
                 PostedWhseRcptHeader."Document Status"::"Completely Put Away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:474` — `WhsePutAwayRqst.SETRANGE("Document Type",WhsePutAwayRqst."Document Type"::Receipt);`
- **record_filter** — IF (PostedWhseRcptHeader."Document Status" =
                 PostedWhseRcptHeader."Document Status"::"Completely Put Away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:475` — `WhsePutAwayRqst.SETRANGE("Document No.",PostedWhseRcptHeader."No.");`
- **record_write** — IF (PostedWhseRcptHeader."Document Status" =
                 PostedWhseRcptHeader."Document Status"::"Completely Put Away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:476` — `WhsePutAwayRqst.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:481-483` — `"Whse. Document Type"::"Internal Pick":
            IF "Action Type" <> "Action Type"::Take THEN BEGIN
              WhseInternalPickHeader.GET("Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:484` — `WhseInternalPickLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:485` — `WhseInternalPickLine.SETRANGE("No.","Whse. Document No.");`
- **record_write** — IF (WhseInternalPickLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:489` — `WhseInternalPickHeader.MODIFY;`
- **record_write** — IF (WhseInternalPickLine.FINDFIRST) THEN → IF (WhseInternalPickHeader."Document Status" =
                   WhseInternalPickHeader."Document Status"::"Completely Picked") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:494` — `WhseInternalPickHeader.DELETE;`
- **record_write** — IF (WhseInternalPickLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:498` — `WhseInternalPickHeader.DELETE;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:501-503` — `"Whse. Document Type"::"Internal Put-away":
            IF "Action Type" <> "Action Type"::Take THEN BEGIN
              WhseInternalPutAwayHeader.GET("Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:504` — `WhseInternalPutAwayLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:505` — `WhseInternalPutAwayLine.SETRANGE("No.","Whse. Document No.");`
- **record_write** — IF (WhseInternalPutAwayLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:509` — `WhseInternalPutAwayHeader.MODIFY;`
- **record_write** — IF (WhseInternalPutAwayLine.FINDFIRST) THEN → IF (WhseInternalPutAwayHeader."Document Status" =
                   WhseInternalPutAwayHeader."Document Status"::"Completely Put Away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:514` — `WhseInternalPutAwayHeader.DELETE;`
- **record_write** — IF (WhseInternalPutAwayLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:518` — `WhseInternalPutAwayHeader.DELETE;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:521-523` — `"Whse. Document Type"::Production:
            IF "Action Type" <> "Action Type"::Take THEN BEGIN
              ProdOrder.GET("Source Subtype","Source No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:524` — `ProdOrder.CALCFIELDS("Completely Picked");`
- **record_filter** — IF (ProdOrder."Completely Picked") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:526` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Production);`
- **record_filter** — IF (ProdOrder."Completely Picked") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:527` — `WhsePickRqst.SETRANGE("Document No.",ProdOrder."No.");`
- **record_write** — IF (ProdOrder."Completely Picked") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:528` — `WhsePickRqst.MODIFYALL("Completely Picked",TRUE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:533-535` — `"Whse. Document Type"::Assembly:
            IF "Action Type" <> "Action Type"::Take THEN BEGIN
              AssemblyHeader.GET("Source Subtype","Source No.");`
- **record_filter** — IF (AssemblyHeader.CompletelyPicked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:537` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Assembly);`
- **record_filter** — IF (AssemblyHeader.CompletelyPicked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:538` — `WhsePickRqst.SETRANGE("Document No.",AssemblyHeader."No.");`
- **record_write** — IF (AssemblyHeader.CompletelyPicked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:539` — `WhsePickRqst.MODIFYALL("Completely Picked",TRUE);`

---

### Codeunit 7307.UpdateWhseSourceDocLine

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:391-393` — `WITH WhseActivLine DO BEGIN
        IF "Original Breakbulk" THEN
          EXIT;`

---

### Codeunit 7307.UpdateWindow

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWindow
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5767.AutofillQtyToHandle

- Depth: 3
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Table 5767.AutofillQtyToHandle
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — IF (NotEnough) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:665` — `MESSAGE(Text008);`

---

### Codeunit 396.GetIntegerPos

- Depth: 4
- Call path: Codeunit 50053.GetNoSeries → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.GetIntegerPos
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.ReplaceNoText

- Depth: 4
- Call path: Codeunit 50053.GetNoSeries → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.ReplaceNoText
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

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine → Codeunit 6500.CheckWhseItemTrkgSetup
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

### Codeunit 6500.DeleteWhseItemTrkgLines

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseDocHeader → Codeunit 6500.DeleteWhseItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | REF | 1 |

---

### Codeunit 6500.ItemTrkgQtyPostedOnSource

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Codeunit 6500.ItemTrkgQtyPostedOnSource
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 10 |
| Table 337 | READ | 9 |
| Table 5741 | READ | 1 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3401-3404` — `WITH SourceTrackingSpec DO BEGIN
        TrackingSpecification.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3406` — `TrackingSpecification.SETRANGE("Source ID","Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3407` — `TrackingSpecification.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3408` — `TrackingSpecification.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3409` — `TrackingSpecification.SETRANGE("Source Batch Name","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3410` — `TrackingSpecification.SETRANGE("Source Prod. Order Line","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3411` — `TrackingSpecification.SETRANGE("Source Ref. No.","Source Ref. No.");`
- **record_lookup** — IF (NOT TrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3413` — `TrackingSpecification.FINDSET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3419` — `ReservEntry.SETRANGE("Source ID","Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3420` — `ReservEntry.SETRANGE("Source Ref. No.","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3421` — `ReservEntry.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3422` — `ReservEntry.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3423` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3424` — `ReservEntry.SETRANGE("Source Prod. Order Line","Source Prod. Order Line");`
- **record_lookup** — IF (NOT ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3426` — `ReservEntry.FINDSET;`
- **record_lookup** — IF ("Source Type" = DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3432` — `TransferLine.GET("Source ID","Source Ref. No.");`

---

### Codeunit 7302.GetBaseUOM

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.RegisterWhseJnlLine → Codeunit 7302.GetBaseUOM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1055` — `EXIT(Item."Base Unit of Measure");`

---

### Codeunit 7302.HandleError

- Depth: 4
- Call path: Codeunit 50053.CheckProcessedBeforeRegWhsePick → Codeunit 7306.setFromHH → Codeunit 7306.Code → Codeunit 7302.CheckBalanceQtyToHandle → Codeunit 7302.HandleError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (LogErrors) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:979` — `ERROR(ErrorText);`

---

### Codeunit 7307.CalcQtyAvailToInsertBase

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine → Codeunit 7307.CalcQtyAvailToInsertBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1188` — `WhseItemTrkgLine.CALCSUMS(WhseItemTrkgLine."Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1189` — `EXIT(SourceLineQtyBase(WhseActivLine) - WhseItemTrkgLine."Quantity (Base)");`

---

### Codeunit 7307.CalcQtyAvailToRegisterBase

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine → Codeunit 7307.CalcQtyAvailToRegisterBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1082` — `WhseItemTrkgLine.SETRANGE("Serial No.",WhseActivLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1083` — `WhseItemTrkgLine.SETRANGE("Lot No.",WhseActivLine."Lot No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1089` — `EXIT(WhseItemTrkgLine2."Quantity (Base)" - WhseItemTrkgLine2."Qty. Registered (Base)");`

---

### Codeunit 7307.CalcTotalAvailQtyToPick

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine → Codeunit 7307.CalcTotalAvailQtyToPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 31

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 9 |
| Table 32 | READ | 10 |
| Table 7312 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1348` — `Item.SETRANGE("Location Filter","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1349` — `Item.SETRANGE("Variant Filter","Variant Code");`
- **record_filter** — IF ("Lot No." <> '') THEN → IF (LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1352` — `Item.SETRANGE("Lot No. Filter","Lot No.")`
- **record_filter** — IF ("Lot No." <> '') THEN → IF (LNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1354` — `Item.SETFILTER("Lot No. Filter",'%1|%2',"Lot No.",'')`
- **record_filter** — IF ("Lot No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1356` — `Item.SETRANGE("Lot No. Filter");`
- **record_filter** — IF ("Serial No." <> '') THEN → IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1359` — `Item.SETRANGE("Serial No. Filter","Serial No.")`
- **record_filter** — IF ("Serial No." <> '') THEN → IF (SNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1361` — `Item.SETFILTER("Serial No. Filter",'%1|%2',"Serial No.",'');`
- **record_filter** — IF ("Serial No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1363` — `Item.SETRANGE("Serial No. Filter");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1364` — `Item.CALCFIELDS("Reserved Qty. on Inventory");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1369` — `WhseEntry.SETCURRENTKEY("Item No.","Location Code","Variant Code","Bin Type Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1370` — `WhseEntry.SETRANGE("Item No.","Item No.");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1371` — `WhseEntry.SETRANGE("Location Code","Location Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1372` — `WhseEntry.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN → IF ("Lot No." <> '') THEN → IF (LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1375` — `WhseEntry.SETRANGE("Lot No.","Lot No.")`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN → IF ("Lot No." <> '') THEN → IF (LNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1377` — `WhseEntry.SETFILTER("Lot No.",'%1|%2',"Lot No.",'');`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN → IF ("Serial No." <> '') THEN → IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1380` — `WhseEntry.SETRANGE("Serial No.","Serial No.")`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN → IF ("Serial No." <> '') THEN → IF (SNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1382` — `WhseEntry.SETFILTER("Serial No.",'%1|%2',"Serial No.",'');`
- **record_calculation** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1383` — `WhseEntry.CALCSUMS("Qty. (Base)");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1386` — `WhseEntry.SETFILTER("Bin Type Code",'<>%1',CreatePick.GetBinTypeFilter(0));`
- **record_calculation** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1387` — `WhseEntry.CALCSUMS("Qty. (Base)");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1419-1420` — `ItemLedgEntry.SETCURRENTKEY(
            "Item No.",Open,"Variant Code",Positive,"Location Code","Posting Date","Expiration Date","Lot No.","Serial No.");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1421` — `ItemLedgEntry.SETRANGE("Item No.","Item No.");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1422` — `ItemLedgEntry.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1423` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1424` — `ItemLedgEntry.SETRANGE("Location Code","Location Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE → IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1427` — `ItemLedgEntry.SETRANGE("Serial No.","Serial No.")`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE → IF (SNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1429` — `ItemLedgEntry.SETFILTER("Serial No.",'%1|%2',"Serial No.",'');`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE → IF (LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1432` — `ItemLedgEntry.SETRANGE("Lot No.","Lot No.")`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE → IF (LNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1434` — `ItemLedgEntry.SETFILTER("Lot No.",'%1|%2',"Lot No.",'');`
- **record_calculation** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1436` — `ItemLedgEntry.CALCSUMS("Remaining Quantity");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1452` — `EXIT(TotalAvailQtyBase);`

---

### Codeunit 7307.CheckBin

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Codeunit 7307.CheckBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:735` — `Bin.GET("Location Code","Bin Code");`

---

### Codeunit 7307.CheckBinContent

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Codeunit 7307.CheckBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:759-763` — `REPEAT
            IF "Qty. to Handle (Base)" < 0 THEN BEGIN
              BinContent.GET(
                "Location Code","Bin Code",
                "Item No.","Variant Code","Unit of Measure Code");`
- **record_filter** — IF (WhseLNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:766` — `BinContent.SETRANGE("Lot No. Filter","Lot No.");`
- **record_filter** — IF (WhseSNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:768` — `BinContent.SETRANGE("Serial No. Filter","Serial No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:782` — `Bin.GET("Location Code","Bin Code");`

---

### Codeunit 7307.CheckItemTrackingInfoBlocked

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Codeunit 7307.CheckItemTrackingInfoBlocked
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6504 | READ | 1 |
| Table 6505 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ((SerialNo = '') AND (LotNo = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1586` — `EXIT;`
- **record_validation** — IF (SerialNo <> '') THEN → IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1590` — `SerialNoInfo.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF (LotNo <> '') THEN → IF (LotNoInfo.GET(ItemNo,VariantCode,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1594` — `LotNoInfo.TESTFIELD(Blocked,FALSE);`

---

### Codeunit 7307.GetItemUnitOfMeasure2

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.RegisterWhseJnlLine → Codeunit 7307.GetItemUnitOfMeasure2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

---

### Codeunit 7307.RegisterWhseItemTrkgLine

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.RegisterWhseItemTrkgLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 2 |
| Table 7321 | READ | 1 |
| Table 901 | READ | 2 |
| Table 5407 | REF | 2 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:943` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:947` — `TempTrackingSpecification.RESET;`
- **record_lookup** — IF (QtyToRegisterBase > 0) THEN → IF ((WhseActivLine2."Whse. Document Type" IN
            [WhseActivLine2."Whse. Document Type"::Shipment,
             WhseActivLine2."Whse. Document Type"::Production,
             WhseActivLine2."Whse. Document Type"::Assembly]) OR
           ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") AND
            (WhseActivLine2."Source Type" > 0))) THEN → CASE (WhseDocType2) = WhseActivLine2."Whse. Document Type"::Shipment (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:971` — `WhseShptLine.GET(WhseActivLine2."Whse. Document No.",WhseActivLine2."Whse. Document Line No.");`
- **record_lookup** — IF (QtyToRegisterBase > 0) THEN → IF ((WhseActivLine2."Whse. Document Type" IN
            [WhseActivLine2."Whse. Document Type"::Shipment,
             WhseActivLine2."Whse. Document Type"::Production,
             WhseActivLine2."Whse. Document Type"::Assembly]) OR
           ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") AND
            (WhseActivLine2."Source Type" > 0))) THEN → CASE (WhseDocType2) = WhseActivLine2."Whse. Document Type"::Production (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:976-977` — `ProdOrderComp.GET(WhseActivLine2."Source Subtype",WhseActivLine2."Source No.",
                  WhseActivLine2."Source Line No.",WhseActivLine2."Source Subline No.");`
- **record_lookup** — IF (QtyToRegisterBase > 0) THEN → IF ((WhseActivLine2."Whse. Document Type" IN
            [WhseActivLine2."Whse. Document Type"::Shipment,
             WhseActivLine2."Whse. Document Type"::Production,
             WhseActivLine2."Whse. Document Type"::Assembly]) OR
           ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") AND
            (WhseActivLine2."Source Type" > 0))) THEN → CASE (WhseDocType2) = WhseActivLine2."Whse. Document Type"::Assembly (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:982-983` — `AssemblyLine.GET(WhseActivLine2."Source Subtype",WhseActivLine2."Source No.",
                  WhseActivLine2."Source Line No.");`
- **record_lookup** — IF (QtyToRegisterBase > 0) THEN → IF ((WhseActivLine2."Whse. Document Type" IN
            [WhseActivLine2."Whse. Document Type"::Shipment,
             WhseActivLine2."Whse. Document Type"::Production,
             WhseActivLine2."Whse. Document Type"::Assembly]) OR
           ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") AND
            (WhseActivLine2."Source Type" > 0))) THEN → IF (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine2."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:992-993` — `ProdOrderComp.GET(WhseActivLine2."Source Subtype",WhseActivLine2."Source No.",
                    WhseActivLine2."Source Line No.",WhseActivLine2."Source Subline No.");`
- **record_lookup** — IF (QtyToRegisterBase > 0) THEN → IF ((WhseActivLine2."Whse. Document Type" IN
            [WhseActivLine2."Whse. Document Type"::Shipment,
             WhseActivLine2."Whse. Document Type"::Production,
             WhseActivLine2."Whse. Document Type"::Assembly]) OR
           ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") AND
            (WhseActivLine2."Source Type" > 0))) THEN → IF (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine2."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:998-999` — `AssemblyLine.GET(WhseActivLine2."Source Subtype",WhseActivLine2."Source No.",
                    WhseActivLine2."Source Line No.");`
- **record_write** — IF (QtyToRegisterBase > 0) THEN → IF ((WhseActivLine2."Whse. Document Type" IN
            [WhseActivLine2."Whse. Document Type"::Shipment,
             WhseActivLine2."Whse. Document Type"::Production,
             WhseActivLine2."Whse. Document Type"::Assembly]) OR
           ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") AND
            (WhseActivLine2."Source Type" > 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1030` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 7307.UpdateAssemblyLine

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.UpdateAssemblyLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | MODIFY | 1 |
| Table 901 | READ | 1 |
| Table 901 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:657` — `AssemblyLine.GET(SourceSubType,SourceNo,SourceLineNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:665` — `AssemblyLine.MODIFY;`

---

### Codeunit 7307.UpdatePostedWhseRcptLine

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.UpdatePostedWhseRcptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7319 | MODIFY | 1 |
| Table 7318 | READ | 1 |
| Table 7319 | READ | 1 |
| Table 7319 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:574` — `PostedWhseRcptHeader.GET(WhseDocNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:576` — `PostedWhseRcptLine.GET(WhseDocNo,WhseDocLineNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:588` — `PostedWhseRcptLine.MODIFY;`

---

### Codeunit 7307.UpdateProdCompLine

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.UpdateProdCompLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | MODIFY | 1 |
| Table 5407 | READ | 1 |
| Table 5407 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:642` — `ProdCompLine.GET(SourceSubType,SourceNo,SourceLineNo,SourceSubLineNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:652` — `ProdCompLine.MODIFY;`

---

### Codeunit 7307.UpdateSourceDocForInvtMovement

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.UpdateSourceDocForInvtMovement
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((WhseActivityLine."Action Type" = WhseActivityLine."Action Type"::Take) OR
         (WhseActivityLine."Source Document" = WhseActivityLine."Source Document"::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1668` — `EXIT;`

---

### Codeunit 7307.UpdateTempBinContentBuffer

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Codeunit 7307.UpdateTempBinContentBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7330 | INSERT | 1 |
| Table 7330 | MODIFY | 1 |
| Table 7330 | READ | 1 |
| Table 7330 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (NOT TempBinContentBuffer.GET("Location Code","Bin Code","Item No.","Variant Code",UOMCode,"Lot No.","Serial No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:708` — `TempBinContentBuffer.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:720` — `TempBinContentBuffer.MODIFY;`

---

### Codeunit 7307.UpdateWhseIntPickLine

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.UpdateWhseIntPickLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7334 | DELETE | 1 |
| Table 7334 | MODIFY | 1 |
| Table 7334 | READ | 1 |
| Table 7334 | VALIDATE | 1 |
| Table 7334 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:593` — `WhseInternalPickLine.GET(WhseDocNo,WhseDocLineNo);`
- **record_write** — IF (WhseInternalPickLine."Qty. (Base)" =
         WhseInternalPickLine."Qty. Picked (Base)" + QtyToHandleBase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:597` — `WhseInternalPickLine.DELETE`
- **record_validation** — IF (WhseInternalPickLine."Qty. (Base)" =
         WhseInternalPickLine."Qty. Picked (Base)" + QtyToHandleBase) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:608-609` — `WhseInternalPickLine.VALIDATE(
          "Qty. Outstanding",WhseInternalPickLine."Qty. Outstanding" - QtyToHandle);`
- **record_write** — IF (WhseInternalPickLine."Qty. (Base)" =
         WhseInternalPickLine."Qty. Picked (Base)" + QtyToHandleBase) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:611` — `WhseInternalPickLine.MODIFY;`

---

### Codeunit 7307.UpdateWhseIntPutAwayLine

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.UpdateWhseIntPutAwayLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7332 | DELETE | 1 |
| Table 7332 | MODIFY | 1 |
| Table 7332 | READ | 1 |
| Table 7332 | VALIDATE | 1 |
| Table 7332 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:617` — `WhseInternalPutAwayLine.GET(WhseDocNo,WhseDocLineNo);`
- **record_write** — IF (WhseInternalPutAwayLine."Qty. (Base)" =
         WhseInternalPutAwayLine."Qty. Put Away (Base)" + QtyToHandleBase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:621` — `WhseInternalPutAwayLine.DELETE`
- **record_validation** — IF (WhseInternalPutAwayLine."Qty. (Base)" =
         WhseInternalPutAwayLine."Qty. Put Away (Base)" + QtyToHandleBase) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:633-634` — `WhseInternalPutAwayLine.VALIDATE(
          "Qty. Outstanding",WhseInternalPutAwayLine."Qty. Outstanding" - QtyToHandle);`
- **record_write** — IF (WhseInternalPutAwayLine."Qty. (Base)" =
         WhseInternalPutAwayLine."Qty. Put Away (Base)" + QtyToHandleBase) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:636` — `WhseInternalPutAwayLine.MODIFY;`

---

### Codeunit 7307.UpdateWhseShptLine

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.UpdateWhseShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | MODIFY | 1 |
| Table 7321 | READ | 1 |
| Table 7321 | VALIDATE | 1 |
| Table 7321 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:549` — `WhseShptLine.GET(WhseDocNo,WhseDocLineNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:565` — `WhseShptLine.VALIDATE("Qty. to Ship",WhseShptLine."Qty. Picked" - WhseShptLine."Qty. Shipped");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:568` — `WhseShptLine.MODIFY;`

---

### Codeunit 825.AuthorizeSalesDoc

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 2 |
| Table 829 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:81` — `EXIT;`
- **error** — IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(
           SalesHeader."Document Type",
           SalesHeader."No.",
           DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:90` — `ERROR(Text008,DOPaymentTransLogEntry."Transaction Type",SalesHeader."Document Type",SalesHeader."No.");`
- **record_lookup** — IF (AuthorizationRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:97` — `CustLedgEntry.GET(CustLedgerEntryNo);`
- **record_calculation** — IF (AuthorizationRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:98` — `CustLedgEntry.CALCFIELDS(Amount);`
- **error** — IF (AmountToCapture = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:103` — `ERROR(Text001);`
- **exit** — IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(
           SalesHeader."Document Type",
           SalesHeader."No.",
           DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:124` — `EXIT(DOPaymentTransLogEntryNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:144` — `EXIT(DOPaymentTransLogEntryNo);`

---

### Codeunit 825.IsAuthorizationRequired

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.IsAuthorizationRequired
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 826 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (DOPaymentSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:485` — `EXIT(DOPaymentSetup."Authorization Required");`

---

### Codeunit 825.IsValidPaymentMethod

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.IsValidPaymentMethod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 289 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (PaymentMethod.GET(PaymentMethodCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:493` — `EXIT(PaymentMethod."Payment Processor" = PaymentMethod."Payment Processor"::"Dynamics Online");`

---

### Page 6510.RegisterItemTrackingLines

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.RegisterItemTrackingLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2017` — `SourceSpecification.TESTFIELD("Source Type");`
- **record_filter** — IF (NOT CalledFromSynchWhseItemTrkg) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2019` — `TempSpecification.RESET;`
- **exit** — IF (NOT TempSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2021` — `EXIT;`
- **error** — IF (UpdateUndefinedQty) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2073-2074` — `ERROR(Text014,TotalItemTrackingLine."Quantity (Base)",
          LOWERCASE(TempReservEntry.TextCaption),SourceQuantityArray[1]);`

---

### Page 6510.SetCalledFromSynchWhseItemTrkg

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.SetCalledFromSynchWhseItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6510.SetPick

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.SetPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 18.CheckBlockedCustOnDocs

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Table 18.CheckBlockedCustOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5767.CheckBinInSourceDoc

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Table 5767.CheckBinInSourceDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 1 |
| Table 901 | READ | 1 |
| Table 5407 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT (("Activity Type" = "Activity Type"::"Invt. Movement") AND
              ("Action Type" = "Action Type"::Place) AND
              ("Source Type" <> 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:854` — `EXIT;`
- **record_lookup** — CASE ("Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:859-861` — `ProdOrderComponentLine.GET(
              "Source Subtype","Source No.",
              "Source Line No.","Source Subline No.");`
- **record_lookup** — CASE ("Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:866-868` — `AssemblyLine.GET(
              "Source Subtype","Source No.",
              "Source Line No.");`

---

### Table 5767.CheckWhseDocLine

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Table 5767.CheckWhseDocLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 1 |
| Table 7319 | READ | 1 |
| Table 7321 | READ | 1 |
| Table 7332 | READ | 1 |
| Table 7334 | READ | 1 |
| Table 901 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ("Bin Code" <> '') THEN → IF ("Breakbulk No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:790` — `EXIT;`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (("Activity Type" = "Activity Type"::Pick) AND
           ("Action Type" = "Action Type"::Place)) THEN → CASE (WhseDocType2) = "Whse. Document Type"::Shipment (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:801` — `WhseShptLine.GET("Whse. Document No.","Whse. Document Line No.");`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (("Activity Type" = "Activity Type"::Pick) AND
           ("Action Type" = "Action Type"::Place)) THEN → CASE (WhseDocType2) = "Whse. Document Type"::"Internal Pick" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:806` — `WhseInternalPickLine.GET("Whse. Document No.","Whse. Document Line No.");`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (("Activity Type" = "Activity Type"::Pick) AND
           ("Action Type" = "Action Type"::Place)) THEN → CASE (WhseDocType2) = "Whse. Document Type"::Production → IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:813` — `ProdOrderCompLine.GET("Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (("Activity Type" = "Activity Type"::Pick) AND
           ("Action Type" = "Action Type"::Place)) THEN → CASE (WhseDocType2) = "Whse. Document Type"::Assembly → IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:821` — `AssemblyLine.GET("Source Subtype","Source No.","Source Line No.");`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (("Activity Type" = "Activity Type"::"Put-away") AND
           ("Action Type" = "Action Type"::Take)) THEN → CASE ("Whse. Document Type") = "Whse. Document Type"::Receipt (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:833` — `PostedWhseRcptLine.GET("Whse. Document No.","Whse. Document Line No.");`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (("Activity Type" = "Activity Type"::"Put-away") AND
           ("Action Type" = "Action Type"::Take)) THEN → CASE ("Whse. Document Type") = "Whse. Document Type"::"Internal Put-away" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5767.txt:838` — `WhseInternalPutAwayLine.GET("Whse. Document No.","Whse. Document Line No.");`

---

### Table 7318.GetHeaderStatus

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseDocHeader → Table 7318.GetHeaderStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7319 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7318.txt:102` — `PostedWhseRcptLine2.SETRANGE("No.","No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7318.txt:123` — `EXIT(OrderStatus);`

---

### Table 7320.GetDocumentStatus

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseDocHeader → Table 7320.GetDocumentStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | READ | 15 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:441` — `WhseShptLine.SETRANGE("No.","No.");`
- **record_filter** — IF (LineNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:443` — `WhseShptLine.SETFILTER("Line No.",'<>%1',LineNo);`
- **exit** — IF (NOT WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:445` — `EXIT(WhseShptLine.Status::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:447` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Partially Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:449` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:451` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Partially Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:453` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:455` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Completely Picked");`
- **record_filter** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:457` — `WhseShptLine.SETFILTER(Status,'<%1',WhseShptLine.Status::"Completely Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:459` — `EXIT(WhseShptLine.Status::"Partially Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:461` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:464` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Completely Shipped");`
- **record_filter** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:466` — `WhseShptLine.SETFILTER(Status,'<%1',WhseShptLine.Status::"Completely Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:468` — `EXIT(WhseShptLine.Status::"Partially Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:470` — `EXIT(WhseShptLine.Status);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:473` — `EXIT(WhseShptLine.Status);`

---

### Table 7331.DeleteRelatedLines

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseDocHeader → Table 7331.DeleteRelatedLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5770 | DELETEALL | 1 |
| Table 7324 | DELETEALL | 1 |
| Table 7332 | DELETEALL | 1 |
| Table 5770 | READ | 3 |
| Table 7324 | READ | 2 |
| Table 7332 | READ | 1 |
| Table 7332 | REF | 1 |
| Table 5770 | WRITE | 1 |
| Table 7324 | WRITE | 1 |
| Table 7332 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7331.txt:340` — `WhseInternalPutAwayLine.SETRANGE("No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7331.txt:341` — `WhseInternalPutAwayLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7331.txt:343` — `WhsePutAwayRqst.SETRANGE("Document Type",WhsePutAwayRqst."Document Type"::"Internal Put-away");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7331.txt:344` — `WhsePutAwayRqst.SETRANGE("Document No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7331.txt:345` — `WhsePutAwayRqst.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7331.txt:347` — `WhseCommentLine.SETRANGE("Table Name",WhseCommentLine."Table Name"::"Internal Put-away");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7331.txt:348` — `WhseCommentLine.SETRANGE(Type,WhseCommentLine.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7331.txt:349` — `WhseCommentLine.SETRANGE("No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7331.txt:350` — `WhseCommentLine.DELETEALL;`

---

### Table 7331.GetDocumentStatus

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseDocHeader → Table 7331.GetDocumentStatus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7332 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7331.txt:258` — `WhseInternalPutAwayLine.SETRANGE("No.","No.");`
- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7331.txt:263` — `EXIT(Status::" ");`
- **exit** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7331.txt:267` — `EXIT(Status);`
- **exit** — IF (FINDFIRST) THEN → IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7331.txt:273` — `EXIT(Status::"Partially Put Away");`
- **exit** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7331.txt:275` — `EXIT(Status);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7331.txt:278` — `EXIT(Status);`

---

### Table 7333.DeleteRelatedLines

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseDocHeader → Table 7333.DeleteRelatedLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5770 | DELETEALL | 1 |
| Table 7325 | DELETEALL | 1 |
| Table 7334 | DELETEALL | 1 |
| Table 5770 | READ | 3 |
| Table 7325 | READ | 2 |
| Table 7334 | READ | 1 |
| Table 7334 | REF | 1 |
| Table 5770 | WRITE | 1 |
| Table 7325 | WRITE | 1 |
| Table 7334 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7333.txt:340` — `WhseInternalPickLine.SETRANGE("No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7333.txt:341` — `WhseInternalPickLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7333.txt:343` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::"Internal Pick");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7333.txt:344` — `WhsePickRqst.SETRANGE("Document No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7333.txt:345` — `WhsePickRqst.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7333.txt:347` — `WhseCommentLine.SETRANGE("Table Name",WhseCommentLine."Table Name"::"Internal Pick");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7333.txt:348` — `WhseCommentLine.SETRANGE(Type,WhseCommentLine.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7333.txt:349` — `WhseCommentLine.SETRANGE("No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7333.txt:350` — `WhseCommentLine.DELETEALL;`

---

### Table 7333.GetDocumentStatus

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseDocHeader → Table 7333.GetDocumentStatus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7334 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7333.txt:246` — `WhseInternalPickLine.SETRANGE("No.","No.");`
- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7333.txt:251` — `EXIT(Status::" ");`
- **exit** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7333.txt:255` — `EXIT(Status);`
- **exit** — IF (FINDFIRST) THEN → IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7333.txt:261` — `EXIT(Status::"Partially Picked");`
- **exit** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7333.txt:263` — `EXIT(Status);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7333.txt:266` — `EXIT(Status);`

---

### Table 900.CompletelyPicked

- Depth: 4
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseDocHeader → Table 900.CompletelyPicked
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table900.txt:1142` — `EXIT(AssemblyLineMgt.CompletelyPicked(Rec));`

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Codeunit 7307.CheckBinContent → Codeunit 5402.GetQtyPerUnitOfMeasure
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:24` — `Item.TESTFIELD("No.");`
- **exit** — IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:26` — `EXIT(1);`
- **record_lookup** — IF ((Item."No." <> ItemUnitOfMeasure."Item No.") OR
         (UnitOfMeasureCode <> ItemUnitOfMeasure.Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:30` — `ItemUnitOfMeasure.GET(Item."No.",UnitOfMeasureCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:31` — `ItemUnitOfMeasure.TESTFIELD("Qty. per Unit of Measure");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:32` — `EXIT(ItemUnitOfMeasure."Qty. per Unit of Measure");`

---

### Codeunit 6500.RemoveItemTrkgFromReservEntry

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseDocHeader → Codeunit 6500.DeleteWhseItemTrkgLines → Codeunit 6500.RemoveItemTrkgFromReservEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1364` — `WarehouseShipmentLine.SETRANGE("No.",SourceID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1365` — `WarehouseShipmentLine.SETRANGE("Line No.",SourceRefNo);`

---

### Codeunit 7302.GetItem

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.RegisterWhseJnlLine → Codeunit 7302.GetBaseUOM → Codeunit 7302.GetItem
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

### Codeunit 7302.InsertErrorLog

- Depth: 5
- Call path: Codeunit 50053.CheckProcessedBeforeRegWhsePick → Codeunit 7306.setFromHH → Codeunit 7306.Code → Codeunit 7302.CheckBalanceQtyToHandle → Codeunit 7302.HandleError → Codeunit 7302.InsertErrorLog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:986` — `TempErrorLog.INSERT;`

---

### Codeunit 7307.CalcBreakBulkQtyToPlace

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Codeunit 7307.CheckBinContent → Codeunit 7307.CalcBreakBulkQtyToPlace
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 14 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:793-796` — `WITH TempBinContentBuffer DO BEGIN
        BreakBulkWhseActivLine.SETCURRENTKEY(
          "Item No.","Bin Code","Location Code","Action Type","Variant Code",
          "Unit of Measure Code","Breakbulk No.","Activity Type","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:797` — `BreakBulkWhseActivLine.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:798` — `BreakBulkWhseActivLine.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:799` — `BreakBulkWhseActivLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:800` — `BreakBulkWhseActivLine.SETRANGE("Action Type",BreakBulkWhseActivLine."Action Type"::Place);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:801` — `BreakBulkWhseActivLine.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:802` — `BreakBulkWhseActivLine.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:803` — `BreakBulkWhseActivLine.SETFILTER("Breakbulk No.",'<>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:804` — `BreakBulkWhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:805` — `BreakBulkWhseActivLine.SETRANGE("Lot No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:806` — `BreakBulkWhseActivLine.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:807` — `BreakBulkWhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:813` — `EXIT(QtyBase);`

---

### Codeunit 7307.CalcQtyPickedNotShipped

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine → Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7307.CalcQtyPickedNotShipped
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 11 |
| Table 5773 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1462-1463` — `WITH WhseActivLine DO BEGIN
        ReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1464` — `ReservEntry.SETCURRENTKEY("Item No.","Variant Code","Location Code","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1465` — `ReservEntry.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1466` — `ReservEntry.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1467` — `ReservEntry.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1468` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Surplus);`
- **record_filter** — IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1471` — `ReservEntry.SETRANGE("Serial No.","Serial No.")`
- **record_filter** — IF (SNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1473` — `ReservEntry.SETFILTER("Serial No.",'%1|%2',"Serial No.",'');`
- **record_filter** — IF (LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1476` — `ReservEntry.SETRANGE("Lot No.","Lot No.")`
- **record_filter** — IF (LNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1478` — `ReservEntry.SETFILTER("Lot No.",'%1|%2',"Lot No.",'');`
- **record_filter** — IF (SNRequired OR LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1493` — `RegWhseActivLine.SETRANGE("Activity Type","Activity Type");`
- **record_filter** — IF (SNRequired OR LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1494` — `RegWhseActivLine.SETRANGE("No.","No.");`
- **record_filter** — IF (SNRequired OR LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1495` — `RegWhseActivLine.SETRANGE("Line No.","Line No.");`
- **record_filter** — IF (SNRequired OR LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1496` — `RegWhseActivLine.SETRANGE("Lot No.","Lot No.");`
- **record_filter** — IF (SNRequired OR LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1497` — `RegWhseActivLine.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — IF (SNRequired OR LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1498` — `RegWhseActivLine.SETRANGE("Bin Code","Bin Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1508` — `EXIT(QtyBasePicked);`

---

### Codeunit 7307.GetItem

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Codeunit 7307.CheckBinContent → Codeunit 7307.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ItemNo <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1514` — `Item.GET(ItemNo);`

---

### Codeunit 7307.GetNextTempEntryNo

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.RegisterWhseItemTrkgLine → Codeunit 7307.GetNextTempEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1692` — `TempTrackingSpecification.RESET;`
- **exit** — IF (TempTrackingSpecification.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1694` — `EXIT(TempTrackingSpecification."Entry No." + 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1696` — `EXIT(1);`

---

### Codeunit 7307.InitTempTrackingSpecification

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.RegisterWhseItemTrkgLine → Codeunit 7307.InitTempTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — IF (NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1059` — `TempTrackingSpecification.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1060` — `TempTrackingSpecification.SETRANGE("Serial No.",WhseActivLine2."Serial No.");`
- **record_filter** — IF (NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1061` — `TempTrackingSpecification.SETRANGE("Lot No.",WhseActivLine2."Lot No.");`
- **record_write** — IF (NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)) THEN → IF (TempTrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1064` — `TempTrackingSpecification.MODIFY;`

---

### Codeunit 7307.InsertRegWhseItemTrkgLine

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.RegisterWhseItemTrkgLine → Codeunit 7307.InsertRegWhseItemTrkgLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | INSERT | 1 |
| Table 6550 | READ | 1 |
| Table 6550 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1197` — `WhseItemTrkgLine2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1222` — `WhseItemTrkgLine2.INSERT;`

---

### Codeunit 7307.SetPointerFilter

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine → Codeunit 7307.CalcQtyAvailToInsertBase → Codeunit 7307.SetPointerFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1310-1312` — `WhseItemTrkgLine.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype","Source Batch Name",
        "Source Prod. Order Line","Source Ref. No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1314` — `WhseItemTrkgLine.SETRANGE("Source Type",WhseItemTrkgLine2."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1315` — `WhseItemTrkgLine.SETRANGE("Source Subtype",WhseItemTrkgLine2."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1316` — `WhseItemTrkgLine.SETRANGE("Source ID",WhseItemTrkgLine2."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1317` — `WhseItemTrkgLine.SETRANGE("Source Batch Name",WhseItemTrkgLine2."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1318` — `WhseItemTrkgLine.SETRANGE("Source Prod. Order Line",WhseItemTrkgLine2."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1319` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.",WhseItemTrkgLine2."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1320` — `WhseItemTrkgLine.SETRANGE("Location Code",WhseItemTrkgLine2."Location Code");`

---

### Codeunit 7307.SourceLineQtyBase

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine → Codeunit 7307.CalcQtyAvailToInsertBase → Codeunit 7307.SourceLineQtyBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 2 |
| Table 5767 | READ | 8 |
| Table 7319 | READ | 1 |
| Table 7321 | READ | 1 |
| Table 7326 | READ | 1 |
| Table 7332 | READ | 1 |
| Table 7334 | READ | 1 |
| Table 901 | READ | 2 |

**Source-level effects by branch**

- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::Receipt → IF (WhsePostedRcptLine.GET(
               WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1116` — `EXIT(WhsePostedRcptLine."Qty. (Base)");`
- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::Shipment → IF (WhseShipmentLine.GET(
               WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1121` — `EXIT(WhseShipmentLine."Qty. (Base)");`
- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::"Internal Put-away" → IF (WhseIntPutAwayLine.GET(
               WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1126` — `EXIT(WhseIntPutAwayLine."Qty. (Base)");`
- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::"Internal Pick" → IF (WhseIntPickLine.GET(
               WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1131` — `EXIT(WhseIntPickLine."Qty. (Base)");`
- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::Production → IF (ProdOrderComponent.GET(
               WhseActivLine."Source Subtype",WhseActivLine."Source No.",
               WhseActivLine."Source Line No.",WhseActivLine."Source Subline No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1137` — `EXIT(ProdOrderComponent."Expected Qty. (Base)");`
- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::Assembly → IF (AssemblyLine.GET(
               WhseActivLine."Source Subtype",WhseActivLine."Source No.",
               WhseActivLine."Source Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1143` — `EXIT(AssemblyLine."Quantity (Base)");`
- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::"Movement Worksheet" → IF (WhseMovementWksh.GET(
               WhseActivLine."Whse. Document No.",WhseActivLine."Source No.",
               WhseActivLine."Location Code",WhseActivLine."Source Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1149` — `EXIT(WhseMovementWksh."Qty. (Base)");`
- **exit** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::"Prod. Consumption" → IF (ProdOrderComponent.GET(
                 WhseActivLine."Source Subtype",WhseActivLine."Source No.",
                 WhseActivLine."Source Line No.",WhseActivLine."Source Subline No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1159` — `EXIT(ProdOrderComponent."Expected Qty. (Base)");`
- **exit** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::"Assembly Consumption" → IF (AssemblyLine.GET(
                 WhseActivLine."Source Subtype",WhseActivLine."Source No.",
                 WhseActivLine."Source Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1165` — `EXIT(AssemblyLine."Quantity (Base)");`
- **record_filter** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1168` — `WhseActivLine2.SETCURRENTKEY("No.","Line No.","Activity Type");`
- **record_filter** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1169` — `WhseActivLine2.SETRANGE("Activity Type",WhseActivLine."Activity Type");`
- **record_filter** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1170` — `WhseActivLine2.SETRANGE("No.",WhseActivLine."No.");`
- **record_filter** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1171` — `WhseActivLine2.SETFILTER("Action Type",'<%1',WhseActivLine2."Action Type"::Place);`
- **record_filter** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1172` — `WhseActivLine2.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_filter** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1173` — `WhseActivLine2.SETRANGE("Breakbulk No.",0);`
- **exit** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7307.txt:1178` — `EXIT(QtyBase);`

---

### Codeunit 7312.CalcQtyOnOutboundBins

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine → Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7312.CalcQtyOnOutboundBins
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.GetBinTypeFilter

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine → Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7312.GetBinTypeFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2286` — `EXIT(Filter);`

---

### Codeunit 7314.CalcLineReservedQtyOnInvt

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine → Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7314.CalcLineReservedQtyOnInvt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 20 |
| Table 32 | REF | 1 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:25-27` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:28` — `ReservEntry.SETRANGE("Source ID",SourceNo);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:30` — `ReservEntry.SETRANGE("Source Ref. No.",SourceSubLineNo);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:31` — `ReservEntry.SETRANGE("Source Prod. Order Line",SourceLineNo);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:33` — `ReservEntry.SETRANGE("Source Ref. No.",SourceLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:34` — `ReservEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:35` — `ReservEntry.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:36` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- **record_filter** — IF (ReservEntry."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:38` — `ReservEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — IF (ReservEntry."Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:40` — `ReservEntry.SETRANGE("Lot No.",LotNo);`
- **record_filter** — IF (ReservEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:42-43` — `REPEAT
          ReservEntry2.SETRANGE("Entry No.",ReservEntry."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:44` — `ReservEntry2.SETRANGE(Positive,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:45` — `ReservEntry2.SETRANGE("Source Type",DATABASE::"Item Ledger Entry");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:46-47` — `ReservEntry2.SETRANGE(
            "Reservation Status",ReservEntry2."Reservation Status"::Reservation);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:49` — `ReservEntry2.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:51` — `ReservEntry2.SETRANGE("Lot No.",LotNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:64` — `EXIT(ReservQtyonInvt);`

---

### Codeunit 7314.CalcQtyOnDedicatedBins

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine → Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7314.CalcQtyOnDedicatedBins
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7312 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:291-292` — `WhseEntry.SETCURRENTKEY("Item No.","Bin Code","Location Code","Variant Code",
        "Unit of Measure Code","Lot No.","Serial No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:293` — `WhseEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:294` — `WhseEntry.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:295` — `WhseEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:296` — `WhseEntry.SETRANGE(Dedicated,TRUE);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:298` — `WhseEntry.SETRANGE("Lot No.",LotNo);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:300` — `WhseEntry.SETRANGE("Serial No.",SerialNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:301` — `WhseEntry.CALCSUMS(WhseEntry."Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:302` — `EXIT(WhseEntry."Qty. (Base)");`

---

### Codeunit 7314.CalcReservQtyOnPicksShips

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckWhseItemTrkgLine → Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7314.CalcReservQtyOnPicksShips
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:75-76` — `ReservEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:77` — `ReservEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:78` — `ReservEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:79` — `ReservEntry.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:80` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:81` — `ReservEntry.SETRANGE(Positive,FALSE);`
- **record_write** — IF (ReservEntry.FINDSET) THEN → IF (TempReservEntryBuffer.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:87` — `TempReservEntryBuffer.MODIFY`
- **record_write** — IF (ReservEntry.FINDSET) THEN → IF (TempReservEntryBuffer.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:89` — `TempReservEntryBuffer.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:101` — `EXIT(ResPickShipQty);`

---

### Codeunit 825.CalcAmountToAuthorize

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcAmountToAuthorize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 826 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (AmountBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:545` — `DOPaymentSetup.GET;`
- **record_lookup** — IF (AmountBase <> 0) THEN → IF (DOPaymentSetup."Charge Value" <> 0) THEN → IF (CurrencyCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:551` — `Currency.GET(CurrencyCode);`
- **record_validation** — IF (AmountBase <> 0) THEN → IF (DOPaymentSetup."Charge Value" <> 0) THEN → IF (CurrencyCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:552` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — IF (AmountBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:571` — `EXIT(ChargeAmount);`

---

### Codeunit 825.CalcSalesDocAmount

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:615` — `Currency.GET(SalesHeader."Currency Code");`
- **record_validation** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:616` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:629` — `EXIT(TotalAmt);`

---

### Codeunit 825.CheckAssociatedDoc

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CheckAssociatedDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 5 |
| Table 36 | READ | 2 |
| Table 37 | READ | 14 |

**Source-level effects by branch**

- **exit** — IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:690` — `EXIT;`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:695` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:696` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:697` — `SalesLine.SETFILTER("Shipment No.",'<>%1','');`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:698` — `SalesLine.SETFILTER(Type,'<>%1',SalesLine.Type::" ");`
- **record_lookup** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice → IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:700-701` — `REPEAT
                SalesShptLine.GET(SalesLine."Shipment No.",SalesLine."Shipment Line No.");`
- **error** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice → IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) THEN → IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(
                       SalesHeader."Document Type",SalesHeader."No.",
                       DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:707-711` — `ERROR(
                      Text008,
                      DOPaymentTransLogEntry."Transaction Type",
                      SalesHeader."Document Type",
                      SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:724` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:725` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:726` — `SalesLine.SETFILTER(Type,'<>%1',SalesLine.Type::" ");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order → IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:728-729` — `REPEAT
                SalesShptLine.SETRANGE("Order No.",SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:730` — `SalesShptLine.SETRANGE("Order Line No.",SalesLine."Line No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order → IF (SalesShptLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:732-733` — `REPEAT
                    SalesLine2.SETRANGE("Document Type",SalesLine2."Document Type"::Invoice);`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:734` — `SalesLine2.SETRANGE("Shipment No.",SalesShptLine."Document No.");`
- **error** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order → IF (SalesLine2.FINDFIRST) THEN → IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) THEN → IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(
                             SalesHeader."Document Type",
                             SalesHeader."No.",
                             DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:742-746` — `ERROR(
                            Text008,
                            DOPaymentTransLogEntry."Transaction Type",
                            SalesHeader."Document Type",
                            SalesHeader."No.");`

---

### Codeunit 825.CheckSalesDoc

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CheckSalesDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 270 | READ | 1 |
| Table 289 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:405` — `SalesHeader.TESTFIELD("Payment Method Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:406` — `PaymentMethod.GET(SalesHeader."Payment Method Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:407` — `PaymentMethod.TESTFIELD("Payment Processor",PaymentMethod."Payment Processor"::"Dynamics Online");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:408` — `PaymentMethod.TESTFIELD("Bal. Account Type",PaymentMethod."Bal. Account Type"::"Bank Account");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:409` — `PaymentMethod.TESTFIELD("Bal. Account No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:410` — `BankAccount.GET(PaymentMethod."Bal. Account No.");`
- **error** — IF (BankAccount."Currency Code" <> SalesHeader."Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:412-419` — `ERROR(
          Text004,
          SalesHeader.FIELDCAPTION("Currency Code"),
          SalesHeader."Document Type",
          SalesHeader."No.",
          BankAccount.TABLECAPTION,
          BankAccount."No.",
          PaymentMethod.TABLECAPTION);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:421` — `SalesHeader.TESTFIELD("Credit Card No.");`

---

### Codeunit 825.FindCurrencyCode

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.FindCurrencyCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:848` — `GLSetup.GET;`
- **record_validation** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:849` — `GLSetup.TESTFIELD("LCY Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:852` — `EXIT(CurrencyCode);`

---

### Codeunit 825.FinishTransaction

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.FinishTransaction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:832` — `COMMIT;`
- **error** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) THEN → IF (DOPaymentTransLogEntry.Amount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:835-839` — `ERROR(
            Text002,
            DOPaymentTransLogEntry."Transaction Type",
            DOPaymentTransLogEntry.Amount,
            DOPaymentTransLogEntry."Transaction Description");`
- **error** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:841` — `ERROR(Text003,DOPaymentTransLogEntry."Transaction Type",DOPaymentTransLogEntry."Transaction Description");`

---

### Codeunit 825.InitTransaction

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.InitTransaction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 825 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (PaymentSetupLoaded) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:817` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:819` — `DOPaymentConnectionSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:820` — `DOPaymentConnectionSetup.TESTFIELD(Active);`
- **message** — IF (NOT TestMessageShown AND DOPaymentConnectionSetup."Run in Test Mode") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:823` — `MESSAGE(Text007);`

---

### Codeunit 825.VoidSalesDoc

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.VoidSalesDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 829 | MODIFY | 2 |
| Table 829 | READ | 1 |
| Table 829 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (VoidDOPaymentTransLogEntry.GET(TransEntryNo)) THEN → IF (VoidDOPaymentTransLogEntry."Transaction Result" = VoidDOPaymentTransLogEntry."Transaction Result"::Success) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:451` — `DOPaymentTransLogEntry.MODIFY;`
- **record_write** — IF (VoidDOPaymentTransLogEntry.GET(TransEntryNo)) THEN → IF (VoidDOPaymentTransLogEntry."Transaction Result" = VoidDOPaymentTransLogEntry."Transaction Result"::Success) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit825.txt:454` — `DOPaymentTransLogEntry.MODIFY;`

---

### Codeunit 826.AuthorizePayment

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.AuthorizePayment
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit826.txt:35-42` — `EXIT(
        CreatePayment(
          ParentDOPaymentTransLogEntry,
          CreditCardNo,
          PaymentInfo,
          SourceType,
          SourceNo,
          ParentDOPaymentTransLogEntry."Transaction Type"::Authorization));`

---

### Codeunit 826.CreateBasicPaymentInfo

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.CreateBasicPaymentInfo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 829.FindPostingNotFinishedEntry

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 829.FindPostingNotFinishedEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit829.txt:104` — `EXIT(FINDFIRST);`

---

### Codeunit 829.FindValidAuthorizationEntry

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 829.FindValidAuthorizationEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit829.txt:90` — `EXIT(FINDFIRST);`

---

### Codeunit 905.CompletelyPicked

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseDocHeader → Table 900.CompletelyPicked → Codeunit 905.CompletelyPicked
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (AssemblyLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:634-636` — `REPEAT
          IF NOT AssemblyLine.CompletelyPicked THEN
            EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:638` — `EXIT(TRUE);`

---

### Page 6510.CalculateSums

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.RegisterItemTrackingLines → Page 6510.CalculateSums
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6510.CheckLine

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.RegisterItemTrackingLines → Page 6510.CheckLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) THEN → IF (SourceQuantityArray[1] < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1113` — `ERROR(Text002,Text003)`
- **error** — IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) THEN → IF (SourceQuantityArray[1] < 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1115` — `ERROR(Text002,Text004);`

---

### Page 6510.NextEntryNo

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.RegisterItemTrackingLines → Page 6510.NextEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1226` — `EXIT(LastEntryNo);`

---

### Page 6510.SetSource

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.RegisterItemTrackingLines → Page 6510.SetSource
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 24

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 9 |
| Table 337 | READ | 11 |
| Table 5406 | REF | 1 |
| Table 5741 | REF | 3 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:775` — `TempTrackingSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:776` — `TempItemTrackLineInsert.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:777` — `TempItemTrackLineModify.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:778` — `TempItemTrackLineDelete.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:780` — `TempReservEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:833-835` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:837` — `ReservEntry.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:838` — `ReservEntry.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:839` — `ReservEntry.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:840` — `ReservEntry.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:841` — `ReservEntry.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:842` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:849` — `ReservEntry.SETRANGE("Source Subtype",0);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:851` — `ReservEntry.SETRANGE("Source Subtype",1);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:852` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Ref. No.");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:853` — `ReservEntry.SETRANGE("Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:862-864` — `TrackingSpecification.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:866` — `TrackingSpecification.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:867` — `TrackingSpecification.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:868` — `TrackingSpecification.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:869` — `TrackingSpecification.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:870` — `TrackingSpecification.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:871` — `TrackingSpecification.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:876` — `TempTrackingSpecification.INSERT;`

---

### Page 6510.SynchronizeLinkedSources

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.RegisterItemTrackingLines → Page 6510.SynchronizeLinkedSources
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (CurrentSourceRowID = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2084` — `EXIT(FALSE);`
- **exit** — IF (SecondSourceRowID = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2086` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2089` — `EXIT(TRUE);`

---

### Page 6510.UpdateUndefinedQty

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.RegisterItemTrackingLines → Page 6510.UpdateUndefinedQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ProdOrderLineHandling) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1137` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1138` — `EXIT(ABS(SourceQuantityArray[1]) >= ABS(TotalItemTrackingLine."Quantity (Base)"));`

---

### Page 6510.WriteToDatabase

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.RegisterItemTrackingLines → Page 6510.WriteToDatabase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Source-level effects by branch**

- **record_lookup** — IF (CurrentFormIsOpen) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1253` — `NoOfLines := TempItemTrackLineInsert.COUNT + TempItemTrackLineModify.COUNT + TempItemTrackLineDelete.COUNT;`
- **record_write** — IF (CurrentFormIsOpen) THEN → IF (TempItemTrackLineDelete.FIND('-')) THEN → IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1261` — `TempItemTrackLineModify.DELETE;`
- **record_write** — IF (CurrentFormIsOpen) THEN → IF (TempItemTrackLineDelete.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1263` — `TempItemTrackLineDelete.DELETEALL;`
- **record_lookup** — IF (CurrentFormIsOpen) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1266-1271` — `FOR ModifyLoop := 1 TO 2 DO BEGIN
          IF TempItemTrackLineModify.FIND('-') THEN
            REPEAT
              IF xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.") THEN BEGIN
                // Process decreases before increases
                Decrease := (xTempItemTrackingLine."Quantity (Base)" > TempItemTrackLineModify."Quantity (Base)");`
- **record_write** — IF (CurrentFormIsOpen) THEN → IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1292` — `TempItemTrackLineModify.DELETE;`
- **record_write** — IF (CurrentFormIsOpen) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1296` — `TempItemTrackLineModify.DELETE;`
- **error** — IF (TempItemTrackLineInsert.FIND('-')) THEN → IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity (Base)")) THEN → IF (NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1312` — `ERROR(Text005);`
- **record_write** — IF (TempItemTrackLineInsert.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1319` — `TempItemTrackLineInsert.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1336` — `xTempItemTrackingLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1338` — `xTempItemTrackingLine.SETCURRENTKEY("Entry No.");`
- **record_write** — IF (FIND('-')) THEN → IF (RegisterChange(xTempItemTrackingLine,Rec,ChangeType::Modify,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1348` — `xTempItemTrackingLine.MODIFY;`
- **record_write** — IF (FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1354` — `xTempItemTrackingLine.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1364` — `xTempItemTrackingLine.INSERT;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1366` — `ERROR(Text005);`
- **commit** — IF (NOT BlockCommit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1376` — `COMMIT;`

---

### Table 18.CustBlockedErrorMessage

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Table 18.CheckBlockedCustOnDocs → Table 18.CustBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table18.txt:1489` — `ERROR(Text006,Action,Cust2."No.",Cust2.Blocked);`

---

### Table 7302.CheckDecreaseBinContent

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Codeunit 7307.CheckBinContent → Table 7302.CheckDecreaseBinContent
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

### Table 7319.GetLineStatus

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.UpdatePostedWhseRcptLine → Table 7319.GetLineStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7319.txt:182` — `EXIT(Status);`

---

### Table 7321.CalcStatusShptLine

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.UpdateWhseShptLine → Table 7321.CalcStatusShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7321.txt:519` — `EXIT(Status::"Completely Shipped");`
- **exit** — IF ("Qty. Shipped" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7321.txt:521` — `EXIT(Status::"Partially Shipped");`
- **exit** — IF ((Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7321.txt:523` — `EXIT(Status::"Completely Picked");`
- **exit** — IF ("Qty. Picked" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7321.txt:525` — `EXIT(Status::"Partially Picked");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7321.txt:526` — `EXIT(Status::" ");`

---

### Table 7332.CalcStatusPutAwayLine

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.UpdateWhseIntPutAwayLine → Table 7332.CalcStatusPutAwayLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF ((Quantity <> 0) AND (Quantity = "Qty. Put Away")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7332.txt:341` — `EXIT(Status::"Completely Put Away");`
- **exit** — IF ("Qty. Put Away" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7332.txt:343` — `EXIT(Status::"Partially Put Away");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7332.txt:344` — `EXIT(Status::" ");`

---

### Table 7334.CalcStatusPickLine

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.UpdateWhseSourceDocLine → Codeunit 7307.UpdateWhseIntPickLine → Table 7334.CalcStatusPickLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF ((Quantity <> 0) AND (Quantity = "Qty. Picked")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7334.txt:331` — `EXIT(Status::"Completely Picked");`
- **exit** — IF ("Qty. Picked" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7334.txt:333` — `EXIT(Status::"Partially Picked");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7334.txt:334` — `EXIT(Status::" ");`

---

### Table 7354.CheckIncreaseBin

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Codeunit 7307.CheckBin → Table 7354.CheckIncreaseBin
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

- Depth: 5
- Call path: Codeunit 50053.FinishRegisteredWhsePick → Codeunit 7307.PickFinishedFromRegisteredPick → Codeunit 7307.Code → Codeunit 7307.CheckLines → Codeunit 7307.CheckBinContent → Table 7354.CheckWhseClass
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

### Codeunit 50053.CallApi

CASE condition: restMethod
- Source: Codeunit50053.txt:765
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.CheckItemTrackPenerimaanBrg

IF condition: PenerimaanBrgLine.FINDFIRST
- Source: Codeunit50053.txt:480
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PenerimaanBrgLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemRec.FIND('-')
- Source: Codeunit50053.txt:484
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PenerimaanBrgLine.FINDFIRST) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemRec."Item Tracking Code" <> ''
- Source: Codeunit50053.txt:486
- Table field references:
  - ItemRec -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PenerimaanBrgLine.FINDFIRST) = True -> IF (ItemRec.FIND('-')) = True
    - Unresolved incoming values: ItemRec."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.CheckProcessedBeforeRegWhsePick

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: Codeunit50053.txt:254
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.CheckProcessedBeforeRegWhsePut

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: Codeunit50053.txt:185
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.CommentLinePenerimaanBarang

IF condition: lRec_CommentLine.FINDLAST
- Source: Codeunit50053.txt:113
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_CommentLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.CreateItemIdentifier

IF condition: ID_CODE = ''
- Source: Codeunit50053.txt:373
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ID_CODE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ITEM_CODE = ''
- Source: Codeunit50053.txt:376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ID_CODE = '') = True
    - Unresolved incoming values: ITEM_CODE
  - Incoming path 2: IF (ID_CODE = '') = False
    - Unresolved incoming values: ITEM_CODE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UOM = ''
- Source: Codeunit50053.txt:379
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
- Source: Codeunit50053.txt:382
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
- Source: Codeunit50053.txt:396
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ID_CODE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT lRec_ItemID.GET(ID_CODE)
- Source: Codeunit50053.txt:399
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ID_CODE = '') = True
    - Unresolved incoming values: ID_CODE
  - Incoming path 2: IF (ID_CODE = '') = False
    - Unresolved incoming values: ID_CODE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.FinishRegisteredWhsePick

IF condition: lRec_RegisteredPick.FINDFIRST
- Source: Codeunit50053.txt:285
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_RegisteredPick.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_RegisteredPick.Finished
- Source: Codeunit50053.txt:286
- Table field references:
  - lRec_RegisteredPick -> Table 5772 (Registered Whse. Activity Hdr.).Finished [Field 50066, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_RegisteredPick.FINDFIRST) = True
    - Unresolved incoming values: lRec_RegisteredPick.Finished
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.GetDfltWHLocation

IF condition: Rec_WHEmployee.FINDFIRST
- Source: Codeunit50053.txt:577
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_WHEmployee.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.GetItemByReffcode

IF condition: ItemRec.GET(SearchCode)
- Source: Codeunit50053.txt:833
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SearchCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemIdentifierRec.FINDFIRST
- Source: Codeunit50053.txt:842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemRec.GET(SearchCode)) = True
    - Unresolved incoming values: ItemIdentifierRec.FINDFIRST
  - Incoming path 2: IF (ItemRec.GET(SearchCode)) = False
    - Unresolved incoming values: ItemIdentifierRec.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemRec.GET(ItemIdentifierRec."Item No.")
- Source: Codeunit50053.txt:844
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
- Source: Codeunit50053.txt:529
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_NoSeriesRel.FINDFIRST
- Source: Codeunit50053.txt:536
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE par_Type IN (1)
    - Unresolved incoming values: lRec_NoSeriesRel.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_NoSeries.GET(lRec_WhseSetup."Penerimaan Barang Nos.")
- Source: Codeunit50053.txt:540
- Table field references:
  - lRec_WhseSetup -> Table 5769 (Warehouse Setup).Penerimaan Barang Nos. [Field 50000, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE par_Type IN (1) -> IF (lRec_NoSeriesRel.FINDFIRST) = False
    - Unresolved incoming values: lRec_WhseSetup."Penerimaan Barang Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_NoSeriesRel.FINDFIRST
- Source: Codeunit50053.txt:552
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE par_Type IN (2)
    - Unresolved incoming values: lRec_NoSeriesRel.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_NoSeries.GET(lRec_WhseSetup."Packing List Nos.")
- Source: Codeunit50053.txt:556
- Table field references:
  - lRec_WhseSetup -> Table 5769 (Warehouse Setup).Packing List Nos. [Field 50001, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE par_Type IN (2) -> IF (lRec_NoSeriesRel.FINDFIRST) = False
    - Unresolved incoming values: lRec_WhseSetup."Packing List Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.GetRegisteredPickNo

IF condition: lRec_RegisteredPick.FINDFIRST
- Source: Codeunit50053.txt:270
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_RegisteredPick.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.GetReportID

IF condition: lRec_UserHH.FINDFIRST
- Source: Codeunit50053.txt:591
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_UserHH.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: par_Type
- Source: Codeunit50053.txt:592
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.GetUserRole

IF condition: lRec_WhseEmp.FINDFIRST
- Source: Codeunit50053.txt:412
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseEmp.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.InboundLOTReq

IF condition: lRec_Item."Item Tracking Code" = ''
- Source: Codeunit50053.txt:426
- Table field references:
  - lRec_Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.PrintPackingList

IF condition: lRec_PackingList.FIND('-')
- Source: Codeunit50053.txt:339
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterFinishWhsePick

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: Codeunit50053.txt:229
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLine.FINDFIRST
- Source: Codeunit50053.txt:234
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterPackingList

IF condition: lRec_PackingList.FINDFIRST
- Source: Codeunit50053.txt:313
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_PackingList.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterPenerimaanBarang

IF condition: lRec_PBHeader.FIND('-')
- Source: Codeunit50053.txt:38
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")
- Source: Codeunit50053.txt:40
- Table field references:
  - lRec_PBHeader -> Table 50031 (Penerimaan Barang Header).Administrative [Field 47, Boolean]
  - lRec_PBHeader -> Table 50031 (Penerimaan Barang Header).Real Transaction [Field 48, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PBHeader.FIND('-')) = True
    - Unresolved incoming values: lRec_PBHeader.Administrative, lRec_PBHeader."Real Transaction"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FIND('-')
- Source: Codeunit50053.txt:45
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PBHeader.FIND('-')) = True -> IF ((NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")) = True
  - Incoming path 2: IF (lRec_PBHeader.FIND('-')) = True -> IF ((NOT lRec_PBHeader.Administrative) AND (NOT lRec_PBHeader."Real Transaction")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FINDFIRST
- Source: Codeunit50053.txt:52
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
- Source: Codeunit50053.txt:65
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
- Source: Codeunit50053.txt:326
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterPrintPenerimaanBarang

IF condition: lRec_PBHeader.FIND('-')
- Source: Codeunit50053.txt:89
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterWarehouseMovement

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: Codeunit50053.txt:355
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLine.FINDFIRST
- Source: Codeunit50053.txt:360
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterWhsePick

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: Codeunit50053.txt:204
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLine.FINDFIRST
- Source: Codeunit50053.txt:209
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.RegisterWhsePutAway

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: Codeunit50053.txt:161
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLine.FINDFIRST
- Source: Codeunit50053.txt:166
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.SetItemSpecDalamKota

IF condition: lRec_PackingListHeader.GET(par_No)
- Source: Codeunit50053.txt:444
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListHeader."Dalam Kota"
- Source: Codeunit50053.txt:445
- Table field references:
  - lRec_PackingListHeader -> Table 50025 (Packing List Header).Dalam Kota [Field 25, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True
    - Unresolved incoming values: lRec_PackingListHeader."Dalam Kota"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListLine.GET(par_No,par_LineNo)
- Source: Codeunit50053.txt:447
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True
    - Unresolved incoming values: par_No, par_LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_ItemUOM.GET(lRec_PackingListLine."Item No.",lRec_PackingListLine."Unit Of Measure Code")
- Source: Codeunit50053.txt:449
- Table field references:
  - lRec_PackingListLine -> Table 50026 (Packing List Line).Item No. [Field 3, Code20]
  - lRec_PackingListLine -> Table 50026 (Packing List Line).Unit Of Measure Code [Field 7, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_PackingListHeader."Dalam Kota") = True -> IF (lRec_PackingListLine.GET(par_No,par_LineNo)) = True
    - Unresolved incoming values: lRec_PackingListLine."Item No.", lRec_PackingListLine."Unit Of Measure Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.SplitLine

IF condition: lRec_WhseActLine.FINDFIRST
- Source: Codeunit50053.txt:303
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50053.ValidateItemPackingList

IF condition: lRec_PackingListHeader.GET(par_No)
- Source: Codeunit50053.txt:618
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_Item.GET(lVar_ItemNo)
- Source: Codeunit50053.txt:623
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True
    - lVar_ItemNo := par_Code (source line 621)
      - Upstream par_Code has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_ItemIdentifier.GET(par_Code)
- Source: Codeunit50053.txt:627
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False
    - Unresolved incoming values: par_Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListLine.FINDLAST
- Source: Codeunit50053.txt:636
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = True
    - Unresolved incoming values: lRec_PackingListLine.FINDLAST
  - Incoming path 2: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = True
    - Unresolved incoming values: lRec_PackingListLine.FINDLAST
  - Incoming path 3: IF (lRec_PackingListHeader.GET(par_No)) = True -> IF (lRec_Item.GET(lVar_ItemNo)) = False -> IF (lRec_ItemIdentifier.GET(par_Code)) = False
    - Unresolved incoming values: lRec_PackingListLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_LineNo = 0
- Source: Codeunit50053.txt:639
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
- Source: Codeunit50053.txt:649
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
- Source: Codeunit50053.txt:651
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
- Source: Codeunit50053.txt:659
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
- Source: Codeunit50053.txt:663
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
- Source: Codeunit50053.txt:667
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
- Source: Codeunit50053.txt:671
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
- Source: Codeunit50053.txt:673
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
- Source: Codeunit50053.txt:679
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
- Source: Codeunit50053.txt:683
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
- Source: Codeunit50053.txt:691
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
- Source: Codeunit50053.txt:696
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
- Source: Codeunit50053.txt:700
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
- Source: Codeunit50053.txt:702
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
- Source: Codeunit50053.txt:710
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
- Source: Codeunit50053.txt:714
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
- Source: Codeunit50053.txt:718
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
- Source: Codeunit50053.txt:722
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
- Source: Codeunit50053.txt:724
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
- Source: Codeunit50053.txt:729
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
- Source: Codeunit7306.txt:125
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Type [Field 1, Option]
- Option member: Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_WhseActHeader.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away"
- Source: Codeunit7306.txt:127
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Type [Field 1, Option]
- Option member: Type::Put-away - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False
    - Unresolved incoming values: par_WhseActHeader.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lVar_WhseAvtLine.FINDSET
- Source: Codeunit7306.txt:129
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = True
    - Unresolved incoming values: lVar_WhseAvtLine.FINDSET
  - Incoming path 2: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False -> IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") = True
    - Unresolved incoming values: lVar_WhseAvtLine.FINDSET
  - Incoming path 3: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False -> IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") = False
    - Unresolved incoming values: lVar_WhseAvtLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gVar_FromHH AND (lVar_WhseAvtLine."Confirmed Item No." = '')
- Source: Codeunit7306.txt:135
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
- Source: Codeunit7307.txt:1769
- Table field references:
  - par_RegisteredPick -> Table 5772 (Registered Whse. Activity Hdr.).Finished [Field 50066, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_RegisteredPick.Finished
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_RegisteredPick."Assigned User ID" = ''
- Source: Codeunit7307.txt:1774
- Table field references:
  - par_RegisteredPick -> Table 5772 (Registered Whse. Activity Hdr.).Assigned User ID [Field 4, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT par_RegisteredPick.Finished) = True
    - Unresolved incoming values: par_RegisteredPick."Assigned User ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_RegWhseActLine.FIND('-')
- Source: Codeunit7307.txt:1789
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = True
  - Incoming path 2: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseShipmHeader.FIND('-')
- Source: Codeunit7307.txt:1795
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = True -> IF (lRec_RegWhseActLine.FIND('-')) = True
  - Incoming path 2: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = False -> IF (lRec_RegWhseActLine.FIND('-')) = True
  - Incoming path 3: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = True -> IF (lRec_RegWhseActLine.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 50025.Register

IF condition: tPLL.FINDSET
- Source: Table50025.txt:493
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tPLL.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GUIALLOWED
- Source: Table50025.txt:504
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPLL.FINDSET) = True
    - Unresolved incoming values: GUIALLOWED
  - Incoming path 2: IF (tPLL.FINDSET) = False
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text50000,FALSE,"No.")
- Source: Table50025.txt:505
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True
    - Unresolved incoming values: Text50000
  - Incoming path 2: IF (tPLL.FINDSET) = False -> IF (GUIALLOWED) = True
    - Unresolved incoming values: Text50000
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPLL.FIND('-')
- Source: Table50025.txt:518
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True
  - Incoming path 2: IF (tPLL.FINDSET) = False -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True
  - Incoming path 3: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tPLL.Kubikasi = 0) OR (tPLL."Berat per Karton" = 0)
- Source: Table50025.txt:535
- Table field references:
  - tPLL -> Table 50026 (Packing List Line).Kubikasi [Field 14, Decimal]
  - tPLL -> Table 50026 (Packing List Line).Berat per Karton [Field 16, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True -> IF (tPLL.FIND('-')) = True
    - tPLL.Kubikasi := tPLL.Panjang * tPLL.Lebar * tPLL.Tinggi (source line 528)
      - Upstream tPLL.Panjang has no tracked assignment on this path
      - Depends on tPLL.Lebar assigned tIUoM.Width at line 525
    - tPLL."Berat per Karton" := tIUoM.Weight (source line 531)
      - Upstream tIUoM.Weight has no tracked assignment on this path
  - Incoming path 2: IF (tPLL.FINDSET) = False -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = True -> IF (tPLL.FIND('-')) = True
    - tPLL.Kubikasi := tPLL.Panjang * tPLL.Lebar * tPLL.Tinggi (source line 528)
      - Upstream tPLL.Panjang has no tracked assignment on this path
      - Depends on tPLL.Lebar assigned tIUoM.Width at line 525
    - tPLL."Berat per Karton" := tIUoM.Weight (source line 531)
      - Upstream tIUoM.Weight has no tracked assignment on this path
  - Incoming path 3: IF (tPLL.FINDSET) = True -> IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text50000,FALSE,"No.")) = False -> IF (tPLL.FIND('-')) = True
    - tPLL.Kubikasi := tPLL.Panjang * tPLL.Lebar * tPLL.Tinggi (source line 528)
      - Upstream tPLL.Panjang has no tracked assignment on this path
      - Depends on tPLL.Lebar assigned tIUoM.Width at line 525
    - tPLL."Berat per Karton" := tIUoM.Weight (source line 531)
      - Upstream tIUoM.Weight has no tracked assignment on this path
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPLL2.FINDSET
- Source: Table50025.txt:547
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
- Source: Table50025.txt:559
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
- Source: Table50025.txt:563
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
- Source: Table50025.txt:583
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
- Source: Table50025.txt:588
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
- Source: Table50026.txt:544
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPH.FINDFIRST
- Source: Table50026.txt:549
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No. Karton" = '') = True
    - Unresolved incoming values: tPH.FINDFIRST
  - Incoming path 2: IF ("No. Karton" = '') = False
    - Unresolved incoming values: tPH.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPH."Dalam Kota"
- Source: Table50026.txt:550
- Table field references:
  - tPH -> Table 50025 (Packing List Header).Dalam Kota [Field 25, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No. Karton" = '') = True -> IF (tPH.FINDFIRST) = True
    - Unresolved incoming values: tPH."Dalam Kota"
  - Incoming path 2: IF ("No. Karton" = '') = False -> IF (tPH.FINDFIRST) = True
    - Unresolved incoming values: tPH."Dalam Kota"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FIND('-')
- Source: Table50026.txt:558
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No. Karton" = '') = True -> IF (tPH.FINDFIRST) = True -> IF (tPH."Dalam Kota") = True
  - Incoming path 2: IF ("No. Karton" = '') = False -> IF (tPH.FINDFIRST) = True -> IF (tPH."Dalam Kota") = True
  - Incoming path 3: IF ("No. Karton" = '') = True -> IF (tPH.FINDFIRST) = True -> IF (tPH."Dalam Kota") = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 50026.SumCubage

IF condition: lRec_PackingListHeader.FINDFIRST
- Source: Table50026.txt:698
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_PackingListHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListLine.FINDSET
- Source: Table50026.txt:702
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.FINDFIRST) = True
    - Unresolved incoming values: lRec_PackingListLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT onDelete
- Source: Table50026.txt:710
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_PackingListHeader.FINDFIRST) = True -> IF (lRec_PackingListLine.FINDSET) = True
    - Unresolved incoming values: onDelete
  - Incoming path 2: IF (lRec_PackingListHeader.FINDFIRST) = True -> IF (lRec_PackingListLine.FINDSET) = False
    - Unresolved incoming values: onDelete
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_PackingListHeader."Dalam Kota"
- Source: Table50026.txt:711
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
- Source: Table50031.txt:431
- Table field references:
  - tPBH -> Table 50031 (Penerimaan Barang Header).Source Document [Field 3, Option]
- Option member: Source Document::Sales Return Order - resolved; allowed values: [, Purchase Order, Sales Return Order, Inbound Transfer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tPBH."Source Document"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FIND('-')
- Source: Table50031.txt:451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True
  - Incoming path 2: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")
- Source: Table50031.txt:455
- Table field references:
  - tPL -> Table 50032 (Penerimaan Barang Line).Lot No. [Field 10, Text30]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True
    - Unresolved incoming values: tPL."Lot No."
  - Incoming path 2: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = False -> IF (tPL.FIND('-')) = True
    - Unresolved incoming values: tPL."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tItem.FINDFIRST
- Source: Table50031.txt:459
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True
    - Unresolved incoming values: tItem.FINDFIRST
  - Incoming path 2: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = False -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True
    - Unresolved incoming values: tItem.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tItem."Item Tracking Code" <> ''
- Source: Table50031.txt:461
- Table field references:
  - tItem -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True
    - Unresolved incoming values: tItem."Item Tracking Code"
  - Incoming path 2: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = False -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True
    - Unresolved incoming values: tItem."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Purchase Order"
- Source: Table50031.txt:472
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True
  - Incoming path 2: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = False -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True
  - Incoming path 3: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = False
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FIND('-')
- Source: Table50031.txt:476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True
  - Incoming path 2: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = False -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True
  - Incoming path 3: IF (tPBH."Source Document" = tPBH."Source Document"::"Sales Return Order") = True -> IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = False -> IF ("Source Document" = "Source Document"::"Purchase Order") = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tItem.FIND('-')
- Source: Table50031.txt:482
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True
  - Incoming path 2: IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True
  - Incoming path 3: IF (tPL.FIND('-')) = True -> IF ((tPL."Lot No." = '') AND ("Source Document" = "Source Document"::"Purchase Order")) = True -> IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = False -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tITC.FIND('-')) AND (tITC."Man. Expir. Date Entry Reqd.")
- Source: Table50031.txt:486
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
- Source: Table50031.txt:500
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True -> IF (tItem.FIND('-')) = True -> IF ((tITC.FIND('-')) AND (tITC."Man. Expir. Date Entry Reqd.")) = True
  - Incoming path 2: IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True -> IF (tItem.FIND('-')) = True -> IF ((tITC.FIND('-')) AND (tITC."Man. Expir. Date Entry Reqd.")) = True
  - Incoming path 3: IF (tItem.FINDFIRST) = True -> IF (tItem."Item Tracking Code" <> '') = False -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (tPL.FIND('-')) = True -> IF (tItem.FIND('-')) = True -> IF ((tITC.FIND('-')) AND (tITC."Man. Expir. Date Entry Reqd.")) = True
  - 67 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Table50031.txt:505
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5767.SplitLine

IF condition: WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away"
- Source: Table5767.txt:952
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Put-away - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivLine."Activity Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Breakbulk No." <> 0
- Source: Table5767.txt:953
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Breakbulk No. [Field 7314, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True
    - Unresolved incoming values: WhseActivLine."Breakbulk No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding"
- Source: Table5767.txt:957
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
- Source: Table5767.txt:962
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True -> IF (WhseActivLine."Breakbulk No." <> 0) = True -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True
  - Incoming path 2: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = True -> IF (WhseActivLine."Breakbulk No." <> 0) = False -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True
  - Incoming path 3: IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Put-away") = False -> IF (WhseActivLine."Qty. to Handle" = WhseActivLine."Qty. Outstanding") = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Table5767.txt:984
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
- Source: Table5767.txt:988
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
- Source: Table5767.txt:1006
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

### Codeunit 7302.CalcCubageAndWeight

IF condition: ItemNo <> ''
- Source: Codeunit7302.txt:806
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7306.Code

IF condition: GUIALLOWED
- Source: Codeunit7306.txt:48
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text001,FALSE,"Activity Type")
- Source: Codeunit7306.txt:49
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GUIALLOWED) = True
    - Unresolved incoming values: Text001
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gVar_Finish
- Source: Codeunit7306.txt:52
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) = True
    - Unresolved incoming values: gVar_Finish
  - Incoming path 2: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) = False
    - Unresolved incoming values: gVar_Finish
  - Incoming path 3: IF (GUIALLOWED) = False
    - Unresolved incoming values: gVar_Finish
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: Codeunit7306.txt:59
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
- Source: Codeunit7307.txt:84
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: Codeunit7307.txt:102
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit7307.txt:108
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: Codeunit7307.txt:116
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle"
- Source: Codeunit7307.txt:120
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
- Source: Codeunit7307.txt:126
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
- Source: Codeunit7307.txt:129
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
- Source: Codeunit7307.txt:131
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
- Source: Codeunit7307.txt:142
- Table field references:
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = True
    - LastLine := WhseActivLine.NEXT = 0 (source line 140)
      - Upstream WhseActivLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: OldWhseActivLine."Whse. Document Type", WhseActivLine."Whse. Document Type", OldWhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document No.", OldWhseActivLine."Action Type", WhseActivLine."Action Type"
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = True
    - LastLine := WhseActivLine.NEXT = 0 (source line 140)
      - Upstream WhseActivLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: OldWhseActivLine."Whse. Document Type", WhseActivLine."Whse. Document Type", OldWhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document No.", OldWhseActivLine."Action Type", WhseActivLine."Action Type"
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = True
    - LastLine := WhseActivLine.NEXT = 0 (source line 140)
      - Upstream WhseActivLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: OldWhseActivLine."Whse. Document Type", WhseActivLine."Whse. Document Type", OldWhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document No.", OldWhseActivLine."Action Type", WhseActivLine."Action Type"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take
- Source: Codeunit7307.txt:149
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
- Source: Codeunit7307.txt:155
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
- Source: Codeunit7307.txt:163
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineCount = 1
- Source: Codeunit7307.txt:175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE 
    - LineCount := LineCount + 1 (source line 173)
      - Depends on LineCount assigned LineCount + 1 at line 173
  - Incoming path 2: IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE 
    - LineCount := LineCount + 1 (source line 173)
      - Depends on LineCount assigned LineCount + 1 at line 173
  - Incoming path 3: IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE 
    - LineCount := LineCount + 1 (source line 173)
      - Depends on LineCount assigned LineCount + 1 at line 173
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseActivLine.FIND('-')
- Source: Codeunit7307.txt:182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE 
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE 
  - Incoming path 3: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: Codeunit7307.txt:188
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
- Source: Codeunit7307.txt:191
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
- Source: Table50026.txt:474
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tPL.FIND('-')
- Source: Table50026.txt:482
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (tPH.FIND('-')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tmpKartonNo <> tPL."No. Karton"
- Source: Table50026.txt:500
- Table field references:
  - tPL -> Table 50026 (Packing List Line).No. Karton [Field 17, Text30]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (tPH.FIND('-')) = True -> IF (tPL.FIND('-')) = False
    - Unresolved incoming values: tmpKartonNo, tPL."No. Karton"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT tPH."Dalam Kota")
- Source: Table50026.txt:511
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
- Source: Table50026.txt:525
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
- Source: Table5767.txt:906
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Table5767.txt:909
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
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

### Codeunit 6500.SynchronizeWhseItemTracking

IF condition: TempTrackingSpecification.FINDSET
- Source: Codeunit6500.txt:2062
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegPickNo <> ''
- Source: Codeunit6500.txt:2068
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True
    - Unresolved incoming values: RegPickNo
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False
    - Unresolved incoming values: RegPickNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RegisteredWhseActLine.FINDFIRST
- Source: Codeunit6500.txt:2081
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True
    - Unresolved incoming values: RegisteredWhseActLine.FINDFIRST
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True
    - Unresolved incoming values: RegisteredWhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment
- Source: Codeunit6500.txt:2084
- Table field references:
  - RegisteredWhseActLine -> Table 5773 (Registered Whse. Activity Line).Whse. Document Type [Field 7306, Option]
- Option member: Whse. Document Type::Shipment - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False
    - Unresolved incoming values: RegisteredWhseActLine."Whse. Document Type"
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False
    - Unresolved incoming values: RegisteredWhseActLine."Whse. Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          RegisteredWhseActLine."Whse. Document Line No.")
- Source: Codeunit6500.txt:2085
- Table field references:
  - RegisteredWhseActLine -> Table 5773 (Registered Whse. Activity Line).Whse. Document No. [Field 7307, Code20]
  - RegisteredWhseActLine -> Table 5773 (Registered Whse. Activity Line).Whse. Document Line No. [Field 7308, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True
    - Unresolved incoming values: RegisteredWhseActLine."Whse. Document No.", RegisteredWhseActLine."Whse. Document Line No."
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True
    - Unresolved incoming values: RegisteredWhseActLine."Whse. Document No.", RegisteredWhseActLine."Whse. Document Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)"
- Source: Codeunit6500.txt:2089
- Table field references:
  - WhseShipmentLine.Qty. to Ship (Base) Qty. to Handle (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True
    - Unresolved incoming values: WhseShipmentLine."Qty. to Ship (Base)", TempTrackingSpecification."Qty. to Handle (Base)"
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True
    - Unresolved incoming values: WhseShipmentLine."Qty. to Ship (Base)", TempTrackingSpecification."Qty. to Handle (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET(TRUE)
- Source: Codeunit6500.txt:2107
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True
  - Incoming path 3: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True -> IF (WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)") = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET(TRUE)
- Source: Codeunit6500.txt:2116
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True
  - Incoming path 3: IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True -> IF (WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)") = True -> IF (ReservEntry.FINDSET(TRUE)) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Deletion
- Source: Codeunit6500.txt:2122
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True
    - Unresolved incoming values: Deletion
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True
    - Unresolved incoming values: Deletion
  - Incoming path 3: IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True -> IF (WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)") = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True
    - Unresolved incoming values: Deletion
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ReservEntry."Qty. to Handle (Base)") > ABS(ReservEntry."Quantity (Base)")
- Source: Codeunit6500.txt:2126
- Table field references:
  - ReservEntry.Qty. to Handle (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (NOT Deletion) = True
    - ReservEntry."Qty. to Handle (Base)" := Qty (source line 2123)
      - Upstream Qty has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (NOT Deletion) = True
    - ReservEntry."Qty. to Handle (Base)" := Qty (source line 2123)
      - Upstream Qty has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 3: IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True -> IF (WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)") = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (NOT Deletion) = True
    - ReservEntry."Qty. to Handle (Base)" := Qty (source line 2123)
      - Upstream Qty has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FINDSET
- Source: Codeunit6500.txt:2139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckBalanceQtyToHandle

IF condition: FINDSET
- Source: Codeunit7302.txt:874
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivLine2.GETFILTER("Action Type") = '')
- Source: Codeunit7302.txt:884
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: WhseActivLine2."Action Type"
  - Incoming path 2: IF (FINDSET) = False
    - Unresolved incoming values: WhseActivLine2."Action Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine3.FINDSET
- Source: Codeunit7302.txt:888
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActivLine2.GETFILTER("Action Type") = '')
- Source: Codeunit7302.txt:896
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Action Type::Place - unverified; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: WhseActivLine2."Action Type"
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: WhseActivLine2."Action Type"
  - Incoming path 3: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = False
    - Unresolved incoming values: WhseActivLine2."Action Type"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine3.FINDSET
- Source: Codeunit7302.txt:900
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
  - Incoming path 3: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPick <> QtyToPutAway
- Source: Codeunit7302.txt:908
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: QtyToPick, QtyToPutAway
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: QtyToPick, QtyToPutAway
  - Incoming path 3: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: QtyToPick, QtyToPutAway
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine3.GETFILTER("Serial No.") <> '') OR                    (WhseActivLine3.GETFILTER("Lot No.") <> '')
- Source: Codeunit7302.txt:909
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF (QtyToPick <> QtyToPutAway) = True
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF (QtyToPick <> QtyToPutAway) = True
  - Incoming path 3: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF (QtyToPick <> QtyToPutAway) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetItemUnitOfMeasure

IF condition: (ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)
- Source: Codeunit7302.txt:1045
- Table field references:
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemUnitOfMeasure."Item No.", ItemNo, ItemUnitOfMeasure.Code, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode)
- Source: Codeunit7302.txt:1048
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)) = True
    - Unresolved incoming values: ItemNo, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7306.UpdateQtyToHandlePlace

IF condition: (par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND          (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)
- Source: Codeunit7306.txt:82
- Table field references:
  - par_CurrWhseActLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
  - par_CurrWhseActLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
  - par_CurrWhseActLine -> Table 5767 (Warehouse Activity Line).From Handheld [Field 50056, Boolean]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_CurrWhseActLine."Activity Type", par_CurrWhseActLine."Action Type", par_CurrWhseActLine."From Handheld"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLineTake.FINDSET
- Source: Codeunit7306.txt:94
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND          (par…) = True
    - Unresolved incoming values: lRec_WhseActLineTake.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLinePlace.FINDFIRST
- Source: Codeunit7306.txt:107
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND          (par…) = True -> IF (lRec_WhseActLineTake.FINDSET) = True
    - Unresolved incoming values: lRec_WhseActLinePlace.FINDFIRST
  - Incoming path 2: IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND          (par…) = True -> IF (lRec_WhseActLineTake.FINDSET) = False
    - Unresolved incoming values: lRec_WhseActLinePlace.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLinePlace."Qty. to Handle (Base)" = 0
- Source: Codeunit7306.txt:108
- Table field references:
  - lRec_WhseActLinePlace -> Table 5767 (Warehouse Activity Line).Qty. to Handle (Base) [Field 27, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND          (par…) = True -> IF (lRec_WhseActLineTake.FINDSET) = True -> IF (lRec_WhseActLinePlace.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseActLinePlace."Qty. to Handle (Base)"
  - Incoming path 2: IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND          (par…) = True -> IF (lRec_WhseActLineTake.FINDSET) = False -> IF (lRec_WhseActLinePlace.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseActLinePlace."Qty. to Handle (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CheckLines

IF condition: WhseActivLine.FIND('-')
- Source: Codeunit7307.txt:1620
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActivLine."Destination Type" = WhseActivLine."Destination Type"::Customer)
- Source: Codeunit7307.txt:1626
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Destination Type [Field 39, Option]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Destination Type::Customer - resolved; allowed values: [, Customer, Vendor, Location, Item, Family, Sales Order]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine."Activity Type", WhseActivLine."Destination Type"
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: WhseActivLine."Activity Type", WhseActivLine."Destination Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit7307.txt:1633
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = False -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = False
    - Unresolved incoming values: Location."Bin Mandatory"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Pick") OR                 (WhseActivLine."Activity Type" = WhseActivLine."Acti…
- Source: Codeunit7307.txt:1639
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Activity Type::Invt. Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseActivLine."Activity Type", WhseActivLine."Action Type"
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = False -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseActivLine."Activity Type", WhseActivLine."Action Type"
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = False -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseActivLine."Activity Type", WhseActivLine."Action Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit7307.txt:1649
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True -> IF (Location."Bin Mandatory") = True -> IF (((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActi…) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = False -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True -> IF (Location."Bin Mandatory") = True -> IF (((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActi…) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = False -> IF (Location."Bin Mandatory") = True -> IF (((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActi…) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Registering No." = ''
- Source: Codeunit7307.txt:1654
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True -> IF (Location."Bin Mandatory") = True -> IF (((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActi…) = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = False -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True -> IF (Location."Bin Mandatory") = True -> IF (((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActi…) = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = False -> IF (Location."Bin Mandatory") = True -> IF (((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActi…) = True -> IF (Location."Bin Mandatory") = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CheckWhseItemTrkgLine

IF condition: NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement"))
- Source: Codeunit7307.txt:844
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivLine."Activity Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: Codeunit7307.txt:850
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True
  - Incoming path 2: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)
- Source: Codeunit7307.txt:853
- Table field references:
  - TempWhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Action Type::Place - unverified; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: TempWhseActivLine."Action Type"
  - Incoming path 2: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = False -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: TempWhseActivLine."Action Type"
  - Incoming path 3: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: TempWhseActivLine."Action Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine.FIND('-')
- Source: Codeunit7307.txt:858
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True
  - Incoming path 2: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True
  - Incoming path 3: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = False -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired OR WhseLNRequired
- Source: Codeunit7307.txt:862
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - WhseSNRequired := FALSE (source line 861)
    - WhseLNRequired := FALSE (source line 861)
  - Incoming path 2: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - WhseSNRequired := FALSE (source line 861)
    - WhseLNRequired := FALSE (source line 861)
  - Incoming path 3: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = False -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - WhseSNRequired := FALSE (source line 861)
    - WhseLNRequired := FALSE (source line 861)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLNRequired
- Source: Codeunit7307.txt:868
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True
    - WhseLNRequired := FALSE (source line 861)
  - Incoming path 2: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True
    - WhseLNRequired := FALSE (source line 861)
  - Incoming path 3: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = False -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True
    - WhseLNRequired := FALSE (source line 861)
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine.FIND('-')
- Source: Codeunit7307.txt:882
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseLNRequired) = True
  - Incoming path 2: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseLNRequired) = True
  - Incoming path 3: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = False -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseLNRequired) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToRegisterBase > QtyAvailToRegisterBase
- Source: Codeunit7307.txt:903
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseLNRequired) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - QtyAvailToRegisterBase := CalcQtyAvailToRegisterBase(TempWhseActivLine) (source line 902)
      - Upstream TempWhseActivLine has no tracked assignment on this path
    - Unresolved incoming values: QtyToRegisterBase
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseLNRequired) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - QtyAvailToRegisterBase := CalcQtyAvailToRegisterBase(TempWhseActivLine) (source line 902)
      - Upstream TempWhseActivLine has no tracked assignment on this path
    - Unresolved incoming values: QtyToRegisterBase
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = False -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseLNRequired) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - QtyAvailToRegisterBase := CalcQtyAvailToRegisterBase(TempWhseActivLine) (source line 902)
      - Upstream TempWhseActivLine has no tracked assignment on this path
    - Unresolved incoming values: QtyToRegisterBase
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToInsertBase < 0
- Source: Codeunit7307.txt:905
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QtyAvailToInsertBase
  - Incoming path 2: CASE 
    - Unresolved incoming values: QtyAvailToInsertBase
  - Incoming path 3: CASE 
    - Unresolved incoming values: QtyAvailToInsertBase
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine."Serial No." <> ''
- Source: Codeunit7307.txt:908
- Table field references:
  - TempWhseActivLine -> Table 5767 (Warehouse Activity Line).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyAvailToInsertBase < 0) = True -> CASE 
    - Unresolved incoming values: TempWhseActivLine."Serial No."
  - Incoming path 2: CASE  -> IF (QtyAvailToInsertBase < 0) = True -> CASE 
    - Unresolved incoming values: TempWhseActivLine."Serial No."
  - Incoming path 3: CASE  -> IF (QtyAvailToInsertBase < 0) = True -> CASE 
    - Unresolved incoming values: TempWhseActivLine."Serial No."
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase
- Source: Codeunit7307.txt:909
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyAvailToInsertBase < 0) = True -> CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True
    - Unresolved incoming values: TempWhseActivLine, WhseSNRequired, WhseLNRequired, QtyToRegisterBase
  - Incoming path 2: CASE  -> IF (QtyAvailToInsertBase < 0) = True -> CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True
    - Unresolved incoming values: TempWhseActivLine, WhseSNRequired, WhseLNRequired, QtyToRegisterBase
  - Incoming path 3: CASE  -> IF (QtyAvailToInsertBase < 0) = True -> CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True
    - Unresolved incoming values: TempWhseActivLine, WhseSNRequired, WhseLNRequired, QtyToRegisterBase
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine."Lot No." <> ''
- Source: Codeunit7307.txt:911
- Table field references:
  - TempWhseActivLine -> Table 5767 (Warehouse Activity Line).Lot No. [Field 6501, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyAvailToInsertBase < 0) = True -> CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True -> IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) = True -> CASE  -> CASE 
    - Unresolved incoming values: TempWhseActivLine."Lot No."
  - Incoming path 2: IF (QtyAvailToInsertBase < 0) = True -> CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True -> IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) = True -> CASE  -> CASE 
    - Unresolved incoming values: TempWhseActivLine."Lot No."
  - Incoming path 3: IF (QtyAvailToInsertBase < 0) = True -> CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True -> IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) = True -> CASE  -> CASE 
    - Unresolved incoming values: TempWhseActivLine."Lot No."
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase
- Source: Codeunit7307.txt:912
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True -> IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) = True -> CASE  -> CASE  -> IF (TempWhseActivLine."Lot No." <> '') = True
    - Unresolved incoming values: TempWhseActivLine, WhseSNRequired, WhseLNRequired, QtyToRegisterBase
  - Incoming path 2: CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True -> IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) = True -> CASE  -> CASE  -> IF (TempWhseActivLine."Lot No." <> '') = True
    - Unresolved incoming values: TempWhseActivLine, WhseSNRequired, WhseLNRequired, QtyToRegisterBase
  - Incoming path 3: CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True -> IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) = True -> CASE  -> CASE  -> IF (TempWhseActivLine."Lot No." <> '') = True
    - Unresolved incoming values: TempWhseActivLine, WhseSNRequired, WhseLNRequired, QtyToRegisterBase
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CreateRegActivHeader

IF condition: isFromHH
- Source: Codeunit7307.txt:298
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: isFromHH
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement"
- Source: Codeunit7307.txt:301
- Table field references:
  - WhseActivHeader -> Table 5766 (Warehouse Activity Header).Type [Field 1, Option]
- Option member: Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (isFromHH) = True
    - Unresolved incoming values: WhseActivHeader.Type
  - Incoming path 2: IF (isFromHH) = False
    - Unresolved incoming values: WhseActivHeader.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegisteredWhseActivHeader.Finished
- Source: Codeunit7307.txt:338
- Table field references:
  - RegisteredWhseActivHeader -> Table 5772 (Registered Whse. Activity Hdr.).Finished [Field 50066, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (isFromHH) = True -> IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") = False
    - RegisteredWhseActivHeader.Finished := WhseActivHeader.Finished (source line 337)
      - Upstream WhseActivHeader.Finished has no tracked assignment on this path
  - Incoming path 2: IF (isFromHH) = False -> IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") = False
    - RegisteredWhseActivHeader.Finished := WhseActivHeader.Finished (source line 337)
      - Upstream WhseActivHeader.Finished has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseCommentLine.FIND('-')
- Source: Codeunit7307.txt:357
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (isFromHH) = True -> IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") = True
  - Incoming path 2: IF (isFromHH) = False -> IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") = True
  - Incoming path 3: IF (isFromHH) = True -> IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") = False -> IF (RegisteredWhseActivHeader.Finished) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CreateRegActivLine

IF condition: WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement"
- Source: Codeunit7307.txt:370
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivLine."Activity Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.DeleteBinContent

IF condition: (FromBinContent."Quantity (Base)" = 0) AND                (FromBinContent."Positive Adjmt. Qty. (Base)" = 0) AND                (FromBinContent."Put-away Quantity (Base)" - "Qty. Outstanding (Base)" <= 0)
- Source: Codeunit7307.txt:827
- Table field references:
  - FromBinContent.Quantity (Base) Positive Adjmt. Qty. (Base) Put-away Quantity (Base) Qty. Outstanding (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromBinContent."Quantity (Base)", FromBinContent."Positive Adjmt. Qty. (Base)", FromBinContent."Put-away Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.EnsureAuthorizationOfSourceDoc

IF condition: FINDSET
- Source: Codeunit7307.txt:1527
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.LocationGet

IF condition: LocationCode = ''
- Source: Codeunit7307.txt:670
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Codeunit7307.txt:673
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.PickFinished

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: Codeunit7307.txt:1710
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_fromHH
- Source: Codeunit7307.txt:1716
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True
    - Unresolved incoming values: par_fromHH
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLine.FIND('-')
- Source: Codeunit7307.txt:1744
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True
  - Incoming path 2: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseShipmHeader.FIND('-')
- Source: Codeunit7307.txt:1750
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True -> IF (lRec_WhseActLine.FIND('-')) = True
  - Incoming path 2: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = False -> IF (lRec_WhseActLine.FIND('-')) = True
  - Incoming path 3: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True -> IF (lRec_WhseActLine.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_fromHH
- Source: Codeunit7307.txt:1753
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True -> IF (lRec_WhseActLine.FIND('-')) = True -> IF (lRec_WhseShipmHeader.FIND('-')) = True
    - Unresolved incoming values: par_fromHH
  - Incoming path 2: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = False -> IF (lRec_WhseActLine.FIND('-')) = True -> IF (lRec_WhseShipmHeader.FIND('-')) = True
    - Unresolved incoming values: par_fromHH
  - Incoming path 3: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True -> IF (lRec_WhseActLine.FIND('-')) = False -> IF (lRec_WhseShipmHeader.FIND('-')) = True
    - Unresolved incoming values: par_fromHH
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.RegisterWhseJnlLine

IF condition: "Action Type" = "Action Type"::Take
- Source: Codeunit7307.txt:211
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7307.txt:221
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Action Type" = "Action Type"::Take) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Action Type" = "Action Type"::Take) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Activity Type"
- Source: Codeunit7307.txt:246
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: Codeunit7307.txt:274
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Action Type" = "Action Type"::Take) = True -> IF (Location."Directed Put-away and Pick") = True -> CASE "Activity Type" IN ("Activity Type"::"Put-away")
  - Incoming path 2: IF ("Action Type" = "Action Type"::Take) = True -> IF (Location."Directed Put-away and Pick") = True -> CASE "Activity Type" IN ("Activity Type"::Pick)
  - Incoming path 3: IF ("Action Type" = "Action Type"::Take) = True -> IF (Location."Directed Put-away and Pick") = True -> CASE "Activity Type" IN ("Activity Type"::Movement)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.SetAssigned

IF condition: par_FromHH
- Source: Codeunit7307.txt:1849
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_FromHH
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_WhseActHeader."Assigned User ID" = ''
- Source: Codeunit7307.txt:1852
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Assigned User ID [Field 4, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_FromHH) = True
    - Unresolved incoming values: par_WhseActHeader."Assigned User ID"
  - Incoming path 2: IF (par_FromHH) = False
    - Unresolved incoming values: par_WhseActHeader."Assigned User ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_WhseActHeader."Assignment Date" = 0D
- Source: Codeunit7307.txt:1854
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Assignment Date [Field 5, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_FromHH) = True -> IF (par_WhseActHeader."Assigned User ID" = '') = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Date"
  - Incoming path 2: IF (par_FromHH) = False -> IF (par_WhseActHeader."Assigned User ID" = '') = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Date"
  - Incoming path 3: IF (par_FromHH) = True -> IF (par_WhseActHeader."Assigned User ID" = '') = False
    - Unresolved incoming values: par_WhseActHeader."Assignment Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_WhseActHeader."Assignment Time" = 0T
- Source: Codeunit7307.txt:1856
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Assignment Time [Field 6, Time]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_FromHH) = True -> IF (par_WhseActHeader."Assigned User ID" = '') = True -> IF (par_WhseActHeader."Assignment Date" = 0D) = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Time"
  - Incoming path 2: IF (par_FromHH) = False -> IF (par_WhseActHeader."Assigned User ID" = '') = True -> IF (par_WhseActHeader."Assignment Date" = 0D) = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Time"
  - Incoming path 3: IF (par_FromHH) = True -> IF (par_WhseActHeader."Assigned User ID" = '') = False -> IF (par_WhseActHeader."Assignment Date" = 0D) = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Time"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateWhseDocHeader

IF condition: PostedWhseRcptLine.FINDFIRST
- Source: Codeunit7307.txt:467
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedWhseRcptLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"Completely Put Away"
- Source: Codeunit7307.txt:471
- Table field references:
  - PostedWhseRcptHeader -> Table 7318 (Posted Whse. Receipt Header).Document Status [Field 15, Option]
- Option member: Document Status::Completely Put Away - unverified; allowed values: [, Partially Put Away, Completely Put Away]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptLine.FINDFIRST) = True
    - PostedWhseRcptHeader."Document Status" := PostedWhseRcptHeader.GetHeaderStatus(0) (source line 468)
  - Incoming path 2: IF (PostedWhseRcptLine.FINDFIRST) = False
    - Unresolved incoming values: PostedWhseRcptHeader."Document Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseInternalPickLine.FINDFIRST
- Source: Codeunit7307.txt:486
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True
    - Unresolved incoming values: WhseInternalPickLine.FINDFIRST
  - Incoming path 2: IF (PostedWhseRcptLine.FINDFIRST) = False -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True
    - Unresolved incoming values: WhseInternalPickLine.FINDFIRST
  - Incoming path 3: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = False
    - Unresolved incoming values: WhseInternalPickLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Status"::"Completely Picked"
- Source: Codeunit7307.txt:490
- Table field references:
  - WhseInternalPickHeader -> Table 7333 (Whse. Internal Pick Header).Document Status [Field 34, Option]
- Option member: Document Status::Completely Picked - unverified; allowed values: [, Partially Picked, Completely Picked]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True
    - WhseInternalPickHeader."Document Status" := WhseInternalPickHeader.GetDocumentStatus(0) (source line 487)
  - Incoming path 2: IF (PostedWhseRcptLine.FINDFIRST) = False -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True
    - WhseInternalPickHeader."Document Status" := WhseInternalPickHeader.GetDocumentStatus(0) (source line 487)
  - Incoming path 3: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = False -> IF (WhseInternalPickLine.FINDFIRST) = True
    - WhseInternalPickHeader."Document Status" := WhseInternalPickHeader.GetDocumentStatus(0) (source line 487)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseInternalPutAwayLine.FINDFIRST
- Source: Codeunit7307.txt:506
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True
    - Unresolved incoming values: WhseInternalPutAwayLine.FINDFIRST
  - Incoming path 2: IF (PostedWhseRcptLine.FINDFIRST) = False -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True
    - Unresolved incoming values: WhseInternalPutAwayLine.FINDFIRST
  - Incoming path 3: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = False -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True
    - Unresolved incoming values: WhseInternalPutAwayLine.FINDFIRST
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Document Status"::"Completely Put Away"
- Source: Codeunit7307.txt:510
- Table field references:
  - WhseInternalPutAwayHeader -> Table 7331 (Whse. Internal Put-away Header).Document Status [Field 11, Option]
- Option member: Document Status::Completely Put Away - unverified; allowed values: [, Partially Put Away, Completely Put Away]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True
    - WhseInternalPutAwayHeader."Document Status" := WhseInternalPutAwayHeader.GetDocumentStatus(0) (source line 507)
  - Incoming path 2: IF (PostedWhseRcptLine.FINDFIRST) = False -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True
    - WhseInternalPutAwayHeader."Document Status" := WhseInternalPutAwayHeader.GetDocumentStatus(0) (source line 507)
  - Incoming path 3: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = False -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True
    - WhseInternalPutAwayHeader."Document Status" := WhseInternalPutAwayHeader.GetDocumentStatus(0) (source line 507)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrder."Completely Picked"
- Source: Codeunit7307.txt:525
- Table field references:
  - ProdOrder -> Table 5405 (Production Order).Completely Picked [Field 7300, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True -> IF (WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Documen…) = True
    - Unresolved incoming values: ProdOrder."Completely Picked"
  - Incoming path 2: IF (PostedWhseRcptLine.FINDFIRST) = False -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True -> IF (WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Documen…) = True
    - Unresolved incoming values: ProdOrder."Completely Picked"
  - Incoming path 3: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = False -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True -> IF (WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Documen…) = True
    - Unresolved incoming values: ProdOrder."Completely Picked"
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssemblyHeader.CompletelyPicked
- Source: Codeunit7307.txt:536
- Table field references:
  - AssemblyHeader.CompletelyPicked: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True -> IF (WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Documen…) = True -> IF (ProdOrder."Completely Picked") = True
    - Unresolved incoming values: AssemblyHeader.CompletelyPicked
  - Incoming path 2: IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True -> IF (WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Documen…) = True -> IF (ProdOrder."Completely Picked") = True
    - Unresolved incoming values: AssemblyHeader.CompletelyPicked
  - Incoming path 3: IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = False -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True -> IF (WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Documen…) = True -> IF (ProdOrder."Completely Picked") = True
    - Unresolved incoming values: AssemblyHeader.CompletelyPicked
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateWhseSourceDocLine

IF condition: ("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order"
- Source: Codeunit7307.txt:394
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseDocType2
- Source: Codeunit7307.txt:398
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)
- Source: Codeunit7307.txt:400
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::Shipment)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)
- Source: Codeunit7307.txt:407
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::"Internal Pick")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)
- Source: Codeunit7307.txt:414
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::Production)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)
- Source: Codeunit7307.txt:421
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::Assembly)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Action Type" <> "Action Type"::Place
- Source: Codeunit7307.txt:428
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::Receipt)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Action Type" <> "Action Type"::Take
- Source: Codeunit7307.txt:435
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::"Internal Put-away")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement"
- Source: Codeunit7307.txt:444
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = True -> CASE WhseDocType2 IN ("Whse. Document Type"::Shipment) -> IF (("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 2: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = True -> CASE WhseDocType2 IN ("Whse. Document Type"::Shipment) -> IF (("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)) = False
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 3: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = True -> CASE WhseDocType2 IN ("Whse. Document Type"::"Internal Pick") -> IF (("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - 23 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateWindow

IF condition: NOT HideDialog
- Source: Codeunit7307.txt:1599
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ControlNo
- Source: Codeunit7307.txt:1600
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5767.AutofillQtyToHandle

IF condition: FIND('-')
- Source: Table5767.txt:652
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Handle (Base)" <> "Qty. Outstanding (Base)"
- Source: Table5767.txt:655
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NotEnough
- Source: Table5767.txt:659
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = True
    - Unresolved incoming values: NotEnough
  - Incoming path 2: IF (FIND('-')) = False -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = True
    - Unresolved incoming values: NotEnough
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = False
    - Unresolved incoming values: NotEnough
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Handle" < "Qty. Outstanding"
- Source: Table5767.txt:660
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = True -> IF (NOT NotEnough) = True
  - Incoming path 2: IF (FIND('-')) = False -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = True -> IF (NOT NotEnough) = True
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = False -> IF (NOT NotEnough) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NotEnough
- Source: Table5767.txt:664
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = True -> IF (NOT NotEnough) = True -> IF ("Qty. to Handle" < "Qty. Outstanding") = True
    - NotEnough := TRUE (source line 661)
  - Incoming path 2: IF (FIND('-')) = False -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = True -> IF (NOT NotEnough) = True -> IF ("Qty. to Handle" < "Qty. Outstanding") = True
    - NotEnough := TRUE (source line 661)
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = False -> IF (NOT NotEnough) = True -> IF ("Qty. to Handle" < "Qty. Outstanding") = True
    - NotEnough := TRUE (source line 661)
  - 9 additional incoming paths omitted.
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

### Codeunit 6500.DeleteWhseItemTrkgLines

IF condition: RelatedToLine
- Source: Codeunit6500.txt:1338
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RelatedToLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6500.txt:1345
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RelatedToLine) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (RelatedToLine) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ItemTrkgQtyPostedOnSource

IF condition: NOT TrackingSpecification.ISEMPTY
- Source: Codeunit6500.txt:3412
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.ISEMPTY
- Source: Codeunit6500.txt:3425
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 2: IF (NOT TrackingSpecification.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Type" = DATABASE::"Transfer Line"
- Source: Codeunit6500.txt:3431
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecification.ISEMPTY) = True -> IF (NOT ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: DATABASE
  - Incoming path 2: IF (NOT TrackingSpecification.ISEMPTY) = False -> IF (NOT ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: DATABASE
  - Incoming path 3: IF (NOT TrackingSpecification.ISEMPTY) = True -> IF (NOT ReservEntry.ISEMPTY) = False
    - Unresolved incoming values: DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.HandleError

IF condition: LogErrors
- Source: Codeunit7302.txt:965
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LogErrors
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position = 0
- Source: Codeunit7302.txt:967
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LogErrors) = True
    - Position := STRPOS(ErrorText,'\') (source line 966)
      - Upstream ErrorText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CalcQtyAvailToRegisterBase

IF condition: WhseItemTrkgLine.FIND('-')
- Source: Codeunit7307.txt:1084
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CalcTotalAvailQtyToPick

IF condition: "Lot No." <> ''
- Source: Codeunit7307.txt:1350
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7307.txt:1351
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: Codeunit7307.txt:1357
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False
  - Incoming path 3: IF ("Lot No." <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7307.txt:1358
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Movement")
- Source: Codeunit7307.txt:1366
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Lot No." <> ''
- Source: Codeunit7307.txt:1373
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7307.txt:1374
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True
    - Unresolved incoming values: LNRequired
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True
    - Unresolved incoming values: LNRequired
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True
    - Unresolved incoming values: LNRequired
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: Codeunit7307.txt:1378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True
  - Incoming path 2: IF (LNRequired) = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True
  - 24 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7307.txt:1379
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: SNRequired
  - 24 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SubTotalBase < 0
- Source: Codeunit7307.txt:1400
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True
    - SubTotalBase := QtyInWhseBase -             QtyOnPickBinsBase - QtyOnOutboundBinsBase - QtyOnDedicatedBinsBase - ABS(Item."Reserved Qty. on Inventory") (source line 1397)
      - Upstream QtyInWhseBase has no tracked assignment on this path
      - Upstream QtyOnPickBinsBase has no tracked assignment on this path
  - Incoming path 2: IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True
    - SubTotalBase := QtyInWhseBase -             QtyOnPickBinsBase - QtyOnOutboundBinsBase - QtyOnDedicatedBinsBase - ABS(Item."Reserved Qty. on Inventory") (source line 1397)
      - Upstream QtyInWhseBase has no tracked assignment on this path
      - Upstream QtyOnPickBinsBase has no tracked assignment on this path
  - Incoming path 3: IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True
    - SubTotalBase := QtyInWhseBase -             QtyOnPickBinsBase - QtyOnOutboundBinsBase - QtyOnDedicatedBinsBase - ABS(Item."Reserved Qty. on Inventory") (source line 1397)
      - Upstream QtyInWhseBase has no tracked assignment on this path
      - Upstream QtyOnPickBinsBase has no tracked assignment on this path
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SubTotalBase) < QtyReservedOnPickShipBase + LineReservedQtyBase
- Source: Codeunit7307.txt:1408
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (SubTotalBase < 0) = True
    - LineReservedQtyBase := WhseAvailMgt.CalcLineReservedQtyOnInvt(                 "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.",TRUE,'','',WhseActivLine2) (source line 1404)
      - Upstream WhseActivLine2 has no tracked assignment on this path
    - Unresolved incoming values: SubTotalBase, QtyReservedOnPickShipBase
  - Incoming path 2: IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (SubTotalBase < 0) = True
    - LineReservedQtyBase := WhseAvailMgt.CalcLineReservedQtyOnInvt(                 "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.",TRUE,'','',WhseActivLine2) (source line 1404)
      - Upstream WhseActivLine2 has no tracked assignment on this path
    - Unresolved incoming values: SubTotalBase, QtyReservedOnPickShipBase
  - Incoming path 3: IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (SubTotalBase < 0) = True
    - LineReservedQtyBase := WhseAvailMgt.CalcLineReservedQtyOnInvt(                 "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.",TRUE,'','',WhseActivLine2) (source line 1404)
      - Upstream WhseActivLine2 has no tracked assignment on this path
    - Unresolved incoming values: SubTotalBase, QtyReservedOnPickShipBase
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: Codeunit7307.txt:1426
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = False
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = False
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = False
    - Unresolved incoming values: SNRequired
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7307.txt:1431
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = False -> IF (SNRequired) = True
    - Unresolved incoming values: LNRequired
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = False -> IF (SNRequired) = True
    - Unresolved incoming values: LNRequired
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = False -> IF (SNRequired) = True
    - Unresolved incoming values: LNRequired
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CheckBin

IF condition: FIND('-')
- Source: Codeunit7307.txt:730
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CheckBinContent

IF condition: FIND('-')
- Source: Codeunit7307.txt:758
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLNRequired
- Source: Codeunit7307.txt:765
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - WhseLNRequired := FALSE (source line 764)
  - Incoming path 2: IF (FIND('-')) = False
    - WhseLNRequired := FALSE (source line 764)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: Codeunit7307.txt:767
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseLNRequired) = True
    - WhseSNRequired := FALSE (source line 764)
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseLNRequired) = True
    - WhseSNRequired := FALSE (source line 764)
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseLNRequired) = False
    - WhseSNRequired := FALSE (source line 764)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BreakBulkQtyBaseToPlace > 0
- Source: Codeunit7307.txt:773
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: BreakBulkQtyBaseToPlace
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: BreakBulkQtyBaseToPlace
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseLNRequired) = False -> IF (WhseSNRequired) = True
    - Unresolved incoming values: BreakBulkQtyBaseToPlace
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AbsQtyToHandleBase <> ABS("Qty. to Handle (Base)")
- Source: Codeunit7307.txt:777
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (BreakBulkQtyBaseToPlace > 0) = True
    - Unresolved incoming values: AbsQtyToHandleBase
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (BreakBulkQtyBaseToPlace > 0) = True
    - Unresolved incoming values: AbsQtyToHandleBase
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseLNRequired) = False -> IF (WhseSNRequired) = True -> IF (BreakBulkQtyBaseToPlace > 0) = True
    - Unresolved incoming values: AbsQtyToHandleBase
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CheckItemTrackingInfoBlocked

IF condition: (SerialNo = '') AND (LotNo = '')
- Source: Codeunit7307.txt:1585
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNo, LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit7307.txt:1588
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SerialNo = '') AND (LotNo = '')) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF ((SerialNo = '') AND (LotNo = '')) = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)
- Source: Codeunit7307.txt:1589
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SerialNo = '') AND (LotNo = '')) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ItemNo, VariantCode, SerialNo
  - Incoming path 2: IF ((SerialNo = '') AND (LotNo = '')) = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ItemNo, VariantCode, SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit7307.txt:1592
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SerialNo = '') AND (LotNo = '')) = True -> IF (SerialNo <> '') = True -> IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF ((SerialNo = '') AND (LotNo = '')) = False -> IF (SerialNo <> '') = True -> IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) = True
    - Unresolved incoming values: LotNo
  - Incoming path 3: IF ((SerialNo = '') AND (LotNo = '')) = True -> IF (SerialNo <> '') = True -> IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) = False
    - Unresolved incoming values: LotNo
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNoInfo.GET(ItemNo,VariantCode,LotNo)
- Source: Codeunit7307.txt:1593
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SerialNo = '') AND (LotNo = '')) = True -> IF (SerialNo <> '') = True -> IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemNo, VariantCode, LotNo
  - Incoming path 2: IF ((SerialNo = '') AND (LotNo = '')) = False -> IF (SerialNo <> '') = True -> IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemNo, VariantCode, LotNo
  - Incoming path 3: IF ((SerialNo = '') AND (LotNo = '')) = True -> IF (SerialNo <> '') = True -> IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) = False -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemNo, VariantCode, LotNo
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.GetItemUnitOfMeasure2

IF condition: (ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)
- Source: Codeunit7307.txt:679
- Table field references:
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemUnitOfMeasure."Item No.", ItemNo, ItemUnitOfMeasure.Code, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode)
- Source: Codeunit7307.txt:682
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)) = True
    - Unresolved incoming values: ItemNo, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.RegisterWhseItemTrkgLine

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: Codeunit7307.txt:942
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 941)
    - WhseLNRequired := FALSE (source line 941)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToRegisterBase > 0
- Source: Codeunit7307.txt:949
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - QtyToRegisterBase := InitTempTrackingSpecification(WhseActivLine2,TempTrackingSpecification) (source line 945)
      - Upstream WhseActivLine2 has no tracked assignment on this path
      - Upstream TempTrackingSpecification has no tracked assignment on this path
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - QtyToRegisterBase := InitTempTrackingSpecification(WhseActivLine2,TempTrackingSpecification) (source line 945)
      - Upstream WhseActivLine2 has no tracked assignment on this path
      - Upstream TempTrackingSpecification has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement")
- Source: Codeunit7307.txt:950
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True
    - Unresolved incoming values: WhseActivLine2."Activity Type"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (QtyToRegisterBase > 0) = True
    - Unresolved incoming values: WhseActivLine2."Activity Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipment,              WhseActivLine2."Whse. Document Type"::Production,              WhseActivLine2."Whse. Document Type"::Assembly]) OR          …
- Source: Codeunit7307.txt:955
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Source Type [Field 4, Integer]
- Option member: Whse. Document Type::Shipment - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Option member: Whse. Document Type::Production - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Option member: Whse. Document Type::Assembly - unverified; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True
    - Unresolved incoming values: WhseActivLine2."Whse. Document Type", WhseActivLine2."Activity Type", WhseActivLine2."Source Type"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True
    - Unresolved incoming values: WhseActivLine2."Whse. Document Type", WhseActivLine2."Activity Type", WhseActivLine2."Source Type"
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = False
    - Unresolved incoming values: WhseActivLine2."Whse. Document Type", WhseActivLine2."Activity Type", WhseActivLine2."Source Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND              WhseActivLine2."Assemble to Order"
- Source: Codeunit7307.txt:962
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Assemble to Order [Field 900, Boolean]
- Option member: Whse. Document Type::Shipment - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True
    - Unresolved incoming values: WhseActivLine2."Whse. Document Type", WhseActivLine2."Assemble to Order"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True
    - Unresolved incoming values: WhseActivLine2."Whse. Document Type", WhseActivLine2."Assemble to Order"
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = False -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True
    - Unresolved incoming values: WhseActivLine2."Whse. Document Type", WhseActivLine2."Assemble to Order"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseDocType2
- Source: Codeunit7307.txt:968
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement"
- Source: Codeunit7307.txt:988
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True -> IF ((WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND        …) = True -> CASE WhseDocType2 IN (WhseActivLine2."Whse. Document Type"::Shipment)
    - Unresolved incoming values: WhseActivLine2."Activity Type"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True -> IF ((WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND        …) = True -> CASE WhseDocType2 IN (WhseActivLine2."Whse. Document Type"::Production)
    - Unresolved incoming values: WhseActivLine2."Activity Type"
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True -> IF ((WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND        …) = True -> CASE WhseDocType2 IN (WhseActivLine2."Whse. Document Type"::Assembly)
    - Unresolved incoming values: WhseActivLine2."Activity Type"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseActivLine2."Source Type"
- Source: Codeunit7307.txt:989
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Source Type [Field 4, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Source Type" = DATABASE::"Prod. Order Component"
- Source: Codeunit7307.txt:1011
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Type [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True -> IF ((WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND        …) = True -> CASE WhseDocType2 IN (WhseActivLine2."Whse. Document Type"::Shipment) -> IF (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") = True -> CASE WhseActivLine2."Source Type" IN (DATABASE::"Prod. Order Component")
    - Unresolved incoming values: WhseActivLine."Source Type", DATABASE
  - Incoming path 2: IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True -> IF ((WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND        …) = True -> CASE WhseDocType2 IN (WhseActivLine2."Whse. Document Type"::Shipment) -> IF (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") = True -> CASE WhseActivLine2."Source Type" IN (DATABASE::"Assembly Line")
    - Unresolved incoming values: WhseActivLine."Source Type", DATABASE
  - Incoming path 3: IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True -> IF ((WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND        …) = True -> CASE WhseDocType2 IN (WhseActivLine2."Whse. Document Type"::Shipment) -> IF (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") = True -> CASE WhseActivLine2."Source Type" unmatched
    - Unresolved incoming values: WhseActivLine."Source Type", DATABASE
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateAssemblyLine

IF condition: QtyPerUOM = AssemblyLine."Qty. per Unit of Measure"
- Source: Codeunit7307.txt:660
- Table field references:
  - AssemblyLine -> Table 901 (Assembly Line).Qty. per Unit of Measure [Field 61, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUOM, AssemblyLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdatePostedWhseRcptLine

IF condition: QtyPerUOM = PostedWhseRcptLine."Qty. per Unit of Measure"
- Source: Codeunit7307.txt:579
- Table field references:
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Qty. per Unit of Measure [Field 30, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUOM, PostedWhseRcptLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateProdCompLine

IF condition: QtyPerUOM = ProdCompLine."Qty. per Unit of Measure"
- Source: Codeunit7307.txt:645
- Table field references:
  - ProdCompLine -> Table 5407 (Prod. Order Component).Qty. per Unit of Measure [Field 60, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUOM, ProdCompLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateSourceDocForInvtMovement

IF condition: (WhseActivityLine."Action Type" = WhseActivityLine."Action Type"::Take) OR          (WhseActivityLine."Source Document" = WhseActivityLine."Source Document"::" ")
- Source: Codeunit7307.txt:1665
- Table field references:
  - WhseActivityLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
  - WhseActivityLine -> Table 5767 (Warehouse Activity Line).Source Document [Field 9, Option]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Option member: Source Document:: - resolved; allowed values: [, Sales Order, , , Sales Return Order, Purchase Order, , , Purchase Return Order, Inbound Transfer, Outbound Transfer, Prod. Consumption, Prod. Output, , , , , , Service Order, 
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivityLine."Action Type", WhseActivityLine."Source Document"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateTempBinContentBuffer

IF condition: NOT TempBinContentBuffer.GET("Location Code","Bin Code","Item No.","Variant Code",UOMCode,"Lot No.","Serial No.")
- Source: Codeunit7307.txt:697
- Assignment provenance: path_specific; symbolic only, not evaluated
    - UOMCode := WMSMgt.GetBaseUOM("Item No.") (source line 696)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Action Type" = "Action Type"::Take
- Source: Codeunit7307.txt:711
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempBinContentBuffer.GET("Location Code","Bin Code","Item No.","Variant Code",UOMCode,"Lot No."…) = True
  - Incoming path 2: IF (NOT TempBinContentBuffer.GET("Location Code","Bin Code","Item No.","Variant Code",UOMCode,"Lot No."…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateWhseIntPickLine

IF condition: WhseInternalPickLine."Qty. (Base)" =          WhseInternalPickLine."Qty. Picked (Base)" + QtyToHandleBase
- Source: Codeunit7307.txt:594
- Table field references:
  - WhseInternalPickLine.Qty. (Base) Qty. Picked (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseInternalPickLine."Qty. (Base)", WhseInternalPickLine."Qty. Picked (Base)", QtyToHandleBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyPerUOM = WhseInternalPickLine."Qty. per Unit of Measure"
- Source: Codeunit7307.txt:601
- Table field references:
  - WhseInternalPickLine -> Table 7334 (Whse. Internal Pick Line).Qty. per Unit of Measure [Field 30, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseInternalPickLine."Qty. (Base)" =          WhseInternalPickLine."Qty. Picked (Base)" + QtyToHand…) = False
    - Unresolved incoming values: QtyPerUOM, WhseInternalPickLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateWhseIntPutAwayLine

IF condition: WhseInternalPutAwayLine."Qty. (Base)" =          WhseInternalPutAwayLine."Qty. Put Away (Base)" + QtyToHandleBase
- Source: Codeunit7307.txt:618
- Table field references:
  - WhseInternalPutAwayLine.Qty. (Base) Qty. Put Away (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseInternalPutAwayLine."Qty. (Base)", WhseInternalPutAwayLine."Qty. Put Away (Base)", QtyToHandleBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyPerUOM = WhseInternalPutAwayLine."Qty. per Unit of Measure"
- Source: Codeunit7307.txt:625
- Table field references:
  - WhseInternalPutAwayLine -> Table 7332 (Whse. Internal Put-away Line).Qty. per Unit of Measure [Field 30, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseInternalPutAwayLine."Qty. (Base)" =          WhseInternalPutAwayLine."Qty. Put Away (Base)" + Q…) = False
    - Unresolved incoming values: QtyPerUOM, WhseInternalPutAwayLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateWhseShptLine

IF condition: QtyPerUOM = WhseShptLine."Qty. per Unit of Measure"
- Source: Codeunit7307.txt:552
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Qty. per Unit of Measure [Field 30, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUOM, WhseShptLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine."Completely Picked" AND (WhseShptLine."Qty. Picked" <> WhseShptLine.Quantity)
- Source: Codeunit7307.txt:562
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Completely Picked [Field 46, Boolean]
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Qty. Picked [Field 23, Decimal]
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyPerUOM = WhseShptLine."Qty. per Unit of Measure") = True
    - WhseShptLine."Completely Picked" := (WhseShptLine."Qty. Picked" = WhseShptLine.Quantity) OR (WhseShptLine."Qty. Picked (Base)" = WhseShptLine."Qty. (Base)") (source line 558)
      - Upstream WhseShptLine."Qty. Picked" has no tracked assignment on this path
      - Upstream WhseShptLine.Quantity has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Picked", WhseShptLine.Quantity
  - Incoming path 2: IF (QtyPerUOM = WhseShptLine."Qty. per Unit of Measure") = False
    - WhseShptLine."Completely Picked" := (WhseShptLine."Qty. Picked" = WhseShptLine.Quantity) OR (WhseShptLine."Qty. Picked (Base)" = WhseShptLine."Qty. (Base)") (source line 558)
      - Upstream WhseShptLine."Qty. Picked" has no tracked assignment on this path
      - Upstream WhseShptLine.Quantity has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Picked", WhseShptLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.AuthorizeSalesDoc

IF condition: NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")
- Source: Codeunit825.txt:80
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Payment Method Code [Field 104, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Payment Method Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",            SalesHeader."No.",            DOPaymentTransLogEntry)
- Source: Codeunit825.txt:85
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AuthorizationRequired
- Source: Codeunit825.txt:94
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True
    - Unresolved incoming values: AuthorizationRequired
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True
    - Unresolved incoming values: AuthorizationRequired
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False
    - Unresolved incoming values: AuthorizationRequired
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AmountToCapture = 0
- Source: Codeunit825.txt:102
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True
    - AmountToCapture := CalcSalesDocAmount(SalesHeader,AuthorizationRequired) (source line 95)
      - Upstream SalesHeader has no tracked assignment on this path
      - Upstream AuthorizationRequired has no tracked assignment on this path
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True
    - AmountToCapture := CalcSalesDocAmount(SalesHeader,AuthorizationRequired) (source line 95)
      - Upstream SalesHeader has no tracked assignment on this path
      - Upstream AuthorizationRequired has no tracked assignment on this path
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False -> IF (AuthorizationRequired) = True
    - AmountToCapture := CalcSalesDocAmount(SalesHeader,AuthorizationRequired) (source line 95)
      - Upstream SalesHeader has no tracked assignment on this path
      - Upstream AuthorizationRequired has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",            SalesHeader."No.",            DOPaymentTransLogEntry)
- Source: Codeunit825.txt:114
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AmountToCapture > DOPaymentTransLogEntry.Amount
- Source: Codeunit825.txt:119
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Amount [Field 9, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True
    - AmountToCapture := AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",           SalesHeader."Posting Date") (source line 105)
      - Depends on AmountToCapture assigned AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",    … at line 105
      - Upstream SalesHeader."Currency Code" has no tracked assignment on this path
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True
    - AmountToCapture := AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",           SalesHeader."Posting Date") (source line 105)
      - Depends on AmountToCapture assigned AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",    … at line 105
      - Upstream SalesHeader."Currency Code" has no tracked assignment on this path
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True
    - AmountToCapture := AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",           SalesHeader."Posting Date") (source line 105)
      - Depends on AmountToCapture assigned AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",    … at line 105
      - Upstream SalesHeader."Currency Code" has no tracked assignment on this path
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo)
- Source: Codeunit825.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True -> IF (AmountToCapture > DOPaymentTransLogEntry.Amount) = True
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           SalesHeader."Credit Card No.",           PaymentInfo,           SalesHeader."Document Type",           SalesHeader."No.") (source line 135)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream SalesHeader."Credit Card No." has no tracked assignment on this path
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True -> IF (AmountToCapture > DOPaymentTransLogEntry.Amount) = True
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           SalesHeader."Credit Card No.",           PaymentInfo,           SalesHeader."Document Type",           SalesHeader."No.") (source line 135)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream SalesHeader."Credit Card No." has no tracked assignment on this path
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True -> IF (AmountToCapture > DOPaymentTransLogEntry.Amount) = True
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           SalesHeader."Credit Card No.",           PaymentInfo,           SalesHeader."Document Type",           SalesHeader."No.") (source line 135)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream SalesHeader."Credit Card No." has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.IsAuthorizationRequired

IF condition: DOPaymentSetup.GET
- Source: Codeunit825.txt:484
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.IsValidPaymentMethod

IF condition: PaymentMethod.GET(PaymentMethodCode)
- Source: Codeunit825.txt:492
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PaymentMethodCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.RegisterItemTrackingLines

IF condition: NOT CalledFromSynchWhseItemTrkg
- Source: Page6510.txt:2018
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalledFromSynchWhseItemTrkg
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempSpecification.FIND('-')
- Source: Page6510.txt:2020
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Page6510.txt:2032
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCorrection
- Source: Page6510.txt:2033
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: IsCorrection
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: IsCorrection
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (FIND('-')) = True
    - Unresolved incoming values: IsCorrection
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::Reclass
- Source: Page6510.txt:2050
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = False
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = False
    - Unresolved incoming values: FormRunMode
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (FIND('-')) = False
    - Unresolved incoming values: FormRunMode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Page6510.txt:2061
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateUndefinedQty
- Source: Page6510.txt:2070
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: UpdateUndefinedQty
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: UpdateUndefinedQty
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: UpdateUndefinedQty
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::Transfer
- Source: Page6510.txt:2077
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True -> IF (UpdateUndefinedQty) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True -> IF (UpdateUndefinedQty) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True -> IF (UpdateUndefinedQty) = True
    - Unresolved incoming values: FormRunMode
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5767.CheckBinInSourceDoc

IF condition: NOT (("Activity Type" = "Activity Type"::"Invt. Movement") AND               ("Action Type" = "Action Type"::Place) AND               ("Source Type" <> 0))
- Source: Table5767.txt:850
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Source Type"
- Source: Table5767.txt:856
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5767.CheckWhseDocLine

IF condition: "Bin Code" <> ''
- Source: Table5767.txt:788
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Breakbulk No." <> 0
- Source: Table5767.txt:789
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)
- Source: Table5767.txt:791
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = True
  - Incoming path 2: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order"
- Source: Table5767.txt:794
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = True -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True
  - Incoming path 2: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = False -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseDocType2
- Source: Table5767.txt:798
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Table5767.txt:812
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = False -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True -> IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::Production)
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Table5767.txt:820
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = False -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True -> IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::Assembly)
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Activity Type" = "Activity Type"::"Put-away") AND            ("Action Type" = "Action Type"::Take)
- Source: Table5767.txt:827
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = True -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True -> IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = True -> CASE WhseDocType2 IN ("Whse. Document Type"::Shipment)
  - Incoming path 2: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = True -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True -> IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = True -> CASE WhseDocType2 IN ("Whse. Document Type"::"Internal Pick")
  - Incoming path 3: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = True -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True -> IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = True -> CASE WhseDocType2 IN ("Whse. Document Type"::Production) -> IF (Location."Directed Put-away and Pick") = True
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Whse. Document Type"
- Source: Table5767.txt:830
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7318.GetHeaderStatus

IF condition: FIND('-')
- Source: Table7318.txt:106
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7320.GetDocumentStatus

IF condition: LineNo <> 0
- Source: Table7320.txt:442
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShptLine.FINDFIRST
- Source: Table7320.txt:444
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False
    - Unresolved incoming values: WhseShptLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:448
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:452
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:456
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:458
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:465
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:467
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7331.GetDocumentStatus

IF condition: NOT FINDFIRST
- Source: Table7331.txt:262
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Table7331.txt:266
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Table7331.txt:270
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = False
    - Unresolved incoming values: FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Table7331.txt:272
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (FINDFIRST) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = False -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7333.GetDocumentStatus

IF condition: NOT FINDFIRST
- Source: Table7333.txt:250
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Table7333.txt:254
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Table7333.txt:258
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = False
    - Unresolved incoming values: FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Table7333.txt:260
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (FINDFIRST) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = False -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5402.GetQtyPerUnitOfMeasure

IF condition: UnitOfMeasureCode IN [Item."Base Unit of Measure",'']
- Source: Codeunit5402.txt:25
- Table field references:
  - Item -> Table 27 (Item).Base Unit of Measure [Field 8, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UnitOfMeasureCode, Item."Base Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."No." <> ItemUnitOfMeasure."Item No.") OR          (UnitOfMeasureCode <> ItemUnitOfMeasure.Code)
- Source: Codeunit5402.txt:27
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) = True
    - Unresolved incoming values: Item."No.", ItemUnitOfMeasure."Item No.", UnitOfMeasureCode, ItemUnitOfMeasure.Code
  - Incoming path 2: IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) = False
    - Unresolved incoming values: Item."No.", ItemUnitOfMeasure."Item No.", UnitOfMeasureCode, ItemUnitOfMeasure.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RemoveItemTrkgFromReservEntry

IF condition: WarehouseShipmentLine.FINDFIRST
- Source: Codeunit6500.txt:1366
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WarehouseShipmentLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Codeunit6500.txt:1376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WarehouseShipmentLine.FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (WarehouseShipmentLine.FINDFIRST) = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Reservation Status"
- Source: Codeunit6500.txt:1377
- Assignment provenance: no tracked prior explicit assignment found.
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

### Codeunit 7307.CalcBreakBulkQtyToPlace

IF condition: BreakBulkWhseActivLine.FIND('-')
- Source: Codeunit7307.txt:808
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CalcQtyPickedNotShipped

IF condition: SNRequired
- Source: Codeunit7307.txt:1470
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: Codeunit7307.txt:1475
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired) = True
    - Unresolved incoming values: LNRequired
  - Incoming path 2: IF (SNRequired) = False
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FIND('-')
- Source: Codeunit7307.txt:1480
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired) = True -> IF (LNRequired) = True
  - Incoming path 2: IF (SNRequired) = False -> IF (LNRequired) = True
  - Incoming path 3: IF (SNRequired) = True -> IF (LNRequired) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired OR LNRequired
- Source: Codeunit7307.txt:1492
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired) = True -> IF (LNRequired) = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SNRequired, LNRequired
  - Incoming path 2: IF (SNRequired) = False -> IF (LNRequired) = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SNRequired, LNRequired
  - Incoming path 3: IF (SNRequired) = True -> IF (LNRequired) = False -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SNRequired, LNRequired
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegWhseActivLine.FINDSET
- Source: Codeunit7307.txt:1499
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired) = True -> IF (LNRequired) = True -> IF (ReservEntry.FIND('-')) = True -> IF (SNRequired OR LNRequired) = True
    - Unresolved incoming values: RegWhseActivLine.FINDSET
  - Incoming path 2: IF (SNRequired) = False -> IF (LNRequired) = True -> IF (ReservEntry.FIND('-')) = True -> IF (SNRequired OR LNRequired) = True
    - Unresolved incoming values: RegWhseActivLine.FINDSET
  - Incoming path 3: IF (SNRequired) = True -> IF (LNRequired) = False -> IF (ReservEntry.FIND('-')) = True -> IF (SNRequired OR LNRequired) = True
    - Unresolved incoming values: RegWhseActivLine.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.GetItem

IF condition: ItemNo <> Item."No."
- Source: Codeunit7307.txt:1513
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.GetNextTempEntryNo

IF condition: TempTrackingSpecification.FINDLAST
- Source: Codeunit7307.txt:1693
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.InitTempTrackingSpecification

IF condition: FINDSET
- Source: Codeunit7307.txt:1046
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)
- Source: Codeunit7307.txt:1058
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - QtyToHandleBase := QtyToRegisterBase (source line 1055)
      - Depends on QtyToRegisterBase assigned 0 at line 1056
    - Unresolved incoming values: WhseActivLine2, TempTrackingSpecification
  - Incoming path 2: IF (FINDSET) = False
    - QtyToHandleBase := QtyToRegisterBase (source line 1055)
      - Depends on QtyToRegisterBase assigned 0 at line 1056
    - Unresolved incoming values: WhseActivLine2, TempTrackingSpecification
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FINDFIRST
- Source: Codeunit7307.txt:1062
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDFIRST
  - Incoming path 2: IF (FINDSET) = False -> IF (NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.InsertRegWhseItemTrkgLine

IF condition: WhseItemTrkgLine2.FINDLAST
- Source: Codeunit7307.txt:1198
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgLine2.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.SourceLineQtyBase

IF condition: (WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          WhseActivLine."Assemble to Order"
- Source: Codeunit7307.txt:1105
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Assemble to Order [Field 900, Boolean]
- Option member: Whse. Document Type::Shipment - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivLine."Whse. Document Type", WhseActivLine."Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseDocType2
- Source: Codeunit7307.txt:1111
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsePostedRcptLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")
- Source: Codeunit7307.txt:1113
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Line No. [Field 7308, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Receipt)
    - Unresolved incoming values: WhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShipmentLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")
- Source: Codeunit7307.txt:1118
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Line No. [Field 7308, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Shipment)
    - Unresolved incoming values: WhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseIntPutAwayLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")
- Source: Codeunit7307.txt:1123
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Line No. [Field 7308, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::"Internal Put-away")
    - Unresolved incoming values: WhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseIntPickLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")
- Source: Codeunit7307.txt:1128
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Line No. [Field 7308, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::"Internal Pick")
    - Unresolved incoming values: WhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderComponent.GET(                WhseActivLine."Source Subtype",WhseActivLine."Source No.",                WhseActivLine."Source Line No.",WhseActivLine."Source Subline No.")
- Source: Codeunit7307.txt:1133
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Subtype [Field 5, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source No. [Field 6, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Line No. [Field 7, Integer]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Subline No. [Field 8, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Production)
    - Unresolved incoming values: WhseActivLine."Source Subtype", WhseActivLine."Source No.", WhseActivLine."Source Line No.", WhseActivLine."Source Subline No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssemblyLine.GET(                WhseActivLine."Source Subtype",WhseActivLine."Source No.",                WhseActivLine."Source Line No.")
- Source: Codeunit7307.txt:1139
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Subtype [Field 5, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source No. [Field 6, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Line No. [Field 7, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Assembly)
    - Unresolved incoming values: WhseActivLine."Source Subtype", WhseActivLine."Source No.", WhseActivLine."Source Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseMovementWksh.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Source No.",                WhseActivLine."Location Code",WhseActivLine."Source Line No.")
- Source: Codeunit7307.txt:1145
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source No. [Field 6, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Location Code [Field 11, Code10]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Line No. [Field 7, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::"Movement Worksheet")
    - Unresolved incoming values: WhseActivLine."Whse. Document No.", WhseActivLine."Source No.", WhseActivLine."Location Code", WhseActivLine."Source Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement"
- Source: Codeunit7307.txt:1152
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = True -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Receipt) -> IF (WhsePostedRcptLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Docu…) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 2: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = True -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Receipt) -> IF (WhsePostedRcptLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Docu…) = False
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 3: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = True -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Shipment) -> IF (WhseShipmentLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Docume…) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseActivLine."Source Document"
- Source: Codeunit7307.txt:1153
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Document [Field 9, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderComponent.GET(                  WhseActivLine."Source Subtype",WhseActivLine."Source No.",                  WhseActivLine."Source Line No.",WhseActivLine."Source Subline No.")
- Source: Codeunit7307.txt:1155
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Subtype [Field 5, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source No. [Field 6, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Line No. [Field 7, Integer]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Subline No. [Field 8, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 unmatched -> IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") = True -> CASE WhseActivLine."Source Document" IN (WhseActivLine."Source Document"::"Prod. Consumption")
    - Unresolved incoming values: WhseActivLine."Source Subtype", WhseActivLine."Source No.", WhseActivLine."Source Line No.", WhseActivLine."Source Subline No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssemblyLine.GET(                  WhseActivLine."Source Subtype",WhseActivLine."Source No.",                  WhseActivLine."Source Line No.")
- Source: Codeunit7307.txt:1161
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Subtype [Field 5, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source No. [Field 6, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Line No. [Field 7, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 unmatched -> IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") = True -> CASE WhseActivLine."Source Document" IN (WhseActivLine."Source Document"::"Assembly Consumption")
    - Unresolved incoming values: WhseActivLine."Source Subtype", WhseActivLine."Source No.", WhseActivLine."Source Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2.FIND('-')
- Source: Codeunit7307.txt:1174
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 unmatched -> IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") = True -> CASE WhseActivLine."Source Document" IN (WhseActivLine."Source Document"::" ")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcQtyOnOutboundBins

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7312.txt:2221
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutBoundFilter <> ''
- Source: Codeunit7312.txt:2228
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True
    - OutBoundFilter := SetOutBoundFilter(Location) (source line 2227)
      - Upstream Location has no tracked assignment on this path
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False
    - OutBoundFilter := SetOutBoundFilter(Location) (source line 2227)
      - Upstream Location has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Pick"
- Source: Codeunit7312.txt:2236
- Table field references:
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (OutBoundFilter <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = False
    - Unresolved incoming values: Location."Require Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit7312.txt:2243
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = False -> IF (Location."Require Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine."Qty. Outstanding (Base)" < QtyOnOutboundBins
- Source: Codeunit7312.txt:2253
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Qty. Outstanding (Base) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True -> IF (Location."Bin Mandatory") = True
    - QtyOnOutboundBins := WhseShptLine."Qty. Picked (Base)" (source line 2252)
      - Upstream WhseShptLine."Qty. Picked (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Outstanding (Base)"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True -> IF (Location."Bin Mandatory") = True
    - QtyOnOutboundBins := WhseShptLine."Qty. Picked (Base)" (source line 2252)
      - Upstream WhseShptLine."Qty. Picked (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Outstanding (Base)"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = False -> IF (Location."Require Pick") = True -> IF (Location."Bin Mandatory") = True
    - QtyOnOutboundBins := WhseShptLine."Qty. Picked (Base)" (source line 2252)
      - Upstream WhseShptLine."Qty. Picked (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Outstanding (Base)"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.GetBinTypeFilter

IF condition: FIND('-')
- Source: Codeunit7312.txt:2279
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Filter <> ''
- Source: Codeunit7312.txt:2283
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: Filter
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: Filter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcLineReservedQtyOnInvt

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: Codeunit7314.txt:29
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Serial No." <> ''
- Source: Codeunit7314.txt:37
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservEntry."Serial No."
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: ReservEntry."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Lot No." <> ''
- Source: Codeunit7314.txt:39
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True
    - Unresolved incoming values: ReservEntry."Lot No."
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True
    - Unresolved incoming values: ReservEntry."Lot No."
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False
    - Unresolved incoming values: ReservEntry."Lot No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FIND('-')
- Source: Codeunit7314.txt:41
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit7314.txt:48
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SerialNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit7314.txt:50
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.FIND('-')
- Source: Codeunit7314.txt:52
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HandleResPickAndShipQty
- Source: Codeunit7314.txt:58
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True -> IF (ReservEntry2.FIND('-')) = True
    - Unresolved incoming values: HandleResPickAndShipQty
  - Incoming path 2: IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True -> IF (ReservEntry2.FIND('-')) = True
    - Unresolved incoming values: HandleResPickAndShipQty
  - Incoming path 3: IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True -> IF (ReservEntry2.FIND('-')) = True
    - Unresolved incoming values: HandleResPickAndShipQty
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcQtyOnDedicatedBins

IF condition: LotNo <> ''
- Source: Codeunit7314.txt:297
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit7314.txt:299
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcReservQtyOnPicksShips

IF condition: ReservEntry.FINDSET
- Source: Codeunit7314.txt:82
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntryBuffer.FIND
- Source: Codeunit7314.txt:85
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: TempReservEntryBuffer.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntryBuffer.FINDSET
- Source: Codeunit7314.txt:92
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF (TempReservEntryBuffer.FIND) = True
    - Unresolved incoming values: TempReservEntryBuffer.FINDSET
  - Incoming path 2: IF (ReservEntry.FINDSET) = True -> IF (TempReservEntryBuffer.FIND) = False
    - Unresolved incoming values: TempReservEntryBuffer.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CalcAmountToAuthorize

IF condition: AmountBase <> 0
- Source: Codeunit825.txt:544
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AmountBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentSetup."Charge Value" <> 0
- Source: Codeunit825.txt:546
- Table field references:
  - DOPaymentSetup -> Table 826 (DO Payment Setup).Charge Value [Field 6, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AmountBase <> 0) = True
    - Unresolved incoming values: DOPaymentSetup."Charge Value"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode = ''
- Source: Codeunit825.txt:547
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AmountBase <> 0) = True -> IF (DOPaymentSetup."Charge Value" <> 0) = True
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DOPaymentSetup."Charge Type"
- Source: Codeunit825.txt:556
- Table field references:
  - DOPaymentSetup -> Table 826 (DO Payment Setup).Charge Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MaxChargeAmount > 0) AND (ChargeAmount > MaxChargeAmount)
- Source: Codeunit825.txt:560
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AmountBase <> 0) = True -> IF (DOPaymentSetup."Charge Value" <> 0) = True -> IF (CurrencyCode = '') = False -> CASE DOPaymentSetup."Charge Type" IN (DOPaymentSetup."Charge Type"::Percent)
    - ChargeAmount := ROUND(AmountBase * DOPaymentSetup."Charge Value" / 100,Currency."Amount Rounding Precision") (source line 559)
      - Upstream AmountBase has no tracked assignment on this path
      - Upstream DOPaymentSetup."Charge Value" has no tracked assignment on this path
    - Unresolved incoming values: MaxChargeAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode <> ''
- Source: Codeunit825.txt:566
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AmountBase <> 0) = True -> IF (DOPaymentSetup."Charge Value" <> 0) = True -> IF (CurrencyCode = '') = False -> CASE DOPaymentSetup."Charge Type" IN (DOPaymentSetup."Charge Type"::Fixed)
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CalcSalesDocAmount

IF condition: SalesHeader."Currency Code" = ''
- Source: Codeunit825.txt:612
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AuthorizationRequired
- Source: Codeunit825.txt:626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: AuthorizationRequired
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: AuthorizationRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CheckAssociatedDoc

IF condition: NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")
- Source: Codeunit825.txt:689
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Payment Method Code [Field 104, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Payment Method Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesHeader."Document Type"
- Source: Codeunit825.txt:692
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDSET
- Source: Codeunit825.txt:699
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice)
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")
- Source: Codeunit825.txt:702
- Table field references:
  - SalesHeader2 -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesShptLine -> Table 111 (Sales Shipment Line).Order No. [Field 65, Code20]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesShptLine."Order No."
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = False
    - Unresolved incoming values: SalesHeader2."Document Type", SalesShptLine."Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                        SalesHeader."Document Type",SalesHeader."No.",                        DOPaymentTransLogEntry)
- Source: Codeunit825.txt:703
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = False -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindValidAuthorizationEntry(                        SalesHeader."Document Type",                        SalesHeader2."No.",                        DOPaymentTransLogEntry)
- Source: Codeunit825.txt:713
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader2 -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                        SalesHeader."Document Type…) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = False -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                        SalesHeader."Document Type…) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                        SalesHeader."Document Type…) = False
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDSET
- Source: Codeunit825.txt:727
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order)
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesShptLine.FINDSET
- Source: Codeunit825.txt:731
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: SalesShptLine.FINDSET
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False
    - Unresolved incoming values: SalesShptLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2.FINDFIRST
- Source: Codeunit825.txt:735
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = True
    - Unresolved incoming values: SalesLine2.FINDFIRST
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False -> IF (SalesShptLine.FINDSET) = True
    - Unresolved incoming values: SalesLine2.FINDFIRST
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = False
    - Unresolved incoming values: SalesLine2.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")
- Source: Codeunit825.txt:736
- Table field references:
  - SalesHeader2 -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesLine2 -> Table 37 (Sales Line).Document No. [Field 3, Code20]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesLine2."Document No."
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesLine2."Document No."
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = False -> IF (SalesLine2.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesLine2."Document No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                              SalesHeader."Document Type",                              SalesHeader."No.",                              DOPaymentTransLogEntry)
- Source: Codeunit825.txt:737
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = False -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindValidAuthorizationEntry(                              SalesHeader2."Document Type",                              SalesHeader2."No.",                              DOPaymentTransLogEntry)
- Source: Codeunit825.txt:748
- Table field references:
  - SalesHeader2 -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader2 -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                              SalesHeader."Documen…) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - Incoming path 2: CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                              SalesHeader."Documen…) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - Incoming path 3: CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = False -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                              SalesHeader."Documen…) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CheckSalesDoc

IF condition: BankAccount."Currency Code" <> SalesHeader."Currency Code"
- Source: Codeunit825.txt:411
- Table field references:
  - BankAccount -> Table 270 (Bank Account).Currency Code [Field 22, Code10]
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BankAccount."Currency Code", SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FindCurrencyCode

IF condition: CurrencyCode = ''
- Source: Codeunit825.txt:847
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FinishTransaction

IF condition: DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed
- Source: Codeunit825.txt:833
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Failed - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.Amount <> 0
- Source: Codeunit825.txt:834
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Amount [Field 9, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) = True
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.InitTransaction

IF condition: PaymentSetupLoaded
- Source: Codeunit825.txt:816
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PaymentSetupLoaded
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TestMessageShown AND DOPaymentConnectionSetup."Run in Test Mode"
- Source: Codeunit825.txt:822
- Table field references:
  - DOPaymentConnectionSetup -> Table 825 (DO Payment Connection Setup).Run in Test Mode [Field 4, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PaymentSetupLoaded) = True
    - Unresolved incoming values: TestMessageShown, DOPaymentConnectionSetup."Run in Test Mode"
  - Incoming path 2: IF (PaymentSetupLoaded) = False
    - Unresolved incoming values: TestMessageShown, DOPaymentConnectionSetup."Run in Test Mode"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.VoidSalesDoc

IF condition: VoidDOPaymentTransLogEntry.GET(TransEntryNo)
- Source: Codeunit825.txt:448
- Assignment provenance: path_specific; symbolic only, not evaluated
    - TransEntryNo := DOPaymentIntegrationMgt.VoidPayment(           DOPaymentTransLogEntry,           DOPaymentTransLogEntry."Credit Card No.",           PaymentInfo,           SalesHeader."Document Type",           SalesHeader."No.") (source line 441)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream DOPaymentTransLogEntry."Credit Card No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VoidDOPaymentTransLogEntry."Transaction Result" = VoidDOPaymentTransLogEntry."Transaction Result"::Success
- Source: Codeunit825.txt:449
- Table field references:
  - VoidDOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Success - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VoidDOPaymentTransLogEntry.GET(TransEntryNo)) = True
    - Unresolved incoming values: VoidDOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 905.CompletelyPicked

IF condition: AssemblyLine.FIND('-')
- Source: Codeunit905.txt:633
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.CheckLine

IF condition: TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0
- Source: Page6510.txt:1111
- Table field references:
  - TrackingLine -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingLine."Quantity (Base)", SourceQuantityArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceQuantityArray[1] < 0
- Source: Page6510.txt:1112
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) = True
    - Unresolved incoming values: SourceQuantityArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.SetSource

IF condition: ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecification."Source Subtype") AND NOT (FormRunMode = FormRunMode::"Drop Shipment")
- Source: Page6510.txt:782
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", FormRunMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::"Combined Ship/Rcpt"
- Source: Page6510.txt:796
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False
    - Unresolved incoming values: FormRunMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",            TrackingSpecification."Source Subtype",            TrackingSpecification."Source ID",            TrackingSpecification."Source Prod. Order …
- Source: Page6510.txt:798
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source ID [Field 12, Code20]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Prod. Order Line [Field 14, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Ref. No. [Field 15, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Location Code [Field 3, Code10]
  - TrackingSpecification -> Table 336 (Tracking Specification).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", TrackingSpecification."Source ID", TrackingSpecification."Source Prod. Order Line", TrackingSpecification."Source Ref. No.", TrackingSpecification."Location Code", TrackingSpecification."Item No."
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", TrackingSpecification."Source ID", TrackingSpecification."Source Prod. Order Line", TrackingSpecification."Source Ref. No.", TrackingSpecification."Location Code", TrackingSpecification."Item No."
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", TrackingSpecification."Source ID", TrackingSpecification."Source Prod. Order Line", TrackingSpecification."Source Ref. No.", TrackingSpecification."Location Code", TrackingSpecification."Item No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentSignFactor < 0
- Source: Page6510.txt:818
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 814)
      - Upstream ReservEntry has no tracked assignment on this path
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 814)
      - Upstream ReservEntry has no tracked assignment on this path
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 814)
      - Upstream ReservEntry has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> FormRunMode::Transfer) AND          (TrackingSpecification."Source Subtype" = 1)
- Source: Page6510.txt:845
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, FormRunMode, TrackingSpecification."Source Subtype"
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, FormRunMode, TrackingSpecification."Source Subtype"
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, FormRunMode, TrackingSpecification."Source Subtype"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification.FINDSET
- Source: Page6510.txt:873
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True
    - Unresolved incoming values: TrackingSpecification.FINDSET
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True
    - Unresolved incoming values: TrackingSpecification.FINDSET
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True
    - Unresolved incoming values: TrackingSpecification.FINDSET
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Type" = DATABASE::"Transfer Line"
- Source: Page6510.txt:880
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExcludePostedEntries
- Source: Page6510.txt:884
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True
    - Unresolved incoming values: ExcludePostedEntries
  - Incoming path 2: IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True
    - Unresolved incoming values: ExcludePostedEntries
  - Incoming path 3: IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True
    - Unresolved incoming values: ExcludePostedEntries
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Assembly Line") OR            (TrackingSpecification."Source Type" = DATABASE::"Assembly Header")
- Source: Page6510.txt:885
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> IF (NOT ExcludePostedEntries) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 2: IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> IF (NOT ExcludePostedEntries) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 3: IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> IF (NOT ExcludePostedEntries) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line"
- Source: Page6510.txt:891
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Subtype" = 3
- Source: Page6510.txt:892
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Subtype"
  - Incoming path 2: CASE  -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Subtype"
  - Incoming path 3: CASE  -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Subtype"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::"Drop Shipment"
- Source: Page6510.txt:896
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: CASE  -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormRunMode
  - Incoming path 3: CASE  -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormRunMode
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (TrackingSpecification."Source Subtype" = 0)
- Source: Page6510.txt:903
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE  -> IF (FormRunMode = FormRunMode::"Drop Shipment") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 2: IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE  -> IF (FormRunMode = FormRunMode::"Drop Shipment") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 3: IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE  -> IF (FormRunMode = FormRunMode::"Drop Shipment") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.SynchronizeLinkedSources

IF condition: CurrentSourceRowID = ''
- Source: Page6510.txt:2083
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentSourceRowID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SecondSourceRowID = ''
- Source: Page6510.txt:2085
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSourceRowID = '') = True
    - Unresolved incoming values: SecondSourceRowID
  - Incoming path 2: IF (CurrentSourceRowID = '') = False
    - Unresolved incoming values: SecondSourceRowID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.UpdateUndefinedQty

IF condition: ProdOrderLineHandling
- Source: Page6510.txt:1136
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdOrderLineHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.WriteToDatabase

IF condition: CurrentFormIsOpen
- Source: Page6510.txt:1239
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentFormIsOpen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: Page6510.txt:1243
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineDelete.FIND('-')
- Source: Page6510.txt:1254
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i MOD 100 = 0
- Source: Page6510.txt:1257
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True
    - Unresolved incoming values: i
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True
    - Unresolved incoming values: i
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")
- Source: Page6510.txt:1260
- Table field references:
  - TempItemTrackLineDelete -> Table 336 (Tracking Specification).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True
    - Unresolved incoming values: TempItemTrackLineDelete."Entry No."
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True
    - Unresolved incoming values: TempItemTrackLineDelete."Entry No."
  - Incoming path 3: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = False
    - Unresolved incoming values: TempItemTrackLineDelete."Entry No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)
- Source: Page6510.txt:1272
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True
    - Unresolved incoming values: ModifyLoop, Decrease
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True
    - Unresolved incoming values: ModifyLoop, Decrease
  - Incoming path 3: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True
    - Unresolved incoming values: ModifyLoop, Decrease
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                      (xTempItemTrackingLine."Lot No." <> TempItemTrackLineModify."Lot No.") OR                      (xTempItemTrackingLine."Appl.-from Item Ent…
- Source: Page6510.txt:1274
- Table field references:
  - xTempItemTrackingLine -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
  - TempItemTrackLineModify -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
  - xTempItemTrackingLine -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
  - TempItemTrackLineModify -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
  - xTempItemTrackingLine -> Table 336 (Tracking Specification).Appl.-from Item Entry [Field 5811, Integer]
  - TempItemTrackLineModify -> Table 336 (Tracking Specification).Appl.-from Item Entry [Field 5811, Integer]
  - xTempItemTrackingLine -> Table 336 (Tracking Specification).Appl.-to Item Entry [Field 38, Integer]
  - TempItemTrackLineModify -> Table 336 (Tracking Specification).Appl.-to Item Entry [Field 38, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True
    - Unresolved incoming values: xTempItemTrackingLine."Serial No.", TempItemTrackLineModify."Serial No.", xTempItemTrackingLine."Lot No.", TempItemTrackLineModify."Lot No.", xTempItemTrackingLine."Appl.-from Item Entry", TempItemTrackLineModify."Appl.-from Item Entry", xTempItemTrackingLine."Appl.-to Item Entry", TempItemTrackLineModify."Appl.-to Item Entry"
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True
    - Unresolved incoming values: xTempItemTrackingLine."Serial No.", TempItemTrackLineModify."Serial No.", xTempItemTrackingLine."Lot No.", TempItemTrackLineModify."Lot No.", xTempItemTrackingLine."Appl.-from Item Entry", TempItemTrackLineModify."Appl.-from Item Entry", xTempItemTrackingLine."Appl.-to Item Entry", TempItemTrackLineModify."Appl.-to Item Entry"
  - Incoming path 3: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True
    - Unresolved incoming values: xTempItemTrackingLine."Serial No.", TempItemTrackLineModify."Serial No.", xTempItemTrackingLine."Lot No.", TempItemTrackLineModify."Lot No.", xTempItemTrackingLine."Appl.-from Item Entry", TempItemTrackLineModify."Appl.-from Item Entry", xTempItemTrackingLine."Appl.-to Item Entry", TempItemTrackLineModify."Appl.-to Item Entry"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR                        (TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Invoice (Base)")
- Source: Page6510.txt:1281
- Table field references:
  - TempItemTrackLineInsert.Quantity (Base) Qty. to Handle (Base) Quantity (Base) Qty. to Invoice (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ChangeAlreadyNonSpecificReservations(                          TempItemTrackLineModify,TempItemTrackLineModify."Quantity (Base)" - xTempItemTrackingLine."Quantity (Base)")
- Source: Page6510.txt:1286
- Table field references:
  - TempItemTrackLineModify.Quantity (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = False
    - Unresolved incoming values: TempItemTrackLineModify, TempItemTrackLineModify."Quantity (Base)", xTempItemTrackingLine."Quantity (Base)"
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = False
    - Unresolved incoming values: TempItemTrackLineModify, TempItemTrackLineModify."Quantity (Base)", xTempItemTrackingLine."Quantity (Base)"
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = False
    - Unresolved incoming values: TempItemTrackLineModify, TempItemTrackLineModify."Quantity (Base)", xTempItemTrackingLine."Quantity (Base)"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i MOD 100 = 0
- Source: Page6510.txt:1298
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True
    - Unresolved incoming values: i
  - Incoming path 2: IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True
    - Unresolved incoming values: i
  - Incoming path 3: IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True
    - Unresolved incoming values: i
  - 48 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineInsert.FIND('-')
- Source: Page6510.txt:1303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True
  - Incoming path 2: IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True
  - Incoming path 3: IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i MOD 100 = 0
- Source: Page6510.txt:1306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineInsert.FIND('-')) = True
    - Unresolved incoming values: i
  - Incoming path 2: IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineInsert.FIND('-')) = True
    - Unresolved incoming values: i
  - Incoming path 3: IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineInsert.FIND('-')) = True
    - Unresolved incoming values: i
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")
- Source: Page6510.txt:1308
- Table field references:
  - TempItemTrackLineInsert -> Table 336 (Tracking Specification).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Entry No."
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Entry No."
  - Incoming path 3: IF (CurrentFormIsOpen) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Entry No."
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity (Base)")
- Source: Page6510.txt:1310
- Table field references:
  - TempItemTrackLineInsert -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert, TempItemTrackLineInsert."Quantity (Base)"
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert, TempItemTrackLineInsert."Quantity (Base)"
  - Incoming path 3: IF (CurrentFormIsOpen) = True -> CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert, TempItemTrackLineInsert."Quantity (Base)"
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)
- Source: Page6510.txt:1311
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE  -> IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity …) = True
    - Unresolved incoming values: TempItemTrackLineInsert, ChangeType
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE  -> IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity …) = True
    - Unresolved incoming values: TempItemTrackLineInsert, ChangeType
  - Incoming path 3: IF (CurrentFormIsOpen) = True -> CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE  -> IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity …) = True
    - Unresolved incoming values: TempItemTrackLineInsert, ChangeType
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR                  (TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Invoice (Base)")
- Source: Page6510.txt:1313
- Table field references:
  - TempItemTrackLineInsert.Quantity (Base) Qty. to Handle (Base) Quantity (Base) Qty. to Invoice (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE  -> IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity …) = True -> IF (NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - Incoming path 2: CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE  -> IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity …) = True -> IF (NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - Incoming path 3: CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE  -> IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity …) = True -> IF (NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: Page6510.txt:1326
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTempItemTrackingLine.FIND('-')
- Source: Page6510.txt:1339
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE 
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Page6510.txt:1343
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegisterChange(xTempItemTrackingLine,Rec,ChangeType::Modify,FALSE)
- Source: Page6510.txt:1344
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FIND('-')) = True
    - Unresolved incoming values: xTempItemTrackingLine, Rec, ChangeType
  - Incoming path 2: CASE  -> IF (FIND('-')) = True
    - Unresolved incoming values: xTempItemTrackingLine, Rec, ChangeType
  - Incoming path 3: CASE  -> IF (FIND('-')) = True
    - Unresolved incoming values: xTempItemTrackingLine, Rec, ChangeType
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Page6510.txt:1360
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FIND('-')) = True -> IF (RegisterChange(xTempItemTrackingLine,Rec,ChangeType::Modify,FALSE)) = True -> CASE  -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT BlockCommit
- Source: Page6510.txt:1375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: BlockCommit
  - Incoming path 2: CASE 
    - Unresolved incoming values: BlockCommit
  - Incoming path 3: CASE 
    - Unresolved incoming values: BlockCommit
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 18.CustBlockedErrorMessage

IF condition: Transaction
- Source: Table18.txt:1485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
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

### Table 7319.GetLineStatus

IF condition: "Qty. Put Away" > 0
- Source: Table7319.txt:176
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Put Away" < Quantity
- Source: Table7319.txt:177
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Put Away" > 0) = True
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7321.CalcStatusShptLine

IF condition: (Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")
- Source: Table7321.txt:518
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Shipped" > 0
- Source: Table7321.txt:520
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True
  - Incoming path 2: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")
- Source: Table7321.txt:522
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True -> IF ("Qty. Shipped" > 0) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = False -> IF ("Qty. Shipped" > 0) = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True -> IF ("Qty. Shipped" > 0) = False
    - Unresolved incoming values: Quantity
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Picked" > 0
- Source: Table7321.txt:524
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True -> IF ("Qty. Shipped" > 0) = True -> IF ((Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")) = True
  - Incoming path 2: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = False -> IF ("Qty. Shipped" > 0) = True -> IF ((Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")) = True
  - Incoming path 3: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True -> IF ("Qty. Shipped" > 0) = False -> IF ((Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7332.CalcStatusPutAwayLine

IF condition: (Quantity <> 0) AND (Quantity = "Qty. Put Away")
- Source: Table7332.txt:340
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Put Away" > 0
- Source: Table7332.txt:342
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity <> 0) AND (Quantity = "Qty. Put Away")) = True
  - Incoming path 2: IF ((Quantity <> 0) AND (Quantity = "Qty. Put Away")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7334.CalcStatusPickLine

IF condition: (Quantity <> 0) AND (Quantity = "Qty. Picked")
- Source: Table7334.txt:330
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Picked" > 0
- Source: Table7334.txt:332
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity <> 0) AND (Quantity = "Qty. Picked")) = True
  - Incoming path 2: IF ((Quantity <> 0) AND (Quantity = "Qty. Picked")) = False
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
| Table 50026 — Packing List Line | DELETE | 1 | 1 |
| Table 50032 — Penerimaan Barang Line | DELETE | 1 | 1 |
| Table 5767 — Warehouse Activity Line | DELETE | 11 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 3 | 0 |
| Table 7302 — Bin Content | DELETE | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | DELETE | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | DELETE | 2 | 0 |
| Table 7332 — Whse. Internal Put-away Line | DELETE | 1 | 0 |
| Table 7333 — Whse. Internal Pick Header | DELETE | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | DELETE | 1 | 0 |
| Table 7704 — Item Identifier | DELETE | 1 | 1 |
| Table 901 — Assembly Line | DELETE | 1 | 0 |
| Table 97 — Comment Line | DELETE | 1 | 1 |
| Table 172 — Standard Customer Sales Code | DELETEALL | 1 | 0 |
| Table 222 — Ship-to Address | DELETEALL | 1 | 0 |
| Table 287 — Customer Bank Account | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 1 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 2 | 0 |
| Table 459 — Sales Prepayment % | DELETEALL | 1 | 0 |
| Table 50026 — Packing List Line | DELETEALL | 2 | 1 |
| Table 50032 — Penerimaan Barang Line | DELETEALL | 1 | 1 |
| Table 5717 — Item Cross Reference | DELETEALL | 1 | 0 |
| Table 5767 — Warehouse Activity Line | DELETEALL | 1 | 0 |
| Table 5770 — Warehouse Comment Line | DELETEALL | 5 | 1 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 2 | 0 |
| Table 7002 — Sales Price | DELETEALL | 1 | 0 |
| Table 7004 — Sales Line Discount | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | DELETEALL | 1 | 0 |
| Table 7324 — Whse. Put-away Request | DELETEALL | 3 | 0 |
| Table 7325 — Whse. Pick Request | DELETEALL | 2 | 0 |
| Table 7330 — Bin Content Buffer | DELETEALL | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | DELETEALL | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | DELETEALL | 1 | 0 |
| Table 825 — DO Payment Connection Setup | DELETEALL | 1 | 0 |
| Table 871 — Social Listening Search Topic | DELETEALL | 1 | 0 |
| Table 901 — Assembly Line | DELETEALL | 1 | 0 |
| Table 97 — Comment Line | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 7 | 0 |
| Table 36 — Sales Header | INSERT | 3 | 0 |
| Table 50023 — All_Purpose_Table | INSERT | 1 | 1 |
| Table 50026 — Packing List Line | INSERT | 3 | 1 |
| Table 5766 — Warehouse Activity Header | INSERT | 1 | 0 |
| Table 5767 — Warehouse Activity Line | INSERT | 6 | 0 |
| Table 5770 — Warehouse Comment Line | INSERT | 2 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | INSERT | 1 | 0 |
| Table 5773 — Registered Whse. Activity Line | INSERT | 1 | 0 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 8 | 0 |
| Table 7330 — Bin Content Buffer | INSERT | 1 | 0 |
| Table 7344 — Registered Invt. Movement Hdr. | INSERT | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | INSERT | 1 | 0 |
| Table 7704 — Item Identifier | INSERT | 1 | 1 |
| Table 824 — DO Payment Connection Details | INSERT | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | INSERT | 1 | 0 |
| Table 900 — Assembly Header | INSERT | 1 | 0 |
| Table 901 — Assembly Line | INSERT | 4 | 0 |
| Table 97 — Comment Line | INSERT | 1 | 1 |
| Table 18 — Customer | MODIFY | 5 | 1 |
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 336 — Tracking Specification | MODIFY | 1 | 0 |
| Table 337 — Reservation Entry | MODIFY | 11 | 0 |
| Table 37 — Sales Line | MODIFY | 5 | 1 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 413 — IC Partner | MODIFY | 2 | 0 |
| Table 50025 — Packing List Header | MODIFY | 8 | 1 |
| Table 50026 — Packing List Line | MODIFY | 12 | 1 |
| Table 50031 — Penerimaan Barang Header | MODIFY | 7 | 1 |
| Table 5407 — Prod. Order Component | MODIFY | 1 | 0 |
| Table 5766 — Warehouse Activity Header | MODIFY | 1 | 1 |
| Table 5767 — Warehouse Activity Line | MODIFY | 9 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | MODIFY | 1 | 1 |
| Table 5773 — Registered Whse. Activity Line | MODIFY | 2 | 1 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 6 | 0 |
| Table 7318 — Posted Whse. Receipt Header | MODIFY | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | MODIFY | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | MODIFY | 7 | 1 |
| Table 7321 — Warehouse Shipment Line | MODIFY | 2 | 0 |
| Table 7330 — Bin Content Buffer | MODIFY | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | MODIFY | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | MODIFY | 2 | 0 |
| Table 7333 — Whse. Internal Pick Header | MODIFY | 3 | 0 |
| Table 7334 — Whse. Internal Pick Line | MODIFY | 1 | 0 |
| Table 824 — DO Payment Connection Details | MODIFY | 1 | 0 |
| Table 825 — DO Payment Connection Setup | MODIFY | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | MODIFY | 12 | 0 |
| Table 901 — Assembly Line | MODIFY | 6 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 1 | 1 |
| Table 5767 — Warehouse Activity Line | MODIFYALL | 1 | 0 |
| Table 5940 — Service Item | MODIFYALL | 1 | 0 |
| Table 5965 — Service Contract Header | MODIFYALL | 2 | 0 |
| Table 7302 — Bin Content | MODIFYALL | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | MODIFYALL | 1 | 0 |
| Table 7324 — Whse. Put-away Request | MODIFYALL | 1 | 0 |
| Table 7325 — Whse. Pick Request | MODIFYALL | 4 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 9 | 0 |
| Table 112 — Sales Invoice Header | READ | 6 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 29 | 1 |
| Table 156 — Resource | READ | 1 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 37 | 1 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 25 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 3 | 0 |
| Table 27 — Item | READ | 68 | 1 |
| Table 270 — Bank Account | READ | 1 | 0 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 3 | 0 |
| Table 308 — No. Series | READ | 15 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 14 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 4 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 1 |
| Table 32 — Item Ledger Entry | READ | 74 | 0 |
| Table 336 — Tracking Specification | READ | 60 | 1 |
| Table 337 — Reservation Entry | READ | 256 | 1 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 36 — Sales Header | READ | 13 | 1 |
| Table 37 — Sales Line | READ | 54 | 1 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 10 | 0 |
| Table 4 — Currency | READ | 2 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50025 — Packing List Header | READ | 39 | 1 |
| Table 50026 — Packing List Line | READ | 79 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 18 | 1 |
| Table 50032 — Penerimaan Barang Line | READ | 25 | 1 |
| Table 50049 — Handheld Login | READ | 2 | 1 |
| Table 50064 — Karton | READ | 4 | 1 |
| Table 5050 — Contact | READ | 7 | 0 |
| Table 5054 — Contact Business Relation | READ | 16 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 6 | 0 |
| Table 5404 — Item Unit of Measure | READ | 34 | 1 |
| Table 5405 — Production Order | READ | 6 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 19 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 5 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 2 | 0 |
| Table 5717 — Item Cross Reference | READ | 3 | 0 |
| Table 5723 — Product Group | READ | 2 | 0 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 6 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 3 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 30 | 1 |
| Table 5767 — Warehouse Activity Line | READ | 329 | 1 |
| Table 5769 — Warehouse Setup | READ | 27 | 1 |
| Table 5770 — Warehouse Comment Line | READ | 26 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | READ | 25 | 1 |
| Table 5773 — Registered Whse. Activity Line | READ | 84 | 1 |
| Table 5790 — Shipping Agent Services | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 1 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 3 | 0 |
| Table 5900 — Service Header | READ | 5 | 0 |
| Table 5902 — Service Line | READ | 7 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5940 — Service Item | READ | 2 | 0 |
| Table 5965 — Service Contract Header | READ | 8 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 11 | 1 |
| Table 6504 — Serial No. Information | READ | 14 | 0 |
| Table 6505 — Lot No. Information | READ | 14 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 79 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 132 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7300 — Zone | READ | 2 | 0 |
| Table 7301 — Warehouse Employee | READ | 57 | 1 |
| Table 7302 — Bin Content | READ | 109 | 0 |
| Table 7303 — Bin Type | READ | 6 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 25 | 0 |
| Table 7312 — Warehouse Entry | READ | 51 | 1 |
| Table 7317 — Warehouse Receipt Line | READ | 10 | 0 |
| Table 7318 — Posted Whse. Receipt Header | READ | 5 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 15 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 19 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 108 | 1 |
| Table 7323 — Posted Whse. Shipment Line | READ | 7 | 1 |
| Table 7324 — Whse. Put-away Request | READ | 8 | 0 |
| Table 7325 — Whse. Pick Request | READ | 12 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 14 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7330 — Bin Content Buffer | READ | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | READ | 7 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 53 | 0 |
| Table 7333 — Whse. Internal Pick Header | READ | 6 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 49 | 0 |
| Table 7354 — Bin | READ | 24 | 0 |
| Table 7704 — Item Identifier | READ | 7 | 1 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 824 — DO Payment Connection Details | READ | 4 | 0 |
| Table 825 — DO Payment Connection Setup | READ | 6 | 0 |
| Table 826 — DO Payment Setup | READ | 3 | 0 |
| Table 827 — DO Payment Credit Card | READ | 3 | 0 |
| Table 828 — DO Payment Credit Card Number | READ | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | READ | 20 | 0 |
| Table 83 — Item Journal Line | READ | 4 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 90 — BOM Component | READ | 8 | 0 |
| Table 900 — Assembly Header | READ | 9 | 0 |
| Table 901 — Assembly Line | READ | 44 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 905 — Assembly Setup | READ | 8 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 97 — Comment Line | READ | 12 | 1 |
| Table 98 — General Ledger Setup | READ | 5 | 1 |
| Table 99000754 — Work Center | READ | 1 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 14 — Location | REF | 1 | 0 |
| Table 156 — Resource | REF | 1 | 0 |
| Table 18 — Customer | REF | 5 | 0 |
| Table 210 — Job Journal Line | REF | 4 | 0 |
| Table 246 — Requisition Line | REF | 2 | 0 |
| Table 27 — Item | REF | 3 | 0 |
| Table 32 — Item Ledger Entry | REF | 6 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 26 | 1 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 16 | 1 |
| Table 5401 — Item Variant | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 12 | 0 |
| Table 5407 — Prod. Order Component | REF | 47 | 0 |
| Table 5741 — Transfer Line | REF | 22 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 3 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 8 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 9 | 0 |
| Table 7320 — Warehouse Shipment Header | REF | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 11 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 8 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 7 | 0 |
| Table 7345 — Registered Invt. Movement Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 9 | 0 |
| Table 900 — Assembly Header | REF | 8 | 0 |
| Table 901 — Assembly Line | REF | 27 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 911 — Posted Assembly Line | REF | 3 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 3 | 0 |
| Table 14 — Location | RELATION | 90 | 1 |
| Table 167 — Job | RELATION | 2 | 1 |
| Table 18 — Customer | RELATION | 11 | 1 |
| Table 222 — Ship-to Address | RELATION | 2 | 1 |
| Table 225 — Post Code | RELATION | 6 | 1 |
| Table 23 — Vendor | RELATION | 4 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 46 | 1 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 4 | 1 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 8 | 0 |
| Table 318 — Tax Area | RELATION | 1 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 11 | 1 |
| Table 349 — Dimension Value | RELATION | 11 | 1 |
| Table 36 — Sales Header | RELATION | 1 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 7 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 8 | 1 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5700 — Stockkeeping Unit | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 1 |
| Table 5723 — Product Group | RELATION | 1 | 1 |
| Table 5790 — Shipping Agent Services | RELATION | 3 | 0 |
| Table 5957 — Service Zone | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 7300 — Zone | RELATION | 43 | 0 |
| Table 7301 — Warehouse Employee | RELATION | 5 | 1 |
| Table 7302 — Bin Content | RELATION | 1 | 0 |
| Table 7303 — Bin Type | RELATION | 3 | 0 |
| Table 7304 — Warehouse Class | RELATION | 2 | 0 |
| Table 7305 — Special Equipment | RELATION | 2 | 0 |
| Table 7318 — Posted Whse. Receipt Header | RELATION | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | RELATION | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | RELATION | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | RELATION | 1 | 0 |
| Table 7322 — Posted Whse. Shipment Header | RELATION | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | RELATION | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | RELATION | 1 | 0 |
| Table 7333 — Whse. Internal Pick Header | RELATION | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 18 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 901 — Assembly Line | RELATION | 1 | 0 |
| Table 91 — User Setup | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 99000773 — Family | RELATION | 2 | 0 |
| Table 336 — Tracking Specification | SOURCE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | SOURCE | 2 | 0 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 337 — Reservation Entry | VALIDATE | 18 | 0 |
| Table 37 — Sales Line | VALIDATE | 3 | 1 |
| Table 39 — Purchase Line | VALIDATE | 1 | 0 |
| Table 50026 — Packing List Line | VALIDATE | 12 | 1 |
| Table 50031 — Penerimaan Barang Header | VALIDATE | 3 | 1 |
| Table 5766 — Warehouse Activity Header | VALIDATE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VALIDATE | 10 | 1 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 7320 — Warehouse Shipment Header | VALIDATE | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | VALIDATE | 2 | 0 |
| Table 7331 — Whse. Internal Put-away Header | VALIDATE | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VALIDATE | 1 | 0 |
| Table 7333 — Whse. Internal Pick Header | VALIDATE | 3 | 0 |
| Table 7334 — Whse. Internal Pick Line | VALIDATE | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | VALIDATE | 1 | 0 |
| Table 901 — Assembly Line | VALIDATE | 16 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 14 — Location | VAR | 39 | 1 |
| Table 156 — Resource | VAR | 2 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 14 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 7 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 3 | 0 |
| Table 246 — Requisition Line | VAR | 5 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 27 — Item | VAR | 42 | 1 |
| Table 270 — Bank Account | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 4 | 0 |
| Table 308 — No. Series | VAR | 2 | 1 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 2 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 22 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 45 | 0 |
| Table 337 — Reservation Entry | VAR | 68 | 0 |
| Table 338 — Entry Summary | VAR | 3 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 21 | 1 |
| Table 37 — Sales Line | VAR | 25 | 1 |
| Table 377 — Object Translation | VAR | 2 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 7 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 50023 — All_Purpose_Table | VAR | 2 | 1 |
| Table 50025 — Packing List Header | VAR | 24 | 1 |
| Table 50026 — Packing List Line | VAR | 18 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 10 | 1 |
| Table 50032 — Penerimaan Barang Line | VAR | 6 | 1 |
| Table 50049 — Handheld Login | VAR | 1 | 1 |
| Table 50064 — Karton | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 4 | 0 |
| Table 5054 — Contact Business Relation | VAR | 4 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 6 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 14 | 1 |
| Table 5405 — Production Order | VAR | 3 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 13 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 3 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5717 — Item Cross Reference | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 2 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 6 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 1 | 1 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 18 | 1 |
| Table 5767 — Warehouse Activity Line | VAR | 100 | 1 |
| Table 5769 — Warehouse Setup | VAR | 10 | 1 |
| Table 5770 — Warehouse Comment Line | VAR | 8 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | VAR | 10 | 1 |
| Table 5773 — Registered Whse. Activity Line | VAR | 15 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 6 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 10 | 1 |
| Table 6504 — Serial No. Information | VAR | 6 | 0 |
| Table 6505 — Lot No. Information | VAR | 6 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 9 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 32 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 2 | 0 |
| Table 7301 — Warehouse Employee | VAR | 20 | 1 |
| Table 7302 — Bin Content | VAR | 43 | 0 |
| Table 7303 — Bin Type | VAR | 6 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 14 | 0 |
| Table 7312 — Warehouse Entry | VAR | 16 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 3 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 5 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 13 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 19 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 38 | 1 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 2 | 1 |
| Table 7324 — Whse. Put-away Request | VAR | 4 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 5 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 17 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7330 — Bin Content Buffer | VAR | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | VAR | 7 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 16 | 0 |
| Table 7333 — Whse. Internal Pick Header | VAR | 8 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 21 | 0 |
| Table 7344 — Registered Invt. Movement Hdr. | VAR | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 16 | 0 |
| Table 7704 — Item Identifier | VAR | 5 | 1 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 6 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 824 — DO Payment Connection Details | VAR | 2 | 0 |
| Table 825 — DO Payment Connection Setup | VAR | 6 | 0 |
| Table 826 — DO Payment Setup | VAR | 3 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 3 | 0 |
| Table 828 — DO Payment Credit Card Number | VAR | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | VAR | 38 | 0 |
| Table 83 — Item Journal Line | VAR | 14 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 90 — BOM Component | VAR | 7 | 0 |
| Table 900 — Assembly Header | VAR | 33 | 0 |
| Table 901 — Assembly Line | VAR | 38 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 6 | 0 |
| Table 905 — Assembly Setup | VAR | 3 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 4 | 1 |
| Table 98 — General Ledger Setup | VAR | 3 | 1 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 336 — Tracking Specification | WRITE | 3 | 0 |
| Table 337 — Reservation Entry | WRITE | 21 | 1 |
| Table 36 — Sales Header | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 5 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 50023 — All_Purpose_Table | WRITE | 1 | 1 |
| Table 50025 — Packing List Header | WRITE | 8 | 1 |
| Table 50026 — Packing List Line | WRITE | 18 | 1 |
| Table 50031 — Penerimaan Barang Header | WRITE | 7 | 1 |
| Table 50032 — Penerimaan Barang Line | WRITE | 2 | 1 |
| Table 5407 — Prod. Order Component | WRITE | 1 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5766 — Warehouse Activity Header | WRITE | 2 | 1 |
| Table 5767 — Warehouse Activity Line | WRITE | 28 | 1 |
| Table 5770 — Warehouse Comment Line | WRITE | 7 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | WRITE | 2 | 1 |
| Table 5773 — Registered Whse. Activity Line | WRITE | 3 | 1 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5965 — Service Contract Header | WRITE | 2 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 19 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 10 | 0 |
| Table 7318 — Posted Whse. Receipt Header | WRITE | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | WRITE | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 7 | 1 |
| Table 7321 — Warehouse Shipment Line | WRITE | 4 | 0 |
| Table 7324 — Whse. Put-away Request | WRITE | 4 | 0 |
| Table 7325 — Whse. Pick Request | WRITE | 6 | 0 |
| Table 7330 — Bin Content Buffer | WRITE | 3 | 0 |
| Table 7331 — Whse. Internal Put-away Header | WRITE | 5 | 0 |
| Table 7332 — Whse. Internal Put-away Line | WRITE | 4 | 0 |
| Table 7333 — Whse. Internal Pick Header | WRITE | 5 | 0 |
| Table 7334 — Whse. Internal Pick Line | WRITE | 3 | 0 |
| Table 7344 — Registered Invt. Movement Hdr. | WRITE | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | WRITE | 1 | 0 |
| Table 7704 — Item Identifier | WRITE | 2 | 1 |
| Table 824 — DO Payment Connection Details | WRITE | 2 | 0 |
| Table 825 — DO Payment Connection Setup | WRITE | 2 | 0 |
| Table 829 — DO Payment Trans. Log Entry | WRITE | 13 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 1 | 0 |
| Table 901 — Assembly Line | WRITE | 12 | 0 |
| Table 97 — Comment Line | WRITE | 3 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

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
| Codeunit 7306.Code | CHANGED | Codeunit 7302.CheckBalanceQtyToHandle | MODIFIED_STANDARD |
| Codeunit 7306.Code | CHANGED | Codeunit 7306.UpdateQtyToHandlePlace | ADDED |
| Codeunit 7306.Code | CHANGED | Codeunit 7307.PickFinished | ADDED |
| Codeunit 7306.Code | CHANGED | Codeunit 7307.SetAssigned | ADDED |
| Codeunit 7306.Code | CHANGED | Codeunit 7307.setFromHH | ADDED |
| Codeunit 7306.SetFinish | ADDED | Codeunit 7306.Code | CHANGED |
| Codeunit 7306.setFromHH | ADDED | Codeunit 7306.Code | CHANGED |
| Codeunit 7307.CalcTotalAvailQtyToPick | MODIFIED_STANDARD | Codeunit 7314.CalcLineReservedQtyOnInvt | STANDARD_UNCHANGED |
| Codeunit 7307.CalcTotalAvailQtyToPick | MODIFIED_STANDARD | Codeunit 7314.CalcQtyOnDedicatedBins | STANDARD_UNCHANGED |
| Codeunit 7307.CalcTotalAvailQtyToPick | MODIFIED_STANDARD | Codeunit 7314.CalcReservQtyOnPicksShips | STANDARD_UNCHANGED |
| Codeunit 7307.CheckBinContent | MODIFIED_STANDARD | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Codeunit 7307.CheckLines | MODIFIED_STANDARD | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 7307.Code | MODIFIED_STANDARD | Codeunit 7307.CreateRegActivHeader | CHANGED |
| Codeunit 7307.Code | MODIFIED_STANDARD | Codeunit 7307.RegisterWhseJnlLine | CHANGED |
| Codeunit 7307.CreateRegActivHeader | CHANGED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Codeunit 7307.EnsureAuthorizationOfSourceDoc | MODIFIED_STANDARD | Codeunit 825.AuthorizeSalesDoc | STANDARD_UNCHANGED |
| Codeunit 7307.EnsureAuthorizationOfSourceDoc | MODIFIED_STANDARD | Codeunit 825.IsAuthorizationRequired | STANDARD_UNCHANGED |
| Codeunit 7307.EnsureAuthorizationOfSourceDoc | MODIFIED_STANDARD | Codeunit 825.IsValidPaymentMethod | STANDARD_UNCHANGED |
| Codeunit 7307.PickFinished | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Codeunit 7307.PickFinishedFromRegisteredPick | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Codeunit 7307.RegisterWhseJnlLine | CHANGED | Codeunit 7302.GetBaseUOM | MODIFIED_STANDARD |
| Codeunit 7307.RegisterWhseJnlLine | CHANGED | Codeunit 7307.GetItemUnitOfMeasure2 | MODIFIED_STANDARD |
| Codeunit 7307.RegisterWhseJnlLine | CHANGED | Codeunit 7307.LocationGet | MODIFIED_STANDARD |
| Codeunit 7307.SetAssigned | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Codeunit 7307.UpdateWhseDocHeader | MODIFIED_STANDARD | Table 7331.DeleteRelatedLines | STANDARD_UNCHANGED |
| Codeunit 7307.UpdateWhseDocHeader | MODIFIED_STANDARD | Table 7331.GetDocumentStatus | STANDARD_UNCHANGED |
| Codeunit 7307.UpdateWhseDocHeader | MODIFIED_STANDARD | Table 7333.DeleteRelatedLines | STANDARD_UNCHANGED |
| Codeunit 7307.UpdateWhseDocHeader | MODIFIED_STANDARD | Table 7333.GetDocumentStatus | STANDARD_UNCHANGED |
| Codeunit 7307.UpdateWhseDocHeader | MODIFIED_STANDARD | Table 900.CompletelyPicked | STANDARD_UNCHANGED |
| Codeunit 7307.UpdateWhseIntPickLine | MODIFIED_STANDARD | Table 7334.CalcStatusPickLine | STANDARD_UNCHANGED |
| Codeunit 7307.UpdateWhseIntPutAwayLine | MODIFIED_STANDARD | Table 7332.CalcStatusPutAwayLine | STANDARD_UNCHANGED |
| Codeunit 7307.setFromHH | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Table 5767.SplitLine | CHANGED | Codeunit 7302.CalcCubageAndWeight | MODIFIED_STANDARD |
| Table 5767.SplitLine | CHANGED | Table 5767.GetLocation | MODIFIED_STANDARD |
| Table 7302.CheckDecreaseBinContent | MODIFIED_STANDARD | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Table 7331.DeleteRelatedLines | STANDARD_UNCHANGED | Codeunit 6500.DeleteWhseItemTrkgLines | MODIFIED_STANDARD |
| Table 7333.DeleteRelatedLines | STANDARD_UNCHANGED | Codeunit 6500.DeleteWhseItemTrkgLines | MODIFIED_STANDARD |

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

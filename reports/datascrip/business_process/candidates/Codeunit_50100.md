# NAV Business Process: Codeunit 50100

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50100`
- Maximum call depth: `5`
- Procedures discovered: `144`
- CALL edges: `164`
- Procedures with condition analysis: `144`
- Table metadata loaded: `136`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 144 |
| Call edges | 164 |
| Tables referenced | 121 |
| Unresolved call targets | 0 |
| Table usage DELETE | 2 |
| Table usage DELETEALL | 6 |
| Table usage INSERT | 24 |
| Table usage MODIFY | 13 |
| Table usage MODIFYALL | 1 |
| Table usage READ | 660 |
| Table usage REF | 73 |
| Table usage RELATION | 124 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 142 |
| Table usage VAR | 251 |
| Table usage WRITE | 46 |
| Source effect commit | 8 |
| Source effect error | 56 |
| Source effect exit | 135 |
| Source effect message | 5 |
| Source effect record_filter | 313 |
| Source effect record_lookup | 90 |
| Source effect record_validation | 136 |
| Source effect record_write | 39 |

## 3. Procedure call paths

### Codeunit 50100.AppendDimension

- Depth: 0
- Call path: Codeunit 50100.AppendDimension
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.Approved

- Depth: 0
- Call path: Codeunit 50100.Approved
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50013 | READ | 1 |

**Source-level effects by branch**

- **error** — IF (NOT ExistCurrentApproval(USERID,"LP2B Header"."Current Approval"+"LP2B Header"."Current Approval2"+"LP2B Header"."Current Approval3"+
           "LP2B Header"."Current Approval4") AND  //T24.13
         (GetUserLevelP2B(USERID)<>'ADMINISTRATOR') AND
         NOT IsSkipApproveLevel(GetUserLevelP2B(USERID))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3313` — `ERROR('This document has been approved by other person..');`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3322` — `MESSAGE('Document P2B No : ' + "No." + ' approved succesfully');`

---

### Codeunit 50100.Canceled

- Depth: 0
- Call path: Codeunit 50100.Canceled
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current Approval4")
           AND (GetUserLevelP2B(USERID)<>'ADMINISTRATOR')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3383` — `ERROR('This document has been approved by other person..');`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3400` — `MESSAGE('Document P2B No : ' + "No." + ' canceled succesfully');`

---

### Codeunit 50100.CancelTransaction

- Depth: 0
- Call path: Codeunit 50100.CancelTransaction
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4584` — `CommentLineTemp.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4585` — `CommentLineTemp.SETRANGE("Table Name",CommentLineTemp."Table Name"::P2B);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4586` — `CommentLineTemp.SETRANGE("No.", Rec_P2BHdr."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4587` — `xJumlah := CommentLineTemp.COUNT;`
- **error** — IF (FormCommentSheet.RUNMODAL = ACTION::OK) THEN → IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4597` — `ERROR('Comment Line perlu ditambahkan sebelum Cancel... ');`
- **error** — IF (FormCommentSheet.RUNMODAL = ACTION::OK) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4604` — `ERROR('Cancel dibatalkan..');`

---

### Codeunit 50100.CekNotifikasiSendEmail

- Depth: 0
- Call path: Codeunit 50100.CekNotifikasiSendEmail
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3231` — `EXIT(retVal);`

---

### Codeunit 50100.CheckDeptMAS

- Depth: 0
- Call path: Codeunit 50100.CheckDeptMAS
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50013 | READ | 3 |

**Source-level effects by branch**

- **error** — IF ((p2bh."Department Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4965` — `ERROR('Dept. Code masih kosong');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4970` — `p2b_header.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4971` — `p2b_header.SETFILTER("Department Code",'%1..%2','301','399');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4972` — `p2b_header.SETRANGE("No.",p2bh."No.");`
- **error** — IF (p2b_header.COUNT > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4975` — `ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');`

---

### Codeunit 50100.CheckingHeader

- Depth: 0
- Call path: Codeunit 50100.CheckingHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 4 |

---

### Codeunit 50100.CheckingLine

- Depth: 0
- Call path: Codeunit 50100.CheckingLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 50014 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3760` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3761` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3762` — `LP2BLine.SETFILTER("Item No.",'<>''''');`
- **error** — IF (LP2BLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3765-3769` — `REPEAT
            CASE POption OF
               POption::Quantity :
                  IF LP2BLine.Quantity = 0 THEN
                     ERROR('Quantity Item No : ' + LP2BLine."Item No." + ' must be more than 0 ...');`
- **error** — IF (LP2BLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3770-3772` — `POption::Location :
                  IF LP2BLine."Location Code" = '' THEN
                     ERROR('Location Item No : ' + LP2BLine."Item No." + ' must be fill ...');`
- **record_validation** — IF (LP2BLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3773-3776` — `POption::Owner :
               BEGIN
                 IF tLoc.GET(LP2BLine."Location Code") AND tLoc.Ownership THEN
                    LP2BLine.TESTFIELD(Owner);`
- **record_lookup** — IF (LP2BLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3773-3776` — `POption::Owner :
               BEGIN
                 IF tLoc.GET(LP2BLine."Location Code") AND tLoc.Ownership THEN
                    LP2BLine.TESTFIELD(Owner);`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3782` — `ERROR('P2B Line must be fill...');`

---

### Codeunit 50100.CheckLocationType

- Depth: 0
- Call path: Codeunit 50100.CheckLocationType
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 2 |
| Table 50014 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3424` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3425` — `LP2BLine.SETFILTER("Document No.","Doc No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3426` — `LP2BLine.SETFILTER("Location Code",'<>''''');`
- **record_filter** — IF (LP2BLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3428-3429` — `REPEAT
        LLocation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3430` — `LLocation.SETFILTER(Code,LP2BLine."Location Code");`
- **error** — IF (LLocation.FINDFIRST) THEN → IF (LLocation."Require Pick") THEN → IF (LocationCode='') ELSE → IF (LocationCode <> LP2BLine."Location Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3438` — `ERROR('Only 1 WMS location allowed..')`
- **error** — IF (LLocation.FINDFIRST) THEN → IF (WMS AND NonWMS) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3441` — `ERROR('Only 1 Type of Location Allowed..');`
- **error** — IF (LLocation.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3444` — `ERROR('Location Code %1 Line %2 is not Valid',LP2BLine."Location Code",LP2BLine."Line No.");`

---

### Codeunit 50100.CopyCommentLines

- Depth: 0
- Call path: Codeunit 50100.CopyCommentLines
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5748 | INSERT | 1 |
| Table 97 | INSERT | 1 |
| Table 97 | READ | 9 |
| Table 5748 | WRITE | 1 |
| Table 97 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4507` — `CommentLine.SETRANGE("Table Name",14);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4508` — `CommentLine.SETRANGE("No.",FromNumber);`
- **record_write** — CASE (ToDocumentType) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4520` — `InventoryCommentLine.INSERT;`
- **record_filter** — CASE (ToDocumentType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4524` — `ToCommentLine.SETRANGE("Table Name",13);`
- **record_filter** — CASE (ToDocumentType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4525` — `ToCommentLine.SETRANGE("No.",ToNumber);`
- **record_lookup** — CASE (ToDocumentType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4526` — `JumlahLine := ToCommentLine.COUNT;`
- **record_filter** — CASE (ToDocumentType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4530` — `ToCommentLine.RESET;`
- **record_write** — CASE (ToDocumentType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4536` — `ToCommentLine.INSERT;`

---

### Codeunit 50100.CreateLog

- Depth: 0
- Call path: Codeunit 50100.CreateLog
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50054 | INSERT | 1 |
| Table 50054 | READ | 3 |
| Table 50054 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:550-551` — `WITH Rec DO BEGIN
        LP2BLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:552` — `LP2BLog.SETRANGE("P2B No.", "No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:553` — `LP2BLog.SETFILTER(Reason,'STEP');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:568` — `LP2BLog.INSERT;`

---

### Codeunit 50100.CreateLogEmail

- Depth: 0
- Call path: Codeunit 50100.CreateLogEmail
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50054 | INSERT | 1 |
| Table 50054 | READ | 3 |
| Table 50054 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2928` — `LP2BLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2929` — `LP2BLog.SETRANGE("P2B No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2932` — `LP2BLog.SETFILTER(Reason,'EMAIL');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2959` — `LP2BLog.INSERT;`

---

### Codeunit 50100.CreateLogLine

- Depth: 0
- Call path: Codeunit 50100.CreateLogLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.ExistCurrentApproval

- Depth: 0
- Call path: Codeunit 50100.ExistCurrentApproval
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:791-793` — `FOR LVi_Counter := 1 TO LVi_Count DO
         IF SELECTSTR(LVi_Counter,PCurrentApprovals) = PUserID THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:794` — `EXIT(FALSE);`

---

### Codeunit 50100.ExistLocationCode

- Depth: 0
- Call path: Codeunit 50100.ExistLocationCode
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (PVariant) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:205-208` — `FOR LVi_Counter := 1 TO LVi_CountLocationCode DO
         BEGIN
            IF PLocationCode = SELECTSTR(LVi_Counter,PVariantLocationCode) THEN
               EXIT(TRUE);`
- **exit** — IF (LRespCenter.GET(PRespCenter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:215-218` — `FOR LVi_Counter := 1 TO LVi_CountLocationCode DO
         BEGIN
            IF PLocationCode = SELECTSTR(LVi_Counter,LRespCenter."P2B Location Code") THEN
               EXIT(TRUE);`

---

### Codeunit 50100.ExistOwnershipCode

- Depth: 0
- Call path: Codeunit 50100.ExistOwnershipCode
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (PVariant) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:496-499` — `FOR LVi_Counter := 1 TO LVi_CountOwnershipCode DO
         BEGIN
            IF POwnershipCode = SELECTSTR(LVi_Counter,PVariantOwnershipCode) THEN
               EXIT(TRUE);`
- **exit** — IF (LRespCenter.GET(PRespCenter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:506-509` — `FOR LVi_Counter := 1 TO LVi_CountOwnershipCode DO
         BEGIN
            IF POwnershipCode = SELECTSTR(LVi_Counter,LRespCenter."P2B Ownership Code") THEN
               EXIT(TRUE);`

---

### Codeunit 50100.ExistUserID

- Depth: 0
- Call path: Codeunit 50100.ExistUserID
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3257-3260` — `FOR LVi_Counter := 1 TO LVi_CountUserID DO
      BEGIN
        IF PUserID = SELECTSTR(LVi_Counter,PStrUserID) THEN
          EXIT(TRUE);`

---

### Codeunit 50100.ExistUserLevel

- Depth: 0
- Call path: Codeunit 50100.ExistUserLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3247` — `EXIT(LVb_Found);`

---

### Codeunit 50100.Fn_CheckP2BNotifByProdGrp

- Depth: 0
- Call path: Codeunit 50100.Fn_CheckP2BNotifByProdGrp
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50052 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4842` — `Rec_P2BSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4843` — `Rec_P2BSetup.SETRANGE(Type, Rec_P2BSetup.Type::"User Level");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4844` — `Rec_P2BSetup.SETRANGE(Code, Cod_UsrLv);`
- **exit** — IF (Rec_P2BSetup.FINDFIRST) THEN → IF (Rec_P2BSetup."P2B Notification by Prod. Grp") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4847` — `EXIT(TRUE)`
- **exit** — IF (Rec_P2BSetup.FINDFIRST) THEN → IF (Rec_P2BSetup."P2B Notification by Prod. Grp") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4849` — `EXIT(FALSE);`
- **exit** — IF (Rec_P2BSetup.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4851` — `EXIT(FALSE);`

---

### Codeunit 50100.Fn_GetP2BMexApprovalFilter

- Depth: 0
- Call path: Codeunit 50100.Fn_GetP2BMexApprovalFilter
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50057 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4860` — `Rec_P2BMEXApprovalSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4861` — `Rec_P2BMEXApprovalSetup.SETRANGE("Responsibility Center", Cod_Owner);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4862` — `Rec_P2BMEXApprovalSetup.SETRANGE("User Level", Cod_P2BUserLevel);`

---

### Codeunit 50100.Fn_GetSvrName

- Depth: 0
- Call path: Codeunit 50100.Fn_GetSvrName
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 2000000110 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4651` — `ActiveSession.SETRANGE("Session ID",SESSIONID);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4652` — `ActiveSession.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4658` — `EXIT(MyServerName);`

---

### Codeunit 50100.GetAllUserEmailInWorkflow

- Depth: 0
- Call path: Codeunit 50100.GetAllUserEmailInWorkflow
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LVi_Counter = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1129` — `Rec_UserSetup.GET(GVarUserID);`

---

### Codeunit 50100.GetCountSeparator

- Depth: 0
- Call path: Codeunit 50100.GetCountSeparator
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:232` — `EXIT(Result);`

---

### Codeunit 50100.GetDeptCodeByP2BLine

- Depth: 0
- Call path: Codeunit 50100.GetDeptCodeByP2BLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50014 | READ | 3 |
| Table 50017 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4667` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4668` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4669` — `LP2BLine.SETFILTER("Item No.",'<>%1','');`
- **exit** — IF (LP2BLine.FINDFIRST) THEN → IF (LItem.GET(LP2BLine."Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4674` — `EXIT(LItem."Global Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4677` — `EXIT('');`

---

### Codeunit 50100.GetDeptCodeByP2BNo

- Depth: 0
- Call path: Codeunit 50100.GetDeptCodeByP2BNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50013 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4808` — `LP2BHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4809` — `LP2BHeader.SETFILTER("No.",PDocNo);`
- **exit** — IF (LP2BHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4811` — `EXIT(LP2BHeader."Department Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4812` — `EXIT('');`

---

### Codeunit 50100.GetDeptCodeByRespCenter

- Depth: 0
- Call path: Codeunit 50100.GetDeptCodeByRespCenter
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (PRespCenter='DIVISI IV') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:254` — `EXIT('104');`
- **exit** — IF (PRespCenter='DIVISI IX') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:255` — `EXIT('109-A|109-B');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:257` — `LRespCenter.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:258` — `LRespCenter.SETFILTER(Code,PRespCenter);`
- **exit** — IF (LRespCenter.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:260` — `EXIT(LRespCenter."Global Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:261` — `EXIT('');`

---

### Codeunit 50100.GetEmail

- Depth: 0
- Call path: Codeunit 50100.GetEmail
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | READ | 2 |
| Table 91 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3057` — `Rec_UserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3058` — `Rec_UserSetup.SETRANGE("User ID", PUserID);`
- **exit** — IF (Rec_UserSetup.FINDFIRST) THEN → IF (Rec_UserSetup."P2B User Email" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3061` — `EXIT(Rec_UserSetup."P2B User Email")`
- **error** — IF (Rec_UserSetup.FINDFIRST) THEN → IF (Rec_UserSetup."P2B User Email" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3063` — `ERROR(Text50000,PUserID);`
- **record_filter** — IF (Rec_UserSetup.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3065` — `Rec_Salesperson.RESET;`
- **record_filter** — IF (Rec_UserSetup.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3066` — `Rec_Salesperson.SETRANGE(Code, PUserID);`
- **exit** — IF (Rec_UserSetup.FINDFIRST) ELSE → IF (Rec_Salesperson.FINDFIRST) THEN → IF (Rec_Salesperson."E-Mail" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3069` — `EXIT(Rec_Salesperson."E-Mail")`
- **error** — IF (Rec_UserSetup.FINDFIRST) ELSE → IF (Rec_Salesperson.FINDFIRST) THEN → IF (Rec_Salesperson."E-Mail" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3071` — `ERROR(Text50002,PUserID);`
- **error** — IF (Rec_UserSetup.FINDFIRST) ELSE → IF (Rec_Salesperson.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3073` — `ERROR(Text50001,PUserID);`

---

### Codeunit 50100.GetEmailUserP2BTransaction

- Depth: 0
- Call path: Codeunit 50100.GetEmailUserP2BTransaction
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50054 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3132` — `LP2BLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3133` — `LP2BLog.SETRANGE("P2B No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3134` — `LP2BLog.SETFILTER(Reason,'%1','EMAIL');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3135` — `LP2BLog.SETRANGE(Status,PStatus);`
- **exit** — IF (LP2BLog.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3137` — `EXIT(GetEmail(LP2BLog."User ID"));`

---

### Codeunit 50100.GetFlagBySystemFromDocNo

- Depth: 0
- Call path: Codeunit 50100.GetFlagBySystemFromDocNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50013 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3149` — `LP2BHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3150` — `LP2BHeader.SETFILTER("No.",PDocNo);`
- **exit** — IF (LP2BHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3152` — `EXIT(LP2BHeader."Flag System");`

---

### Codeunit 50100.GetHistoryRecordByUserID

- Depth: 0
- Call path: Codeunit 50100.GetHistoryRecordByUserID
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50013 | READ | 3 |
| Table 50054 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4919` — `LP2BHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4920` — `LP2BHeader.SETFILTER(Status,'CLOSE|CANCEL');`
- **record_write** — IF (LP2BHeader.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4923` — `TmpP2BHeader.DELETEALL;`
- **record_filter** — IF (LP2BHeader.FINDSET) THEN → IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH','AQ','AD','SSN'])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4930` — `LP2BLog.RESET;`
- **record_filter** — IF (LP2BHeader.FINDSET) THEN → IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH','AQ','AD','SSN'])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4931` — `LP2BLog.SETFILTER("P2B No.",LP2BHeader."No.");`
- **record_filter** — IF (LP2BHeader.FINDSET) THEN → IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH','AQ','AD','SSN'])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4932` — `LP2BLog.SETFILTER(Reason,'EMAIL');`
- **record_filter** — IF (LP2BHeader.FINDSET) THEN → IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH','AQ','AD','SSN'])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4933` — `LP2BLog.SETFILTER("User ID",USERID);`
- **record_write** — IF (LP2BHeader.FINDSET) THEN → IF (AppendData) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4945` — `TmpP2BHeader.INSERT;`

---

### Codeunit 50100.GetNextStep

- Depth: 0
- Call path: Codeunit 50100.GetNextStep
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50056 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — IF (CurrentStep = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1251` — `Rec_P2BWorkflowLine.RESET;`
- **record_filter** — IF (CurrentStep = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1252` — `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- **exit** — IF (CurrentStep = '') THEN → IF (Rec_P2BWorkflowLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1255` — `EXIT(Rec_P2BWorkflowLine."User Level");`
- **exit** — IF (CurrentStep = '') THEN → IF (Rec_P2BWorkflowLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1258` — `EXIT('');`
- **record_filter** — IF (CurrentStep = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1261` — `Rec_P2BWorkflowLine.RESET;`
- **record_filter** — IF (CurrentStep = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1262` — `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- **exit** — IF (CurrentStep = '') ELSE → IF (Rec_P2BWorkflowLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1276` — `EXIT(Rec_P2BWorkflowLine."User Level");`
- **exit** — IF (CurrentStep = '') ELSE → IF (Rec_P2BWorkflowLine.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1280` — `EXIT('');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1284` — `EXIT('');`

---

### Codeunit 50100.GetP2BNotificationBySubGroup

- Depth: 0
- Call path: Codeunit 50100.GetP2BNotificationBySubGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4684` — `LRespCenter.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4685` — `LRespCenter.SETFILTER(Code,PRespCenter);`
- **exit** — IF (LRespCenter.FIND('-')) THEN → IF (LRespCenter."P2B Notification by Prod. Grp") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4688` — `EXIT(1)`
- **exit** — IF (LRespCenter.FIND('-')) THEN → IF (LRespCenter."P2B Notification by Prod. Grp") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4690` — `EXIT(0);`

---

### Codeunit 50100.GetP2BSupervisorGlobal

- Depth: 0
- Call path: Codeunit 50100.GetP2BSupervisorGlobal
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4820` — `LRespCenter.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4821` — `LRespCenter.SETFILTER(Code,PRespCenter);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4834` — `EXIT('');`

---

### Codeunit 50100.GetPriorStep

- Depth: 0
- Call path: Codeunit 50100.GetPriorStep
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50056 | READ | 6 |

**Source-level effects by branch**

- **error** — IF (CurrentStep = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1182` — `ERROR('The Current Step cannot be blank');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1184` — `Rec_P2BWorkflowLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1185` — `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1186` — `Rec_P2BWorkflowLine.SETRANGE("User Level", CurrentStep);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1190` — `Rec_P2BWorkflowLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1191` — `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1192` — `Rec_P2BWorkflowLine.SETFILTER("Sequence No.", '<%1', Int_CurrentSeq);`
- **exit** — IF (Rec_P2BWorkflowLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1195` — `EXIT(Rec_P2BWorkflowLine."User Level");`
- **error** — IF (Rec_P2BWorkflowLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1197` — `ERROR('The Current Step is the first step, there is no prior step');`

---

### Codeunit 50100.GetQuantityAvailable

- Depth: 0
- Call path: Codeunit 50100.GetQuantityAvailable
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 54

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 5 |
| Table 37 | READ | 6 |
| Table 39 | READ | 6 |
| Table 50013 | READ | 11 |
| Table 50014 | READ | 11 |
| Table 5741 | READ | 6 |
| Table 5902 | READ | 5 |
| Table 5913 | READ | 5 |
| Table 83 | READ | 8 |

**Source-level effects by branch**

- **exit** — IF ((PLocationCode = '') OR (PItemNo = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3555` — `EXIT(0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3565` — `LItemLedgerEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3566` — `LItemLedgerEntry.SETCURRENTKEY("Item No.","Location Code","Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3567` — `LItemLedgerEntry.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3568` — `LItemLedgerEntry.SETFILTER("Location Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3574` — `LP2BHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3575` — `LP2BHeader.SETCURRENTKEY(Status,"Posting To","From Location","To Location");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3576` — `LP2BHeader.SETFILTER(Status,'%1|%2|%3',LP2BHeader.Status::Open,LP2BHeader.Status::Release,LP2BHeader.Status::Approve);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3578` — `LP2BHeader.SETRANGE("Posting To",LP2BHeader."Posting To"::"Item Journal");`
- **record_filter** — IF (LP2BHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3580-3581` — `REPEAT
         LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3582` — `LP2BLine.SETCURRENTKEY("Document No.","Item No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3583` — `LP2BLine.SETFILTER("Document No.",LP2BHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3584` — `LP2BLine.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3585` — `LP2BLine.SETFILTER("Location Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3592` — `LP2BHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3593` — `LP2BHeader.SETCURRENTKEY(Status,"Posting To","From Location","To Location");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3594` — `LP2BHeader.SETFILTER(Status,'%1|%2|%3',LP2BHeader.Status::Open,LP2BHeader.Status::Release,LP2BHeader.Status::Approve);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3596` — `LP2BHeader.SETRANGE("Posting To",LP2BHeader."Posting To"::"Transfer Order",LP2BHeader."Posting To"::Loan);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3597` — `LP2BHeader.SETFILTER("From Location",PLocationCode);`
- **record_filter** — IF (LP2BHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3599-3600` — `REPEAT
         LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3601` — `LP2BLine.SETCURRENTKEY("Document No.","Item No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3602` — `LP2BLine.SETFILTER("Document No.",LP2BHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3603` — `LP2BLine.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3610` — `LSalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3611` — `LSalesLine.SETCURRENTKEY("Document Type","Document No.","Location Code","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3612` — `LSalesLine.SETRANGE("Document Type",LSalesLine."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3613` — `LSalesLine.SETFILTER("No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3614` — `LSalesLine.SETFILTER("Location Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3620` — `LPurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3621` — `LPurchLine.SETCURRENTKEY("Document Type","Document No.","Location Code","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3622` — `LPurchLine.SETRANGE("Document Type",LPurchLine."Document Type"::"Return Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3623` — `LPurchLine.SETFILTER("No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3624` — `LPurchLine.SETFILTER("Location Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3630` — `LServiceInvLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3631` — `LServiceInvLine.SETCURRENTKEY("Document Type","Customer No.","No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3632` — `LServiceInvLine.SETFILTER("No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3633` — `LServiceInvLine.SETFILTER("Location Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3639` — `LLoaner.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3640` — `LLoaner.SETCURRENTKEY("Location Code","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3641` — `LLoaner.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3642` — `LLoaner.SETFILTER("Location Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3648` — `LTransferLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3649-3650` — `LTransferLine.SETCURRENTKEY("Transfer-from Code",Status,
      "Derived From Line No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3651` — `LTransferLine.SETRANGE("Derived From Line No.",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3652` — `LTransferLine.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3653` — `LTransferLine.SETFILTER("Transfer-from Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3659` — `LItemJurnalLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3660-3661` — `LItemJurnalLine.SETCURRENTKEY("Journal Template Name","Entry Type",
      "Quantity (Base)","Item No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3662` — `LItemJurnalLine.SETFILTER("Journal Template Name",'<>PHYS. INVE');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3663` — `LItemJurnalLine.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3664` — `LItemJurnalLine.SETRANGE("Entry Type",LItemJurnalLine."Entry Type"::"Negative Adjmt.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3665` — `LItemJurnalLine.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3666` — `LItemJurnalLine.SETFILTER("Location Code",PLocationCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3675` — `EXIT(LQtyAvailable);`

---

### Codeunit 50100.GetTextDefaultFirstStep

- Depth: 0
- Call path: Codeunit 50100.GetTextDefaultFirstStep
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:516` — `EXIT(TextDefaultFirstStep);`

---

### Codeunit 50100.GetTextStatusApprove

- Depth: 0
- Call path: Codeunit 50100.GetTextStatusApprove
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:345` — `EXIT(TextStatusApprove);`

---

### Codeunit 50100.GetTextStatusCancel

- Depth: 0
- Call path: Codeunit 50100.GetTextStatusCancel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:340` — `EXIT(TextStatusCancel);`

---

### Codeunit 50100.GetTextStatusClose

- Depth: 0
- Call path: Codeunit 50100.GetTextStatusClose
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:350` — `EXIT(TextStatusClose);`

---

### Codeunit 50100.GetTextStatusOpen

- Depth: 0
- Call path: Codeunit 50100.GetTextStatusOpen
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:330` — `EXIT(TextStatusOpen);`

---

### Codeunit 50100.GetTextStatusRelease

- Depth: 0
- Call path: Codeunit 50100.GetTextStatusRelease
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:335` — `EXIT(TextStatusRelease);`

---

### Codeunit 50100.GetTextValueColor

- Depth: 0
- Call path: Codeunit 50100.GetTextValueColor
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4955` — `EXIT(TextValueColor);`

---

### Codeunit 50100.GetUserApproval

- Depth: 0
- Call path: Codeunit 50100.GetUserApproval
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 26

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50056 | READ | 3 |
| Table 5714 | READ | 2 |
| Table 91 | READ | 12 |

**Source-level effects by branch**

- **exit** — IF (CurrentStep = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2646` — `EXIT('');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2647` — `UserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2648-2651` — `WITH WorkflowP2B DO
      BEGIN
         //Ganti ke p2b workflow line
         gRec_TempP2BWFLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2652` — `gRec_TempP2BWFLine.SETRANGE("P2B Workflow ID", "P2B Workflow ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2653` — `gRec_TempP2BWFLine.SETRANGE("User Level", CurrentStep);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2654` — `gRec_TempP2BWFLine.SETRANGE("Step Ctr", gInt_GlobalCtr);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2655` — `gRec_TempP2BWFLine.FINDFIRST;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2657` — `Rec_P2BWorkflowLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2658` — `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", "P2B Workflow ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2659` — `Rec_P2BWorkflowLine.SETRANGE("Sequence No.", gRec_TempP2BWFLine."Sequence No.");`
- **record_filter** — IF (Rec_P2BWorkflowLine.FINDFIRST) THEN → CASE (Rec_P2BWorkflowLine."P2B Responsibility Type") = Rec_P2BWorkflowLine."P2B Responsibility Type"::Requester (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2665` — `UserSetup.SETRANGE("P2B Resp. Ctr. Filter",Requester);`
- **record_filter** — IF (Rec_P2BWorkflowLine.FINDFIRST) THEN → CASE (Rec_P2BWorkflowLine."P2B Responsibility Type") = Rec_P2BWorkflowLine."P2B Responsibility Type"::Owner (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2670` — `UserSetup.SETRANGE("P2B Resp. Ctr. Filter",Owner);`
- **record_filter** — IF (Rec_P2BWorkflowLine.FINDFIRST) THEN → CASE (Rec_P2BWorkflowLine."P2B Responsibility Type") = Rec_P2BWorkflowLine."P2B Responsibility Type"::Confirmation (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2675` — `UserSetup.SETRANGE("P2B Resp. Ctr. Filter",Confirmation);`
- **record_filter** — IF (LVs_GroupLevel = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2719` — `UserSetup.SETFILTER("P2B User Level",Cod_UserLvFilter);`
- **record_filter** — IF (LVs_GroupLevel = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2724` — `LRespCenter.RESET;`
- **record_filter** — IF (LVs_GroupLevel = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2725` — `LRespCenter.SETRANGE(Code,LVs_GroupLevel);`
- **error** — IF (LVs_GroupLevel = '') ELSE → IF (STRPOS(LVs_UserLevel,',') > 0) THEN → IF (LVi_CountUserLevel > 3) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2757` — `ERROR('Maximum Level in Step is 3');`
- **record_filter** — IF (LVs_GroupLevel = '') ELSE → IF (STRPOS(LVs_UserLevel,',') > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2782` — `UserSetup.SETFILTER("P2B User Level",P2BUserLevelFilter);`
- **record_filter** — IF (LVs_GroupLevel = '') ELSE → IF (STRPOS(LVs_UserLevel,',') > 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2786` — `UserSetup.SETFILTER("P2B User Level",Cod_P2BUserLvFilter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2795` — `UserSetup.SETFILTER("P2B User Level",LVs_UserLevel);`
- **error** — IF (LVb_Found = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2800` — `ERROR('User Level in STEP ' + LVs_UserLevel + ' is not defined');`
- **exit** — IF (UserSetup.FINDFIRST) THEN → IF (UserSetup.COUNT = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2826` — `EXIT(UserSetup."User ID");`
- **record_lookup** — IF (UserSetup.FINDFIRST) THEN → IF (UserSetup.COUNT = 1) ELSE → IF (UserSetup.COUNT > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2868` — `UserSetup.FINDSET;`
- **exit** — IF (UserSetup.FINDFIRST) THEN → IF (UserSetup.COUNT = 1) ELSE → IF (UserSetup.COUNT > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2890` — `EXIT(LVs_UserID);`
- **error** — IF (UserSetup.FINDFIRST) THEN → IF (UserSetup.COUNT = 1) ELSE → IF (UserSetup.COUNT > 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2893` — `ERROR('User does not exist.');`
- **error** — IF (UserSetup.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2896` — `ERROR('User Level : ' + LVs_UserLevel + ' not defined ');`

---

### Codeunit 50100.GetUserApprovalFromList

- Depth: 0
- Call path: Codeunit 50100.GetUserApprovalFromList
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 74

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50014 | READ | 18 |
| Table 50054 | READ | 15 |
| Table 50056 | READ | 4 |
| Table 91 | READ | 36 |

**Source-level effects by branch**

- **record_filter** — IF (CurrentStep <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1376` — `Rec_P2BWorkflowSetupLine.RESET;`
- **record_filter** — IF (CurrentStep <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1377` — `Rec_P2BWorkflowSetupLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- **record_filter** — IF (CurrentStep <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1378` — `Rec_P2BWorkflowSetupLine.SETRANGE("Sequence No.", gInt_NextStepSeqNo);`
- **record_filter** — IF (CurrentStep <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1379` — `Rec_P2BWorkflowSetupLine.SETRANGE("User Level", CurrentStep);`
- **record_lookup** — IF (CurrentStep <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1380` — `Rec_P2BWorkflowSetupLine.FINDFIRST;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1388` — `LP2BLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1394` — `LP2BLog.SETFILTER("P2B No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1395` — `LP2BLog.SETFILTER(Reason,'EMAIL');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1396` — `LP2BLog.SETFILTER(Status,'<>%1',LP2BLog.Status::Open);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1397` — `LP2BLog.SETFILTER("Next Step",'%1',Cod_StepSummary);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1398` — `LP2BLog.SETRANGE("Sequence No.", gInt_NextStepSeqNo);`
- **record_filter** — IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1401` — `LP2BLog.SETFILTER("User Email", '<>%1', '');`
- **exit** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1522` — `EXIT(LVs_Result);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1526` — `LP2BLine.RESET;`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1527` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1528` — `LP2BLine.SETFILTER("Item No.",'<>''''');`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1533` — `LP2BLine.FINDFIRST;`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1542` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1547` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1564` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1569` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1579` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1584` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **exit** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1665` — `EXIT(LVs_Result);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1669` — `LP2BLine.RESET;`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1670` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1671` — `LP2BLine.SETFILTER("Item No.",'<>''''');`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1675` — `LP2BLine.SETFILTER("User ID Responsibility",LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1682` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1687` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1703` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1708` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1718` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1723` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1735` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1740` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1753` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1758` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **exit** — IF (STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1843` — `EXIT(LVs_Result);`
- **record_lookup** — IF (LVb_AddDetail) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1852` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LVb_AddDetail) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1857` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **error** — IF (PResult = 'EMAIL') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1867` — `ERROR('Tidak ada user approval dalam list informasi document P2B');`
- **record_filter** — IF (LP2BLog.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1873` — `LP2BLog.RESET;`
- **record_filter** — IF (LP2BLog.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1878` — `LP2BLog.SETFILTER("P2B No.",PDocNo);`
- **record_filter** — IF (LP2BLog.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1879` — `LP2BLog.SETFILTER(Reason,'EMAIL');`
- **record_filter** — IF (LP2BLog.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1880` — `LP2BLog.SETFILTER(Status,'<>%1',LP2BLog.Status::Open);`
- **record_filter** — IF (LP2BLog.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1882` — `LP2BLog.SETRANGE("Line No.",0,MaxLineNo);`
- **exit** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1950` — `EXIT(LVs_Result);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1954` — `LP2BLine.RESET;`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1955` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1959` — `LP2BLine.SETFILTER("User ID Responsibility",LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1966` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1971` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1987` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1992` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2002` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2007` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2018` — `LP2BLine.RESET;`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2019` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2023` — `LP2BLine.SETFILTER("User ID Responsibility",LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2030` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2035` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2051` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2056` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2066` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2071` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2083` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2088` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2101` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2106` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LVb_AddDetail) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2126` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LVb_AddDetail) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2131` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **error** — IF (PResult = 'EMAIL') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2141` — `ERROR('Tidak ada user approval dalam list informasi document P2B');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2143` — `EXIT(LVs_Result);`

---

### Codeunit 50100.GetUserEmail

- Depth: 0
- Call path: Codeunit 50100.GetUserEmail
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (PUserID <> '') THEN → IF (Rec_UserSetup.GET(PUserID)) THEN → IF (Rec_UserSetup."P2B User Email" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2569` — `EXIT(Rec_UserSetup."P2B User Email")`
- **error** — IF (PUserID <> '') THEN → IF (Rec_UserSetup.GET(PUserID)) THEN → IF (Rec_UserSetup."P2B User Email" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2571` — `ERROR(Text50000,PUserID);`
- **error** — IF (PUserID <> '') THEN → IF (Rec_UserSetup.GET(PUserID)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2573` — `ERROR(Text50001,PUserID);`

---

### Codeunit 50100.GetUserFlagBySystem

- Depth: 0
- Call path: Codeunit 50100.GetUserFlagBySystem
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3159` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3160` — `LUserSetup.SETFILTER("User ID",PUserID);`
- **exit** — IF (LUserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3162` — `EXIT(LUserSetup."P2B Flag System");`

---

### Codeunit 50100.GetUserIDByLevelP2BRespCenter

- Depth: 0
- Call path: Codeunit 50100.GetUserIDByLevelP2BRespCenter
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4698` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4699` — `LUserSetup.SETFILTER("P2B Resp. Ctr. Filter",PRespCenter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4700` — `LUserSetup.SETFILTER("P2B User Level",PUserLevel);`
- **exit** — IF (LUserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4702` — `EXIT(LUserSetup."User ID");`

---

### Codeunit 50100.GetUserLevel

- Depth: 0
- Call path: Codeunit 50100.GetUserLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.GetUserLevelP2B

- Depth: 0
- Call path: Codeunit 50100.GetUserLevelP2B
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:481` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:482` — `LUserSetup.SETRANGE("User ID",PUserID);`
- **exit** — IF (LUserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:484` — `EXIT(LUserSetup."P2B User Level");`

---

### Codeunit 50100.GetUserName

- Depth: 0
- Call path: Codeunit 50100.GetUserName
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | READ | 1 |
| Table 2000000120 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2615` — `User.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2616` — `User.SETRANGE("User Name",PUserID);`
- **exit** — IF (User.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2618` — `EXIT(UPPERCASE(User."Full Name"))`
- **exit** — IF (User.FINDFIRST) ELSE → IF (Salesperson.GET(PUserID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2621` — `EXIT(UPPERCASE(Salesperson.Name));`

---

### Codeunit 50100.GetUserNameRequesterP2B

- Depth: 0
- Call path: Codeunit 50100.GetUserNameRequesterP2B
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50054 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3119` — `LP2BLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3120` — `LP2BLog.SETRANGE("P2B No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3121` — `LP2BLog.SETFILTER(Reason,'%1','EMAIL');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3122` — `LP2BLog.SETRANGE(Status,PStatus);`
- **exit** — IF (LP2BLog.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3124` — `EXIT(LP2BLog."User ID");`

---

### Codeunit 50100.GetUserP2BRespCenter

- Depth: 0
- Call path: Codeunit 50100.GetUserP2BRespCenter
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:471` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:472` — `LUserSetup.SETFILTER("User ID",PUserID);`
- **exit** — IF (LUserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:474` — `EXIT(LUserSetup."P2B Resp. Ctr. Filter");`

---

### Codeunit 50100.GetUserP2BSupervisor

- Depth: 0
- Call path: Codeunit 50100.GetUserP2BSupervisor
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4798` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4799` — `LUserSetup.SETFILTER("User ID",PUserID);`
- **exit** — IF (LUserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4801` — `EXIT(LUserSetup."P2B Supervisor By Sub Group");`

---

### Codeunit 50100.HasStepSubstitution

- Depth: 0
- Call path: Codeunit 50100.HasStepSubstitution
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (PStep = LStepSubstitution) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4723` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4727` — `EXIT(FALSE);`

---

### Codeunit 50100.InitializeApproveLevel

- Depth: 0
- Call path: Codeunit 50100.InitializeApproveLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializeFirstStepMandatory

- Depth: 0
- Call path: Codeunit 50100.InitializeFirstStepMandatory
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializeGlobalLevel

- Depth: 0
- Call path: Codeunit 50100.InitializeGlobalLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializePostingLevel

- Depth: 0
- Call path: Codeunit 50100.InitializePostingLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializeRespCenterOwner

- Depth: 0
- Call path: Codeunit 50100.InitializeRespCenterOwner
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializeRespHasNoLocation

- Depth: 0
- Call path: Codeunit 50100.InitializeRespHasNoLocation
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializeSkipApproveLevel

- Depth: 0
- Call path: Codeunit 50100.InitializeSkipApproveLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializeStepSubstitution

- Depth: 0
- Call path: Codeunit 50100.InitializeStepSubstitution
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializeSubGroupLevel

- Depth: 0
- Call path: Codeunit 50100.InitializeSubGroupLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializeSupervisorLevel

- Depth: 0
- Call path: Codeunit 50100.InitializeSupervisorLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializeUserID

- Depth: 0
- Call path: Codeunit 50100.InitializeUserID
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (PUserLevel = GlobalLevel[LVi_Counter]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:749` — `UserSetup.RESET;`
- **record_filter** — IF (PUserLevel = GlobalLevel[LVi_Counter]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:750` — `UserSetup.SETFILTER("P2B Resp. Ctr. Filter",PRespCenter);`
- **record_filter** — IF (PUserLevel = GlobalLevel[LVi_Counter]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:751` — `UserSetup.SETFILTER("P2B User Level",'<>%1',GlobalLevel[LVi_Counter]);`
- **error** — IF (PUserLevel = GlobalLevel[LVi_Counter]) THEN → IF (UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:763` — `ERROR('User ID P2B not defined for Global Level ' + GlobalLevel[LVi_Counter]);`
- **error** — IF (PUserLevel = GlobalLevel[LVi_Counter]) THEN → IF (UserSetup.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:766` — `ERROR('User ID P2B not defined for Responsibility Center ' + PRespCenter);`

---

### Codeunit 50100.InitializeUserLevel

- Depth: 0
- Call path: Codeunit 50100.InitializeUserLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializeWorkflow

- Depth: 0
- Call path: Codeunit 50100.InitializeWorkflow
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializeWorkflowStep

- Depth: 0
- Call path: Codeunit 50100.InitializeWorkflowStep
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50056 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:842` — `gRec_TempP2BWFLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:843` — `gRec_TempP2BWFLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:846` — `Rec_P2BWorkflowSetupLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:847` — `Rec_P2BWorkflowSetupLine.SETRANGE("P2B Workflow ID", Rec."P2B Workflow ID");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:858` — `gRec_TempP2BWFLine.INSERT;`

---

### Codeunit 50100.IsApproveLevel

- Depth: 0
- Call path: Codeunit 50100.IsApproveLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3495-3497` — `FOR LVi_Counter := 1 TO ARRAYLEN(ApproveLevel) DO
         IF PLevel = ApproveLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3498` — `EXIT(FALSE);`

---

### Codeunit 50100.IsBackOffice

- Depth: 0
- Call path: Codeunit 50100.IsBackOffice
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (LRespCtr.GET(RespCtrCode)) THEN → IF (LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::"Back Office") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:419` — `EXIT(TRUE)`
- **exit** — IF (LRespCtr.GET(RespCtrCode)) THEN → IF (LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::"Back Office") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:421` — `EXIT(FALSE)`
- **exit** — IF (LRespCtr.GET(RespCtrCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:424` — `EXIT(FALSE);`

---

### Codeunit 50100.IsCrossDivisi

- Depth: 0
- Call path: Codeunit 50100.IsCrossDivisi
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (P2BHeader.Owner='') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:368` — `EXIT(FALSE);`
- **exit** — IF (P2BHeader.Owner= P2BHeader.Requester) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:370` — `EXIT(FALSE);`
- **exit** — IF (IsDivisi(P2BHeader.Owner) OR IsDivisi(P2BHeader.Requester)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:373` — `EXIT(TRUE)`
- **exit** — IF (IsDivisi(P2BHeader.Owner) OR IsDivisi(P2BHeader.Requester)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:375` — `EXIT(FALSE);`

---

### Codeunit 50100.IsDivisi

- Depth: 0
- Call path: Codeunit 50100.IsDivisi
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:382` — `LRespCtr.GET(RespCtrCode);`
- **exit** — IF (LRespCtr."P2B Resp. Owner") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:384` — `EXIT(TRUE)`
- **exit** — IF (LRespCtr."P2B Resp. Owner") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:386` — `EXIT(FALSE);`

---

### Codeunit 50100.IsFirstStepMandatory

- Depth: 0
- Call path: Codeunit 50100.IsFirstStepMandatory
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3408-3410` — `FOR LVi_Counter := 1 TO ARRAYLEN(FirstStepMandatory) DO
         IF PFirstStep = FirstStepMandatory[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3411` — `EXIT(FALSE);`

---

### Codeunit 50100.IsKPC

- Depth: 0
- Call path: Codeunit 50100.IsKPC
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 1 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LRespCtr.GET(RespCtrCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:440` — `Rec_UserSetup.GET(PUserID);`
- **exit** — IF (LRespCtr.GET(RespCtrCode)) THEN → IF ((LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::KPC) AND (Rec_UserSetup."P2B Sub Dept. Filter" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:443` — `EXIT(TRUE)`
- **exit** — IF (LRespCtr.GET(RespCtrCode)) THEN → IF ((LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::KPC) AND (Rec_UserSetup."P2B Sub Dept. Filter" <> '')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:445` — `EXIT(FALSE)`
- **exit** — IF (LRespCtr.GET(RespCtrCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:448` — `EXIT(FALSE);`

---

### Codeunit 50100.IsMoreThanOneSubDept

- Depth: 0
- Call path: Codeunit 50100.IsMoreThanOneSubDept
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50014 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4762` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4763` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4764` — `LP2BLine.SETFILTER("Item No.",'<>''''');`

---

### Codeunit 50100.IsMoreThanOneSubGroup

- Depth: 0
- Call path: Codeunit 50100.IsMoreThanOneSubGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50014 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4738` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4739` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4740` — `LP2BLine.SETFILTER("Item No.",'<>''''');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4753` — `EXIT(LJumlahSubGroup > 1);`

---

### Codeunit 50100.IsOwner

- Depth: 0
- Call path: Codeunit 50100.IsOwner
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (PRespCenterOwner = GetUserP2BRespCenter(PUserID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:392` — `EXIT(TRUE)`
- **exit** — IF (PRespCenterOwner = GetUserP2BRespCenter(PUserID)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:394` — `EXIT(FALSE);`

---

### Codeunit 50100.IsPostingLevel

- Depth: 0
- Call path: Codeunit 50100.IsPostingLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3505-3507` — `FOR LVi_Counter := 1 TO ARRAYLEN(PostingLevel) DO
         IF PLevel = PostingLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3508` — `EXIT(FALSE);`

---

### Codeunit 50100.IsRespCenterHasNoLocation

- Depth: 0
- Call path: Codeunit 50100.IsRespCenterHasNoLocation
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (PRangeLocationCode<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:189` — `EXIT(TRUE)`
- **exit** — IF (PRangeLocationCode<>'') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:191` — `EXIT(FALSE);`

---

### Codeunit 50100.IsRespCenterOwner

- Depth: 0
- Call path: Codeunit 50100.IsRespCenterOwner
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (LRespCenter.GET(PRespCenter)) THEN → IF (LRespCenter."P2B Resp. Owner") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:316` — `EXIT(TRUE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:318-322` — `FOR LVi_Counter := 1 TO ARRAYLEN(RespCenterOwner) DO
         IF PRespCenter = RespCenterOwner[LVi_Counter] THEN
         BEGIN
            IF LRespCenter.GET(PRespCenter) THEN
               PDeptCode := LRespCenter."Global Dimension 1 Code";`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:323` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:325` — `EXIT(FALSE);`

---

### Codeunit 50100.IsSalesAdmin

- Depth: 0
- Call path: Codeunit 50100.IsSalesAdmin
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((LevelUserID IN ['SALES ADMIN CIKARANG','SALES ADMIN PLG','SALES ADMIN 18BD','SALES ADMIN STR'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:404` — `EXIT(TRUE)`
- **exit** — IF ((LevelUserID IN ['SALES ADMIN CIKARANG','SALES ADMIN PLG','SALES ADMIN 18BD','SALES ADMIN STR'])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:406` — `EXIT(FALSE);`

---

### Codeunit 50100.IsSkipApproveLevel

- Depth: 0
- Call path: Codeunit 50100.IsSkipApproveLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3516` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3517` — `LUserSetup.SETFILTER("User ID",USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3518` — `LUserSetup.SETRANGE("P2B Force Approve Level",TRUE);`
- **exit** — IF (LUserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3520` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3522-3524` — `FOR LVi_Counter := 1 TO ARRAYLEN(SkipApproveLevel) DO
         IF PLevel = SkipApproveLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3525` — `EXIT(FALSE);`

---

### Codeunit 50100.IsSpesialPerson

- Depth: 0
- Call path: Codeunit 50100.IsSpesialPerson
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((GetUserLevelP2B(PUserID) IN
      ['MIS MANAGER',
      'HRO MANAGER',
      'FINANCE MANAGER',
      'NON CANON DIREKTUR',
      'SALES DIREKTUR',
      'PRESIDEN DIREKTUR',
      'DIV_DIR',
      'CHAIRMAN'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:462` — `EXIT(TRUE)`
- **exit** — IF ((GetUserLevelP2B(PUserID) IN
      ['MIS MANAGER',
      'HRO MANAGER',
      'FINANCE MANAGER',
      'NON CANON DIREKTUR',
      'SALES DIREKTUR',
      'PRESIDEN DIREKTUR',
      'DIV_DIR',
      'CHAIRMAN'])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:464` — `EXIT(FALSE);`

---

### Codeunit 50100.IsSubGroupLevel

- Depth: 0
- Call path: Codeunit 50100.IsSubGroupLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4787-4789` — `FOR LVi_Counter := 1 TO ARRAYLEN(SubGroupLevel) DO
         IF PLevel = SubGroupLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4790` — `EXIT(FALSE);`

---

### Codeunit 50100.IsSupervisorLevel

- Depth: 0
- Call path: Codeunit 50100.IsSupervisorLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:778-780` — `FOR LVi_Counter := 1 TO ARRAYLEN(SupervisorLevel) DO
         IF PLevel = SupervisorLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:781` — `EXIT(FALSE);`

---

### Codeunit 50100.LocationWMS

- Depth: 0
- Call path: Codeunit 50100.LocationWMS
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4083` — `LLocation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4084` — `LLocation.SETFILTER(Code,LocationCode);`
- **exit** — IF (LLocation.FINDFIRST) THEN → IF (LLocation.Ownership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4088` — `EXIT(TRUE)`
- **exit** — IF (LLocation.FINDFIRST) THEN → IF (LLocation.Ownership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4090` — `EXIT(FALSE)`
- **error** — IF (LLocation.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4093` — `ERROR('Location Code %1 not Found...',LocationCode);`

---

### Codeunit 50100.Posted

- Depth: 0
- Call path: Codeunit 50100.Posted
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **error** — IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current Approval4")
           AND (GetUserLevelP2B(USERID)<>'ADMINISTRATOR')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3697` — `ERROR('This document has been approved by other person..');`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3749` — `COMMIT;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3751` — `MESSAGE('Document P2B No. : %1 posted succesfully. Posted Doc No. : %2', "No.", Rec."Posted Doc No.");`

---

### Codeunit 50100.PostingItemJournal

- Depth: 0
- Call path: Codeunit 50100.PostingItemJournal
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 45

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | DELETEALL | 1 |
| Table 83 | INSERT | 1 |
| Table 97 | INSERT | 3 |
| Table 83 | MODIFY | 1 |
| Table 233 | READ | 1 |
| Table 352 | READ | 1 |
| Table 50014 | READ | 5 |
| Table 83 | READ | 9 |
| Table 97 | READ | 4 |
| Table 98 | READ | 1 |
| Table 83 | VALIDATE | 14 |
| Table 83 | WRITE | 3 |
| Table 97 | WRITE | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3927` — `LGenLedgSetup.FINDFIRST;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3928-3931` — `WITH Rec DO
      BEGIN
         //FDR 13Okt2010
         LOldItemJnlLine.SETFILTER("P2B Document No.",Rec."No.");`
- **record_write** — IF (LOldItemJnlLine.COUNT<>0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3933` — `LOldItemJnlLine.DELETEALL;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3934` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3935` — `LOldItemJnlLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3939` — `LOldItemJnlLine.SETFILTER("P2B Document No.",'<>''''');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3940` — `LOldItemJnlLine.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3941` — `LOldItemJnlLine.SETRANGE("Journal Batch Name","Journal Batch Name");`
- **record_filter** — IF (LOldItemJnlLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3944` — `LP2BLine.RESET;`
- **record_filter** — IF (LOldItemJnlLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3945` — `LP2BLine.SETFILTER("Document No.",LOldItemJnlLine."P2B Document No.");`
- **error** — IF (LOldItemJnlLine.FIND('-')) THEN → IF (LP2BLine.FIND('-')) THEN → IF (LP2BLine.Status = LP2BLine.Status::Close) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3949` — `ERROR('%1 belum terposting..',LOldItemJnlLine."Document No.")`
- **error** — IF (LOldItemJnlLine.FIND('-')) THEN → IF (LP2BLine.FIND('-')) THEN → IF (LP2BLine.Status = LP2BLine.Status::Close) ELSE → IF (LP2BLine.Status=LP2BLine.Status::Release) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3951-3952` — `ERROR('%1 gagal Posting, Item Journal No. %2 harap dihapus terlebih dahulu..',
                  LOldItemJnlLine."P2B Document No.",LOldItemJnlLine."Document No.")`
- **error** — IF (LOldItemJnlLine.FIND('-')) THEN → IF (LP2BLine.FIND('-')) THEN → IF (LP2BLine.Status = LP2BLine.Status::Close) ELSE → IF (LP2BLine.Status=LP2BLine.Status::Release) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3954` — `ERROR('Hubungi MIS untuk pengecekan Error 1...');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3959` — `ItemJnlBatch.GET("Journal Template Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3960` — `LOldItemJnlLine.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3961` — `LOldItemJnlLine.SETRANGE("Journal Batch Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3964` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3965` — `LP2BLine.SETFILTER("Document No.",Rec."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3971` — `LItemJnlLine.VALIDATE("P2B Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3980` — `LItemJnlLine.VALIDATE("Line No.",LVi_MaxLine);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3981` — `LItemJnlLine.VALIDATE("Entry Type",LItemJnlLine."Entry Type"::"Negative Adjmt.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3982` — `LItemJnlLine.VALIDATE("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3983` — `LItemJnlLine.VALIDATE("Item No.",LP2BLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3984` — `LItemJnlLine.VALIDATE("Unit of Measure Code",LP2BLine."Unit of Measure");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3985` — `LItemJnlLine.VALIDATE("Location Code",LP2BLine."Location Code");`
- **record_validation** — IF (LP2BLine.Owner<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3987` — `LItemJnlLine.VALIDATE(Owner, LP2BLine.Owner);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3990` — `LItemJnlLine.VALIDATE(Quantity,LP2BLine.Quantity);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3991` — `LItemJnlLine.INSERT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3992` — `LItemJnlLine.VALIDATE("Salespers./Purch. Code","Salesperson Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3993` — `LItemJnlLine.VALIDATE("Shortcut Dimension 1 Code","Department Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3994` — `LItemJnlLine.VALIDATE("Shortcut Dimension 2 Code","Area Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3997` — `LItemJnlLine.VALIDATE("Flag Interdivision", "Flag Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3998` — `LItemJnlLine.VALIDATE("No. PO Interdivision", "No. PO Interdivision");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4002` — `LItemJnlLine.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4009` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4039` — `FromCommentLineJnl.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4040` — `FromCommentLineJnl.SETRANGE("Table Name", 13);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4041` — `FromCommentLineJnl.SETRANGE("No.", LDocNo);`
- **record_lookup** — IF (FromCommentLineJnl.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4043` — `JumlahLine := FromCommentLineJnl.COUNT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4046` — `ToCommentLineJnl.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4053` — `ToCommentLineJnl.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4056` — `ToCommentLineJnl.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4063` — `ToCommentLineJnl.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4066` — `ToCommentLineJnl.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4073` — `ToCommentLineJnl.INSERT;`

---

### Codeunit 50100.PostingLoan

- Depth: 0
- Call path: Codeunit 50100.PostingLoan
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 50

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5740 | INSERT | 1 |
| Table 5741 | INSERT | 1 |
| Table 5740 | MODIFY | 1 |
| Table 5741 | MODIFY | 1 |
| Table 313 | READ | 1 |
| Table 50014 | READ | 3 |
| Table 5740 | READ | 1 |
| Table 5741 | READ | 5 |
| Table 5740 | VALIDATE | 27 |
| Table 5741 | VALIDATE | 10 |
| Table 5740 | WRITE | 2 |
| Table 5741 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4374` — `InvtSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4375-4379` — `WITH Rec DO
      BEGIN
         IF LTrfHeader.FIND('+') THEN
         BEGIN
            LNoSeries := LTrfHeader."No. Series";`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4388` — `LTrfHeader.VALIDATE("P2B Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4389` — `LTrfHeader.VALIDATE("Posting Date",TODAY);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4390` — `LTrfHeader.VALIDATE("Loan Due Date","Loan Due Date");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4392` — `LTrfHeader.INSERT(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4393` — `LTrfHeader.VALIDATE("Transfer-from Code","From Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4394` — `LTrfHeader.VALIDATE("Transfer-to Code","To Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4395` — `LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4396` — `LTrfHeader.VALIDATE("To Location Ownership","To Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4398` — `LTrfHeader.VALIDATE("In-Transit Code","Transit Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4400` — `LTrfHeader.VALIDATE("Loan Type","Loan Type");`
- **record_validation** — IF ("Loan-to Customer No."<> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4402` — `LTrfHeader.VALIDATE("Loan-to Customer No.","Loan-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4403` — `LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");`
- **record_validation** — IF ("Area Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4405` — `LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4406` — `LTrfHeader.VALIDATE("Salesperson Code","Salesperson Code");`
- **record_validation** — IF ("Purchaser Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4408` — `LTrfHeader.VALIDATE("Purchaser Code","Purchaser Code");`
- **record_validation** — IF ("Ship-to Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4412` — `LTrfHeader.VALIDATE("Ship-to Code","Ship-to Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4415` — `LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4416` — `LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4417` — `LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4418` — `LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4419` — `LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4420` — `LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4421` — `LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4424` — `LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4428` — `LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4431` — `LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4432` — `LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4435` — `LTrfHeader.VALIDATE("Ex Loan No.","Ex Loan No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4437` — `LTrfHeader.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4441` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4443` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4444` — `LP2BLine.SETFILTER("Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4449` — `LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4450` — `LTrfLine.VALIDATE("Line No.",LVi_LineNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4451` — `LTrfLine.VALIDATE("Item No.",LP2BLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4452` — `LTrfLine.VALIDATE(Description,LP2BLine.Description);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4455` — `LTrfLine.VALIDATE("Transfer-from Code","From Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4456` — `LTrfLine.VALIDATE("Transfer-to Code","To Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4457` — `LTrfLine.VALIDATE("From Location Ownership","From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4458` — `LTrfLine.VALIDATE("To Location Ownership","To Location Ownership");`
- **record_validation** — IF (LP2BLine.Owner <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4460` — `LTrfLine.VALIDATE(Owner,LP2BLine.Owner);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4461` — `LTrfLine.VALIDATE(Quantity,LP2BLine.Quantity);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4464` — `LTrfLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4466` — `LTrfLine2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4467` — `LTrfLine2.SETFILTER("Document No.",LTrfHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4468` — `LTrfLine2.SETFILTER("Item No.",LP2BLine."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4469` — `LTrfLine2.SETFILTER("Line No.",FORMAT(LVi_LineNo));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4474` — `LTrfLine2.MODIFY;`

---

### Codeunit 50100.PostingOwnerTransfer

- Depth: 0
- Call path: Codeunit 50100.PostingOwnerTransfer
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 39

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50037 | DELETEALL | 1 |
| Table 50037 | INSERT | 2 |
| Table 50014 | READ | 6 |
| Table 50036 | READ | 2 |
| Table 50037 | READ | 10 |
| Table 50037 | VALIDATE | 16 |
| Table 50037 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4109-4111` — `WITH Rec DO
      BEGIN
         LOldOwnTransfer.SETFILTER("P2B Document No.","No.");`
- **record_write** — IF (LOldOwnTransfer.COUNT<>0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4113` — `LOldOwnTransfer.DELETEALL;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4114` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4118` — `LOldOwnTransfer.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4120` — `LOldOwnTransfer.SETRANGE("Journal Batch Name",OwnJnlBatchName);`
- **record_filter** — IF (LOldOwnTransfer.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4123` — `LP2BLine.RESET;`
- **record_filter** — IF (LOldOwnTransfer.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4124` — `LP2BLine.SETFILTER("Document No.",LOldOwnTransfer."P2B Document No.");`
- **error** — IF (LOldOwnTransfer.FIND('-')) THEN → IF (LP2BLine.FIND('-')) THEN → IF (LP2BLine.Status=LP2BLine.Status::Close) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4128` — `ERROR('%1 belum terposting..',LOldOwnTransfer."Document No.")`
- **error** — IF (LOldOwnTransfer.FIND('-')) THEN → IF (LP2BLine.FIND('-')) THEN → IF (LP2BLine.Status=LP2BLine.Status::Close) ELSE → IF (LP2BLine.Status=LP2BLine.Status::Release) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4130-4131` — `ERROR('%1 gagal Posting, Item Journal No. %2 harap dihapus terlebih dahulu..',
                  LOldOwnTransfer."P2B Document No.",LOldOwnTransfer."Document No.")`
- **error** — IF (LOldOwnTransfer.FIND('-')) THEN → IF (LP2BLine.FIND('-')) THEN → IF (LP2BLine.Status=LP2BLine.Status::Close) ELSE → IF (LP2BLine.Status=LP2BLine.Status::Release) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4133` — `ERROR('Hubungi MIS untuk pengecekan Error 2...');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4137` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4138` — `LP2BLine.SETFILTER("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4139` — `LP2BLine.SETFILTER("Item No.",'<>''''');`
- **record_filter** — IF (LP2BLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4141-4142` — `REPEAT
            LOldOwnTransfer.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4143` — `LOldOwnTransfer.SETRANGE("Journal Batch Name",OwnJnlBatchName);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4147` — `LOwnTransfer.VALIDATE("P2B Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4148` — `LOwnTransfer.VALIDATE("Journal Batch Name",OwnJnlBatchName);`
- **record_lookup** — IF (LOwnTransfer."Journal Batch Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4154` — `tOJB.FINDFIRST`
- **record_lookup** — IF (LOwnTransfer."Journal Batch Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4156` — `tOJB.GET(LOwnTransfer."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4158` — `tOT.SETRANGE("Journal Batch Name", LOwnTransfer."Journal Batch Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4181` — `LOwnTransfer.VALIDATE("Line No.",LVi_MaxLine);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4182` — `LOwnTransfer.VALIDATE("Item No.",LP2BLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4183` — `LOwnTransfer.VALIDATE("Unit of Measure Code",LP2BLine."Unit of Measure");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4184` — `LOwnTransfer.VALIDATE("Location Code","From Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4186` — `LOwnTransfer.VALIDATE("Transfer-from Owner","From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4187` — `LOwnTransfer.VALIDATE(Quantity,LP2BLine.Quantity);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4188` — `LOwnTransfer.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4190` — `LOldOwnTransfer.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4191` — `LOldOwnTransfer.SETRANGE("Journal Batch Name",OwnJnlBatchName);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4196` — `LOwnTransfer.VALIDATE("P2B Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4197` — `LOwnTransfer.VALIDATE("Journal Batch Name",OwnJnlBatchName);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4205` — `LOwnTransfer.VALIDATE("Line No.",LVi_MaxLine);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4206` — `LOwnTransfer.VALIDATE("Item No.",LP2BLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4207` — `LOwnTransfer.VALIDATE("Unit of Measure Code",LP2BLine."Unit of Measure");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4208` — `LOwnTransfer.VALIDATE("Location Code","To Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4210` — `LOwnTransfer.VALIDATE("Transfer-to Owner", "To Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4211` — `LOwnTransfer.VALIDATE(Quantity,LP2BLine.Quantity);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4212` — `LOwnTransfer.INSERT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4218` — `COMMIT;`

---

### Codeunit 50100.PostingTransferOrder

- Depth: 0
- Call path: Codeunit 50100.PostingTransferOrder
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 45

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5740 | INSERT | 1 |
| Table 5741 | INSERT | 1 |
| Table 5740 | MODIFY | 1 |
| Table 5741 | MODIFY | 1 |
| Table 313 | READ | 1 |
| Table 50014 | READ | 3 |
| Table 5740 | READ | 1 |
| Table 5741 | READ | 8 |
| Table 5741 | REF | 1 |
| Table 5740 | VALIDATE | 22 |
| Table 5741 | VALIDATE | 10 |
| Table 5740 | WRITE | 2 |
| Table 5741 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4239` — `InvtSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4240-4245` — `WITH Rec DO
      BEGIN

         IF LTrfHeader.FIND('+') THEN
         BEGIN
            LNoSeries := LTrfHeader."No. Series";`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4256` — `LTrfHeader.VALIDATE("P2B Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4257` — `LTrfHeader.VALIDATE("Posting Date",TODAY);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4260` — `LTrfHeader.VALIDATE("Salesperson Code","Salesperson Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4264` — `LTrfHeader.INSERT(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4265` — `LTrfHeader.VALIDATE("Transfer-from Code","From Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4266` — `LTrfHeader.VALIDATE("Transfer-to Code","To Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4268` — `LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4269` — `LTrfHeader.VALIDATE("To Location Ownership","To Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4272` — `LTrfHeader.VALIDATE("Salesperson Code", "Salesperson Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4275` — `LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4278` — `LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4279` — `LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4280` — `LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4281` — `LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4282` — `LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4283` — `LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4286` — `LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4287` — `LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4290` — `LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4291` — `LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4294` — `LTrfHeader.VALIDATE("In-Transit Code","Transit Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4295` — `LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4296` — `LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4297` — `LTrfHeader.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4301` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4303` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4304` — `LP2BLine.SETFILTER("Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4309` — `LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4310` — `LTrfLine.VALIDATE("Line No.",LVi_LineNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4311` — `LTrfLine.VALIDATE("Item No.",LP2BLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4312` — `LTrfLine.VALIDATE(Description,LP2BLine.Description);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4315` — `LTrfLine.VALIDATE("Transfer-from Code","From Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4316` — `LTrfLine.VALIDATE("Transfer-to Code","To Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4317` — `LTrfLine.VALIDATE("From Location Ownership","From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4318` — `LTrfLine.VALIDATE("To Location Ownership","To Location Ownership");`
- **record_validation** — IF (LP2BLine.Owner <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4320` — `LTrfLine.VALIDATE(Owner,LP2BLine.Owner);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4321` — `LTrfLine.VALIDATE(Quantity,LP2BLine.Quantity);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4322` — `LTrfLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4325` — `LTrfLine2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4326` — `LTrfLine2.SETFILTER("Document No.",LTrfHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4327` — `LTrfLine2.SETFILTER("Item No.",LP2BLine."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4328` — `LTrfLine2.SETFILTER("Line No.",FORMAT(LVi_LineNo));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:4333` — `LTrfLine2.MODIFY;`

---

### Codeunit 50100.PostingTransferOrderWMS

- Depth: 0
- Call path: Codeunit 50100.PostingTransferOrderWMS
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 45

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5740 | INSERT | 1 |
| Table 5741 | INSERT | 1 |
| Table 5740 | MODIFY | 1 |
| Table 5741 | MODIFY | 1 |
| Table 313 | READ | 1 |
| Table 50014 | READ | 3 |
| Table 5740 | READ | 1 |
| Table 5741 | READ | 5 |
| Table 5740 | VALIDATE | 23 |
| Table 5741 | VALIDATE | 9 |
| Table 5740 | WRITE | 2 |
| Table 5741 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3796` — `InvtSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3797-3801` — `WITH Rec DO
      BEGIN
         IF LTrfHeader.FIND('+') THEN
         BEGIN
            LNoSeries := LTrfHeader."No. Series";`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3811` — `LTrfHeader.VALIDATE("P2B Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3812` — `LTrfHeader.VALIDATE("Posting Date","Posting Date");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3813` — `LTrfHeader.INSERT(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3815` — `LTrfHeader.VALIDATE("Transfer-from Code",LocationCode);`
- **record_validation** — IF ("From Location Ownership" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3817` — `LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3818` — `LTrfHeader.VALIDATE("Transfer-to Code",InvtSetup."P2B Location Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3819` — `LTrfHeader.VALIDATE("In-Transit Code",'TRANSIT');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3820` — `LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3821` — `LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3824` — `LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3825` — `LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3826` — `LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3827` — `LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3828` — `LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3829` — `LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3830` — `LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3834` — `LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3837` — `LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3838` — `LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3842` — `LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3845` — `LTrfHeader.VALIDATE("Transfer to Item Journal",TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3846` — `LTrfHeader.VALIDATE("Journal Template Name",Rec."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3847` — `LTrfHeader.VALIDATE("Journal Batch Name",Rec."Journal Batch Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3848` — `LTrfHeader.VALIDATE("Gen. Bus. Posting Group",Rec."Gen. Bus. Posting Group");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3849` — `LTrfHeader.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3853` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3855` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3856` — `LP2BLine.SETFILTER("Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3861` — `LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3862` — `LTrfLine.VALIDATE("Line No.",LVi_LineNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3863` — `LTrfLine.VALIDATE("Item No.",LP2BLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3866` — `LTrfLine.VALIDATE("Transfer-from Code",LocationCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3867` — `LTrfLine.VALIDATE("Transfer-to Code",InvtSetup."P2B Location Code");`
- **record_validation** — IF (LP2BLine.Owner <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3869` — `LTrfLine.VALIDATE(Owner,LP2BLine.Owner)`
- **record_validation** — IF (LP2BLine.Owner <> '') ELSE → IF (LTrfHeader."From Location Ownership" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3871` — `LTrfLine.VALIDATE(Owner,LTrfHeader."From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3872` — `LTrfLine.VALIDATE(Description,LP2BLine.Description);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3873` — `LTrfLine.VALIDATE(Quantity,LP2BLine.Quantity);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3874` — `LTrfLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3876` — `LTrfLine2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3877` — `LTrfLine2.SETFILTER("Document No.",LTrfHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3878` — `LTrfLine2.SETFILTER("Item No.",LP2BLine."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3879` — `LTrfLine2.SETFILTER("Line No.",FORMAT(LVi_LineNo));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3884` — `LTrfLine2.MODIFY;`

---

### Codeunit 50100.ProcessWorkflow

- Depth: 0
- Call path: Codeunit 50100.ProcessWorkflow
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 313 | READ | 1 |
| Table 50055 | READ | 8 |
| Table 50056 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:981` — `InvtSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:990` — `WorkflowP2B.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:991` — `WorkflowP2B.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:992` — `WorkflowP2B.SETRANGE(Requester,Requester);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:993` — `WorkflowP2B.SETRANGE("Sub Dept. Requester",Variant);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:994` — `WorkflowP2B.SETRANGE(Owner,Owner);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:995` — `WorkflowP2B.SETRANGE("Sub Dept. Owner","Variant Owner");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:996` — `WorkflowP2B.SETRANGE(Confirmation, Confirmation);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:997` — `WorkflowP2B.SETRANGE("Warehouse Code","Warehouse Code");`
- **record_filter** — IF (WorkflowP2B.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1006` — `WorkflowP2BLine.RESET;`
- **record_filter** — IF (WorkflowP2B.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1007` — `WorkflowP2BLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- **error** — IF (WorkflowP2B.FINDFIRST) THEN → IF (WorkflowP2BLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1014` — `ERROR('Cannot find P2B Workflow Setup Line.');`
- **error** — IF (WorkflowP2B.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1098` — `ERROR('Workflow P2B does not exist');`

---

### Codeunit 50100.Released

- Depth: 0
- Call path: Codeunit 50100.Released
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3332-3336` — `WITH Rec DO
      BEGIN
         //IF NOT IsFirstStepMandatory("Current Step") THEN
         //   ERROR('The current step must be first step mandatory ... ');
         TESTFIELD("Document Type");`
- **error** — IF (Rec."Flag Fisik" = Rec."Flag System") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3355` — `ERROR('Pilih salah satu, Proses sistem atau Fisik..');`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3366` — `MESSAGE('Document P2B No : ' + "No." + ' released succesfully');`

---

### Codeunit 50100.ResetAllUserEmailInWorkflow

- Depth: 0
- Call path: Codeunit 50100.ResetAllUserEmailInWorkflow
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50054 | DELETEALL | 1 |
| Table 50054 | READ | 3 |
| Table 50054 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2906` — `LP2BLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2907` — `LP2BLog.SETFILTER("P2B No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2908` — `LP2BLog.SETFILTER(Reason,'EMAIL');`
- **record_write** — IF (LP2BLog.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2910` — `LP2BLog.DELETEALL;`

---

### Codeunit 50100.SendEmail

- Depth: 0
- Call path: Codeunit 50100.SendEmail
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 313 | READ | 1 |
| Table 349 | READ | 2 |
| Table 409 | READ | 1 |
| Table 50013 | READ | 2 |
| Table 50014 | READ | 3 |
| Table 97 | READ | 4 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2178` — `SMTPMailSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2179` — `InvtSetup.GET;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2266` — `LP2BHeader.RESET;`
- **record_lookup** — IF (PCurrentStatus = PCurrentStatus::Approve) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2267` — `LP2BHeader.GET(PDocNo);`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2284` — `LCommentLine.RESET;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2285` — `LCommentLine.SETFILTER("Table Name",'P2B');`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2286` — `LCommentLine.SETFILTER("No.",PDocNo);`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2287` — `LCommentLine.SETFILTER("User ID",PSender);`
- **record_lookup** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2288` — `LCommentLine.FINDLAST;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2307` — `LP2BLine.RESET;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2308` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE → IF (LP2BLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2310-2311` — `REPEAT
            LItemVariant.RESET;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2312` — `LItemVariant.SETFILTER(Description,LP2BLine."Item Category Code");`
- **record_write** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE → IF (NOT LItemVariant.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2319` — `LItemVariant.INSERT;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE → IF (LItemVariant.COUNT >10) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2325` — `LItemVariant.RESET;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE → IF (LItemVariant.COUNT >10) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2334` — `LItemVariant.RESET;`
- **record_filter** — IF (PCurrentStatus <> PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2352` — `LP2BHeader.RESET;`
- **record_lookup** — IF (PCurrentStatus <> PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2353` — `LP2BHeader.GET(PDocNo);`
- **record_filter** — IF (PCurrentStatus <> PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2355` — `rDimVal.RESET;`
- **record_filter** — IF (PCurrentStatus <> PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2356` — `rDimVal.SETFILTER(Code,'%1', LP2BHeader."Department Code") ;`

---

### Codeunit 50100.SendEmailToSalesperson

- Depth: 0
- Call path: Codeunit 50100.SendEmailToSalesperson
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 409 | READ | 1 |
| Table 50013 | READ | 1 |
| Table 97 | READ | 4 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2452` — `SMTPMailSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2470` — `LP2BHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2471` — `LP2BHeader.GET(PDocNo);`
- **record_lookup** — IF (LP2BHeader."Loan-to Customer No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2473` — `Customer.GET(LP2BHeader."Loan-to Customer No.");`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2483` — `LCommentLine.RESET;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2484` — `LCommentLine.SETFILTER("Table Name",'P2B');`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2485` — `LCommentLine.SETFILTER("No.",PDocNo);`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2486` — `LCommentLine.SETFILTER("User ID",PSender);`
- **record_lookup** — IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:2487` — `LCommentLine.FINDLAST;`

---

### Codeunit 50100.SetGlobalTempLogEmail

- Depth: 0
- Call path: Codeunit 50100.SetGlobalTempLogEmail
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.SetGlobalTempLogEmailNotif

- Depth: 0
- Call path: Codeunit 50100.SetGlobalTempLogEmailNotif
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.SetGlobalTempLogSequence

- Depth: 0
- Call path: Codeunit 50100.SetGlobalTempLogSequence
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.SetUserAdministrator

- Depth: 0
- Call path: Codeunit 50100.SetUserAdministrator
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.SetViewWorkflow

- Depth: 0
- Call path: Codeunit 50100.SetViewWorkflow
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50055 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:805-807` — `WITH Rec DO
      BEGIN
         WorkflowP2B.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:808` — `WorkflowP2B.SETFILTER(Requester,PRespCenterCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:809` — `WorkflowP2B.SETFILTER("Sub Dept. Requester",PUserVariant);`

---

### Codeunit 50100.strReplace

- Depth: 0
- Call path: Codeunit 50100.strReplace
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:3276` — `EXIT (st)`

---

### Codeunit 50100.UpdateStatusP2BLine

- Depth: 0
- Call path: Codeunit 50100.UpdateStatusP2BLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50014 | MODIFYALL | 1 |
| Table 50014 | READ | 2 |
| Table 50014 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1342` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1343` — `LP2BLine.SETRANGE("Document No.","Doc No.");`
- **record_write** — IF (LP2BLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50100.txt:1345` — `LP2BLine.MODIFYALL(Status,Opt_Status);`

---

### Codeunit 396.InitSeries

- Depth: 1
- Call path: Codeunit 50100.PostingLoan → Codeunit 396.InitSeries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — IF (NewNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:56` — `NoSeries.GET(DefaultNoSeriesCode);`
- **error** — IF (NewNo = '') THEN → IF (NOT NoSeries."Default Nos.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:58-61` — `ERROR(
            Text002 +
            Text003,
            NoSeries.FIELDCAPTION("Default Nos."),NoSeries.TABLECAPTION,NoSeries.Code);`
- **record_lookup** — IF (NewNo = '') THEN → IF (OldNoSeriesCode <> '') THEN → IF (NOT NoSeries.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:67` — `NoSeries.GET(DefaultNoSeriesCode);`

---

### Codeunit 396.TryGetNextNo

- Depth: 1
- Call path: Codeunit 50100.PostingOwnerTransfer → Codeunit 396.TryGetNextNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NoSeriesMgt.RUN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:319` — `EXIT(NoSeriesMgt.GetNextNo2);`

---

### Codeunit 400.CreateMessage

- Depth: 1
- Call path: Codeunit 50100.SendEmail → Codeunit 400.CreateMessage
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 409 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:35` — `SMTPMailSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:36` — `SMTPMailSetup.TESTFIELD("SMTP Server");`

---

### Codeunit 400.Send

- Depth: 1
- Call path: Codeunit 50100.SendEmail → Codeunit 400.Send
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT TrySend) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:75` — `ERROR(Text003,SendResult+' : '+RecipientList);`

---

### Codeunit 408.ValidateShortcutDimValues

- Depth: 1
- Call path: Codeunit 50100.PostingItemJournal → Codeunit 408.ValidateShortcutDimValues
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

### Page 124.GETRECORDCOUNT

- Depth: 1
- Call path: Codeunit 50100.CancelTransaction → Page 124.GETRECORDCOUNT
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page124.txt:144` — `EXIT(COUNT);`

---

### Page 124.INSERTONLY

- Depth: 1
- Call path: Codeunit 50100.CancelTransaction → Page 124.INSERTONLY
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 50037.SetUpNewLine

- Depth: 1
- Call path: Codeunit 50100.PostingOwnerTransfer → Table 50037.SetUpNewLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50036 | READ | 1 |
| Table 50037 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50037.txt:235` — `OwnershipJnlBatch.GET("Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50037.txt:236` — `OwnershipTransfer.SETRANGE("Journal Batch Name", "Journal Batch Name");`

---

### Table 83.SetUpNewLine

- Depth: 1
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 233 | READ | 1 |
| Table 82 | READ | 1 |
| Table 83 | READ | 3 |
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table83.txt:1807` — `MfgSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table83.txt:1808` — `ItemJnlTemplate.GET("Journal Template Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table83.txt:1809` — `ItemJnlBatch.GET("Journal Template Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table83.txt:1810` — `ItemJnlLine.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table83.txt:1811` — `ItemJnlLine.SETRANGE("Journal Batch Name","Journal Batch Name");`

---

### Codeunit 396.FilterSeries

- Depth: 2
- Call path: Codeunit 50100.PostingLoan → Codeunit 396.InitSeries → Codeunit 396.FilterSeries
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 2 |
| Table 310 | READ | 8 |
| Table 311 | READ | 1 |
| Table 312 | READ | 1 |
| Table 313 | READ | 1 |
| Table 5769 | READ | 1 |
| Table 5911 | READ | 1 |
| Table 7301 | READ | 3 |
| Table 91 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:137` — `NoSeries.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:154` — `NoSeriesTemp.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:160` — `UserSetup.SETRANGE(UserSetup."User ID",USERID);`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:163` — `SalesSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:164` — `PurchaseSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:165` — `ServiceSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:166` — `InvtSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:168` — `WhseSetup.GET;`
- **record_filter** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:170` — `NoSeriesRelationship.SETRANGE(Code,NoSeriesCode);`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = SalesSetup."Proforma Invoice Nos.",
         SalesSetup."Order Nos.",
         SalesSetup."Quote Nos.",
         SalesSetup."Invoice Nos.",
         SalesSetup."Return Order Nos.",
         SalesSetup."Nota Kredit Nos.",
         SalesSetup."Credit Memo Nos.",
         SalesSetup."Blanket Order Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:181` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."Sales Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = PurchaseSetup."Order Nos.",
         PurchaseSetup."Quote Nos.",
         PurchaseSetup."Invoice Nos.",
         PurchaseSetup."Blanket Order Nos.",
         PurchaseSetup."Return Order Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:188` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."Purchase Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = ServiceSetup."Service Order Nos.",
         ServiceSetup."Service Item Nos.",
         ServiceSetup."Loaner Nos.",
         ServiceSetup."Picking Register Nos.",
         ServiceSetup."Service Invoice Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:195` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."Service Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = InvtSetup."P2B Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:197` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."P2B Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = WhseSetup."Penerimaan Barang Nos."
          , WhseSetup."Packing List Nos."
          , WhseSetup."STBU Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:206` — `tWE.RESET;`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = WhseSetup."Penerimaan Barang Nos."
          , WhseSetup."Packing List Nos."
          , WhseSetup."STBU Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:207` — `tWE.SETRANGE("User ID", USERID);`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = WhseSetup."Penerimaan Barang Nos."
          , WhseSetup."Packing List Nos."
          , WhseSetup."STBU Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:214` — `NoSeriesRelationship.SETFILTER(NoSeriesRelationship."Location Code", txtLocationFilter);`

---

### Codeunit 396.GetNextNo

- Depth: 2
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 396.GetNextNo1

- Depth: 2
- Call path: Codeunit 50100.PostingOwnerTransfer → Codeunit 396.TryGetNextNo → Codeunit 396.GetNextNo1
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo2

- Depth: 2
- Call path: Codeunit 50100.PostingOwnerTransfer → Codeunit 396.TryGetNextNo → Codeunit 396.GetNextNo2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:330` — `EXIT(TryNo);`

---

### Codeunit 396.TestManual

- Depth: 2
- Call path: Codeunit 50100.PostingLoan → Codeunit 396.InitSeries → Codeunit 396.TestManual
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (DefaultNoSeriesCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:44` — `NoSeries.GET(DefaultNoSeriesCode);`
- **error** — IF (DefaultNoSeriesCode <> '') THEN → IF (NOT NoSeries."Manual Nos.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:46-49` — `ERROR(
            Text000 +
            Text001,
            NoSeries.FIELDCAPTION("Manual Nos."),NoSeries.TABLECAPTION,NoSeries.Code);`

---

### Codeunit 397.FormatTextForHtml

- Depth: 2
- Call path: Codeunit 50100.SendEmail → Codeunit 400.CreateMessage → Codeunit 397.FormatTextForHtml
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Text <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit397.txt:281` — `EXIT(String.Replace(FORMAT(Char13) + FORMAT(Char10),'<br />'));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit397.txt:284` — `EXIT('');`

---

### Codeunit 400.CheckValidEmailAddresses

- Depth: 2
- Call path: Codeunit 50100.SendEmail → Codeunit 400.CreateMessage → Codeunit 400.CheckValidEmailAddresses
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 400.TrySend

- Depth: 2
- Call path: Codeunit 50100.SendEmail → Codeunit 400.Send → Codeunit 400.TrySend
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:69` — `EXIT(SendResult = '');`

---

### Codeunit 408.CheckDim

- Depth: 2
- Call path: Codeunit 50100.PostingItemJournal → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.CheckDim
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

### Codeunit 408.CheckDimValue

- Depth: 2
- Call path: Codeunit 50100.PostingItemJournal → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.CheckDimValue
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

### Codeunit 408.GetDimensionSet

- Depth: 2
- Call path: Codeunit 50100.PostingItemJournal → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.GetDimensionSet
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

- Depth: 2
- Call path: Codeunit 50100.PostingItemJournal → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.GetDimensionSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:63` — `EXIT(DimSetEntry.GetDimensionSetID(DimSetEntry2));`

---

### Codeunit 408.GetDimErr

- Depth: 2
- Call path: Codeunit 50100.PostingItemJournal → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.GetDimErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1137` — `EXIT(DimErr);`

---

### Codeunit 408.ValidateDimValueCode

- Depth: 2
- Call path: Codeunit 50100.PostingItemJournal → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.ValidateDimValueCode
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

### Codeunit 5700.GetLocation

- Depth: 2
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 5700.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (AccLocation <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:168` — `EXIT(AccLocation);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:170` — `EXIT(UserLocation);`

---

### Codeunit 5700.GetPurchasesFilter

- Depth: 2
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 5700.GetPurchasesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:44` — `EXIT(GetPurchasesFilter2(USERID));`

---

### Codeunit 5700.GetSalesFilter

- Depth: 2
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 5700.GetSalesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:39` — `EXIT(GetSalesFilter2(USERID));`

---

### Codeunit 396.GetNextNo3

- Depth: 3
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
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

### Codeunit 408.GetGLSetup

- Depth: 3
- Call path: Codeunit 50100.PostingItemJournal → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.ValidateDimValueCode → Codeunit 408.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotGLSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:245` — `GLSetup.GET;`

---

### Codeunit 5700.GetPurchasesFilter2

- Depth: 3
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 5700.GetPurchasesFilter → Codeunit 5700.GetPurchasesFilter2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotPurchUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:69` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:77` — `EXIT(PurchUserRespCenter);`

---

### Codeunit 5700.GetSalesFilter2

- Depth: 3
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 5700.GetSalesFilter → Codeunit 5700.GetSalesFilter2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotSalesUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:55` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:63` — `EXIT(SalesUserRespCenter);`

---

### Codeunit 5700.GetServiceFilter

- Depth: 3
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 5700.GetLocation → Codeunit 5700.GetServiceFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:49` — `EXIT(GetServiceFilter2(USERID));`

---

### Codeunit 9520.CheckValidEmailAddresses

- Depth: 3
- Call path: Codeunit 50100.SendEmail → Codeunit 400.CreateMessage → Codeunit 400.CheckValidEmailAddresses → Codeunit 9520.CheckValidEmailAddresses
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Recipients = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:112` — `ERROR(InvalidEmailAddressErr,Recipients);`

---

### Table 480.GetDimensionSetID

- Depth: 3
- Call path: Codeunit 50100.PostingItemJournal → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.GetDimensionSetID → Table 480.GetDimensionSetID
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

### Codeunit 396.IncrementNoText

- Depth: 4
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.SetNoSeriesLineFilter

- Depth: 4
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.SetNoSeriesLineFilter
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

### Codeunit 5700.GetServiceFilter2

- Depth: 4
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 5700.GetLocation → Codeunit 5700.GetServiceFilter → Codeunit 5700.GetServiceFilter2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotServUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:83` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:91` — `EXIT(ServUserRespCenter);`

---

### Codeunit 9520.CheckValidEmailAddress

- Depth: 4
- Call path: Codeunit 50100.SendEmail → Codeunit 400.CreateMessage → Codeunit 400.CheckValidEmailAddresses → Codeunit 9520.CheckValidEmailAddresses → Codeunit 9520.CheckValidEmailAddress
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **error** — IF (EmailAddress = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:130` — `ERROR(InvalidEmailAddressErr,EmailAddress);`
- **error** — IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:133` — `ERROR(InvalidEmailAddressErr,EmailAddress);`
- **error** — IF (EmailAddress[i] = ' ') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:140` — `ERROR(InvalidEmailAddressErr,EmailAddress);`
- **error** — IF (NoOfAtSigns <> 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:144` — `ERROR(InvalidEmailAddressErr,EmailAddress);`

---

### Table 480.InsertDimSetEntries

- Depth: 4
- Call path: Codeunit 50100.PostingItemJournal → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.GetDimensionSetID → Table 480.GetDimensionSetID → Table 480.InsertDimSetEntries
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

### Codeunit 396.GetIntegerPos

- Depth: 5
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.GetIntegerPos
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.ReplaceNoText

- Depth: 5
- Call path: Codeunit 50100.PostingItemJournal → Table 83.SetUpNewLine → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.ReplaceNoText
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

### Codeunit 50100.Approved

IF condition: (IsOwner(USERID,Owner))
- Source: Codeunit50100.txt:3298
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: USERID, Owner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExistCurrentApproval(USERID,"LP2B Header"."Current Approval"+"LP2B Header"."Current Approval2"+"LP2B Header"."Current Approval3"+            "LP2B Header"."Current Approval4") AND  //T24.13          (GetUserLevelP2B(USERID)<>'ADMINISTR…
- Source: Codeunit50100.txt:3309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((IsOwner(USERID,Owner))) = True
    - Unresolved incoming values: USERID, T24
  - Incoming path 2: IF ((IsOwner(USERID,Owner))) = False
    - Unresolved incoming values: USERID, T24
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.Canceled

IF condition: NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current Approval4")            AND (GetUserLevelP2B(USERID)<>'ADMINISTRATOR')
- Source: Codeunit50100.txt:3381
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CancelTransaction

IF condition: FormCommentSheet.RUNMODAL = ACTION::OK
- Source: Codeunit50100.txt:4594
- Table field references:
  - FormCommentSheet.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FormCommentSheet.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xJumlah = FormCommentSheet.GETRECORDCOUNT
- Source: Codeunit50100.txt:4595
- Table field references:
  - FormCommentSheet.GETRECORDCOUNT: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FormCommentSheet.RUNMODAL = ACTION::OK) = True
    - Unresolved incoming values: xJumlah, FormCommentSheet.GETRECORDCOUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CekNotifikasiSendEmail

IF condition: NOT LADORec.EOF
- Source: Codeunit50100.txt:3216
- Table field references:
  - LADORec.EOF: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LADORec.EOF
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: retVal = ''
- Source: Codeunit50100.txt:3218
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LADORec.EOF) = True
    - Unresolved incoming values: retVal
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CheckDeptMAS

IF condition: (p2bh."Department Code" = '')
- Source: Codeunit50100.txt:4964
- Table field references:
  - p2bh -> Table 50013 (P2B Header).Department Code [Field 29, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: p2bh."Department Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: p2b_header.COUNT > 0
- Source: Codeunit50100.txt:4974
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((p2bh."Department Code" = '')) = True
    - Unresolved incoming values: p2b_header.COUNT
  - Incoming path 2: IF ((p2bh."Department Code" = '')) = False
    - Unresolved incoming values: p2b_header.COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CheckingHeader

IF condition: (LLocation.GET("From Location"))AND(LLocation.Ownership)
- Source: Codeunit50100.txt:280
- Table field references:
  - LLocation -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LLocation.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LLocation.GET("To Location"))AND(LLocation.Ownership)
- Source: Codeunit50100.txt:283
- Table field references:
  - LLocation -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True
    - Unresolved incoming values: LLocation.Ownership
  - Incoming path 2: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = False
    - Unresolved incoming values: LLocation.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LLocation.GET("From Location"))AND(LLocation.Ownership)
- Source: Codeunit50100.txt:290
- Table field references:
  - LLocation -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True
    - Unresolved incoming values: LLocation.Ownership
  - Incoming path 2: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = False -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True
    - Unresolved incoming values: LLocation.Ownership
  - Incoming path 3: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = False
    - Unresolved incoming values: LLocation.Ownership
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LLocation.GET("To Location"))AND(LLocation.Ownership)
- Source: Codeunit50100.txt:293
- Table field references:
  - LLocation -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True
    - Unresolved incoming values: LLocation.Ownership
  - Incoming path 2: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = False -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True
    - Unresolved incoming values: LLocation.Ownership
  - Incoming path 3: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = False -> IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True
    - Unresolved incoming values: LLocation.Ownership
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Loan Type"="Loan Type"::Customer
- Source: Codeunit50100.txt:300
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True
  - Incoming path 2: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = False -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True
  - Incoming path 3: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = False -> IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CheckingLine

IF condition: LP2BLine.FINDSET
- Source: Codeunit50100.txt:3763
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CheckLocationType

IF condition: LP2BLine.FINDFIRST
- Source: Codeunit50100.txt:3427
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LLocation.FINDFIRST
- Source: Codeunit50100.txt:3431
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FINDFIRST) = True
    - Unresolved incoming values: LLocation.FINDFIRST
  - Incoming path 2: IF (LP2BLine.FINDFIRST) = False
    - Unresolved incoming values: LLocation.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LLocation."Require Pick"
- Source: Codeunit50100.txt:3433
- Table field references:
  - LLocation -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FINDFIRST) = True -> IF (LLocation.FINDFIRST) = True
    - Unresolved incoming values: LLocation."Require Pick"
  - Incoming path 2: IF (LP2BLine.FINDFIRST) = False -> IF (LLocation.FINDFIRST) = True
    - Unresolved incoming values: LLocation."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode=''
- Source: Codeunit50100.txt:3436
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FINDFIRST) = True -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True
    - LocationCode := '' (source line 3422)
  - Incoming path 2: IF (LP2BLine.FINDFIRST) = False -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True
    - LocationCode := '' (source line 3422)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> LP2BLine."Location Code"
- Source: Codeunit50100.txt:3437
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Location Code [Field 7, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FINDFIRST) = True -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True -> IF (LocationCode='') = False
    - LocationCode := '' (source line 3422)
    - Unresolved incoming values: LP2BLine."Location Code"
  - Incoming path 2: IF (LP2BLine.FINDFIRST) = False -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True -> IF (LocationCode='') = False
    - LocationCode := '' (source line 3422)
    - Unresolved incoming values: LP2BLine."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WMS AND NonWMS
- Source: Codeunit50100.txt:3441
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FINDFIRST) = True -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True -> IF (LocationCode='') = True
    - WMS := TRUE (source line 3435)
    - NonWMS := FALSE (source line 3421)
  - Incoming path 2: IF (LP2BLine.FINDFIRST) = False -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True -> IF (LocationCode='') = True
    - WMS := TRUE (source line 3435)
    - NonWMS := FALSE (source line 3421)
  - Incoming path 3: IF (LP2BLine.FINDFIRST) = True -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True -> IF (LocationCode='') = False -> IF (LocationCode <> LP2BLine."Location Code") = True
    - Unresolved incoming values: WMS, NonWMS
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CopyCommentLines

CASE condition: ToDocumentType
- Source: Codeunit50100.txt:4510
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CommentLine.FINDSET
- Source: Codeunit50100.txt:4512
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ToDocumentType IN (1)
    - Unresolved incoming values: CommentLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CommentLine.FINDSET
- Source: Codeunit50100.txt:4527
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ToDocumentType IN (2)
    - Unresolved incoming values: CommentLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CreateLog

IF condition: LP2BLog.FINDLAST
- Source: Codeunit50100.txt:554
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLog.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CreateLogEmail

IF condition: LP2BLog.FINDLAST
- Source: Codeunit50100.txt:2933
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLog.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PEmailNotif
- Source: Codeunit50100.txt:2955
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLog.FINDLAST) = True
    - Unresolved incoming values: PEmailNotif
  - Incoming path 2: IF (LP2BLog.FINDLAST) = False
    - Unresolved incoming values: PEmailNotif
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.ExistLocationCode

IF condition: PVariant
- Source: Codeunit50100.txt:202
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCenter.GET(PRespCenter)
- Source: Codeunit50100.txt:212
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PVariant) = True
    - Unresolved incoming values: PRespCenter
  - Incoming path 2: IF (PVariant) = False
    - Unresolved incoming values: PRespCenter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.ExistOwnershipCode

IF condition: PVariant
- Source: Codeunit50100.txt:493
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCenter.GET(PRespCenter)
- Source: Codeunit50100.txt:503
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PVariant) = True
    - Unresolved incoming values: PRespCenter
  - Incoming path 2: IF (PVariant) = False
    - Unresolved incoming values: PRespCenter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.ExistUserLevel

IF condition: STRPOS(PUserLevel,UserLevel[LVi_Counter]) > 0
- Source: Codeunit50100.txt:3241
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PUserLevel, UserLevel, LVi_Counter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.Fn_CheckP2BNotifByProdGrp

IF condition: Rec_P2BSetup.FINDFIRST
- Source: Codeunit50100.txt:4845
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_P2BSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BSetup."P2B Notification by Prod. Grp"
- Source: Codeunit50100.txt:4846
- Table field references:
  - Rec_P2BSetup -> Table 50052 (P2B Setup).P2B Notification by Prod. Grp [Field 50052, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BSetup.FINDFIRST) = True
    - Unresolved incoming values: Rec_P2BSetup."P2B Notification by Prod. Grp"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.Fn_GetP2BMexApprovalFilter

IF condition: Rec_P2BMEXApprovalSetup.FINDSET
- Source: Codeunit50100.txt:4863
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 2")<>0)
- Source: Codeunit50100.txt:4874
- Table field references:
  - Rec_P2BMEXApprovalSetup -> Table 50057 (P2B MEX Approval Setup).Approval 2 [Field 6, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 2", Cod_P2BUserLvList
  - Incoming path 2: IF (Rec_P2BMEXApprovalSetup.FINDSET) = False
    - Cod_P2BUserLvList := Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup.Approval (source line 4870)
      - Depends on Cod_P2BUserLvList assigned Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup.Approval at line 4870
      - Upstream Rec_P2BMEXApprovalSetup.Approval has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 2"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cod_P2BUserLvList = ''
- Source: Codeunit50100.txt:4875
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Unresolved incoming values: Cod_P2BUserLvList
  - Incoming path 2: IF (Rec_P2BMEXApprovalSetup.FINDSET) = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup.Approval (source line 4870)
      - Depends on Cod_P2BUserLvList assigned Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup.Approval at line 4870
      - Upstream Rec_P2BMEXApprovalSetup.Approval has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 3")<>0)
- Source: Codeunit50100.txt:4882
- Table field references:
  - Rec_P2BMEXApprovalSetup -> Table 50057 (P2B MEX Approval Setup).Approval 3 [Field 7, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 2" (source line 4876)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 2" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 3"
  - Incoming path 2: IF (Rec_P2BMEXApprovalSetup.FINDSET) = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 2" (source line 4876)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 2" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 3"
  - Incoming path 3: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = False
    - Cod_P2BUserLvList := Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup."Approval 2" (source line 4878)
      - Depends on Cod_P2BUserLvList assigned Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup."Approval 2" at line 4878
      - Upstream Rec_P2BMEXApprovalSetup."Approval 2" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 3"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cod_P2BUserLvList = ''
- Source: Codeunit50100.txt:4883
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 2" (source line 4876)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 2" has no tracked assignment on this path
  - Incoming path 2: IF (Rec_P2BMEXApprovalSetup.FINDSET) = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 2" (source line 4876)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 2" has no tracked assignment on this path
  - Incoming path 3: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup."Approval 2" (source line 4878)
      - Depends on Cod_P2BUserLvList assigned Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup."Approval 2" at line 4878
      - Upstream Rec_P2BMEXApprovalSetup."Approval 2" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 4")<>0)
- Source: Codeunit50100.txt:4890
- Table field references:
  - Rec_P2BMEXApprovalSetup -> Table 50057 (P2B MEX Approval Setup).Approval 4 [Field 8, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 3" (source line 4884)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 3" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 4"
  - Incoming path 2: IF (Rec_P2BMEXApprovalSetup.FINDSET) = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 3" (source line 4884)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 3" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 4"
  - Incoming path 3: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 3" (source line 4884)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 3" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 4"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cod_P2BUserLvList = ''
- Source: Codeunit50100.txt:4891
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 3" (source line 4884)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 3" has no tracked assignment on this path
  - Incoming path 2: IF (Rec_P2BMEXApprovalSetup.FINDSET) = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 3" (source line 4884)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 3" has no tracked assignment on this path
  - Incoming path 3: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 3" (source line 4884)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 3" has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_P2BMEXApprovalSetup."Approval 5" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 5")<>0)
- Source: Codeunit50100.txt:4898
- Table field references:
  - Rec_P2BMEXApprovalSetup -> Table 50057 (P2B MEX Approval Setup).Approval 5 [Field 9, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 4" (source line 4892)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 4" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 5"
  - Incoming path 2: IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 4" (source line 4892)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 4" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 5"
  - Incoming path 3: IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 4" (source line 4892)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 4" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 5"
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cod_P2BUserLvList = ''
- Source: Codeunit50100.txt:4899
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 5" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 4" (source line 4892)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 4" has no tracked assignment on this path
  - Incoming path 2: IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 5" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 4" (source line 4892)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 4" has no tracked assignment on this path
  - Incoming path 3: IF (Cod_P2BUserLvList = '') = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 5" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 4" (source line 4892)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 4" has no tracked assignment on this path
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.Fn_GetSvrName

IF condition: Int_Dot > 1
- Source: Codeunit50100.txt:4655
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Int_Dot := STRPOS(MyServerName, '.') (source line 4654)
      - Upstream MyServerName has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetAllUserEmailInWorkflow

IF condition: LVi_Counter = 1
- Source: Codeunit50100.txt:1119
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LVi_Counter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_UserSetup."Not Send P2B Notifikasi"
- Source: Codeunit50100.txt:1130
- Table field references:
  - Rec_UserSetup -> Table 91 (User Setup).Not Send P2B Notifikasi [Field 50018, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LVi_Counter = 1) = True
    - Unresolved incoming values: Rec_UserSetup."Not Send P2B Notifikasi"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LVi_Counter = 2
- Source: Codeunit50100.txt:1138
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LVi_Counter = 1) = False
    - Unresolved incoming values: LVi_Counter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GTempStep[LVi_Counter] = GTempStep[GTempCounter]
- Source: Codeunit50100.txt:1157
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LVi_Counter = 1) = True -> IF (Rec_UserSetup."Not Send P2B Notifikasi") = True
    - Unresolved incoming values: GTempStep, LVi_Counter, GTempCounter
  - Incoming path 2: IF (LVi_Counter = 1) = True -> IF (Rec_UserSetup."Not Send P2B Notifikasi") = False
    - Unresolved incoming values: GTempStep, LVi_Counter, GTempCounter
  - Incoming path 3: IF (LVi_Counter = 1) = False -> IF (LVi_Counter = 2) = True
    - Unresolved incoming values: GTempStep, LVi_Counter, GTempCounter
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetDeptCodeByP2BLine

IF condition: LP2BLine.FINDFIRST
- Source: Codeunit50100.txt:4670
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItem.GET(LP2BLine."Item No.")
- Source: Codeunit50100.txt:4672
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Item No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FINDFIRST) = True
    - Unresolved incoming values: LP2BLine."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetDeptCodeByP2BNo

IF condition: LP2BHeader.FIND('-')
- Source: Codeunit50100.txt:4810
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetDeptCodeByRespCenter

IF condition: PRespCenter='DIVISI IV'
- Source: Codeunit50100.txt:254
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PRespCenter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PRespCenter='DIVISI IX'
- Source: Codeunit50100.txt:255
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PRespCenter='DIVISI IV') = True
    - Unresolved incoming values: PRespCenter
  - Incoming path 2: IF (PRespCenter='DIVISI IV') = False
    - Unresolved incoming values: PRespCenter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCenter.FINDFIRST
- Source: Codeunit50100.txt:259
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PRespCenter='DIVISI IV') = True -> IF (PRespCenter='DIVISI IX') = True
    - Unresolved incoming values: LRespCenter.FINDFIRST
  - Incoming path 2: IF (PRespCenter='DIVISI IV') = False -> IF (PRespCenter='DIVISI IX') = True
    - Unresolved incoming values: LRespCenter.FINDFIRST
  - Incoming path 3: IF (PRespCenter='DIVISI IV') = True -> IF (PRespCenter='DIVISI IX') = False
    - Unresolved incoming values: LRespCenter.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetEmail

IF condition: Rec_UserSetup.FINDFIRST
- Source: Codeunit50100.txt:3059
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_UserSetup."P2B User Email" <> ''
- Source: Codeunit50100.txt:3060
- Table field references:
  - Rec_UserSetup -> Table 91 (User Setup).P2B User Email [Field 50053, Text80]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_UserSetup.FINDFIRST) = True
    - Unresolved incoming values: Rec_UserSetup."P2B User Email"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_Salesperson.FINDFIRST
- Source: Codeunit50100.txt:3067
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_UserSetup.FINDFIRST) = False
    - Unresolved incoming values: Rec_Salesperson.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_Salesperson."E-Mail" <> ''
- Source: Codeunit50100.txt:3068
- Table field references:
  - Rec_Salesperson -> Table 13 (Salesperson/Purchaser).E-Mail [Field 5052, Text80]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_UserSetup.FINDFIRST) = False -> IF (Rec_Salesperson.FINDFIRST) = True
    - Unresolved incoming values: Rec_Salesperson."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetEmailUserP2BTransaction

IF condition: LP2BLog.FINDFIRST
- Source: Codeunit50100.txt:3136
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLog.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetFlagBySystemFromDocNo

IF condition: LP2BHeader.FIND('-')
- Source: Codeunit50100.txt:3151
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetHistoryRecordByUserID

IF condition: LP2BHeader.FINDSET
- Source: Codeunit50100.txt:4921
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BHeader.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH','AQ','AD','SSN'])
- Source: Codeunit50100.txt:4926
- Table field references:
  - LP2BHeader -> Table 50013 (P2B Header).Requester [Field 4, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader.FINDSET) = True
    - Unresolved incoming values: LP2BHeader.Requester, RespCenter, USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLog.FIND('-')
- Source: Codeunit50100.txt:4934
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader.FINDSET) = True -> IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH'…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LP2BHeader."Salesperson Code"=USERID)
- Source: Codeunit50100.txt:4938
- Table field references:
  - LP2BHeader -> Table 50013 (P2B Header).Salesperson Code [Field 30, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader.FINDSET) = True -> IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH'…) = True
    - Unresolved incoming values: LP2BHeader."Salesperson Code", USERID
  - Incoming path 2: IF (LP2BHeader.FINDSET) = True -> IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH'…) = False -> IF (LP2BLog.FIND('-')) = True
    - Unresolved incoming values: LP2BHeader."Salesperson Code", USERID
  - Incoming path 3: IF (LP2BHeader.FINDSET) = True -> IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH'…) = False -> IF (LP2BLog.FIND('-')) = False
    - Unresolved incoming values: LP2BHeader."Salesperson Code", USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppendData
- Source: Codeunit50100.txt:4941
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader.FINDSET) = True -> IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH'…) = True -> IF ((LP2BHeader."Salesperson Code"=USERID)) = True
    - AppendData := TRUE (source line 4939)
  - Incoming path 2: IF (LP2BHeader.FINDSET) = True -> IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH'…) = False -> IF (LP2BLog.FIND('-')) = True -> IF ((LP2BHeader."Salesperson Code"=USERID)) = True
    - AppendData := TRUE (source line 4939)
  - Incoming path 3: IF (LP2BHeader.FINDSET) = True -> IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH'…) = False -> IF (LP2BLog.FIND('-')) = False -> IF ((LP2BHeader."Salesperson Code"=USERID)) = True
    - AppendData := TRUE (source line 4939)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetNextStep

IF condition: CurrentStep = ''
- Source: Codeunit50100.txt:1250
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine.FINDFIRST
- Source: Codeunit50100.txt:1253
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine.FINDSET
- Source: Codeunit50100.txt:1265
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = False
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine."User Level 2" <> ''
- Source: Codeunit50100.txt:1272
- Table field references:
  - Rec_P2BWorkflowLine -> Table 50056 (P2B Workflow Setup Line).User Level 2 [Field 5, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = False -> IF (Rec_P2BWorkflowLine.FINDSET) = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 2"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine."User Level 3" <> ''
- Source: Codeunit50100.txt:1274
- Table field references:
  - Rec_P2BWorkflowLine -> Table 50056 (P2B Workflow Setup Line).User Level 3 [Field 6, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = False -> IF (Rec_P2BWorkflowLine.FINDSET) = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 3"
  - Incoming path 2: IF (CurrentStep = '') = False -> IF (Rec_P2BWorkflowLine.FINDSET) = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = False
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 3"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetP2BNotificationBySubGroup

IF condition: LRespCenter.FIND('-')
- Source: Codeunit50100.txt:4686
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCenter."P2B Notification by Prod. Grp"
- Source: Codeunit50100.txt:4687
- Table field references:
  - LRespCenter -> Table 5714 (Responsibility Center).P2B Notification by Prod. Grp [Field 50052, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LRespCenter.FIND('-')) = True
    - Unresolved incoming values: LRespCenter."P2B Notification by Prod. Grp"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetP2BSupervisorGlobal

IF condition: LRespCenter.FIND('-')
- Source: Codeunit50100.txt:4822
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetPriorStep

IF condition: CurrentStep = ''
- Source: Codeunit50100.txt:1181
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine.FINDFIRST
- Source: Codeunit50100.txt:1187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
  - Incoming path 2: IF (CurrentStep = '') = False
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine.FINDFIRST
- Source: Codeunit50100.txt:1193
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
  - Incoming path 2: IF (CurrentStep = '') = False -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
  - Incoming path 3: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = False
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetQuantityAvailable

IF condition: (PLocationCode = '') OR (PItemNo = '')
- Source: Codeunit50100.txt:3554
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PLocationCode, PItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemLedgerEntry.FIND('-')
- Source: Codeunit50100.txt:3569
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PLocationCode = '') OR (PItemNo = '')) = True
  - Incoming path 2: IF ((PLocationCode = '') OR (PItemNo = '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BHeader.FIND('-')
- Source: Codeunit50100.txt:3579
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = True
  - Incoming path 2: IF ((PLocationCode = '') OR (PItemNo = '')) = False -> IF (LItemLedgerEntry.FIND('-')) = True
  - Incoming path 3: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: Codeunit50100.txt:3586
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True
  - Incoming path 2: IF ((PLocationCode = '') OR (PItemNo = '')) = False -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True
  - Incoming path 3: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = False -> IF (LP2BHeader.FIND('-')) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BHeader.FIND('-')
- Source: Codeunit50100.txt:3598
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
  - Incoming path 2: IF ((PLocationCode = '') OR (PItemNo = '')) = False -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
  - Incoming path 3: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = False -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: Codeunit50100.txt:3604
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True
  - Incoming path 2: IF ((PLocationCode = '') OR (PItemNo = '')) = False -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True
  - Incoming path 3: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = False -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesLine.FIND('-')
- Source: Codeunit50100.txt:3615
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
  - Incoming path 2: IF ((PLocationCode = '') OR (PItemNo = '')) = False -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
  - Incoming path 3: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = False -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LPurchLine.FIND('-')
- Source: Codeunit50100.txt:3625
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LSalesLine.FIND('-')) = True
  - Incoming path 2: IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LSalesLine.FIND('-')) = True
  - Incoming path 3: IF (LItemLedgerEntry.FIND('-')) = False -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LSalesLine.FIND('-')) = True
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LServiceInvLine.FINDSET
- Source: Codeunit50100.txt:3634
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: LServiceInvLine.FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: LServiceInvLine.FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: LServiceInvLine.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LLoaner.FINDSET
- Source: Codeunit50100.txt:3643
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LServiceInvLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: LLoaner.FINDSET
  - Incoming path 2: CASE  -> IF (LServiceInvLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: LLoaner.FINDSET
  - Incoming path 3: CASE  -> IF (LServiceInvLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: LLoaner.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LTransferLine.FIND('-')
- Source: Codeunit50100.txt:3654
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LServiceInvLine.FINDSET) = True -> CASE  -> IF (LLoaner.FINDSET) = True -> CASE 
  - Incoming path 2: CASE  -> IF (LServiceInvLine.FINDSET) = True -> CASE  -> IF (LLoaner.FINDSET) = True -> CASE 
  - Incoming path 3: CASE  -> IF (LServiceInvLine.FINDSET) = True -> CASE  -> IF (LLoaner.FINDSET) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemJurnalLine.FIND('-')
- Source: Codeunit50100.txt:3667
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LServiceInvLine.FINDSET) = True -> CASE  -> IF (LLoaner.FINDSET) = True -> CASE  -> IF (LTransferLine.FIND('-')) = True -> CASE 
  - Incoming path 2: IF (LServiceInvLine.FINDSET) = True -> CASE  -> IF (LLoaner.FINDSET) = True -> CASE  -> IF (LTransferLine.FIND('-')) = True -> CASE 
  - Incoming path 3: IF (LServiceInvLine.FINDSET) = True -> CASE  -> IF (LLoaner.FINDSET) = True -> CASE  -> IF (LTransferLine.FIND('-')) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserApproval

IF condition: CurrentStep = ''
- Source: Codeunit50100.txt:2645
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine.FINDFIRST
- Source: Codeunit50100.txt:2661
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
  - Incoming path 2: IF (CurrentStep = '') = False
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Rec_P2BWorkflowLine."P2B Responsibility Type"
- Source: Codeunit50100.txt:2662
- Table field references:
  - Rec_P2BWorkflowLine -> Table 50056 (P2B Workflow Setup Line).P2B Responsibility Type [Field 4, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LVs_GroupLevel = ''
- Source: Codeunit50100.txt:2700
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Re…
    - LVs_GroupLevel := Requester (source line 2666)
      - Upstream Requester has no tracked assignment on this path
  - Incoming path 2: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Ow…
    - LVs_GroupLevel := Owner (source line 2671)
      - Upstream Owner has no tracked assignment on this path
  - Incoming path 3: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Co…
    - LVs_GroupLevel := Confirmation (source line 2676)
      - Upstream Confirmation has no tracked assignment on this path
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine."User Level 2" <> ''
- Source: Codeunit50100.txt:2709
- Table field references:
  - Rec_P2BWorkflowLine -> Table 50056 (P2B Workflow Setup Line).User Level 2 [Field 5, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Re… -> IF (LVs_GroupLevel = '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 2"
  - Incoming path 2: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Ow… -> IF (LVs_GroupLevel = '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 2"
  - Incoming path 3: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Co… -> IF (LVs_GroupLevel = '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 2"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine."User Level 3" <> ''
- Source: Codeunit50100.txt:2713
- Table field references:
  - Rec_P2BWorkflowLine -> Table 50056 (P2B Workflow Setup Line).User Level 3 [Field 6, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Re… -> IF (LVs_GroupLevel = '') = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 3"
  - Incoming path 2: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Ow… -> IF (LVs_GroupLevel = '') = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 3"
  - Incoming path 3: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Co… -> IF (LVs_GroupLevel = '') = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 3"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCenter.FINDFIRST
- Source: Codeunit50100.txt:2726
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Re… -> IF (LVs_GroupLevel = '') = False
    - Unresolved incoming values: LRespCenter.FINDFIRST
  - Incoming path 2: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Ow… -> IF (LVs_GroupLevel = '') = False
    - Unresolved incoming values: LRespCenter.FINDFIRST
  - Incoming path 3: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Co… -> IF (LVs_GroupLevel = '') = False
    - Unresolved incoming values: LRespCenter.FINDFIRST
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."User Level"))
- Source: Codeunit50100.txt:2734
- Table field references:
  - LRespCenter -> Table 5714 (Responsibility Center).P2B Notification by Prod. Grp [Field 50052, Boolean]
  - Rec_P2BWorkflowLine -> Table 50056 (P2B Workflow Setup Line).User Level [Field 3, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Re… -> IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True
    - Unresolved incoming values: LRespCenter."P2B Notification by Prod. Grp", Rec_P2BWorkflowLine."User Level"
  - Incoming path 2: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Ow… -> IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True
    - Unresolved incoming values: LRespCenter."P2B Notification by Prod. Grp", Rec_P2BWorkflowLine."User Level"
  - Incoming path 3: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Co… -> IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True
    - Unresolved incoming values: LRespCenter."P2B Notification by Prod. Grp", Rec_P2BWorkflowLine."User Level"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine."User Level 2" <> ''
- Source: Codeunit50100.txt:2737
- Table field references:
  - Rec_P2BWorkflowLine -> Table 50056 (P2B Workflow Setup Line).User Level 2 [Field 5, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Re… -> IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 2"
  - Incoming path 2: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Ow… -> IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 2"
  - Incoming path 3: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Co… -> IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 2"
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."User Level 2"))
- Source: Codeunit50100.txt:2739
- Table field references:
  - LRespCenter -> Table 5714 (Responsibility Center).P2B Notification by Prod. Grp [Field 50052, Boolean]
  - Rec_P2BWorkflowLine -> Table 50056 (P2B Workflow Setup Line).User Level 2 [Field 5, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Re… -> IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True
    - Unresolved incoming values: LRespCenter."P2B Notification by Prod. Grp", Rec_P2BWorkflowLine."User Level 2"
  - Incoming path 2: IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Ow… -> IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True
    - Unresolved incoming values: LRespCenter."P2B Notification by Prod. Grp", Rec_P2BWorkflowLine."User Level 2"
  - Incoming path 3: IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Co… -> IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True
    - Unresolved incoming values: LRespCenter."P2B Notification by Prod. Grp", Rec_P2BWorkflowLine."User Level 2"
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine."User Level 3" <> ''
- Source: Codeunit50100.txt:2743
- Table field references:
  - Rec_P2BWorkflowLine -> Table 50056 (P2B Workflow Setup Line).User Level 3 [Field 6, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Re… -> IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 3"
  - Incoming path 2: CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Ow… -> IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 3"
  - Incoming path 3: CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Co… -> IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 3"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."User Level 3"))
- Source: Codeunit50100.txt:2745
- Table field references:
  - LRespCenter -> Table 5714 (Responsibility Center).P2B Notification by Prod. Grp [Field 50052, Boolean]
  - Rec_P2BWorkflowLine -> Table 50056 (P2B Workflow Setup Line).User Level 3 [Field 6, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True -> IF (Rec_P2BWorkflowLine."User Level 3" <> '') = True
    - Unresolved incoming values: LRespCenter."P2B Notification by Prod. Grp", Rec_P2BWorkflowLine."User Level 3"
  - Incoming path 2: IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True -> IF (Rec_P2BWorkflowLine."User Level 3" <> '') = True
    - Unresolved incoming values: LRespCenter."P2B Notification by Prod. Grp", Rec_P2BWorkflowLine."User Level 3"
  - Incoming path 3: IF (LVs_GroupLevel = '') = False -> IF (LRespCenter.FINDFIRST) = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True -> IF (Rec_P2BWorkflowLine."User Level 2" <> '') = True -> IF ((LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."U…) = True -> IF (Rec_P2BWorkflowLine."User Level 3" <> '') = True
    - Unresolved incoming values: LRespCenter."P2B Notification by Prod. Grp", Rec_P2BWorkflowLine."User Level 3"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(LVs_UserLevel,',') > 0
- Source: Codeunit50100.txt:2749
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: LVs_UserLevel
  - Incoming path 2: IF (CurrentStep = '') = False -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: LVs_UserLevel
  - Incoming path 3: CASE 
    - Unresolved incoming values: LVs_UserLevel
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LVi_CountUserLevel > 3
- Source: Codeunit50100.txt:2756
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (STRPOS(LVs_UserLevel,',') > 0) = True
    - LVi_CountUserLevel := GetCountSeparator(LVs_UserLevel+',',',') (source line 2755)
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - Incoming path 2: IF (CurrentStep = '') = False -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (STRPOS(LVs_UserLevel,',') > 0) = True
    - LVi_CountUserLevel := GetCountSeparator(LVs_UserLevel+',',',') (source line 2755)
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (STRPOS(LVs_UserLevel,',') > 0) = True
    - LVi_CountUserLevel := GetCountSeparator(LVs_UserLevel+',',',') (source line 2755)
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cod_P2BUserLvFilter = ''
- Source: Codeunit50100.txt:2759
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Cod_P2BUserLvFilter
  - Incoming path 2: CASE  -> IF (STRPOS(LVs_UserLevel,',') > 0) = True -> IF (LVi_CountUserLevel > 3) = True -> CASE 
    - Unresolved incoming values: Cod_P2BUserLvFilter
  - Incoming path 3: CASE 
    - Unresolved incoming values: Cod_P2BUserLvFilter
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LVb_Found
- Source: Codeunit50100.txt:2765
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Cod_P2BUserLvFilter = '') = True
    - LVb_Found := ExistUserLevel(SELECTSTR(LVi_Counter,LVs_UserLevel)) (source line 2764)
      - Upstream LVi_Counter has no tracked assignment on this path
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (STRPOS(LVs_UserLevel,',') > 0) = True -> IF (LVi_CountUserLevel > 3) = True -> CASE  -> IF (Cod_P2BUserLvFilter = '') = True
    - LVb_Found := ExistUserLevel(SELECTSTR(LVi_Counter,LVs_UserLevel)) (source line 2764)
      - Upstream LVi_Counter has no tracked assignment on this path
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (Cod_P2BUserLvFilter = '') = True
    - LVb_Found := ExistUserLevel(SELECTSTR(LVi_Counter,LVs_UserLevel)) (source line 2764)
      - Upstream LVi_Counter has no tracked assignment on this path
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LVs_StepLevel[LVi_CountStepLevel]='MM') AND (LVs_GroupLevel='DIVISI IV')
- Source: Codeunit50100.txt:2768
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Cod_P2BUserLvFilter = '') = True -> IF (LVb_Found) = True
    - Unresolved incoming values: LVs_StepLevel, LVi_CountStepLevel, LVs_GroupLevel
  - Incoming path 2: CASE  -> IF (STRPOS(LVs_UserLevel,',') > 0) = True -> IF (LVi_CountUserLevel > 3) = True -> CASE  -> IF (Cod_P2BUserLvFilter = '') = True -> IF (LVb_Found) = True
    - Unresolved incoming values: LVs_StepLevel, LVi_CountStepLevel, LVs_GroupLevel
  - Incoming path 3: CASE  -> IF (Cod_P2BUserLvFilter = '') = True -> IF (LVb_Found) = True
    - Unresolved incoming values: LVs_StepLevel, LVi_CountStepLevel, LVs_GroupLevel
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LVb_Found = FALSE
- Source: Codeunit50100.txt:2799
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE 
    - LVb_Found := ExistUserLevel(LVs_UserLevel) (source line 2794)
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - Incoming path 2: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE 
    - LVb_Found := ExistUserLevel(LVs_UserLevel) (source line 2794)
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - Incoming path 3: IF (CurrentStep = '') = False -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE 
    - LVb_Found := ExistUserLevel(LVs_UserLevel) (source line 2794)
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GVarStatus <> GVarStatus::Open
- Source: Codeunit50100.txt:2803
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE  -> IF (LVb_Found = FALSE) = True -> CASE 
    - Unresolved incoming values: GVarStatus
  - Incoming path 2: IF (CurrentStep = '') = False -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE  -> IF (LVb_Found = FALSE) = True -> CASE 
    - Unresolved incoming values: GVarStatus
  - Incoming path 3: CASE 
    - Unresolved incoming values: GVarStatus
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.FINDFIRST
- Source: Codeunit50100.txt:2808
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE  -> IF (GVarStatus <> GVarStatus::Open) = True -> CASE 
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 3: CASE 
    - Unresolved incoming values: UserSetup.FINDFIRST
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.COUNT = 1
- Source: Codeunit50100.txt:2810
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup.COUNT
  - Incoming path 2: CASE  -> IF (GVarStatus <> GVarStatus::Open) = True -> CASE  -> IF (UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup.COUNT
  - Incoming path 3: CASE  -> IF (UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup.COUNT
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: P2BNotification
- Source: Codeunit50100.txt:2819
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = True
    - Unresolved incoming values: P2BNotification
  - Incoming path 2: CASE  -> IF (GVarStatus <> GVarStatus::Open) = True -> CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = True
    - Unresolved incoming values: P2BNotification
  - Incoming path 3: CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = True
    - Unresolved incoming values: P2BNotification
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Not Send P2B Notifikasi"
- Source: Codeunit50100.txt:2820
- Table field references:
  - UserSetup -> Table 91 (User Setup).Not Send P2B Notifikasi [Field 50018, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = True -> IF (P2BNotification) = True
    - Unresolved incoming values: UserSetup."Not Send P2B Notifikasi"
  - Incoming path 2: CASE  -> IF (GVarStatus <> GVarStatus::Open) = True -> CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = True -> IF (P2BNotification) = True
    - Unresolved incoming values: UserSetup."Not Send P2B Notifikasi"
  - Incoming path 3: CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = True -> IF (P2BNotification) = True
    - Unresolved incoming values: UserSetup."Not Send P2B Notifikasi"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.COUNT > 1
- Source: Codeunit50100.txt:2827
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = False
    - Unresolved incoming values: UserSetup.COUNT
  - Incoming path 2: CASE  -> IF (GVarStatus <> GVarStatus::Open) = True -> CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = False
    - Unresolved incoming values: UserSetup.COUNT
  - Incoming path 3: CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = False
    - Unresolved incoming values: UserSetup.COUNT
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: P2BNotification
- Source: Codeunit50100.txt:2879
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = False -> IF (UserSetup.COUNT > 1) = True
    - Unresolved incoming values: P2BNotification
  - Incoming path 2: CASE  -> IF (GVarStatus <> GVarStatus::Open) = True -> CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = False -> IF (UserSetup.COUNT > 1) = True
    - Unresolved incoming values: P2BNotification
  - Incoming path 3: CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = False -> IF (UserSetup.COUNT > 1) = True
    - Unresolved incoming values: P2BNotification
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Not Send P2B Notifikasi"
- Source: Codeunit50100.txt:2880
- Table field references:
  - UserSetup -> Table 91 (User Setup).Not Send P2B Notifikasi [Field 50018, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = False -> IF (UserSetup.COUNT > 1) = True -> IF (P2BNotification) = True
    - Unresolved incoming values: UserSetup."Not Send P2B Notifikasi"
  - Incoming path 2: IF (GVarStatus <> GVarStatus::Open) = True -> CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = False -> IF (UserSetup.COUNT > 1) = True -> IF (P2BNotification) = True
    - Unresolved incoming values: UserSetup."Not Send P2B Notifikasi"
  - Incoming path 3: CASE  -> IF (UserSetup.FINDFIRST) = True -> IF (UserSetup.COUNT = 1) = False -> IF (UserSetup.COUNT > 1) = True -> IF (P2BNotification) = True
    - Unresolved incoming values: UserSetup."Not Send P2B Notifikasi"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserApprovalFromList

IF condition: CurrentStep <> ''
- Source: Codeunit50100.txt:1374
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowSetupLine."User Level 2" <> ''
- Source: Codeunit50100.txt:1382
- Table field references:
  - Rec_P2BWorkflowSetupLine -> Table 50056 (P2B Workflow Setup Line).User Level 2 [Field 5, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True
    - Unresolved incoming values: Rec_P2BWorkflowSetupLine."User Level 2"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowSetupLine."User Level 3" <> ''
- Source: Codeunit50100.txt:1384
- Table field references:
  - Rec_P2BWorkflowSetupLine -> Table 50056 (P2B Workflow Setup Line).User Level 3 [Field 6, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True
    - Unresolved incoming values: Rec_P2BWorkflowSetupLine."User Level 3"
  - Incoming path 2: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = False
    - Unresolved incoming values: Rec_P2BWorkflowSetupLine."User Level 3"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'EMAIL'
- Source: Codeunit50100.txt:1400
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True
    - Unresolved incoming values: PResult
  - Incoming path 2: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = False -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True
    - Unresolved incoming values: PResult
  - Incoming path 3: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = False
    - Unresolved incoming values: PResult
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PCurrentOnly
- Source: Codeunit50100.txt:1403
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True
    - Unresolved incoming values: PCurrentOnly
  - Incoming path 2: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = False -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True
    - Unresolved incoming values: PCurrentOnly
  - Incoming path 3: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = False -> IF (PResult = 'EMAIL') = True
    - Unresolved incoming values: PCurrentOnly
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLog.FINDSET
- Source: Codeunit50100.txt:1405
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True
    - Unresolved incoming values: LP2BLog.FINDSET
  - Incoming path 2: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = False -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True
    - Unresolved incoming values: LP2BLog.FINDSET
  - Incoming path 3: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = False -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True
    - Unresolved incoming values: LP2BLog.FINDSET
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WorkflowP2B.Owner = GetUserP2BRespCenter(LP2BLog."User ID"))
- Source: Codeunit50100.txt:1417
- Table field references:
  - WorkflowP2B -> Table 50055 (P2B Workflow Setup Header).Owner [Field 3, Code10]
  - LP2BLog -> Table 50054 (P2B Approval Log).User ID [Field 3, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = False
    - Unresolved incoming values: WorkflowP2B.Owner, LP2BLog."User ID"
  - Incoming path 2: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = False -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = False
    - Unresolved incoming values: WorkflowP2B.Owner, LP2BLog."User ID"
  - Incoming path 3: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = False -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = False
    - Unresolved incoming values: WorkflowP2B.Owner, LP2BLog."User ID"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BNotificationBySubGroup = 1
- Source: Codeunit50100.txt:1424
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True
    - Unresolved incoming values: LP2BNotificationBySubGroup
  - Incoming path 2: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = False -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True
    - Unresolved incoming values: LP2BNotificationBySubGroup
  - Incoming path 3: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = False -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True
    - Unresolved incoming values: LP2BNotificationBySubGroup
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)
- Source: Codeunit50100.txt:1428
- Table field references:
  - LP2BLog -> Table 50054 (P2B Approval Log).Next Step [Field 5, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True
    - LStepWorkflowSubstitution := '' (source line 1426)
    - Unresolved incoming values: LP2BLog."Next Step"
  - Incoming path 2: IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = False -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True
    - LStepWorkflowSubstitution := '' (source line 1426)
    - Unresolved incoming values: LP2BLog."Next Step"
  - Incoming path 3: IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = False -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True
    - LStepWorkflowSubstitution := '' (source line 1426)
    - Unresolved incoming values: LP2BLog."Next Step"
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsMoreThanOneSubGroup(PDocNo)
- Source: Codeunit50100.txt:1430
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True
    - Unresolved incoming values: PDocNo
  - Incoming path 2: IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True
    - Unresolved incoming values: PDocNo
  - Incoming path 3: IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = False -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True
    - Unresolved incoming values: PDocNo
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VOneSubDept AND (VSubDept='4B')
- Source: Codeunit50100.txt:1435
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True
    - Unresolved incoming values: VOneSubDept, VSubDept
  - Incoming path 2: IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True
    - Unresolved incoming values: VOneSubDept, VSubDept
  - Incoming path 3: IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True
    - Unresolved incoming values: VOneSubDept, VSubDept
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERID'
- Source: Codeunit50100.txt:1437
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True -> IF (VOneSubDept AND (VSubDept='4B')) = True
    - Unresolved incoming values: PResult
  - Incoming path 2: IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True -> IF (VOneSubDept AND (VSubDept='4B')) = True
    - Unresolved incoming values: PResult
  - Incoming path 3: IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True -> IF (VOneSubDept AND (VSubDept='4B')) = True
    - Unresolved incoming values: PResult
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERNAME'
- Source: Codeunit50100.txt:1442
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True -> IF (VOneSubDept AND (VSubDept='4B')) = True -> IF (PResult = 'USERID') = True
    - Unresolved incoming values: PResult
  - Incoming path 2: IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True -> IF (VOneSubDept AND (VSubDept='4B')) = True -> IF (PResult = 'USERID') = True
    - Unresolved incoming values: PResult
  - Incoming path 3: IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True -> IF (VOneSubDept AND (VSubDept='4B')) = True -> IF (PResult = 'USERID') = True
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'EMAIL'
- Source: Codeunit50100.txt:1447
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: IF (CurrentStep <> '') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERID'
- Source: Codeunit50100.txt:1452
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True -> CASE  -> IF (PResult = 'EMAIL') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERNAME'
- Source: Codeunit50100.txt:1457
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE  -> IF (PResult = 'USERID') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'EMAIL'
- Source: Codeunit50100.txt:1462
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERID'
- Source: Codeunit50100.txt:1470
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True -> IF (VOneSubDept AND (VSubDept='4B')) = False
    - Unresolved incoming values: PResult
  - Incoming path 2: IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True -> IF (VOneSubDept AND (VSubDept='4B')) = False
    - Unresolved incoming values: PResult
  - Incoming path 3: IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True -> IF (VOneSubDept AND (VSubDept='4B')) = False
    - Unresolved incoming values: PResult
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERNAME'
- Source: Codeunit50100.txt:1475
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True -> IF (VOneSubDept AND (VSubDept='4B')) = False -> IF (PResult = 'USERID') = True
    - Unresolved incoming values: PResult
  - Incoming path 2: IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True -> IF (VOneSubDept AND (VSubDept='4B')) = False -> IF (PResult = 'USERID') = True
    - Unresolved incoming values: PResult
  - Incoming path 3: IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = True -> IF (VOneSubDept AND (VSubDept='4B')) = False -> IF (PResult = 'USERID') = True
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'EMAIL'
- Source: Codeunit50100.txt:1480
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: IF (CurrentStep <> '') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERID'
- Source: Codeunit50100.txt:1485
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True -> CASE  -> IF (PResult = 'EMAIL') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERNAME'
- Source: Codeunit50100.txt:1490
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE  -> IF (PResult = 'USERID') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'EMAIL'
- Source: Codeunit50100.txt:1495
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERID'
- Source: Codeunit50100.txt:1500
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PResult = 'EMAIL') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE  -> IF (PResult = 'EMAIL') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERNAME'
- Source: Codeunit50100.txt:1505
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PResult = 'EMAIL') = True -> CASE  -> IF (PResult = 'USERID') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'EMAIL'
- Source: Codeunit50100.txt:1510
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE  -> IF (PResult = 'USERNAME') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))
- Source: Codeunit50100.txt:1530
- Table field references:
  - LP2BLog -> Table 50054 (P2B Approval Log).User ID [Field 3, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = False
    - Unresolved incoming values: LP2BLog."User ID"
  - Incoming path 2: IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = False
    - Unresolved incoming values: LP2BLog."User ID"
  - Incoming path 3: IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = False
    - Unresolved incoming values: LP2BLog."User ID"
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERID'
- Source: Codeunit50100.txt:1538
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = False -> IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True
    - Unresolved incoming values: PResult
  - Incoming path 2: IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = False -> IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True
    - Unresolved incoming values: PResult
  - Incoming path 3: IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = False -> IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True
    - Unresolved incoming values: PResult
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERNAME'
- Source: Codeunit50100.txt:1540
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = False -> IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (PResult = 'USERID') = True
    - Unresolved incoming values: PResult
  - Incoming path 2: IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = False -> IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (PResult = 'USERID') = True
    - Unresolved incoming values: PResult
  - Incoming path 3: IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True -> IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) = True -> IF (IsMoreThanOneSubGroup(PDocNo)) = False -> IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (PResult = 'USERID') = True
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'EMAIL'
- Source: Codeunit50100.txt:1545
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: IF (CurrentStep <> '') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))
- Source: Codeunit50100.txt:1554
- Table field references:
  - LP2BLog -> Table 50054 (P2B Approval Log).User ID [Field 3, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: LP2BLog."User ID"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: LP2BLog."User ID"
  - Incoming path 3: CASE 
    - Unresolved incoming values: LP2BLog."User ID"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FINDFIRST
- Source: Codeunit50100.txt:1556
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True
    - Unresolved incoming values: LP2BLine.FINDFIRST
  - Incoming path 2: CASE  -> CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True
    - Unresolved incoming values: LP2BLine.FINDFIRST
  - Incoming path 3: CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True
    - Unresolved incoming values: LP2BLine.FINDFIRST
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")
- Source: Codeunit50100.txt:1558
- Table field references:
  - LP2BLog -> Table 50054 (P2B Approval Log).User ID [Field 3, Code50]
  - LP2BLine -> Table 50014 (P2B Line).User ID Responsibility [Field 10, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (LP2BLine.FINDFIRST) = True
    - Unresolved incoming values: LP2BLog."User ID", LP2BLine."User ID Responsibility"
  - Incoming path 2: CASE  -> CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (LP2BLine.FINDFIRST) = True
    - Unresolved incoming values: LP2BLog."User ID", LP2BLine."User ID Responsibility"
  - Incoming path 3: CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (LP2BLine.FINDFIRST) = True
    - Unresolved incoming values: LP2BLog."User ID", LP2BLine."User ID Responsibility"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERID'
- Source: Codeunit50100.txt:1560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (LP2BLine.FINDFIRST) = True -> IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) = True
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE  -> CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (LP2BLine.FINDFIRST) = True -> IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) = True
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (LP2BLine.FINDFIRST) = True -> IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) = True
    - Unresolved incoming values: PResult
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERNAME'
- Source: Codeunit50100.txt:1562
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'EMAIL'
- Source: Codeunit50100.txt:1567
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PResult = 'USERNAME') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE  -> IF (PResult = 'USERNAME') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)
- Source: Codeunit50100.txt:1573
- Table field references:
  - LP2BLog -> Table 50054 (P2B Approval Log).User ID [Field 3, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (LP2BLine.FINDFIRST) = True -> IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) = False
    - Unresolved incoming values: LP2BLog."User ID", CurrentStep
  - Incoming path 2: CASE  -> CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (LP2BLine.FINDFIRST) = True -> IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) = False
    - Unresolved incoming values: LP2BLog."User ID", CurrentStep
  - Incoming path 3: CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (LP2BLine.FINDFIRST) = True -> IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) = False
    - Unresolved incoming values: LP2BLog."User ID", CurrentStep
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERID'
- Source: Codeunit50100.txt:1575
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (LP2BLine.FINDFIRST) = True -> IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) = False -> IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) = True
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE  -> CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (LP2BLine.FINDFIRST) = True -> IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) = False -> IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) = True
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE  -> IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) = True -> IF (LP2BLine.FINDFIRST) = True -> IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) = False -> IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) = True
    - Unresolved incoming values: PResult
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'USERNAME'
- Source: Codeunit50100.txt:1577
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'EMAIL'
- Source: Codeunit50100.txt:1582
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PResult = 'USERNAME') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 2: CASE  -> IF (PResult = 'USERNAME') = True -> CASE 
    - Unresolved incoming values: PResult
  - Incoming path 3: CASE 
    - Unresolved incoming values: PResult
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

- 114 additional IF/CASE nodes omitted for report size.

### Codeunit 50100.GetUserEmail

IF condition: PUserID <> ''
- Source: Codeunit50100.txt:2566
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PUserID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_UserSetup.GET(PUserID)
- Source: Codeunit50100.txt:2567
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PUserID <> '') = True
    - Unresolved incoming values: PUserID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_UserSetup."P2B User Email" <> ''
- Source: Codeunit50100.txt:2568
- Table field references:
  - Rec_UserSetup -> Table 91 (User Setup).P2B User Email [Field 50053, Text80]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PUserID <> '') = True -> IF (Rec_UserSetup.GET(PUserID)) = True
    - Unresolved incoming values: Rec_UserSetup."P2B User Email"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserFlagBySystem

IF condition: LUserSetup.FIND('-')
- Source: Codeunit50100.txt:3161
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserIDByLevelP2BRespCenter

IF condition: LUserSetup.FIND('-')
- Source: Codeunit50100.txt:4701
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserLevelP2B

IF condition: LUserSetup.FINDFIRST
- Source: Codeunit50100.txt:483
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LUserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserName

IF condition: User.FINDFIRST
- Source: Codeunit50100.txt:2617
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: User.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Salesperson.GET(PUserID)
- Source: Codeunit50100.txt:2620
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (User.FINDFIRST) = False
    - Unresolved incoming values: PUserID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserNameRequesterP2B

IF condition: LP2BLog.FINDFIRST
- Source: Codeunit50100.txt:3123
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLog.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserP2BRespCenter

IF condition: LUserSetup.FINDFIRST
- Source: Codeunit50100.txt:473
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LUserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserP2BSupervisor

IF condition: LUserSetup.FIND('-')
- Source: Codeunit50100.txt:4800
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.HasStepSubstitution

IF condition: STRPOS(PStep,' ') > 0
- Source: Codeunit50100.txt:4711
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PStep = LStepSubstitution
- Source: Codeunit50100.txt:4719
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRPOS(PStep,' ') > 0) = True
    - LStepSubstitution := COPYSTR(LStepSubstitution,1,STRPOS(LStepSubstitution,'=')-1) (source line 4718)
      - Depends on LStepSubstitution assigned COPYSTR(LStepSubstitution,1,STRPOS(LStepSubstitution,'=')-1) at line 4718
    - Unresolved incoming values: PStep
  - Incoming path 2: IF (STRPOS(PStep,' ') > 0) = False
    - LStepSubstitution := COPYSTR(LStepSubstitution,1,STRPOS(LStepSubstitution,'=')-1) (source line 4718)
      - Depends on LStepSubstitution assigned COPYSTR(LStepSubstitution,1,STRPOS(LStepSubstitution,'=')-1) at line 4718
    - Unresolved incoming values: PStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.InitializeUserID

IF condition: PUserLevel = GlobalLevel[LVi_Counter]
- Source: Codeunit50100.txt:747
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PUserLevel, GlobalLevel, LVi_Counter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.FINDFIRST
- Source: Codeunit50100.txt:752
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PUserLevel = GlobalLevel[LVi_Counter]) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LVb_Found = FALSE
- Source: Codeunit50100.txt:769
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PUserLevel = GlobalLevel[LVi_Counter]) = True -> IF (UserSetup.FINDFIRST) = True
    - Unresolved incoming values: LVb_Found
  - Incoming path 2: IF (PUserLevel = GlobalLevel[LVi_Counter]) = True -> IF (UserSetup.FINDFIRST) = False
    - Unresolved incoming values: LVb_Found
  - Incoming path 3: IF (PUserLevel = GlobalLevel[LVi_Counter]) = False
    - Unresolved incoming values: LVb_Found
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.InitializeWorkflowStep

IF condition: Rec_P2BWorkflowSetupLine.FINDSET
- Source: Codeunit50100.txt:848
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_P2BWorkflowSetupLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsBackOffice

IF condition: LRespCtr.GET(RespCtrCode)
- Source: Codeunit50100.txt:415
- Assignment provenance: path_specific; symbolic only, not evaluated
    - RespCtrCode := GetUserP2BRespCenter(PUserID) (source line 414)
      - Upstream PUserID has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::"Back Office"
- Source: Codeunit50100.txt:418
- Table field references:
  - LRespCtr -> Table 5714 (Responsibility Center).P2B Job Title [Field 50053, Option]
- Option member: P2B Job Title::Back Office - resolved; allowed values: Divisi, Back Office, KPC, HRO, Sales Dept.
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LRespCtr.GET(RespCtrCode)) = True
    - Unresolved incoming values: LRespCtr."P2B Job Title"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsCrossDivisi

IF condition: P2BHeader.Owner=''
- Source: Codeunit50100.txt:368
- Table field references:
  - P2BHeader -> Table 50013 (P2B Header).Owner [Field 5, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: P2BHeader.Owner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: P2BHeader.Owner= P2BHeader.Requester
- Source: Codeunit50100.txt:369
- Table field references:
  - P2BHeader -> Table 50013 (P2B Header).Owner [Field 5, Code10]
  - P2BHeader -> Table 50013 (P2B Header).Requester [Field 4, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (P2BHeader.Owner='') = True
    - Unresolved incoming values: P2BHeader.Owner, P2BHeader.Requester
  - Incoming path 2: IF (P2BHeader.Owner='') = False
    - Unresolved incoming values: P2BHeader.Owner, P2BHeader.Requester
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsDivisi(P2BHeader.Owner) OR IsDivisi(P2BHeader.Requester)
- Source: Codeunit50100.txt:372
- Table field references:
  - P2BHeader -> Table 50013 (P2B Header).Owner [Field 5, Code10]
  - P2BHeader -> Table 50013 (P2B Header).Requester [Field 4, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (P2BHeader.Owner='') = True -> IF (P2BHeader.Owner= P2BHeader.Requester) = True
    - Unresolved incoming values: P2BHeader.Owner, P2BHeader.Requester
  - Incoming path 2: IF (P2BHeader.Owner='') = False -> IF (P2BHeader.Owner= P2BHeader.Requester) = True
    - Unresolved incoming values: P2BHeader.Owner, P2BHeader.Requester
  - Incoming path 3: IF (P2BHeader.Owner='') = True -> IF (P2BHeader.Owner= P2BHeader.Requester) = False
    - Unresolved incoming values: P2BHeader.Owner, P2BHeader.Requester
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsDivisi

IF condition: LRespCtr."P2B Resp. Owner"
- Source: Codeunit50100.txt:383
- Table field references:
  - LRespCtr -> Table 5714 (Responsibility Center).P2B Resp. Owner [Field 50006, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LRespCtr."P2B Resp. Owner"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsKPC

IF condition: LRespCtr.GET(RespCtrCode)
- Source: Codeunit50100.txt:437
- Assignment provenance: path_specific; symbolic only, not evaluated
    - RespCtrCode := GetUserP2BRespCenter(PUserID) (source line 436)
      - Upstream PUserID has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::KPC) AND (Rec_UserSetup."P2B Sub Dept. Filter" <> '')
- Source: Codeunit50100.txt:442
- Table field references:
  - LRespCtr -> Table 5714 (Responsibility Center).P2B Job Title [Field 50053, Option]
  - Rec_UserSetup -> Table 91 (User Setup).P2B Sub Dept. Filter [Field 50052, Code20]
- Option member: P2B Job Title::KPC - resolved; allowed values: Divisi, Back Office, KPC, HRO, Sales Dept.
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LRespCtr.GET(RespCtrCode)) = True
    - Unresolved incoming values: LRespCtr."P2B Job Title", Rec_UserSetup."P2B Sub Dept. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsMoreThanOneSubDept

IF condition: LP2BLine.FIND('-')
- Source: Codeunit50100.txt:4765
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OneSubDept
- Source: Codeunit50100.txt:4779
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FIND('-')) = True
    - OneSubDept := LJumlahSubDept = 1 (source line 4778)
      - Upstream LJumlahSubDept has no tracked assignment on this path
  - Incoming path 2: IF (LP2BLine.FIND('-')) = False
    - OneSubDept := LJumlahSubDept = 1 (source line 4778)
      - Upstream LJumlahSubDept has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsMoreThanOneSubGroup

IF condition: LP2BLine.FIND('-')
- Source: Codeunit50100.txt:4741
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsOwner

IF condition: PRespCenterOwner = GetUserP2BRespCenter(PUserID)
- Source: Codeunit50100.txt:391
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PRespCenterOwner, PUserID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsRespCenterHasNoLocation

IF condition: (PRespCenter = LRespCode) AND (LVariantCode = PVariant)
- Source: Codeunit50100.txt:166
- Assignment provenance: path_specific; symbolic only, not evaluated
    - LVariantCode := SELECTSTR(2,RespCenterHasNoLocation[LVi_Counter]) (source line 165)
      - Upstream RespCenterHasNoLocation has no tracked assignment on this path
      - Upstream LVi_Counter has no tracked assignment on this path
    - Unresolved incoming values: PRespCenter, LRespCode, PVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PRangeLocationCode = ''
- Source: Codeunit50100.txt:175
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PRespCenter = LRespCode) AND (LVariantCode = PVariant)) = True
    - Unresolved incoming values: PRangeLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PRangeLocationCode<>''
- Source: Codeunit50100.txt:188
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PRespCenter = LRespCode) AND (LVariantCode = PVariant)) = True -> IF (PRangeLocationCode = '') = True
    - PRangeLocationCode := COPYSTR(RespCenterHasNoLocation[LVi_Counter],                   LVi_Index,STRLEN(RespCenterHasNoLocation[LVi_Counter])) (source line 176)
      - Upstream RespCenterHasNoLocation has no tracked assignment on this path
      - Upstream LVi_Counter has no tracked assignment on this path
  - Incoming path 2: IF ((PRespCenter = LRespCode) AND (LVariantCode = PVariant)) = True -> IF (PRangeLocationCode = '') = False
    - PRangeLocationCode := PRangeLocationCode +',' +COPYSTR(RespCenterHasNoLocation[LVi_Counter],                   LVi_Index,STRLEN(RespCenterHasNoLocation[LVi_Counter])) (source line 179)
      - Depends on PRangeLocationCode assigned PRangeLocationCode +',' +COPYSTR(RespCenterHasNoLocation[LVi_Counter],                   LVi_Index,STRLEN(RespCenterHasNoLocation[LVi_Counter])) at line 179
      - Upstream RespCenterHasNoLocation has no tracked assignment on this path
  - Incoming path 3: IF ((PRespCenter = LRespCode) AND (LVariantCode = PVariant)) = False
    - Unresolved incoming values: PRangeLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsRespCenterOwner

IF condition: LRespCenter.GET(PRespCenter)
- Source: Codeunit50100.txt:312
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PRespCenter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCenter."P2B Resp. Owner"
- Source: Codeunit50100.txt:313
- Table field references:
  - LRespCenter -> Table 5714 (Responsibility Center).P2B Resp. Owner [Field 50006, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LRespCenter.GET(PRespCenter)) = True
    - Unresolved incoming values: LRespCenter."P2B Resp. Owner"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsSalesAdmin

IF condition: (LevelUserID IN ['SALES ADMIN CIKARANG','SALES ADMIN PLG','SALES ADMIN 18BD','SALES ADMIN STR'])
- Source: Codeunit50100.txt:403
- Assignment provenance: path_specific; symbolic only, not evaluated
    - LevelUserID := GetUserLevelP2B(PUserID) (source line 401)
      - Upstream PUserID has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsSkipApproveLevel

IF condition: LUserSetup.FINDFIRST
- Source: Codeunit50100.txt:3519
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LUserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsSpesialPerson

IF condition: (GetUserLevelP2B(PUserID) IN       ['MIS MANAGER',       'HRO MANAGER',       'FINANCE MANAGER',       'NON CANON DIREKTUR',       'SALES DIREKTUR',       'PRESIDEN DIREKTUR',       'DIV_DIR',       'CHAIRMAN'])
- Source: Codeunit50100.txt:453
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PUserID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.LocationWMS

IF condition: LLocation.FINDFIRST
- Source: Codeunit50100.txt:4085
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LLocation.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LLocation.Ownership
- Source: Codeunit50100.txt:4087
- Table field references:
  - LLocation -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LLocation.FINDFIRST) = True
    - Unresolved incoming values: LLocation.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.Posted

IF condition: NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current Approval4")            AND (GetUserLevelP2B(USERID)<>'ADMINISTRATOR')
- Source: Codeunit50100.txt:3695
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting To" = "Posting To"::Loan
- Source: Codeunit50100.txt:3699
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = True
  - Incoming path 2: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Loan Type"="Loan Type"::Customer
- Source: Codeunit50100.txt:3701
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = True -> IF ("Posting To" = "Posting To"::Loan) = True
  - Incoming path 2: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = False -> IF ("Posting To" = "Posting To"::Loan) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Loan Type"="Loan Type"::Department
- Source: Codeunit50100.txt:3703
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = True -> IF ("Posting To" = "Posting To"::Loan) = True -> IF ("Loan Type"="Loan Type"::Customer) = False
  - Incoming path 2: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = False -> IF ("Posting To" = "Posting To"::Loan) = True -> IF ("Loan Type"="Loan Type"::Customer) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Posting To"
- Source: Codeunit50100.txt:3707
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WMS
- Source: Codeunit50100.txt:3713
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = False -> IF ("Posting To" = "Posting To"::Loan) = False -> CASE "Posting To" IN ("Posting To"::"Item Journal")
    - WMS := FALSE (source line 3712)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location")
- Source: Codeunit50100.txt:3725
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = False -> IF ("Posting To" = "Posting To"::Loan) = False -> CASE "Posting To" IN ("Posting To"::"Transfer Order")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.PostingItemJournal

IF condition: LOldItemJnlLine.COUNT<>0
- Source: Codeunit50100.txt:3932
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LOldItemJnlLine.COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LOldItemJnlLine.FIND('-')
- Source: Codeunit50100.txt:3942
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldItemJnlLine.COUNT<>0) = True
  - Incoming path 2: IF (LOldItemJnlLine.COUNT<>0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: Codeunit50100.txt:3946
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldItemJnlLine.COUNT<>0) = True -> IF (LOldItemJnlLine.FIND('-')) = True
  - Incoming path 2: IF (LOldItemJnlLine.COUNT<>0) = False -> IF (LOldItemJnlLine.FIND('-')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Status = LP2BLine.Status::Close
- Source: Codeunit50100.txt:3948
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Status [Field 17, Option]
- Option member: Status::Close - resolved; allowed values: Open, Release, Cancel, Approve, Close
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldItemJnlLine.COUNT<>0) = True -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LP2BLine.Status
  - Incoming path 2: IF (LOldItemJnlLine.COUNT<>0) = False -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LP2BLine.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Status=LP2BLine.Status::Release
- Source: Codeunit50100.txt:3950
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Status [Field 17, Option]
- Option member: Status::Release - resolved; allowed values: Open, Release, Cancel, Approve, Close
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldItemJnlLine.COUNT<>0) = True -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = False
    - Unresolved incoming values: LP2BLine.Status
  - Incoming path 2: IF (LOldItemJnlLine.COUNT<>0) = False -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = False
    - Unresolved incoming values: LP2BLine.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LOldItemJnlLine.FINDLAST
- Source: Codeunit50100.txt:3962
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldItemJnlLine.COUNT<>0) = True -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = True
    - Unresolved incoming values: LOldItemJnlLine.FINDLAST
  - Incoming path 2: IF (LOldItemJnlLine.COUNT<>0) = False -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = True
    - Unresolved incoming values: LOldItemJnlLine.FINDLAST
  - Incoming path 3: IF (LOldItemJnlLine.COUNT<>0) = True -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = False -> IF (LP2BLine.Status=LP2BLine.Status::Release) = True
    - Unresolved incoming values: LOldItemJnlLine.FINDLAST
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: Codeunit50100.txt:3966
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldItemJnlLine.COUNT<>0) = True -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = True -> IF (LOldItemJnlLine.FINDLAST) = True
  - Incoming path 2: IF (LOldItemJnlLine.COUNT<>0) = False -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = True -> IF (LOldItemJnlLine.FINDLAST) = True
  - Incoming path 3: IF (LOldItemJnlLine.COUNT<>0) = True -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = False -> IF (LP2BLine.Status=LP2BLine.Status::Release) = True -> IF (LOldItemJnlLine.FINDLAST) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemJnlLine."Document No." = ''
- Source: Codeunit50100.txt:3973
- Table field references:
  - LItemJnlLine -> Table 83 (Item Journal Line).Document No. [Field 7, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldItemJnlLine.COUNT<>0) = True -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = True -> IF (LOldItemJnlLine.FINDLAST) = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LItemJnlLine."Document No."
  - Incoming path 2: IF (LOldItemJnlLine.COUNT<>0) = False -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = True -> IF (LOldItemJnlLine.FINDLAST) = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LItemJnlLine."Document No."
  - Incoming path 3: IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = False -> IF (LP2BLine.Status=LP2BLine.Status::Release) = True -> IF (LOldItemJnlLine.FINDLAST) = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LItemJnlLine."Document No."
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Owner<>''
- Source: Codeunit50100.txt:3987
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Owner [Field 50035, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = True -> IF (LOldItemJnlLine.FINDLAST) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LItemJnlLine."Document No." = '') = True
    - Unresolved incoming values: LP2BLine.Owner
  - Incoming path 2: IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = True -> IF (LOldItemJnlLine.FINDLAST) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LItemJnlLine."Document No." = '') = True
    - Unresolved incoming values: LP2BLine.Owner
  - Incoming path 3: IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = False -> IF (LP2BLine.Status=LP2BLine.Status::Release) = True -> IF (LOldItemJnlLine.FINDLAST) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LItemJnlLine."Document No." = '') = True
    - Unresolved incoming values: LP2BLine.Owner
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemJnlLine."Salespers./Purch. Code" <> ''
- Source: Codeunit50100.txt:4027
- Table field references:
  - LItemJnlLine -> Table 83 (Item Journal Line).Salespers./Purch. Code [Field 23, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: LItemJnlLine."Salespers./Purch. Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: LItemJnlLine."Salespers./Purch. Code"
  - Incoming path 3: CASE 
    - Unresolved incoming values: LItemJnlLine."Salespers./Purch. Code"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_DfltDim.GET(13,LItemJnlLine."Salespers./Purch. Code",'SLSPERSON')
- Source: Codeunit50100.txt:4028
- Table field references:
  - LItemJnlLine -> Table 83 (Item Journal Line).Salespers./Purch. Code [Field 23, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LItemJnlLine."Salespers./Purch. Code" <> '') = True
    - Unresolved incoming values: LItemJnlLine."Salespers./Purch. Code"
  - Incoming path 2: CASE  -> IF (LItemJnlLine."Salespers./Purch. Code" <> '') = True
    - Unresolved incoming values: LItemJnlLine."Salespers./Purch. Code"
  - Incoming path 3: CASE  -> IF (LItemJnlLine."Salespers./Purch. Code" <> '') = True
    - Unresolved incoming values: LItemJnlLine."Salespers./Purch. Code"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromCommentLineJnl.FINDFIRST
- Source: Codeunit50100.txt:4042
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LItemJnlLine."Salespers./Purch. Code" <> '') = True -> IF (Rec_DfltDim.GET(13,LItemJnlLine."Salespers./Purch. Code",'SLSPERSON')) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromCommentLineJnl.FINDFIRST
  - Incoming path 2: CASE  -> IF (LItemJnlLine."Salespers./Purch. Code" <> '') = True -> IF (Rec_DfltDim.GET(13,LItemJnlLine."Salespers./Purch. Code",'SLSPERSON')) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromCommentLineJnl.FINDFIRST
  - Incoming path 3: CASE  -> IF (LItemJnlLine."Salespers./Purch. Code" <> '') = True -> IF (Rec_DfltDim.GET(13,LItemJnlLine."Salespers./Purch. Code",'SLSPERSON')) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromCommentLineJnl.FINDFIRST
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.PostingLoan

IF condition: "Loan-to Customer No."<> ''
- Source: Codeunit50100.txt:4401
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Area Code"<>''
- Source: Codeunit50100.txt:4404
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Loan-to Customer No."<> '') = True
  - Incoming path 2: IF ("Loan-to Customer No."<> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Purchaser Code"<>''
- Source: Codeunit50100.txt:4407
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = True
  - Incoming path 2: IF ("Loan-to Customer No."<> '') = False -> IF ("Area Code"<>'') = True
  - Incoming path 3: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Ship-to Code" <> ''
- Source: Codeunit50100.txt:4411
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True
  - Incoming path 2: IF ("Loan-to Customer No."<> '') = False -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True
  - Incoming path 3: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = False -> IF ("Purchaser Code"<>'') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: Codeunit50100.txt:4445
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True
  - Incoming path 2: IF ("Loan-to Customer No."<> '') = False -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True
  - Incoming path 3: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = False -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Owner <> ''
- Source: Codeunit50100.txt:4459
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Owner [Field 50035, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LP2BLine.Owner
  - Incoming path 2: IF ("Loan-to Customer No."<> '') = False -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LP2BLine.Owner
  - Incoming path 3: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = False -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LP2BLine.Owner
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LTrfLine2.FINDSET (TRUE, TRUE)
- Source: Codeunit50100.txt:4470
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = True
  - Incoming path 2: IF ("Loan-to Customer No."<> '') = False -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = True
  - Incoming path 3: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = False -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.PostingOwnerTransfer

IF condition: LOldOwnTransfer.COUNT<>0
- Source: Codeunit50100.txt:4112
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LOldOwnTransfer.COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Warehouse Code"='CKG'
- Source: Codeunit50100.txt:4116
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldOwnTransfer.COUNT<>0) = True
  - Incoming path 2: IF (LOldOwnTransfer.COUNT<>0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LOldOwnTransfer.FIND('-')
- Source: Codeunit50100.txt:4121
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = True
  - Incoming path 2: IF (LOldOwnTransfer.COUNT<>0) = False -> IF ("Warehouse Code"='CKG') = True
  - Incoming path 3: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: Codeunit50100.txt:4125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True
  - Incoming path 2: IF (LOldOwnTransfer.COUNT<>0) = False -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True
  - Incoming path 3: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = False -> IF (LOldOwnTransfer.FIND('-')) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Status=LP2BLine.Status::Close
- Source: Codeunit50100.txt:4127
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Status [Field 17, Option]
- Option member: Status::Close - resolved; allowed values: Open, Release, Cancel, Approve, Close
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LP2BLine.Status
  - Incoming path 2: IF (LOldOwnTransfer.COUNT<>0) = False -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LP2BLine.Status
  - Incoming path 3: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = False -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LP2BLine.Status
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Status=LP2BLine.Status::Release
- Source: Codeunit50100.txt:4129
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Status [Field 17, Option]
- Option member: Status::Release - resolved; allowed values: Open, Release, Cancel, Approve, Close
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = False
    - Unresolved incoming values: LP2BLine.Status
  - Incoming path 2: IF (LOldOwnTransfer.COUNT<>0) = False -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = False
    - Unresolved incoming values: LP2BLine.Status
  - Incoming path 3: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = False -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = False
    - Unresolved incoming values: LP2BLine.Status
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: Codeunit50100.txt:4140
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = True
  - Incoming path 2: IF (LOldOwnTransfer.COUNT<>0) = False -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = True
  - Incoming path 3: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = False -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LOldOwnTransfer.FINDLAST
- Source: Codeunit50100.txt:4144
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LOldOwnTransfer.FINDLAST
  - Incoming path 2: IF (LOldOwnTransfer.COUNT<>0) = False -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LOldOwnTransfer.FINDLAST
  - Incoming path 3: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = False -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LOldOwnTransfer.FINDLAST
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LOwnTransfer."Journal Batch Name" = ''
- Source: Codeunit50100.txt:4153
- Table field references:
  - LOwnTransfer -> Table 50037 (Ownership Transfer).Journal Batch Name [Field 10, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LOldOwnTransfer.FINDLAST) = True
    - Unresolved incoming values: LOwnTransfer."Journal Batch Name"
  - Incoming path 2: IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LOldOwnTransfer.FINDLAST) = True
    - Unresolved incoming values: LOwnTransfer."Journal Batch Name"
  - Incoming path 3: IF ("Warehouse Code"='CKG') = False -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LOldOwnTransfer.FINDLAST) = True
    - Unresolved incoming values: LOwnTransfer."Journal Batch Name"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tOT.FIND('-')
- Source: Codeunit50100.txt:4159
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tOJB."No. Series" <> ''
- Source: Codeunit50100.txt:4163
- Table field references:
  - tOJB -> Table 50036 (Ownership Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (tOT.FIND('-')) = False
    - Unresolved incoming values: tOJB."No. Series"
  - Incoming path 2: CASE  -> IF (tOT.FIND('-')) = False
    - Unresolved incoming values: tOJB."No. Series"
  - Incoming path 3: CASE  -> IF (tOT.FIND('-')) = False
    - Unresolved incoming values: tOJB."No. Series"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LOwnTransfer."Document No." = ''
- Source: Codeunit50100.txt:4175
- Table field references:
  - LOwnTransfer -> Table 50037 (Ownership Transfer).Document No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (tOT.FIND('-')) = True -> CASE 
    - LOwnTransfer."Document No." := LOwnTransfer."Document No." (source line 4160)
      - Depends on LOwnTransfer."Document No." assigned LOwnTransfer."Document No." at line 4160
  - Incoming path 2: CASE  -> IF (tOT.FIND('-')) = True -> CASE 
    - LOwnTransfer."Document No." := LOwnTransfer."Document No." (source line 4160)
      - Depends on LOwnTransfer."Document No." assigned LOwnTransfer."Document No." at line 4160
  - Incoming path 3: CASE  -> IF (tOT.FIND('-')) = True -> CASE 
    - LOwnTransfer."Document No." := LOwnTransfer."Document No." (source line 4160)
      - Depends on LOwnTransfer."Document No." assigned LOwnTransfer."Document No." at line 4160
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LOldOwnTransfer.FINDLAST
- Source: Codeunit50100.txt:4192
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (tOT.FIND('-')) = True -> CASE  -> IF (LOwnTransfer."Document No." = '') = True -> CASE 
    - Unresolved incoming values: LOldOwnTransfer.FINDLAST
  - Incoming path 2: CASE  -> IF (tOT.FIND('-')) = True -> CASE  -> IF (LOwnTransfer."Document No." = '') = True -> CASE 
    - Unresolved incoming values: LOldOwnTransfer.FINDLAST
  - Incoming path 3: CASE  -> IF (tOT.FIND('-')) = True -> CASE  -> IF (LOwnTransfer."Document No." = '') = True -> CASE 
    - Unresolved incoming values: LOldOwnTransfer.FINDLAST
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LOwnTransfer."Document No." = ''
- Source: Codeunit50100.txt:4199
- Table field references:
  - LOwnTransfer -> Table 50037 (Ownership Transfer).Document No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tOT.FIND('-')) = True -> CASE  -> IF (LOwnTransfer."Document No." = '') = True -> CASE  -> IF (LOldOwnTransfer.FINDLAST) = True -> CASE 
    - Unresolved incoming values: LOwnTransfer."Document No."
  - Incoming path 2: IF (tOT.FIND('-')) = True -> CASE  -> IF (LOwnTransfer."Document No." = '') = True -> CASE  -> IF (LOldOwnTransfer.FINDLAST) = True -> CASE 
    - Unresolved incoming values: LOwnTransfer."Document No."
  - Incoming path 3: IF (tOT.FIND('-')) = True -> CASE  -> IF (LOwnTransfer."Document No." = '') = True -> CASE  -> IF (LOldOwnTransfer.FINDLAST) = True -> CASE 
    - Unresolved incoming values: LOwnTransfer."Document No."
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.PostingTransferOrder

IF condition: LP2BLine.FIND('-')
- Source: Codeunit50100.txt:4305
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Owner <> ''
- Source: Codeunit50100.txt:4319
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Owner [Field 50035, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LP2BLine.Owner
  - Incoming path 2: IF (LP2BLine.FIND('-')) = False
    - Unresolved incoming values: LP2BLine.Owner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LTrfLine2.FINDSET (TRUE, TRUE)
- Source: Codeunit50100.txt:4329
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = True
  - Incoming path 2: IF (LP2BLine.FIND('-')) = False -> IF (LP2BLine.Owner <> '') = True
  - Incoming path 3: IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.PostingTransferOrderWMS

IF condition: "From Location Ownership" <> ''
- Source: Codeunit50100.txt:3816
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: Codeunit50100.txt:3857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("From Location Ownership" <> '') = True
  - Incoming path 2: IF ("From Location Ownership" <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Owner <> ''
- Source: Codeunit50100.txt:3868
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Owner [Field 50035, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("From Location Ownership" <> '') = True -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LP2BLine.Owner
  - Incoming path 2: IF ("From Location Ownership" <> '') = False -> IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LP2BLine.Owner
  - Incoming path 3: IF ("From Location Ownership" <> '') = True -> IF (LP2BLine.FIND('-')) = False
    - Unresolved incoming values: LP2BLine.Owner
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LTrfHeader."From Location Ownership" <> ''
- Source: Codeunit50100.txt:3870
- Table field references:
  - LTrfHeader -> Table 5740 (Transfer Header).From Location Ownership [Field 50026, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("From Location Ownership" <> '') = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = False
    - Unresolved incoming values: LTrfHeader."From Location Ownership"
  - Incoming path 2: IF ("From Location Ownership" <> '') = False -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = False
    - Unresolved incoming values: LTrfHeader."From Location Ownership"
  - Incoming path 3: IF ("From Location Ownership" <> '') = True -> IF (LP2BLine.FIND('-')) = False -> IF (LP2BLine.Owner <> '') = False
    - Unresolved incoming values: LTrfHeader."From Location Ownership"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LTrfLine2.FINDSET (TRUE, TRUE)
- Source: Codeunit50100.txt:3880
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("From Location Ownership" <> '') = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = True
  - Incoming path 2: IF ("From Location Ownership" <> '') = False -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = True
  - Incoming path 3: IF ("From Location Ownership" <> '') = True -> IF (LP2BLine.FIND('-')) = False -> IF (LP2BLine.Owner <> '') = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.ProcessWorkflow

IF condition: WorkflowP2B.FINDFIRST
- Source: Codeunit50100.txt:998
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WorkflowP2B.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WorkflowP2BLine.FINDFIRST
- Source: Codeunit50100.txt:1008
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True
    - Unresolved incoming values: WorkflowP2BLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GVarOldStep = WorkflowP2BLine."User Level"
- Source: Codeunit50100.txt:1009
- Table field references:
  - WorkflowP2BLine -> Table 50056 (P2B Workflow Setup Line).User Level [Field 3, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True
    - GVarOldStep := "Current Step" (source line 1002)
    - Unresolved incoming values: WorkflowP2BLine."User Level"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GVarStatus = GVarStatus::Open
- Source: Codeunit50100.txt:1016
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True
    - GVarStatus := Status (source line 1001)
      - Upstream Status has no tracked assignment on this path
  - Incoming path 2: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False
    - GVarStatus := Status (source line 1001)
      - Upstream Status has no tracked assignment on this path
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False
    - Unresolved incoming values: GVarStatus
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GVarStatus = GVarStatus::Release
- Source: Codeunit50100.txt:1030
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True -> IF (GVarStatus = GVarStatus::Open) = False
    - GVarStatus := Status (source line 1001)
      - Upstream Status has no tracked assignment on this path
  - Incoming path 2: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False -> IF (GVarStatus = GVarStatus::Open) = False
    - GVarStatus := Status (source line 1001)
      - Upstream Status has no tracked assignment on this path
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False -> IF (GVarStatus = GVarStatus::Open) = False
    - Unresolved incoming values: GVarStatus
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDefaultFirstStep)                AND("Posting To" = "Posting To"::Loan)
- Source: Codeunit50100.txt:1032
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True
    - GVarOldStep := "Current Step" (source line 1002)
    - Unresolved incoming values: USERID, Owner, TextDefaultFirstStep
  - Incoming path 2: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True
    - GVarOldStep := "Current Step" (source line 1002)
    - Unresolved incoming values: USERID, Owner, TextDefaultFirstStep
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True
    - Unresolved incoming values: USERID, Owner, GVarOldStep, TextDefaultFirstStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Current Step" = '') OR ("Current Step" = 'FINISH')
- Source: Codeunit50100.txt:1042
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True -> IF ((IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDe…) = True
  - Incoming path 2: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True -> IF ((IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDe…) = True
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True -> IF ((IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDe…) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetNextStep("Current Step") <> ''
- Source: Codeunit50100.txt:1061
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True -> IF ((IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDe…) = True -> IF (("Current Step" = '') OR ("Current Step" = 'FINISH')) = False
  - Incoming path 2: IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True -> IF ((IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDe…) = True -> IF (("Current Step" = '') OR ("Current Step" = 'FINISH')) = False
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True -> IF ((IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDe…) = True -> IF (("Current Step" = '') OR ("Current Step" = 'FINISH')) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GVarStatus = GVarStatus::Cancel
- Source: Codeunit50100.txt:1082
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = False
    - GVarStatus := Status (source line 1001)
      - Upstream Status has no tracked assignment on this path
  - Incoming path 2: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = False
    - GVarStatus := Status (source line 1001)
      - Upstream Status has no tracked assignment on this path
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = False
    - Unresolved incoming values: GVarStatus
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting To"="Posting To"::Loan)AND("Salesperson Code"<>'')
- Source: Codeunit50100.txt:1094
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True -> IF (GVarStatus = GVarStatus::Open) = True
  - Incoming path 2: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False -> IF (GVarStatus = GVarStatus::Open) = True
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False -> IF (GVarStatus = GVarStatus::Open) = True
  - 24 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.Released

IF condition: "Flag Consumables/Inventaris" = "Flag Consumables/Inventaris"::"Consumables-Inventaris"
- Source: Codeunit50100.txt:3341
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Posting To"
- Source: Codeunit50100.txt:3344
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec."Flag Fisik" = Rec."Flag System"
- Source: Codeunit50100.txt:3354
- Table field references:
  - Rec -> Table 50013 (P2B Header).Flag Fisik [Field 39, Boolean]
  - Rec -> Table 50013 (P2B Header).Flag System [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Flag Consumables/Inventaris" = "Flag Consumables/Inventaris"::"Consumables-Inventaris") = True -> CASE "Posting To" IN ("Posting To"::"Transfer Order","Posting To"::Loan)
    - Unresolved incoming values: Rec."Flag Fisik", Rec."Flag System"
  - Incoming path 2: IF ("Flag Consumables/Inventaris" = "Flag Consumables/Inventaris"::"Consumables-Inventaris") = True -> CASE "Posting To" IN ("Posting To"::"Item Journal")
    - Unresolved incoming values: Rec."Flag Fisik", Rec."Flag System"
  - Incoming path 3: IF ("Flag Consumables/Inventaris" = "Flag Consumables/Inventaris"::"Consumables-Inventaris") = True -> CASE "Posting To" unmatched
    - Unresolved incoming values: Rec."Flag Fisik", Rec."Flag System"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.ResetAllUserEmailInWorkflow

IF condition: LP2BLog.FINDSET
- Source: Codeunit50100.txt:2909
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLog.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.SendEmail

IF condition: UserAdministrator <> ''
- Source: Codeunit50100.txt:2203
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserAdministrator
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PCurrentStep = ''
- Source: Codeunit50100.txt:2218
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserAdministrator <> '') = True
    - Unresolved incoming values: PCurrentStep
  - Incoming path 2: IF (UserAdministrator <> '') = False
    - Unresolved incoming values: PCurrentStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRecipient <> ''
- Source: Codeunit50100.txt:2227
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = True
    - LRecipient := GetUserApprovalFromList(PDocNo,TRUE,POldStep,'EMAIL',';',TextDomain) (source line 2220)
      - Upstream PDocNo has no tracked assignment on this path
      - Upstream POldStep has no tracked assignment on this path
  - Incoming path 2: IF (UserAdministrator <> '') = False -> IF (PCurrentStep = '') = True
    - LRecipient := GetUserApprovalFromList(PDocNo,TRUE,POldStep,'EMAIL',';',TextDomain) (source line 2220)
      - Upstream PDocNo has no tracked assignment on this path
      - Upstream POldStep has no tracked assignment on this path
  - Incoming path 3: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = False
    - LRecipient := GetUserApprovalFromList(PDocNo,TRUE,PCurrentStep,'EMAIL',';',TextDomain) (source line 2223)
      - Upstream PDocNo has no tracked assignment on this path
      - Upstream PCurrentStep has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LUserNameHasBeenApproval <> ''
- Source: Codeunit50100.txt:2229
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True
    - Unresolved incoming values: LUserNameHasBeenApproval
  - Incoming path 2: IF (UserAdministrator <> '') = False -> IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True
    - Unresolved incoming values: LUserNameHasBeenApproval
  - Incoming path 3: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = False -> IF (LRecipient <> '') = True
    - Unresolved incoming values: LUserNameHasBeenApproval
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(PCurrentApproval,',') > 0
- Source: Codeunit50100.txt:2234
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True
    - Unresolved incoming values: PCurrentApproval
  - Incoming path 2: IF (UserAdministrator <> '') = False -> IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True
    - Unresolved incoming values: PCurrentApproval
  - Incoming path 3: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = False -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True
    - Unresolved incoming values: PCurrentApproval
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PCurrentStatus = PCurrentStatus::Approve
- Source: Codeunit50100.txt:2259
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True
    - Unresolved incoming values: PCurrentStatus
  - Incoming path 2: IF (UserAdministrator <> '') = False -> IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True
    - Unresolved incoming values: PCurrentStatus
  - Incoming path 3: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = False -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True
    - Unresolved incoming values: PCurrentStatus
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PVariant = ''
- Source: Codeunit50100.txt:2269
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = True
    - Unresolved incoming values: PVariant
  - Incoming path 2: IF (UserAdministrator <> '') = False -> IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = True
    - Unresolved incoming values: PVariant
  - Incoming path 3: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = False -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = True
    - Unresolved incoming values: PVariant
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PCurrentStatus = PCurrentStatus::Cancel
- Source: Codeunit50100.txt:2276
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False
    - Unresolved incoming values: PCurrentStatus
  - Incoming path 2: IF (UserAdministrator <> '') = False -> IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False
    - Unresolved incoming values: PCurrentStatus
  - Incoming path 3: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = False -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False
    - Unresolved incoming values: PCurrentStatus
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PVariant = ''
- Source: Codeunit50100.txt:2291
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True
    - Unresolved incoming values: PVariant
  - Incoming path 2: IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True
    - Unresolved incoming values: PVariant
  - Incoming path 3: IF (PCurrentStep = '') = False -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True
    - Unresolved incoming values: PVariant
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PVariant = ''
- Source: Codeunit50100.txt:2301
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False
    - Unresolved incoming values: PVariant
  - Incoming path 2: IF (PCurrentStep = '') = True -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False
    - Unresolved incoming values: PVariant
  - Incoming path 3: IF (PCurrentStep = '') = False -> IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False
    - Unresolved incoming values: PVariant
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: Codeunit50100.txt:2309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PVariant = '') = True
  - Incoming path 2: IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PVariant = '') = True
  - Incoming path 3: IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PVariant = '') = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT LItemVariant.FIND('-')
- Source: Codeunit50100.txt:2313
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PVariant = '') = True -> IF (LP2BLine.FIND('-')) = True
  - Incoming path 2: IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PVariant = '') = True -> IF (LP2BLine.FIND('-')) = True
  - Incoming path 3: IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PVariant = '') = True -> IF (LP2BLine.FIND('-')) = True
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemVariant.COUNT >10
- Source: Codeunit50100.txt:2322
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: LItemVariant.COUNT
  - Incoming path 2: CASE 
    - Unresolved incoming values: LItemVariant.COUNT
  - Incoming path 3: CASE 
    - Unresolved incoming values: LItemVariant.COUNT
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemVariant.FIND('-')
- Source: Codeunit50100.txt:2326
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LItemVariant.COUNT >10) = True
  - Incoming path 2: CASE  -> IF (LItemVariant.COUNT >10) = True
  - Incoming path 3: CASE  -> IF (LItemVariant.COUNT >10) = True
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemVariant.FIND('-')
- Source: Codeunit50100.txt:2335
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LItemVariant.COUNT >10) = False
  - Incoming path 2: CASE  -> IF (LItemVariant.COUNT >10) = False
  - Incoming path 3: CASE  -> IF (LItemVariant.COUNT >10) = False
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus <> PCurrentStatus::Approve)
- Source: Codeunit50100.txt:2343
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: LUserNameHasBeenApproval, PCurrentStatus
  - Incoming path 2: CASE 
    - Unresolved incoming values: LUserNameHasBeenApproval, PCurrentStatus
  - Incoming path 3: CASE 
    - Unresolved incoming values: LUserNameHasBeenApproval, PCurrentStatus
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PCurrentStatus <> PCurrentStatus::Cancel
- Source: Codeunit50100.txt:2350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus…) = True -> CASE 
    - Unresolved incoming values: PCurrentStatus
  - Incoming path 2: CASE  -> IF ((LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus…) = True -> CASE 
    - Unresolved incoming values: PCurrentStatus
  - Incoming path 3: CASE  -> IF ((LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus…) = True -> CASE 
    - Unresolved incoming values: PCurrentStatus
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: rDimVal.FINDFIRST
- Source: Codeunit50100.txt:2357
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus…) = True -> CASE  -> IF (PCurrentStatus <> PCurrentStatus::Cancel) = True
    - Unresolved incoming values: rDimVal.FINDFIRST
  - Incoming path 2: CASE  -> IF ((LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus…) = True -> CASE  -> IF (PCurrentStatus <> PCurrentStatus::Cancel) = True
    - Unresolved incoming values: rDimVal.FINDFIRST
  - Incoming path 3: CASE  -> IF ((LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus…) = True -> CASE  -> IF (PCurrentStatus <> PCurrentStatus::Cancel) = True
    - Unresolved incoming values: rDimVal.FINDFIRST
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BHeader."Posting To" =  LP2BHeader."Posting To"::"Item Journal"
- Source: Codeunit50100.txt:2360
- Table field references:
  - LP2BHeader -> Table 50013 (P2B Header).Posting To [Field 8, Option]
- Option member: Posting To::Item Journal - resolved; allowed values: Item Journal, Transfer Order, Loan
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus…) = True -> CASE  -> IF (PCurrentStatus <> PCurrentStatus::Cancel) = True -> IF (rDimVal.FINDFIRST) = True -> CASE 
    - Unresolved incoming values: LP2BHeader."Posting To"
  - Incoming path 2: CASE  -> IF ((LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus…) = True -> CASE  -> IF (PCurrentStatus <> PCurrentStatus::Cancel) = True -> IF (rDimVal.FINDFIRST) = True -> CASE 
    - Unresolved incoming values: LP2BHeader."Posting To"
  - Incoming path 3: CASE  -> IF ((LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus…) = True -> CASE  -> IF (PCurrentStatus <> PCurrentStatus::Cancel) = True -> IF (rDimVal.FINDFIRST) = True -> CASE 
    - Unresolved incoming values: LP2BHeader."Posting To"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRecipient <> ''
- Source: Codeunit50100.txt:2430
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PCurrentStatus <> PCurrentStatus::Cancel) = True -> IF (rDimVal.FINDFIRST) = True -> CASE  -> IF (LP2BHeader."Posting To" =  LP2BHeader."Posting To"::"Item Journal") = True -> CASE  -> CASE 
    - Unresolved incoming values: LRecipient
  - Incoming path 2: IF (PCurrentStatus <> PCurrentStatus::Cancel) = True -> IF (rDimVal.FINDFIRST) = True -> CASE  -> IF (LP2BHeader."Posting To" =  LP2BHeader."Posting To"::"Item Journal") = True -> CASE  -> CASE 
    - Unresolved incoming values: LRecipient
  - Incoming path 3: IF (PCurrentStatus <> PCurrentStatus::Cancel) = True -> IF (rDimVal.FINDFIRST) = True -> CASE  -> IF (LP2BHeader."Posting To" =  LP2BHeader."Posting To"::"Item Journal") = True -> CASE  -> CASE 
    - Unresolved incoming values: LRecipient
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.SendEmailToSalesperson

IF condition: LP2BHeader."Loan-to Customer No." <> ''
- Source: Codeunit50100.txt:2472
- Table field references:
  - LP2BHeader -> Table 50013 (P2B Header).Loan-to Customer No. [Field 14, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BHeader."Loan-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PCurrentStatus = PCurrentStatus::Cancel
- Source: Codeunit50100.txt:2477
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True
    - Unresolved incoming values: PCurrentStatus
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False
    - Unresolved incoming values: PCurrentStatus
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PVariant = ''
- Source: Codeunit50100.txt:2490
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True
    - Unresolved incoming values: PVariant
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True
    - Unresolved incoming values: PVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PCurrentStatus = PCurrentStatus::Approve
- Source: Codeunit50100.txt:2495
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False
    - Unresolved incoming values: PCurrentStatus
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False
    - Unresolved incoming values: PCurrentStatus
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PVariant = ''
- Source: Codeunit50100.txt:2502
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PCurrentStatus = PCurrentStatus::Approve) = True
    - Unresolved incoming values: PVariant
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PCurrentStatus = PCurrentStatus::Approve) = True
    - Unresolved incoming values: PVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GVarOldStep=TextDefaultFirstStep
- Source: Codeunit50100.txt:2507
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PCurrentStatus = PCurrentStatus::Approve) = False
    - Unresolved incoming values: GVarOldStep, TextDefaultFirstStep
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PCurrentStatus = PCurrentStatus::Approve) = False
    - Unresolved incoming values: GVarOldStep, TextDefaultFirstStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PVariant = ''
- Source: Codeunit50100.txt:2513
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (GVarOldStep=TextDefaultFirstStep) = True
    - Unresolved incoming values: PVariant
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (GVarOldStep=TextDefaultFirstStep) = True
    - Unresolved incoming values: PVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BHeader."Loan-to Customer No." <> ''
- Source: Codeunit50100.txt:2520
- Table field references:
  - LP2BHeader -> Table 50013 (P2B Header).Loan-to Customer No. [Field 14, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True -> IF (PVariant = '') = True
    - Unresolved incoming values: LP2BHeader."Loan-to Customer No."
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True -> IF (PVariant = '') = True
    - Unresolved incoming values: LP2BHeader."Loan-to Customer No."
  - Incoming path 3: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True -> IF (PVariant = '') = False
    - Unresolved incoming values: LP2BHeader."Loan-to Customer No."
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSubject<>''
- Source: Codeunit50100.txt:2536
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True -> IF (PVariant = '') = True -> IF (LP2BHeader."Loan-to Customer No." <> '') = True
    - Unresolved incoming values: LSubject
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True -> IF (PVariant = '') = True -> IF (LP2BHeader."Loan-to Customer No." <> '') = True
    - Unresolved incoming values: LSubject
  - Incoming path 3: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True -> IF (PVariant = '') = False -> IF (LP2BHeader."Loan-to Customer No." <> '') = True
    - Unresolved incoming values: LSubject
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.SetViewWorkflow

IF condition: WorkflowP2B.FINDSET
- Source: Codeunit50100.txt:810
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WorkflowP2B.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LAppendData
- Source: Codeunit50100.txt:813
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDSET) = True
    - Unresolved incoming values: LAppendData
  - Incoming path 2: IF (WorkflowP2B.FINDSET) = False
    - Unresolved incoming values: LAppendData
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.UpdateStatusP2BLine

IF condition: LP2BLine.FINDSET
- Source: Codeunit50100.txt:1344
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.InitSeries

IF condition: NewNo = ''
- Source: Codeunit396.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries."Default Nos."
- Source: Codeunit396.txt:57
- Table field references:
  - NoSeries -> Table 308 (No. Series).Default Nos. [Field 3, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True
    - Unresolved incoming values: NoSeries."Default Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldNoSeriesCode <> ''
- Source: Codeunit396.txt:62
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = True
    - Unresolved incoming values: OldNoSeriesCode
  - Incoming path 2: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = False
    - Unresolved incoming values: OldNoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.FIND
- Source: Codeunit396.txt:66
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = True -> IF (OldNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries.FIND
  - Incoming path 2: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = False -> IF (OldNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.TryGetNextNo

IF condition: NoSeriesMgt.RUN
- Source: Codeunit396.txt:318
- Table field references:
  - NoSeriesMgt.RUN: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesMgt.RUN
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.CreateMessage

IF condition: Recipients <> ''
- Source: Codeunit400.txt:32
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Recipients
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(Mail)
- Source: Codeunit400.txt:37
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Recipients <> '') = True
    - Unresolved incoming values: Mail
  - Incoming path 2: IF (Recipients <> '') = False
    - Unresolved incoming values: Mail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HtmlFormatted
- Source: Codeunit400.txt:47
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Recipients <> '') = True -> IF (NOT ISNULL(Mail)) = True
    - Unresolved incoming values: HtmlFormatted
  - Incoming path 2: IF (Recipients <> '') = False -> IF (NOT ISNULL(Mail)) = True
    - Unresolved incoming values: HtmlFormatted
  - Incoming path 3: IF (Recipients <> '') = True -> IF (NOT ISNULL(Mail)) = False
    - Unresolved incoming values: HtmlFormatted
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.Send

IF condition: NOT TrySend
- Source: Codeunit400.txt:74
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrySend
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

### Table 50037.SetUpNewLine

IF condition: OwnershipTransfer.FINDFIRST
- Source: Table50037.txt:237
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OwnershipTransfer.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OwnershipJnlBatch."No. Series" <> ''
- Source: Table50037.txt:244
- Table field references:
  - OwnershipJnlBatch -> Table 50036 (Ownership Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OwnershipTransfer.FINDFIRST) = False
    - Unresolved incoming values: OwnershipJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 83.SetUpNewLine

IF condition: ItemJnlLine.FINDFIRST
- Source: Table83.txt:1812
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Output])
- Source: Table83.txt:1815
- Table field references:
  - ItemJnlTemplate.Type IN: unresolved (field_not_found)
  - ItemJnlTemplate -> Table 82 (Item Journal Template).Type [Field 9, Option]
- Option member: Type::Consumption - resolved; allowed values: Item, Transfer, Phys. Inventory, Revaluation, Consumption, Output, Capacity, Prod. Order
- Option member: Type::Output - resolved; allowed values: Item, Transfer, Phys. Inventory, Revaluation, Consumption, Output, Capacity, Prod. Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = True
    - Unresolved incoming values: ItemJnlTemplate.Type IN, ItemJnlTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MfgSetup."Doc. No. Is Prod. Order No."
- Source: Table83.txt:1818
- Table field references:
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Doc. No. Is Prod. Order No. [Field 9, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True
    - Unresolved incoming values: MfgSetup."Doc. No. Is Prod. Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlBatch."No. Series" <> ''
- Source: Table83.txt:1825
- Table field references:
  - ItemJnlBatch -> Table 233 (Item Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = False
    - Unresolved incoming values: ItemJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Output]) AND            NOT MfgSetup."Doc. No. Is Prod. Order No."
- Source: Table83.txt:1829
- Table field references:
  - ItemJnlTemplate.Type IN: unresolved (field_not_found)
  - ItemJnlTemplate -> Table 82 (Item Journal Template).Type [Field 9, Option]
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Doc. No. Is Prod. Order No. [Field 9, Boolean]
- Option member: Type::Consumption - resolved; allowed values: Item, Transfer, Phys. Inventory, Revaluation, Consumption, Output, Capacity, Prod. Order
- Option member: Type::Output - resolved; allowed values: Item, Transfer, Phys. Inventory, Revaluation, Consumption, Output, Capacity, Prod. Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = False -> IF (ItemJnlBatch."No. Series" <> '') = True
    - Unresolved incoming values: ItemJnlTemplate.Type IN, ItemJnlTemplate.Type, MfgSetup."Doc. No. Is Prod. Order No."
  - Incoming path 2: IF (ItemJnlLine.FINDFIRST) = False -> IF (ItemJnlBatch."No. Series" <> '') = False
    - Unresolved incoming values: ItemJnlTemplate.Type IN, ItemJnlTemplate.Type, MfgSetup."Doc. No. Is Prod. Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlBatch."No. Series" <> ''
- Source: Table83.txt:1833
- Table field references:
  - ItemJnlBatch -> Table 233 (Item Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = False -> IF (ItemJnlBatch."No. Series" <> '') = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True
    - Unresolved incoming values: ItemJnlBatch."No. Series"
  - Incoming path 2: IF (ItemJnlLine.FINDFIRST) = False -> IF (ItemJnlBatch."No. Series" <> '') = False -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True
    - Unresolved incoming values: ItemJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation
- Source: Table83.txt:1843
- Table field references:
  - ItemJnlTemplate -> Table 82 (Item Journal Template).Type [Field 9, Option]
- Option member: Type::Revaluation - resolved; allowed values: Item, Transfer, Phys. Inventory, Revaluation, Consumption, Output, Capacity, Prod. Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True
    - Unresolved incoming values: ItemJnlTemplate.Type
  - Incoming path 2: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = False
    - Unresolved incoming values: ItemJnlTemplate.Type
  - Incoming path 3: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = False
    - Unresolved incoming values: ItemJnlTemplate.Type
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: Table83.txt:1848
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.GET("Location Code")
- Source: Table83.txt:1857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Purchase)
  - Incoming path 2: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Sale)
  - Incoming path 3: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Output)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Table83.txt:1858
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Purchase) -> IF (Location.GET("Location Code")) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Sale) -> IF (Location.GET("Location Code")) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Output) -> IF (Location.GET("Location Code")) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.FilterSeries

IF condition: NoSeries.FIND('-')
- Source: Codeunit396.txt:151
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries.Code = NoSeriesCode
- Source: Codeunit396.txt:155
- Table field references:
  - NoSeries -> Table 308 (No. Series).Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True
    - Unresolved incoming values: NoSeries.Code, NoSeriesCode
  - Incoming path 2: IF (NoSeries.FIND('-')) = False
    - Unresolved incoming values: NoSeries.Code, NoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.FIND('-')
- Source: Codeunit396.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True
  - Incoming path 2: IF (NoSeries.FIND('-')) = False -> IF (NoSeries.Code = NoSeriesCode) = True
  - Incoming path 3: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: NoSeriesCode
- Source: Codeunit396.txt:172
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tWE.FIND('-')
- Source: Codeunit396.txt:208
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = False -> IF (NoSeries.Code = NoSeriesCode) = False -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (WhseSetup."Penerimaan Barang Nos."           , WhseSetup."Packing List Nos."      …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesRelationship.FIND('-')
- Source: Codeunit396.txt:218
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (SalesSetup."Proforma Invoice Nos.",          SalesSetup."Order Nos.",          Sal…
  - Incoming path 2: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (PurchaseSetup."Order Nos.",          PurchaseSetup."Quote Nos.",          Purchase…
  - Incoming path 3: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (ServiceSetup."Service Order Nos.",          ServiceSetup."Service Item Nos.",     …
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesTemp.GET(NoSeriesRelationship."Series Code")
- Source: Codeunit396.txt:221
- Table field references:
  - NoSeriesRelationship -> Table 310 (No. Series Relationship).Series Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (SalesSetup."Proforma Invoice Nos.",          SalesSetup."Order Nos.",          Sal… -> IF (NoSeriesRelationship.FIND('-')) = True
    - Unresolved incoming values: NoSeriesRelationship."Series Code"
  - Incoming path 2: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (PurchaseSetup."Order Nos.",          PurchaseSetup."Quote Nos.",          Purchase… -> IF (NoSeriesRelationship.FIND('-')) = True
    - Unresolved incoming values: NoSeriesRelationship."Series Code"
  - Incoming path 3: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (ServiceSetup."Service Order Nos.",          ServiceSetup."Service Item Nos.",     … -> IF (NoSeriesRelationship.FIND('-')) = True
    - Unresolved incoming values: NoSeriesRelationship."Series Code"
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.TestManual

IF condition: DefaultNoSeriesCode <> ''
- Source: Codeunit396.txt:43
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultNoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries."Manual Nos."
- Source: Codeunit396.txt:45
- Table field references:
  - NoSeries -> Table 308 (No. Series).Manual Nos. [Field 4, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries."Manual Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 397.FormatTextForHtml

IF condition: Text <> ''
- Source: Codeunit397.txt:277
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text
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

### Codeunit 408.GetDimensionSet

IF condition: FINDSET
- Source: Codeunit408.txt:73
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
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

### Codeunit 5700.GetLocation

CASE condition: DocType
- Source: Codeunit5700.txt:154
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserRespCenter <> ''
- Source: Codeunit5700.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales)
    - UserRespCenter := GetSalesFilter (source line 156)
      - Upstream GetSalesFilter has no tracked assignment on this path
  - Incoming path 2: CASE DocType IN (DocType::Purchase)
    - UserRespCenter := GetPurchasesFilter (source line 158)
      - Upstream GetPurchasesFilter has no tracked assignment on this path
  - Incoming path 3: CASE DocType IN (DocType::Service)
    - UserRespCenter := GetServiceFilter (source line 160)
      - Upstream GetServiceFilter has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter.GET(RespCenterCode)
- Source: Codeunit5700.txt:164
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 163)
      - Depends on UserRespCenter assigned GetSalesFilter at line 156
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 163)
      - Depends on UserRespCenter assigned GetPurchasesFilter at line 158
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 163)
      - Depends on UserRespCenter assigned GetServiceFilter at line 160
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter."Location Code" <> ''
- Source: Codeunit5700.txt:165
- Table field references:
  - RespCenter -> Table 5714 (Responsibility Center).Location Code [Field 14, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True
    - Unresolved incoming values: RespCenter."Location Code"
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True
    - Unresolved incoming values: RespCenter."Location Code"
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True
    - Unresolved incoming values: RespCenter."Location Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccLocation <> ''
- Source: Codeunit5700.txt:167
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - 21 additional incoming paths omitted.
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

### Codeunit 408.GetGLSetup

IF condition: NOT HasGotGLSetup
- Source: Codeunit408.txt:244
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotGLSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetPurchasesFilter2

IF condition: NOT HasGotPurchUserSetup
- Source: Codeunit5700.txt:68
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotPurchUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:72
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotPurchUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Purchase Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:73
- Table field references:
  - UserSetup -> Table 91 (User Setup).Purchase Resp. Ctr. Filter [Field 5701, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotPurchUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Purchase Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetSalesFilter2

IF condition: NOT HasGotSalesUserSetup
- Source: Codeunit5700.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotSalesUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:58
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Sales Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:59
- Table field references:
  - UserSetup -> Table 91 (User Setup).Sales Resp. Ctr. Filter [Field 5700, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Sales Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9520.CheckValidEmailAddresses

IF condition: Recipients = ''
- Source: Codeunit9520.txt:111
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Recipients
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

### Codeunit 5700.GetServiceFilter2

IF condition: NOT HasGotServUserSetup
- Source: Codeunit5700.txt:82
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotServUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:86
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotServUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Service Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:87
- Table field references:
  - UserSetup -> Table 91 (User Setup).Service Resp. Ctr. Filter [Field 5900, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotServUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Service Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9520.CheckValidEmailAddress

IF condition: EmailAddress = ''
- Source: Codeunit9520.txt:129
- Assignment provenance: path_specific; symbolic only, not evaluated
    - EmailAddress := DELCHR(EmailAddress,'<>') (source line 127)
      - Depends on EmailAddress assigned DELCHR(EmailAddress,'<>') at line 127
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')
- Source: Codeunit9520.txt:132
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EmailAddress = '') = True
    - Unresolved incoming values: EmailAddress
  - Incoming path 2: IF (EmailAddress = '') = False
    - EmailAddress := DELCHR(EmailAddress,'<>') (source line 127)
      - Depends on EmailAddress assigned DELCHR(EmailAddress,'<>') at line 127
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EmailAddress[i] = ' '
- Source: Codeunit9520.txt:139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EmailAddress = '') = True -> IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) = True
    - Unresolved incoming values: EmailAddress, i
  - Incoming path 2: IF (EmailAddress = '') = False -> IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) = True
    - Unresolved incoming values: EmailAddress, i
  - Incoming path 3: IF (EmailAddress = '') = True -> IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) = False
    - Unresolved incoming values: EmailAddress, i
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoOfAtSigns <> 1
- Source: Codeunit9520.txt:143
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EmailAddress = '') = True -> IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) = True -> IF (EmailAddress[i] = ' ') = True
    - Unresolved incoming values: NoOfAtSigns
  - Incoming path 2: IF (EmailAddress = '') = False -> IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) = True -> IF (EmailAddress[i] = ' ') = True
    - Unresolved incoming values: NoOfAtSigns
  - Incoming path 3: IF (EmailAddress = '') = True -> IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) = False -> IF (EmailAddress[i] = ' ') = True
    - Unresolved incoming values: NoOfAtSigns
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 480.InsertDimSetEntries

IF condition: DimSetEntry.FINDSET
- Source: Table480.txt:137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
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
| Table 337 — Reservation Entry | DELETE | 1 | 1 |
| Table 352 — Default Dimension | DELETE | 1 | 0 |
| Table 352 — Default Dimension | DELETEALL | 1 | 0 |
| Table 480 — Dimension Set Entry | DELETEALL | 1 | 0 |
| Table 50037 — Ownership Transfer | DELETEALL | 1 | 1 |
| Table 50054 — P2B Approval Log | DELETEALL | 1 | 1 |
| Table 5100 — Communication Method | DELETEALL | 1 | 0 |
| Table 83 — Item Journal Line | DELETEALL | 1 | 1 |
| Table 337 — Reservation Entry | INSERT | 2 | 1 |
| Table 352 — Default Dimension | INSERT | 1 | 0 |
| Table 480 — Dimension Set Entry | INSERT | 3 | 0 |
| Table 481 — Dimension Set Tree Node | INSERT | 1 | 0 |
| Table 50037 — Ownership Transfer | INSERT | 2 | 1 |
| Table 50054 — P2B Approval Log | INSERT | 2 | 1 |
| Table 5740 — Transfer Header | INSERT | 3 | 1 |
| Table 5741 — Transfer Line | INSERT | 3 | 1 |
| Table 5748 — Inventory Comment Line | INSERT | 1 | 1 |
| Table 83 — Item Journal Line | INSERT | 2 | 1 |
| Table 97 — Comment Line | INSERT | 4 | 1 |
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 337 — Reservation Entry | MODIFY | 1 | 1 |
| Table 352 — Default Dimension | MODIFY | 1 | 0 |
| Table 481 — Dimension Set Tree Node | MODIFY | 1 | 0 |
| Table 5740 — Transfer Header | MODIFY | 3 | 1 |
| Table 5741 — Transfer Line | MODIFY | 3 | 1 |
| Table 83 — Item Journal Line | MODIFY | 1 | 1 |
| Table 50014 — P2B Line | MODIFYALL | 1 | 1 |
| Table 13 — Salesperson/Purchaser | READ | 3 | 1 |
| Table 14 — Location | READ | 15 | 1 |
| Table 156 — Resource | READ | 1 | 0 |
| Table 18 — Customer | READ | 1 | 1 |
| Table 2000000110 — Active Session | READ | 2 | 1 |
| Table 2000000120 — User | READ | 4 | 1 |
| Table 204 — Unit of Measure | READ | 1 | 1 |
| Table 233 — Item Journal Batch | READ | 3 | 1 |
| Table 27 — Item | READ | 3 | 1 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 6 | 1 |
| Table 32 — Item Ledger Entry | READ | 21 | 1 |
| Table 337 — Reservation Entry | READ | 6 | 1 |
| Table 349 — Dimension Value | READ | 9 | 1 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 26 | 1 |
| Table 37 — Sales Line | READ | 6 | 1 |
| Table 39 — Purchase Line | READ | 6 | 1 |
| Table 409 — SMTP Mail Setup | READ | 5 | 1 |
| Table 480 — Dimension Set Entry | READ | 52 | 1 |
| Table 481 — Dimension Set Tree Node | READ | 3 | 0 |
| Table 50013 — P2B Header | READ | 25 | 1 |
| Table 50014 — P2B Line | READ | 73 | 1 |
| Table 50017 — P2B Item | READ | 1 | 1 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 50036 — Ownership Journal Batch | READ | 3 | 1 |
| Table 50037 — Ownership Transfer | READ | 12 | 1 |
| Table 50052 — P2B Setup | READ | 3 | 1 |
| Table 50054 — P2B Approval Log | READ | 36 | 1 |
| Table 50055 — P2B Workflow Setup Header | READ | 12 | 1 |
| Table 50056 — P2B Workflow Setup Line | READ | 24 | 1 |
| Table 50057 — P2B MEX Approval Setup | READ | 4 | 1 |
| Table 5050 — Contact | READ | 2 | 0 |
| Table 5051 — Contact Alt. Address | READ | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | READ | 6 | 0 |
| Table 5100 — Communication Method | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 3 | 1 |
| Table 5405 — Production Order | READ | 3 | 0 |
| Table 5406 — Prod. Order Line | READ | 8 | 0 |
| Table 5407 — Prod. Order Component | READ | 5 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 4 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 16 | 1 |
| Table 5740 — Transfer Header | READ | 3 | 1 |
| Table 5741 — Transfer Line | READ | 24 | 1 |
| Table 5769 — Warehouse Setup | READ | 1 | 1 |
| Table 5802 — Value Entry | READ | 9 | 0 |
| Table 5902 — Service Line | READ | 5 | 1 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5913 — Loaner | READ | 5 | 1 |
| Table 7301 — Warehouse Employee | READ | 6 | 1 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 79 — Company Information | READ | 4 | 1 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 24 | 1 |
| Table 900 — Assembly Header | READ | 2 | 0 |
| Table 901 — Assembly Line | READ | 1 | 0 |
| Table 91 — User Setup | READ | 81 | 1 |
| Table 914 — Posted Assemble-to-Order Link | READ | 5 | 0 |
| Table 97 — Comment Line | READ | 21 | 1 |
| Table 98 — General Ledger Setup | READ | 2 | 1 |
| Table 99000754 — Work Center | READ | 3 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 2 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 6 | 0 |
| Table 15 — G/L Account | REF | 6 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 5 | 0 |
| Table 167 — Job | REF | 6 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 23 — Vendor | REF | 2 | 0 |
| Table 27 — Item | REF | 10 | 0 |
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
| Table 5741 — Transfer Line | REF | 1 | 1 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 3 | 0 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 99000754 — Work Center | REF | 6 | 0 |
| Table 14 — Location | RELATION | 13 | 1 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 18 — Customer | RELATION | 5 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 23 — Vendor | RELATION | 5 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 2 | 1 |
| Table 233 — Item Journal Batch | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 25 | 1 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 2 | 1 |
| Table 32 — Item Ledger Entry | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 11 | 1 |
| Table 349 — Dimension Value | RELATION | 9 | 1 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 0 |
| Table 50036 — Ownership Journal Batch | RELATION | 1 | 1 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 2 | 1 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5407 — Prod. Order Component | RELATION | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | RELATION | 1 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7354 — Bin | RELATION | 3 | 0 |
| Table 7381 — Phys. Invt. Counting Period | RELATION | 1 | 0 |
| Table 82 — Item Journal Template | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 2 | 0 |
| Table 99000750 — Work Shift | RELATION | 1 | 0 |
| Table 99000754 — Work Center | RELATION | 2 | 0 |
| Table 99000756 — Work Center Group | RELATION | 1 | 0 |
| Table 99000758 — Machine Center | RELATION | 1 | 0 |
| Table 99000761 — Stop | RELATION | 1 | 0 |
| Table 99000762 — Scrap | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 99000780 — Capacity Unit of Measure | RELATION | 1 | 0 |
| Table 97 — Comment Line | SOURCE | 1 | 0 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 337 — Reservation Entry | VALIDATE | 2 | 1 |
| Table 352 — Default Dimension | VALIDATE | 5 | 0 |
| Table 50037 — Ownership Transfer | VALIDATE | 16 | 1 |
| Table 5740 — Transfer Header | VALIDATE | 72 | 1 |
| Table 5741 — Transfer Line | VALIDATE | 29 | 1 |
| Table 83 — Item Journal Line | VALIDATE | 16 | 1 |
| Table 13 — Salesperson/Purchaser | VAR | 2 | 1 |
| Table 14 — Location | VAR | 8 | 1 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 1 | 1 |
| Table 2000000110 — Active Session | VAR | 1 | 1 |
| Table 2000000120 — User | VAR | 2 | 1 |
| Table 204 — Unit of Measure | VAR | 1 | 1 |
| Table 233 — Item Journal Batch | VAR | 2 | 1 |
| Table 27 — Item | VAR | 3 | 1 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 2 | 1 |
| Table 32 — Item Ledger Entry | VAR | 7 | 1 |
| Table 337 — Reservation Entry | VAR | 2 | 1 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 3 | 1 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 2 | 1 |
| Table 37 — Sales Line | VAR | 1 | 1 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 1 |
| Table 409 — SMTP Mail Setup | VAR | 6 | 1 |
| Table 480 — Dimension Set Entry | VAR | 8 | 0 |
| Table 481 — Dimension Set Tree Node | VAR | 1 | 0 |
| Table 50013 — P2B Header | VAR | 24 | 1 |
| Table 50014 — P2B Line | VAR | 14 | 1 |
| Table 50017 — P2B Item | VAR | 1 | 1 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 50036 — Ownership Journal Batch | VAR | 3 | 1 |
| Table 50037 — Ownership Transfer | VAR | 7 | 1 |
| Table 50052 — P2B Setup | VAR | 1 | 1 |
| Table 50054 — P2B Approval Log | VAR | 10 | 1 |
| Table 50055 — P2B Workflow Setup Header | VAR | 4 | 1 |
| Table 50056 — P2B Workflow Setup Line | VAR | 6 | 1 |
| Table 50057 — P2B MEX Approval Setup | VAR | 2 | 1 |
| Table 5050 — Contact | VAR | 2 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | VAR | 1 | 0 |
| Table 5100 — Communication Method | VAR | 3 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 3 | 1 |
| Table 5405 — Production Order | VAR | 3 | 0 |
| Table 5406 — Prod. Order Line | VAR | 5 | 0 |
| Table 5407 — Prod. Order Component | VAR | 4 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 5 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 13 | 1 |
| Table 5740 — Transfer Header | VAR | 4 | 1 |
| Table 5741 — Transfer Line | VAR | 7 | 1 |
| Table 5748 — Inventory Comment Line | VAR | 1 | 1 |
| Table 5769 — Warehouse Setup | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 3 | 0 |
| Table 5902 — Service Line | VAR | 1 | 1 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5913 — Loaner | VAR | 1 | 1 |
| Table 7301 — Warehouse Employee | VAR | 2 | 1 |
| Table 7354 — Bin | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 11 | 1 |
| Table 900 — Assembly Header | VAR | 2 | 0 |
| Table 901 — Assembly Line | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 18 | 1 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 9500 — Email Item | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 6 | 1 |
| Table 98 — General Ledger Setup | VAR | 2 | 1 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 337 — Reservation Entry | WRITE | 4 | 1 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 4 | 0 |
| Table 481 — Dimension Set Tree Node | WRITE | 2 | 0 |
| Table 50014 — P2B Line | WRITE | 1 | 1 |
| Table 50037 — Ownership Transfer | WRITE | 3 | 1 |
| Table 50054 — P2B Approval Log | WRITE | 3 | 1 |
| Table 5100 — Communication Method | WRITE | 1 | 0 |
| Table 5740 — Transfer Header | WRITE | 6 | 1 |
| Table 5741 — Transfer Line | WRITE | 6 | 1 |
| Table 5748 — Inventory Comment Line | WRITE | 1 | 1 |
| Table 83 — Item Journal Line | WRITE | 4 | 1 |
| Table 97 — Comment Line | WRITE | 4 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 396.InitSeries | MODIFIED_STANDARD | Codeunit 396.FilterSeries | CHANGED |
| Codeunit 396.InitSeries | MODIFIED_STANDARD | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 400.CheckValidEmailAddresses | MODIFIED_STANDARD | Codeunit 9520.CheckValidEmailAddresses | STANDARD_UNCHANGED |
| Codeunit 400.CreateMessage | CHANGED | Codeunit 397.FormatTextForHtml | STANDARD_UNCHANGED |
| Codeunit 400.CreateMessage | CHANGED | Codeunit 400.CheckValidEmailAddresses | MODIFIED_STANDARD |
| Codeunit 400.Send | CHANGED | Codeunit 400.TrySend | MODIFIED_STANDARD |
| Codeunit 408.GetDimensionSetID | MODIFIED_STANDARD | Table 480.GetDimensionSetID | STANDARD_UNCHANGED |
| Codeunit 50100.CancelTransaction | CUSTOM | Page 124.GETRECORDCOUNT | ADDED |
| Codeunit 50100.CancelTransaction | CUSTOM | Page 124.INSERTONLY | ADDED |
| Codeunit 50100.PostingItemJournal | CUSTOM | Codeunit 408.ValidateShortcutDimValues | MODIFIED_STANDARD |
| Codeunit 50100.PostingItemJournal | CUSTOM | Table 83.SetUpNewLine | MODIFIED_STANDARD |
| Codeunit 50100.PostingLoan | CUSTOM | Codeunit 396.InitSeries | MODIFIED_STANDARD |
| Codeunit 50100.PostingLoan | CUSTOM | Codeunit 408.ValidateShortcutDimValues | MODIFIED_STANDARD |
| Codeunit 50100.PostingOwnerTransfer | CUSTOM | Codeunit 396.TryGetNextNo | MODIFIED_STANDARD |
| Codeunit 50100.PostingTransferOrder | CUSTOM | Codeunit 396.InitSeries | MODIFIED_STANDARD |
| Codeunit 50100.PostingTransferOrder | CUSTOM | Codeunit 408.ValidateShortcutDimValues | MODIFIED_STANDARD |
| Codeunit 50100.PostingTransferOrderWMS | CUSTOM | Codeunit 396.InitSeries | MODIFIED_STANDARD |
| Codeunit 50100.PostingTransferOrderWMS | CUSTOM | Codeunit 408.ValidateShortcutDimValues | MODIFIED_STANDARD |
| Codeunit 50100.SendEmail | CUSTOM | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 50100.SendEmail | CUSTOM | Codeunit 400.Send | CHANGED |
| Codeunit 50100.SendEmailToSalesperson | CUSTOM | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 50100.SendEmailToSalesperson | CUSTOM | Codeunit 400.Send | CHANGED |
| Table 50037.SetUpNewLine | CUSTOM | Codeunit 396.TryGetNextNo | MODIFIED_STANDARD |
| Table 83.SetUpNewLine | MODIFIED_STANDARD | Codeunit 396.GetNextNo | CHANGED |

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

# NAV Business Process: Codeunit 50100

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50100`
- Maximum call depth: `2`
- Procedures discovered: `130`
- CALL edges: `150`
- Procedures with condition analysis: `130`
- Table metadata loaded: `87`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 130 |
| Call edges | 150 |
| Tables referenced | 119 |
| Unresolved call targets | 1 |
| Table usage READ | 646 |
| Table usage REF | 73 |
| Table usage RELATION | 120 |
| Table usage SOURCE | 1 |
| Table usage VAR | 244 |
| Table usage WRITE | 43 |
| Source effect commit | 8 |
| Source effect error | 46 |
| Source effect exit | 123 |
| Source effect message | 4 |
| Source effect record_filter | 302 |
| Source effect record_lookup | 83 |
| Source effect record_validation | 133 |
| Source effect record_write | 36 |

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
  - Evidence: `AllObjects.txt:2986812` — `ERROR('This document has been approved by other person..');`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986821` — `MESSAGE('Document P2B No : ' + "No." + ' approved succesfully');`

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
  - Evidence: `AllObjects.txt:2986882` — `ERROR('This document has been approved by other person..');`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986899` — `MESSAGE('Document P2B No : ' + "No." + ' canceled succesfully');`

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
  - Evidence: `AllObjects.txt:2988083` — `CommentLineTemp.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988084` — `CommentLineTemp.SETRANGE("Table Name",CommentLineTemp."Table Name"::P2B);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988085` — `CommentLineTemp.SETRANGE("No.", Rec_P2BHdr."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988086` — `xJumlah := CommentLineTemp.COUNT;`
- **error** — IF (FormCommentSheet.RUNMODAL = ACTION::OK) THEN → IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988096` — `ERROR('Comment Line perlu ditambahkan sebelum Cancel... ');`
- **error** — IF (FormCommentSheet.RUNMODAL = ACTION::OK) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988103` — `ERROR('Cancel dibatalkan..');`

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
  - Evidence: `AllObjects.txt:2986730` — `EXIT(retVal);`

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
  - Evidence: `AllObjects.txt:2988464` — `ERROR('Dept. Code masih kosong');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988469` — `p2b_header.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988470` — `p2b_header.SETFILTER("Department Code",'%1..%2','301','399');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988471` — `p2b_header.SETRANGE("No.",p2bh."No.");`
- **error** — IF (p2b_header.COUNT > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988474` — `ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');`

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
  - Evidence: `AllObjects.txt:2987259` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987260` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987261` — `LP2BLine.SETFILTER("Item No.",'<>''''');`
- **error** — IF (LP2BLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987264-2987268` — `REPEAT
            CASE POption OF
               POption::Quantity :
                  IF LP2BLine.Quantity = 0 THEN
                     ERROR('Quantity Item No : ' + LP2BLine."Item No." + ' must be more than 0 ...');`
- **error** — IF (LP2BLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987269-2987271` — `POption::Location :
                  IF LP2BLine."Location Code" = '' THEN
                     ERROR('Location Item No : ' + LP2BLine."Item No." + ' must be fill ...');`
- **record_validation** — IF (LP2BLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987272-2987275` — `POption::Owner :
               BEGIN
                 IF tLoc.GET(LP2BLine."Location Code") AND tLoc.Ownership THEN
                    LP2BLine.TESTFIELD(Owner);`
- **record_lookup** — IF (LP2BLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987272-2987275` — `POption::Owner :
               BEGIN
                 IF tLoc.GET(LP2BLine."Location Code") AND tLoc.Ownership THEN
                    LP2BLine.TESTFIELD(Owner);`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987281` — `ERROR('P2B Line must be fill...');`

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
  - Evidence: `AllObjects.txt:2986923` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986924` — `LP2BLine.SETFILTER("Document No.","Doc No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986925` — `LP2BLine.SETFILTER("Location Code",'<>''''');`
- **record_filter** — IF (LP2BLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986927-2986928` — `REPEAT
        LLocation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986929` — `LLocation.SETFILTER(Code,LP2BLine."Location Code");`
- **error** — IF (LLocation.FINDFIRST) THEN → IF (LLocation."Require Pick") THEN → IF (LocationCode='') ELSE → IF (LocationCode <> LP2BLine."Location Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986937` — `ERROR('Only 1 WMS location allowed..')`
- **error** — IF (LLocation.FINDFIRST) THEN → IF (WMS AND NonWMS) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986940` — `ERROR('Only 1 Type of Location Allowed..');`
- **error** — IF (LLocation.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986943` — `ERROR('Location Code %1 Line %2 is not Valid',LP2BLine."Location Code",LP2BLine."Line No.");`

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
| Table 97 | READ | 9 |
| Table 5748 | WRITE | 1 |
| Table 97 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988006` — `CommentLine.SETRANGE("Table Name",14);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988007` — `CommentLine.SETRANGE("No.",FromNumber);`
- **record_write** — CASE (ToDocumentType) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988019` — `InventoryCommentLine.INSERT;`
- **record_filter** — CASE (ToDocumentType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988023` — `ToCommentLine.SETRANGE("Table Name",13);`
- **record_filter** — CASE (ToDocumentType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988024` — `ToCommentLine.SETRANGE("No.",ToNumber);`
- **record_lookup** — CASE (ToDocumentType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988025` — `JumlahLine := ToCommentLine.COUNT;`
- **record_filter** — CASE (ToDocumentType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988029` — `ToCommentLine.RESET;`
- **record_write** — CASE (ToDocumentType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988035` — `ToCommentLine.INSERT;`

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
| Table 50054 | READ | 3 |
| Table 50054 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984049-2984050` — `WITH Rec DO BEGIN
        LP2BLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984051` — `LP2BLog.SETRANGE("P2B No.", "No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984052` — `LP2BLog.SETFILTER(Reason,'STEP');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984067` — `LP2BLog.INSERT;`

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
| Table 50054 | READ | 3 |
| Table 50054 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986427` — `LP2BLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986428` — `LP2BLog.SETRANGE("P2B No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986431` — `LP2BLog.SETFILTER(Reason,'EMAIL');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986458` — `LP2BLog.INSERT;`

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
  - Evidence: `AllObjects.txt:2984290-2984292` — `FOR LVi_Counter := 1 TO LVi_Count DO
         IF SELECTSTR(LVi_Counter,PCurrentApprovals) = PUserID THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984293` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2983704-2983707` — `FOR LVi_Counter := 1 TO LVi_CountLocationCode DO
         BEGIN
            IF PLocationCode = SELECTSTR(LVi_Counter,PVariantLocationCode) THEN
               EXIT(TRUE);`
- **exit** — IF (LRespCenter.GET(PRespCenter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983714-2983717` — `FOR LVi_Counter := 1 TO LVi_CountLocationCode DO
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
  - Evidence: `AllObjects.txt:2983995-2983998` — `FOR LVi_Counter := 1 TO LVi_CountOwnershipCode DO
         BEGIN
            IF POwnershipCode = SELECTSTR(LVi_Counter,PVariantOwnershipCode) THEN
               EXIT(TRUE);`
- **exit** — IF (LRespCenter.GET(PRespCenter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984005-2984008` — `FOR LVi_Counter := 1 TO LVi_CountOwnershipCode DO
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
  - Evidence: `AllObjects.txt:2986756-2986759` — `FOR LVi_Counter := 1 TO LVi_CountUserID DO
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
  - Evidence: `AllObjects.txt:2986746` — `EXIT(LVb_Found);`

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
  - Evidence: `AllObjects.txt:2988341` — `Rec_P2BSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988342` — `Rec_P2BSetup.SETRANGE(Type, Rec_P2BSetup.Type::"User Level");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988343` — `Rec_P2BSetup.SETRANGE(Code, Cod_UsrLv);`
- **exit** — IF (Rec_P2BSetup.FINDFIRST) THEN → IF (Rec_P2BSetup."P2B Notification by Prod. Grp") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988346` — `EXIT(TRUE)`
- **exit** — IF (Rec_P2BSetup.FINDFIRST) THEN → IF (Rec_P2BSetup."P2B Notification by Prod. Grp") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988348` — `EXIT(FALSE);`
- **exit** — IF (Rec_P2BSetup.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988350` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2988359` — `Rec_P2BMEXApprovalSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988360` — `Rec_P2BMEXApprovalSetup.SETRANGE("Responsibility Center", Cod_Owner);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988361` — `Rec_P2BMEXApprovalSetup.SETRANGE("User Level", Cod_P2BUserLevel);`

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
  - Evidence: `AllObjects.txt:2988150` — `ActiveSession.SETRANGE("Session ID",SESSIONID);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988151` — `ActiveSession.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988157` — `EXIT(MyServerName);`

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
  - Evidence: `AllObjects.txt:2984628` — `Rec_UserSetup.GET(GVarUserID);`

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
  - Evidence: `AllObjects.txt:2983731` — `EXIT(Result);`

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
  - Evidence: `AllObjects.txt:2988166` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988167` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988168` — `LP2BLine.SETFILTER("Item No.",'<>%1','');`
- **exit** — IF (LP2BLine.FINDFIRST) THEN → IF (LItem.GET(LP2BLine."Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988173` — `EXIT(LItem."Global Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988176` — `EXIT('');`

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
  - Evidence: `AllObjects.txt:2988307` — `LP2BHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988308` — `LP2BHeader.SETFILTER("No.",PDocNo);`
- **exit** — IF (LP2BHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988310` — `EXIT(LP2BHeader."Department Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988311` — `EXIT('');`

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
  - Evidence: `AllObjects.txt:2983753` — `EXIT('104');`
- **exit** — IF (PRespCenter='DIVISI IX') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983754` — `EXIT('109-A|109-B');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983756` — `LRespCenter.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983757` — `LRespCenter.SETFILTER(Code,PRespCenter);`
- **exit** — IF (LRespCenter.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983759` — `EXIT(LRespCenter."Global Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983760` — `EXIT('');`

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
  - Evidence: `AllObjects.txt:2986556` — `Rec_UserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986557` — `Rec_UserSetup.SETRANGE("User ID", PUserID);`
- **exit** — IF (Rec_UserSetup.FINDFIRST) THEN → IF (Rec_UserSetup."P2B User Email" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986560` — `EXIT(Rec_UserSetup."P2B User Email")`
- **error** — IF (Rec_UserSetup.FINDFIRST) THEN → IF (Rec_UserSetup."P2B User Email" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986562` — `ERROR(Text50000,PUserID);`
- **record_filter** — IF (Rec_UserSetup.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986564` — `Rec_Salesperson.RESET;`
- **record_filter** — IF (Rec_UserSetup.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986565` — `Rec_Salesperson.SETRANGE(Code, PUserID);`
- **exit** — IF (Rec_UserSetup.FINDFIRST) ELSE → IF (Rec_Salesperson.FINDFIRST) THEN → IF (Rec_Salesperson."E-Mail" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986568` — `EXIT(Rec_Salesperson."E-Mail")`
- **error** — IF (Rec_UserSetup.FINDFIRST) ELSE → IF (Rec_Salesperson.FINDFIRST) THEN → IF (Rec_Salesperson."E-Mail" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986570` — `ERROR(Text50002,PUserID);`
- **error** — IF (Rec_UserSetup.FINDFIRST) ELSE → IF (Rec_Salesperson.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986572` — `ERROR(Text50001,PUserID);`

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
  - Evidence: `AllObjects.txt:2986631` — `LP2BLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986632` — `LP2BLog.SETRANGE("P2B No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986633` — `LP2BLog.SETFILTER(Reason,'%1','EMAIL');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986634` — `LP2BLog.SETRANGE(Status,PStatus);`
- **exit** — IF (LP2BLog.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986636` — `EXIT(GetEmail(LP2BLog."User ID"));`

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
  - Evidence: `AllObjects.txt:2986648` — `LP2BHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986649` — `LP2BHeader.SETFILTER("No.",PDocNo);`
- **exit** — IF (LP2BHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986651` — `EXIT(LP2BHeader."Flag System");`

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
  - Evidence: `AllObjects.txt:2988418` — `LP2BHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988419` — `LP2BHeader.SETFILTER(Status,'CLOSE|CANCEL');`
- **record_write** — IF (LP2BHeader.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988422` — `TmpP2BHeader.DELETEALL;`
- **record_filter** — IF (LP2BHeader.FINDSET) THEN → IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH','AQ','AD','SSN'])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988429` — `LP2BLog.RESET;`
- **record_filter** — IF (LP2BHeader.FINDSET) THEN → IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH','AQ','AD','SSN'])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988430` — `LP2BLog.SETFILTER("P2B No.",LP2BHeader."No.");`
- **record_filter** — IF (LP2BHeader.FINDSET) THEN → IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH','AQ','AD','SSN'])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988431` — `LP2BLog.SETFILTER(Reason,'EMAIL');`
- **record_filter** — IF (LP2BHeader.FINDSET) THEN → IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH','AQ','AD','SSN'])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988432` — `LP2BLog.SETFILTER("User ID",USERID);`
- **record_write** — IF (LP2BHeader.FINDSET) THEN → IF (AppendData) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988444` — `TmpP2BHeader.INSERT;`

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
  - Evidence: `AllObjects.txt:2984750` — `Rec_P2BWorkflowLine.RESET;`
- **record_filter** — IF (CurrentStep = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984751` — `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- **exit** — IF (CurrentStep = '') THEN → IF (Rec_P2BWorkflowLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984754` — `EXIT(Rec_P2BWorkflowLine."User Level");`
- **exit** — IF (CurrentStep = '') THEN → IF (Rec_P2BWorkflowLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984757` — `EXIT('');`
- **record_filter** — IF (CurrentStep = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984760` — `Rec_P2BWorkflowLine.RESET;`
- **record_filter** — IF (CurrentStep = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984761` — `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- **exit** — IF (CurrentStep = '') ELSE → IF (Rec_P2BWorkflowLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984775` — `EXIT(Rec_P2BWorkflowLine."User Level");`
- **exit** — IF (CurrentStep = '') ELSE → IF (Rec_P2BWorkflowLine.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984779` — `EXIT('');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984783` — `EXIT('');`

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
  - Evidence: `AllObjects.txt:2988183` — `LRespCenter.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988184` — `LRespCenter.SETFILTER(Code,PRespCenter);`
- **exit** — IF (LRespCenter.FIND('-')) THEN → IF (LRespCenter."P2B Notification by Prod. Grp") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988187` — `EXIT(1)`
- **exit** — IF (LRespCenter.FIND('-')) THEN → IF (LRespCenter."P2B Notification by Prod. Grp") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988189` — `EXIT(0);`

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
  - Evidence: `AllObjects.txt:2988319` — `LRespCenter.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988320` — `LRespCenter.SETFILTER(Code,PRespCenter);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988333` — `EXIT('');`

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
  - Evidence: `AllObjects.txt:2984681` — `ERROR('The Current Step cannot be blank');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984683` — `Rec_P2BWorkflowLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984684` — `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984685` — `Rec_P2BWorkflowLine.SETRANGE("User Level", CurrentStep);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984689` — `Rec_P2BWorkflowLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984690` — `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984691` — `Rec_P2BWorkflowLine.SETFILTER("Sequence No.", '<%1', Int_CurrentSeq);`
- **exit** — IF (Rec_P2BWorkflowLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984694` — `EXIT(Rec_P2BWorkflowLine."User Level");`
- **error** — IF (Rec_P2BWorkflowLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984696` — `ERROR('The Current Step is the first step, there is no prior step');`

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
  - Evidence: `AllObjects.txt:2987054` — `EXIT(0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987064` — `LItemLedgerEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987065` — `LItemLedgerEntry.SETCURRENTKEY("Item No.","Location Code","Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987066` — `LItemLedgerEntry.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987067` — `LItemLedgerEntry.SETFILTER("Location Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987073` — `LP2BHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987074` — `LP2BHeader.SETCURRENTKEY(Status,"Posting To","From Location","To Location");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987075` — `LP2BHeader.SETFILTER(Status,'%1|%2|%3',LP2BHeader.Status::Open,LP2BHeader.Status::Release,LP2BHeader.Status::Approve);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987077` — `LP2BHeader.SETRANGE("Posting To",LP2BHeader."Posting To"::"Item Journal");`
- **record_filter** — IF (LP2BHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987079-2987080` — `REPEAT
         LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987081` — `LP2BLine.SETCURRENTKEY("Document No.","Item No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987082` — `LP2BLine.SETFILTER("Document No.",LP2BHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987083` — `LP2BLine.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987084` — `LP2BLine.SETFILTER("Location Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987091` — `LP2BHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987092` — `LP2BHeader.SETCURRENTKEY(Status,"Posting To","From Location","To Location");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987093` — `LP2BHeader.SETFILTER(Status,'%1|%2|%3',LP2BHeader.Status::Open,LP2BHeader.Status::Release,LP2BHeader.Status::Approve);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987095` — `LP2BHeader.SETRANGE("Posting To",LP2BHeader."Posting To"::"Transfer Order",LP2BHeader."Posting To"::Loan);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987096` — `LP2BHeader.SETFILTER("From Location",PLocationCode);`
- **record_filter** — IF (LP2BHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987098-2987099` — `REPEAT
         LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987100` — `LP2BLine.SETCURRENTKEY("Document No.","Item No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987101` — `LP2BLine.SETFILTER("Document No.",LP2BHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987102` — `LP2BLine.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987109` — `LSalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987110` — `LSalesLine.SETCURRENTKEY("Document Type","Document No.","Location Code","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987111` — `LSalesLine.SETRANGE("Document Type",LSalesLine."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987112` — `LSalesLine.SETFILTER("No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987113` — `LSalesLine.SETFILTER("Location Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987119` — `LPurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987120` — `LPurchLine.SETCURRENTKEY("Document Type","Document No.","Location Code","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987121` — `LPurchLine.SETRANGE("Document Type",LPurchLine."Document Type"::"Return Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987122` — `LPurchLine.SETFILTER("No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987123` — `LPurchLine.SETFILTER("Location Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987129` — `LServiceInvLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987130` — `LServiceInvLine.SETCURRENTKEY("Document Type","Customer No.","No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987131` — `LServiceInvLine.SETFILTER("No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987132` — `LServiceInvLine.SETFILTER("Location Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987138` — `LLoaner.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987139` — `LLoaner.SETCURRENTKEY("Location Code","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987140` — `LLoaner.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987141` — `LLoaner.SETFILTER("Location Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987147` — `LTransferLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987148-2987149` — `LTransferLine.SETCURRENTKEY("Transfer-from Code",Status,
      "Derived From Line No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987150` — `LTransferLine.SETRANGE("Derived From Line No.",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987151` — `LTransferLine.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987152` — `LTransferLine.SETFILTER("Transfer-from Code",PLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987158` — `LItemJurnalLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987159-2987160` — `LItemJurnalLine.SETCURRENTKEY("Journal Template Name","Entry Type",
      "Quantity (Base)","Item No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987161` — `LItemJurnalLine.SETFILTER("Journal Template Name",'<>PHYS. INVE');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987162` — `LItemJurnalLine.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987163` — `LItemJurnalLine.SETRANGE("Entry Type",LItemJurnalLine."Entry Type"::"Negative Adjmt.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987164` — `LItemJurnalLine.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987165` — `LItemJurnalLine.SETFILTER("Location Code",PLocationCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987174` — `EXIT(LQtyAvailable);`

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
  - Evidence: `AllObjects.txt:2984015` — `EXIT(TextDefaultFirstStep);`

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
  - Evidence: `AllObjects.txt:2983844` — `EXIT(TextStatusApprove);`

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
  - Evidence: `AllObjects.txt:2983839` — `EXIT(TextStatusCancel);`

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
  - Evidence: `AllObjects.txt:2983849` — `EXIT(TextStatusClose);`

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
  - Evidence: `AllObjects.txt:2983829` — `EXIT(TextStatusOpen);`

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
  - Evidence: `AllObjects.txt:2983834` — `EXIT(TextStatusRelease);`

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
  - Evidence: `AllObjects.txt:2988454` — `EXIT(TextValueColor);`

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
  - Evidence: `AllObjects.txt:2986145` — `EXIT('');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986146` — `UserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986147-2986150` — `WITH WorkflowP2B DO
      BEGIN
         //Ganti ke p2b workflow line
         gRec_TempP2BWFLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986151` — `gRec_TempP2BWFLine.SETRANGE("P2B Workflow ID", "P2B Workflow ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986152` — `gRec_TempP2BWFLine.SETRANGE("User Level", CurrentStep);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986153` — `gRec_TempP2BWFLine.SETRANGE("Step Ctr", gInt_GlobalCtr);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986154` — `gRec_TempP2BWFLine.FINDFIRST;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986156` — `Rec_P2BWorkflowLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986157` — `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", "P2B Workflow ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986158` — `Rec_P2BWorkflowLine.SETRANGE("Sequence No.", gRec_TempP2BWFLine."Sequence No.");`
- **record_filter** — IF (Rec_P2BWorkflowLine.FINDFIRST) THEN → CASE (Rec_P2BWorkflowLine."P2B Responsibility Type") = Rec_P2BWorkflowLine."P2B Responsibility Type"::Requester (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986164` — `UserSetup.SETRANGE("P2B Resp. Ctr. Filter",Requester);`
- **record_filter** — IF (Rec_P2BWorkflowLine.FINDFIRST) THEN → CASE (Rec_P2BWorkflowLine."P2B Responsibility Type") = Rec_P2BWorkflowLine."P2B Responsibility Type"::Owner (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986169` — `UserSetup.SETRANGE("P2B Resp. Ctr. Filter",Owner);`
- **record_filter** — IF (Rec_P2BWorkflowLine.FINDFIRST) THEN → CASE (Rec_P2BWorkflowLine."P2B Responsibility Type") = Rec_P2BWorkflowLine."P2B Responsibility Type"::Confirmation (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986174` — `UserSetup.SETRANGE("P2B Resp. Ctr. Filter",Confirmation);`
- **record_filter** — IF (LVs_GroupLevel = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986218` — `UserSetup.SETFILTER("P2B User Level",Cod_UserLvFilter);`
- **record_filter** — IF (LVs_GroupLevel = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986223` — `LRespCenter.RESET;`
- **record_filter** — IF (LVs_GroupLevel = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986224` — `LRespCenter.SETRANGE(Code,LVs_GroupLevel);`
- **error** — IF (LVs_GroupLevel = '') ELSE → IF (STRPOS(LVs_UserLevel,',') > 0) THEN → IF (LVi_CountUserLevel > 3) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986256` — `ERROR('Maximum Level in Step is 3');`
- **record_filter** — IF (LVs_GroupLevel = '') ELSE → IF (STRPOS(LVs_UserLevel,',') > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986281` — `UserSetup.SETFILTER("P2B User Level",P2BUserLevelFilter);`
- **record_filter** — IF (LVs_GroupLevel = '') ELSE → IF (STRPOS(LVs_UserLevel,',') > 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986285` — `UserSetup.SETFILTER("P2B User Level",Cod_P2BUserLvFilter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986294` — `UserSetup.SETFILTER("P2B User Level",LVs_UserLevel);`
- **error** — IF (LVb_Found = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986299` — `ERROR('User Level in STEP ' + LVs_UserLevel + ' is not defined');`
- **exit** — IF (UserSetup.FINDFIRST) THEN → IF (UserSetup.COUNT = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986325` — `EXIT(UserSetup."User ID");`
- **record_lookup** — IF (UserSetup.FINDFIRST) THEN → IF (UserSetup.COUNT = 1) ELSE → IF (UserSetup.COUNT > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986367` — `UserSetup.FINDSET;`
- **exit** — IF (UserSetup.FINDFIRST) THEN → IF (UserSetup.COUNT = 1) ELSE → IF (UserSetup.COUNT > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986389` — `EXIT(LVs_UserID);`
- **error** — IF (UserSetup.FINDFIRST) THEN → IF (UserSetup.COUNT = 1) ELSE → IF (UserSetup.COUNT > 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986392` — `ERROR('User does not exist.');`
- **error** — IF (UserSetup.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986395` — `ERROR('User Level : ' + LVs_UserLevel + ' not defined ');`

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
  - Evidence: `AllObjects.txt:2984875` — `Rec_P2BWorkflowSetupLine.RESET;`
- **record_filter** — IF (CurrentStep <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984876` — `Rec_P2BWorkflowSetupLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- **record_filter** — IF (CurrentStep <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984877` — `Rec_P2BWorkflowSetupLine.SETRANGE("Sequence No.", gInt_NextStepSeqNo);`
- **record_filter** — IF (CurrentStep <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984878` — `Rec_P2BWorkflowSetupLine.SETRANGE("User Level", CurrentStep);`
- **record_lookup** — IF (CurrentStep <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984879` — `Rec_P2BWorkflowSetupLine.FINDFIRST;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984887` — `LP2BLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984893` — `LP2BLog.SETFILTER("P2B No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984894` — `LP2BLog.SETFILTER(Reason,'EMAIL');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984895` — `LP2BLog.SETFILTER(Status,'<>%1',LP2BLog.Status::Open);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984896` — `LP2BLog.SETFILTER("Next Step",'%1',Cod_StepSummary);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984897` — `LP2BLog.SETRANGE("Sequence No.", gInt_NextStepSeqNo);`
- **record_filter** — IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984900` — `LP2BLog.SETFILTER("User Email", '<>%1', '');`
- **exit** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985021` — `EXIT(LVs_Result);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985025` — `LP2BLine.RESET;`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985026` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985027` — `LP2BLine.SETFILTER("Item No.",'<>''''');`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985032` — `LP2BLine.FINDFIRST;`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985041` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985046` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985063` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985068` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985078` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985083` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **exit** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985164` — `EXIT(LVs_Result);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985168` — `LP2BLine.RESET;`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985169` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985170` — `LP2BLine.SETFILTER("Item No.",'<>''''');`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985174` — `LP2BLine.SETFILTER("User ID Responsibility",LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985181` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985186` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985202` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985207` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985217` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985222` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985234` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF ((STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985239` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985252` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985257` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **exit** — IF (STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985342` — `EXIT(LVs_Result);`
- **record_lookup** — IF (LVb_AddDetail) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985351` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LVb_AddDetail) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985356` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **error** — IF (PResult = 'EMAIL') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985366` — `ERROR('Tidak ada user approval dalam list informasi document P2B');`
- **record_filter** — IF (LP2BLog.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985372` — `LP2BLog.RESET;`
- **record_filter** — IF (LP2BLog.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985377` — `LP2BLog.SETFILTER("P2B No.",PDocNo);`
- **record_filter** — IF (LP2BLog.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985378` — `LP2BLog.SETFILTER(Reason,'EMAIL');`
- **record_filter** — IF (LP2BLog.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985379` — `LP2BLog.SETFILTER(Status,'<>%1',LP2BLog.Status::Open);`
- **record_filter** — IF (LP2BLog.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985381` — `LP2BLog.SETRANGE("Line No.",0,MaxLineNo);`
- **exit** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985449` — `EXIT(LVs_Result);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985453` — `LP2BLine.RESET;`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985454` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985458` — `LP2BLine.SETFILTER("User ID Responsibility",LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985465` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985470` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985486` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985491` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985501` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) THEN → IF (IsMoreThanOneSubGroup(PDocNo)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985506` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985517` — `LP2BLine.RESET;`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985518` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985522` — `LP2BLine.SETFILTER("User ID Responsibility",LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985529` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985534` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985550` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985555` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985565` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) THEN → IF (LP2BLine.FINDFIRST) THEN → IF (LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility")) ELSE → IF ((GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0)) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985570` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985582` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) THEN → IF (HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) ELSE → IF (IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) ELSE → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985587` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985600` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LP2BNotificationBySubGroup = 1) ELSE → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985605` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LVb_AddDetail) THEN → IF (PResult = 'USERNAME') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985625` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **record_lookup** — IF (LVb_AddDetail) THEN → IF (PResult = 'EMAIL') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985630` — `Rec_UserSetup.GET(LP2BLog."User ID");`
- **error** — IF (PResult = 'EMAIL') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985640` — `ERROR('Tidak ada user approval dalam list informasi document P2B');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985642` — `EXIT(LVs_Result);`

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
  - Evidence: `AllObjects.txt:2986068` — `EXIT(Rec_UserSetup."P2B User Email")`
- **error** — IF (PUserID <> '') THEN → IF (Rec_UserSetup.GET(PUserID)) THEN → IF (Rec_UserSetup."P2B User Email" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986070` — `ERROR(Text50000,PUserID);`
- **error** — IF (PUserID <> '') THEN → IF (Rec_UserSetup.GET(PUserID)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986072` — `ERROR(Text50001,PUserID);`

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
  - Evidence: `AllObjects.txt:2986658` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986659` — `LUserSetup.SETFILTER("User ID",PUserID);`
- **exit** — IF (LUserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986661` — `EXIT(LUserSetup."P2B Flag System");`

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
  - Evidence: `AllObjects.txt:2988197` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988198` — `LUserSetup.SETFILTER("P2B Resp. Ctr. Filter",PRespCenter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988199` — `LUserSetup.SETFILTER("P2B User Level",PUserLevel);`
- **exit** — IF (LUserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988201` — `EXIT(LUserSetup."User ID");`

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
  - Evidence: `AllObjects.txt:2983980` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983981` — `LUserSetup.SETRANGE("User ID",PUserID);`
- **exit** — IF (LUserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983983` — `EXIT(LUserSetup."P2B User Level");`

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
  - Evidence: `AllObjects.txt:2986114` — `User.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986115` — `User.SETRANGE("User Name",PUserID);`
- **exit** — IF (User.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986117` — `EXIT(UPPERCASE(User."Full Name"))`
- **exit** — IF (User.FINDFIRST) ELSE → IF (Salesperson.GET(PUserID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986120` — `EXIT(UPPERCASE(Salesperson.Name));`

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
  - Evidence: `AllObjects.txt:2986618` — `LP2BLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986619` — `LP2BLog.SETRANGE("P2B No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986620` — `LP2BLog.SETFILTER(Reason,'%1','EMAIL');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986621` — `LP2BLog.SETRANGE(Status,PStatus);`
- **exit** — IF (LP2BLog.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986623` — `EXIT(LP2BLog."User ID");`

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
  - Evidence: `AllObjects.txt:2983970` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983971` — `LUserSetup.SETFILTER("User ID",PUserID);`
- **exit** — IF (LUserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983973` — `EXIT(LUserSetup."P2B Resp. Ctr. Filter");`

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
  - Evidence: `AllObjects.txt:2988297` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988298` — `LUserSetup.SETFILTER("User ID",PUserID);`
- **exit** — IF (LUserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988300` — `EXIT(LUserSetup."P2B Supervisor By Sub Group");`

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
  - Evidence: `AllObjects.txt:2988222` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988226` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2984248` — `UserSetup.RESET;`
- **record_filter** — IF (PUserLevel = GlobalLevel[LVi_Counter]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984249` — `UserSetup.SETFILTER("P2B Resp. Ctr. Filter",PRespCenter);`
- **record_filter** — IF (PUserLevel = GlobalLevel[LVi_Counter]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984250` — `UserSetup.SETFILTER("P2B User Level",'<>%1',GlobalLevel[LVi_Counter]);`
- **error** — IF (PUserLevel = GlobalLevel[LVi_Counter]) THEN → IF (UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984262` — `ERROR('User ID P2B not defined for Global Level ' + GlobalLevel[LVi_Counter]);`
- **error** — IF (PUserLevel = GlobalLevel[LVi_Counter]) THEN → IF (UserSetup.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984265` — `ERROR('User ID P2B not defined for Responsibility Center ' + PRespCenter);`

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
  - Evidence: `AllObjects.txt:2984341` — `gRec_TempP2BWFLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984342` — `gRec_TempP2BWFLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984345` — `Rec_P2BWorkflowSetupLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984346` — `Rec_P2BWorkflowSetupLine.SETRANGE("P2B Workflow ID", Rec."P2B Workflow ID");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984357` — `gRec_TempP2BWFLine.INSERT;`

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
  - Evidence: `AllObjects.txt:2986994-2986996` — `FOR LVi_Counter := 1 TO ARRAYLEN(ApproveLevel) DO
         IF PLevel = ApproveLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986997` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2983918` — `EXIT(TRUE)`
- **exit** — IF (LRespCtr.GET(RespCtrCode)) THEN → IF (LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::"Back Office") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983920` — `EXIT(FALSE)`
- **exit** — IF (LRespCtr.GET(RespCtrCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983923` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2983867` — `EXIT(FALSE);`
- **exit** — IF (P2BHeader.Owner= P2BHeader.Requester) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983869` — `EXIT(FALSE);`
- **exit** — IF (IsDivisi(P2BHeader.Owner) OR IsDivisi(P2BHeader.Requester)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983872` — `EXIT(TRUE)`
- **exit** — IF (IsDivisi(P2BHeader.Owner) OR IsDivisi(P2BHeader.Requester)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983874` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2983881` — `LRespCtr.GET(RespCtrCode);`
- **exit** — IF (LRespCtr."P2B Resp. Owner") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983883` — `EXIT(TRUE)`
- **exit** — IF (LRespCtr."P2B Resp. Owner") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983885` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2986907-2986909` — `FOR LVi_Counter := 1 TO ARRAYLEN(FirstStepMandatory) DO
         IF PFirstStep = FirstStepMandatory[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986910` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2983939` — `Rec_UserSetup.GET(PUserID);`
- **exit** — IF (LRespCtr.GET(RespCtrCode)) THEN → IF ((LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::KPC) AND (Rec_UserSetup."P2B Sub Dept. Filter" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983942` — `EXIT(TRUE)`
- **exit** — IF (LRespCtr.GET(RespCtrCode)) THEN → IF ((LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::KPC) AND (Rec_UserSetup."P2B Sub Dept. Filter" <> '')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983944` — `EXIT(FALSE)`
- **exit** — IF (LRespCtr.GET(RespCtrCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983947` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2988261` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988262` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988263` — `LP2BLine.SETFILTER("Item No.",'<>''''');`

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
  - Evidence: `AllObjects.txt:2988237` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988238` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988239` — `LP2BLine.SETFILTER("Item No.",'<>''''');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988252` — `EXIT(LJumlahSubGroup > 1);`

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
  - Evidence: `AllObjects.txt:2983891` — `EXIT(TRUE)`
- **exit** — IF (PRespCenterOwner = GetUserP2BRespCenter(PUserID)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983893` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2987004-2987006` — `FOR LVi_Counter := 1 TO ARRAYLEN(PostingLevel) DO
         IF PLevel = PostingLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987007` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2983688` — `EXIT(TRUE)`
- **exit** — IF (PRangeLocationCode<>'') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983690` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2983815` — `EXIT(TRUE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983817-2983821` — `FOR LVi_Counter := 1 TO ARRAYLEN(RespCenterOwner) DO
         IF PRespCenter = RespCenterOwner[LVi_Counter] THEN
         BEGIN
            IF LRespCenter.GET(PRespCenter) THEN
               PDeptCode := LRespCenter."Global Dimension 1 Code";`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983822` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983824` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2983903` — `EXIT(TRUE)`
- **exit** — IF ((LevelUserID IN ['SALES ADMIN CIKARANG','SALES ADMIN PLG','SALES ADMIN 18BD','SALES ADMIN STR'])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983905` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2987015` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987016` — `LUserSetup.SETFILTER("User ID",USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987017` — `LUserSetup.SETRANGE("P2B Force Approve Level",TRUE);`
- **exit** — IF (LUserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987019` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987021-2987023` — `FOR LVi_Counter := 1 TO ARRAYLEN(SkipApproveLevel) DO
         IF PLevel = SkipApproveLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987024` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2983961` — `EXIT(TRUE)`
- **exit** — IF ((GetUserLevelP2B(PUserID) IN
      ['MIS MANAGER',
      'HRO MANAGER',
      'FINANCE MANAGER',
      'NON CANON DIREKTUR',
      'SALES DIREKTUR',
      'PRESIDEN DIREKTUR',
      'DIV_DIR',
      'CHAIRMAN'])) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983963` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2988286-2988288` — `FOR LVi_Counter := 1 TO ARRAYLEN(SubGroupLevel) DO
         IF PLevel = SubGroupLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988289` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2984277-2984279` — `FOR LVi_Counter := 1 TO ARRAYLEN(SupervisorLevel) DO
         IF PLevel = SupervisorLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984280` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2987582` — `LLocation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987583` — `LLocation.SETFILTER(Code,LocationCode);`
- **exit** — IF (LLocation.FINDFIRST) THEN → IF (LLocation.Ownership) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987587` — `EXIT(TRUE)`
- **exit** — IF (LLocation.FINDFIRST) THEN → IF (LLocation.Ownership) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987589` — `EXIT(FALSE)`
- **error** — IF (LLocation.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987592` — `ERROR('Location Code %1 not Found...',LocationCode);`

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
  - Evidence: `AllObjects.txt:2987196` — `ERROR('This document has been approved by other person..');`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987248` — `COMMIT;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987250` — `MESSAGE('Document P2B No. : %1 posted succesfully. Posted Doc No. : %2', "No.", Rec."Posted Doc No.");`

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
| Table 233 | READ | 1 |
| Table 352 | READ | 1 |
| Table 50014 | READ | 5 |
| Table 83 | READ | 9 |
| Table 97 | READ | 4 |
| Table 98 | READ | 1 |
| Table 83 | WRITE | 3 |
| Table 97 | WRITE | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987426` — `LGenLedgSetup.FINDFIRST;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987427-2987430` — `WITH Rec DO
      BEGIN
         //FDR 13Okt2010
         LOldItemJnlLine.SETFILTER("P2B Document No.",Rec."No.");`
- **record_write** — IF (LOldItemJnlLine.COUNT<>0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987432` — `LOldItemJnlLine.DELETEALL;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987433` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987434` — `LOldItemJnlLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987438` — `LOldItemJnlLine.SETFILTER("P2B Document No.",'<>''''');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987439` — `LOldItemJnlLine.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987440` — `LOldItemJnlLine.SETRANGE("Journal Batch Name","Journal Batch Name");`
- **record_filter** — IF (LOldItemJnlLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987443` — `LP2BLine.RESET;`
- **record_filter** — IF (LOldItemJnlLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987444` — `LP2BLine.SETFILTER("Document No.",LOldItemJnlLine."P2B Document No.");`
- **error** — IF (LOldItemJnlLine.FIND('-')) THEN → IF (LP2BLine.FIND('-')) THEN → IF (LP2BLine.Status = LP2BLine.Status::Close) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987448` — `ERROR('%1 belum terposting..',LOldItemJnlLine."Document No.")`
- **error** — IF (LOldItemJnlLine.FIND('-')) THEN → IF (LP2BLine.FIND('-')) THEN → IF (LP2BLine.Status = LP2BLine.Status::Close) ELSE → IF (LP2BLine.Status=LP2BLine.Status::Release) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987450-2987451` — `ERROR('%1 gagal Posting, Item Journal No. %2 harap dihapus terlebih dahulu..',
                  LOldItemJnlLine."P2B Document No.",LOldItemJnlLine."Document No.")`
- **error** — IF (LOldItemJnlLine.FIND('-')) THEN → IF (LP2BLine.FIND('-')) THEN → IF (LP2BLine.Status = LP2BLine.Status::Close) ELSE → IF (LP2BLine.Status=LP2BLine.Status::Release) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987453` — `ERROR('Hubungi MIS untuk pengecekan Error 1...');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987458` — `ItemJnlBatch.GET("Journal Template Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987459` — `LOldItemJnlLine.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987460` — `LOldItemJnlLine.SETRANGE("Journal Batch Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987463` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987464` — `LP2BLine.SETFILTER("Document No.",Rec."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987470` — `LItemJnlLine.VALIDATE("P2B Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987479` — `LItemJnlLine.VALIDATE("Line No.",LVi_MaxLine);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987480` — `LItemJnlLine.VALIDATE("Entry Type",LItemJnlLine."Entry Type"::"Negative Adjmt.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987481` — `LItemJnlLine.VALIDATE("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987482` — `LItemJnlLine.VALIDATE("Item No.",LP2BLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987483` — `LItemJnlLine.VALIDATE("Unit of Measure Code",LP2BLine."Unit of Measure");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987484` — `LItemJnlLine.VALIDATE("Location Code",LP2BLine."Location Code");`
- **record_validation** — IF (LP2BLine.Owner<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987486` — `LItemJnlLine.VALIDATE(Owner, LP2BLine.Owner);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987489` — `LItemJnlLine.VALIDATE(Quantity,LP2BLine.Quantity);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987490` — `LItemJnlLine.INSERT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987491` — `LItemJnlLine.VALIDATE("Salespers./Purch. Code","Salesperson Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987492` — `LItemJnlLine.VALIDATE("Shortcut Dimension 1 Code","Department Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987493` — `LItemJnlLine.VALIDATE("Shortcut Dimension 2 Code","Area Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987496` — `LItemJnlLine.VALIDATE("Flag Interdivision", "Flag Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987497` — `LItemJnlLine.VALIDATE("No. PO Interdivision", "No. PO Interdivision");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987501` — `LItemJnlLine.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987508` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987538` — `FromCommentLineJnl.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987539` — `FromCommentLineJnl.SETRANGE("Table Name", 13);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987540` — `FromCommentLineJnl.SETRANGE("No.", LDocNo);`
- **record_lookup** — IF (FromCommentLineJnl.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987542` — `JumlahLine := FromCommentLineJnl.COUNT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987545` — `ToCommentLineJnl.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987552` — `ToCommentLineJnl.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987555` — `ToCommentLineJnl.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987562` — `ToCommentLineJnl.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987565` — `ToCommentLineJnl.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987572` — `ToCommentLineJnl.INSERT;`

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
| Table 313 | READ | 1 |
| Table 50014 | READ | 3 |
| Table 5740 | READ | 1 |
| Table 5741 | READ | 5 |
| Table 5740 | WRITE | 2 |
| Table 5741 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987873` — `InvtSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987874-2987878` — `WITH Rec DO
      BEGIN
         IF LTrfHeader.FIND('+') THEN
         BEGIN
            LNoSeries := LTrfHeader."No. Series";`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987887` — `LTrfHeader.VALIDATE("P2B Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987888` — `LTrfHeader.VALIDATE("Posting Date",TODAY);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987889` — `LTrfHeader.VALIDATE("Loan Due Date","Loan Due Date");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987891` — `LTrfHeader.INSERT(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987892` — `LTrfHeader.VALIDATE("Transfer-from Code","From Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987893` — `LTrfHeader.VALIDATE("Transfer-to Code","To Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987894` — `LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987895` — `LTrfHeader.VALIDATE("To Location Ownership","To Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987897` — `LTrfHeader.VALIDATE("In-Transit Code","Transit Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987899` — `LTrfHeader.VALIDATE("Loan Type","Loan Type");`
- **record_validation** — IF ("Loan-to Customer No."<> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987901` — `LTrfHeader.VALIDATE("Loan-to Customer No.","Loan-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987902` — `LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");`
- **record_validation** — IF ("Area Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987904` — `LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987905` — `LTrfHeader.VALIDATE("Salesperson Code","Salesperson Code");`
- **record_validation** — IF ("Purchaser Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987907` — `LTrfHeader.VALIDATE("Purchaser Code","Purchaser Code");`
- **record_validation** — IF ("Ship-to Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987911` — `LTrfHeader.VALIDATE("Ship-to Code","Ship-to Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987914` — `LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987915` — `LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987916` — `LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987917` — `LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987918` — `LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987919` — `LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987920` — `LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987923` — `LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987927` — `LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987930` — `LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987931` — `LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987934` — `LTrfHeader.VALIDATE("Ex Loan No.","Ex Loan No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987936` — `LTrfHeader.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987940` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987942` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987943` — `LP2BLine.SETFILTER("Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987948` — `LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987949` — `LTrfLine.VALIDATE("Line No.",LVi_LineNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987950` — `LTrfLine.VALIDATE("Item No.",LP2BLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987951` — `LTrfLine.VALIDATE(Description,LP2BLine.Description);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987954` — `LTrfLine.VALIDATE("Transfer-from Code","From Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987955` — `LTrfLine.VALIDATE("Transfer-to Code","To Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987956` — `LTrfLine.VALIDATE("From Location Ownership","From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987957` — `LTrfLine.VALIDATE("To Location Ownership","To Location Ownership");`
- **record_validation** — IF (LP2BLine.Owner <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987959` — `LTrfLine.VALIDATE(Owner,LP2BLine.Owner);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987960` — `LTrfLine.VALIDATE(Quantity,LP2BLine.Quantity);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987963` — `LTrfLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987965` — `LTrfLine2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987966` — `LTrfLine2.SETFILTER("Document No.",LTrfHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987967` — `LTrfLine2.SETFILTER("Item No.",LP2BLine."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987968` — `LTrfLine2.SETFILTER("Line No.",FORMAT(LVi_LineNo));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987973` — `LTrfLine2.MODIFY;`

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
| Table 50014 | READ | 6 |
| Table 50036 | READ | 2 |
| Table 50037 | READ | 10 |
| Table 50037 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987608-2987610` — `WITH Rec DO
      BEGIN
         LOldOwnTransfer.SETFILTER("P2B Document No.","No.");`
- **record_write** — IF (LOldOwnTransfer.COUNT<>0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987612` — `LOldOwnTransfer.DELETEALL;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987613` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987617` — `LOldOwnTransfer.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987619` — `LOldOwnTransfer.SETRANGE("Journal Batch Name",OwnJnlBatchName);`
- **record_filter** — IF (LOldOwnTransfer.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987622` — `LP2BLine.RESET;`
- **record_filter** — IF (LOldOwnTransfer.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987623` — `LP2BLine.SETFILTER("Document No.",LOldOwnTransfer."P2B Document No.");`
- **error** — IF (LOldOwnTransfer.FIND('-')) THEN → IF (LP2BLine.FIND('-')) THEN → IF (LP2BLine.Status=LP2BLine.Status::Close) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987627` — `ERROR('%1 belum terposting..',LOldOwnTransfer."Document No.")`
- **error** — IF (LOldOwnTransfer.FIND('-')) THEN → IF (LP2BLine.FIND('-')) THEN → IF (LP2BLine.Status=LP2BLine.Status::Close) ELSE → IF (LP2BLine.Status=LP2BLine.Status::Release) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987629-2987630` — `ERROR('%1 gagal Posting, Item Journal No. %2 harap dihapus terlebih dahulu..',
                  LOldOwnTransfer."P2B Document No.",LOldOwnTransfer."Document No.")`
- **error** — IF (LOldOwnTransfer.FIND('-')) THEN → IF (LP2BLine.FIND('-')) THEN → IF (LP2BLine.Status=LP2BLine.Status::Close) ELSE → IF (LP2BLine.Status=LP2BLine.Status::Release) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987632` — `ERROR('Hubungi MIS untuk pengecekan Error 2...');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987636` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987637` — `LP2BLine.SETFILTER("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987638` — `LP2BLine.SETFILTER("Item No.",'<>''''');`
- **record_filter** — IF (LP2BLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987640-2987641` — `REPEAT
            LOldOwnTransfer.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987642` — `LOldOwnTransfer.SETRANGE("Journal Batch Name",OwnJnlBatchName);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987646` — `LOwnTransfer.VALIDATE("P2B Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987647` — `LOwnTransfer.VALIDATE("Journal Batch Name",OwnJnlBatchName);`
- **record_lookup** — IF (LOwnTransfer."Journal Batch Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987653` — `tOJB.FINDFIRST`
- **record_lookup** — IF (LOwnTransfer."Journal Batch Name" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987655` — `tOJB.GET(LOwnTransfer."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987657` — `tOT.SETRANGE("Journal Batch Name", LOwnTransfer."Journal Batch Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987680` — `LOwnTransfer.VALIDATE("Line No.",LVi_MaxLine);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987681` — `LOwnTransfer.VALIDATE("Item No.",LP2BLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987682` — `LOwnTransfer.VALIDATE("Unit of Measure Code",LP2BLine."Unit of Measure");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987683` — `LOwnTransfer.VALIDATE("Location Code","From Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987685` — `LOwnTransfer.VALIDATE("Transfer-from Owner","From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987686` — `LOwnTransfer.VALIDATE(Quantity,LP2BLine.Quantity);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987687` — `LOwnTransfer.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987689` — `LOldOwnTransfer.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987690` — `LOldOwnTransfer.SETRANGE("Journal Batch Name",OwnJnlBatchName);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987695` — `LOwnTransfer.VALIDATE("P2B Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987696` — `LOwnTransfer.VALIDATE("Journal Batch Name",OwnJnlBatchName);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987704` — `LOwnTransfer.VALIDATE("Line No.",LVi_MaxLine);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987705` — `LOwnTransfer.VALIDATE("Item No.",LP2BLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987706` — `LOwnTransfer.VALIDATE("Unit of Measure Code",LP2BLine."Unit of Measure");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987707` — `LOwnTransfer.VALIDATE("Location Code","To Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987709` — `LOwnTransfer.VALIDATE("Transfer-to Owner", "To Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987710` — `LOwnTransfer.VALIDATE(Quantity,LP2BLine.Quantity);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987711` — `LOwnTransfer.INSERT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987717` — `COMMIT;`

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
| Table 313 | READ | 1 |
| Table 50014 | READ | 3 |
| Table 5740 | READ | 1 |
| Table 5741 | READ | 8 |
| Table 5741 | REF | 1 |
| Table 5740 | WRITE | 2 |
| Table 5741 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987738` — `InvtSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987739-2987744` — `WITH Rec DO
      BEGIN

         IF LTrfHeader.FIND('+') THEN
         BEGIN
            LNoSeries := LTrfHeader."No. Series";`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987755` — `LTrfHeader.VALIDATE("P2B Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987756` — `LTrfHeader.VALIDATE("Posting Date",TODAY);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987759` — `LTrfHeader.VALIDATE("Salesperson Code","Salesperson Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987763` — `LTrfHeader.INSERT(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987764` — `LTrfHeader.VALIDATE("Transfer-from Code","From Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987765` — `LTrfHeader.VALIDATE("Transfer-to Code","To Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987767` — `LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987768` — `LTrfHeader.VALIDATE("To Location Ownership","To Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987771` — `LTrfHeader.VALIDATE("Salesperson Code", "Salesperson Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987774` — `LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987777` — `LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987778` — `LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987779` — `LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987780` — `LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987781` — `LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987782` — `LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987785` — `LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987786` — `LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987789` — `LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987790` — `LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987793` — `LTrfHeader.VALIDATE("In-Transit Code","Transit Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987794` — `LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987795` — `LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987796` — `LTrfHeader.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987800` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987802` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987803` — `LP2BLine.SETFILTER("Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987808` — `LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987809` — `LTrfLine.VALIDATE("Line No.",LVi_LineNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987810` — `LTrfLine.VALIDATE("Item No.",LP2BLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987811` — `LTrfLine.VALIDATE(Description,LP2BLine.Description);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987814` — `LTrfLine.VALIDATE("Transfer-from Code","From Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987815` — `LTrfLine.VALIDATE("Transfer-to Code","To Location");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987816` — `LTrfLine.VALIDATE("From Location Ownership","From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987817` — `LTrfLine.VALIDATE("To Location Ownership","To Location Ownership");`
- **record_validation** — IF (LP2BLine.Owner <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987819` — `LTrfLine.VALIDATE(Owner,LP2BLine.Owner);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987820` — `LTrfLine.VALIDATE(Quantity,LP2BLine.Quantity);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987821` — `LTrfLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987824` — `LTrfLine2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987825` — `LTrfLine2.SETFILTER("Document No.",LTrfHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987826` — `LTrfLine2.SETFILTER("Item No.",LP2BLine."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987827` — `LTrfLine2.SETFILTER("Line No.",FORMAT(LVi_LineNo));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987832` — `LTrfLine2.MODIFY;`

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
| Table 313 | READ | 1 |
| Table 50014 | READ | 3 |
| Table 5740 | READ | 1 |
| Table 5741 | READ | 5 |
| Table 5740 | WRITE | 2 |
| Table 5741 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987295` — `InvtSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987296-2987300` — `WITH Rec DO
      BEGIN
         IF LTrfHeader.FIND('+') THEN
         BEGIN
            LNoSeries := LTrfHeader."No. Series";`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987310` — `LTrfHeader.VALIDATE("P2B Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987311` — `LTrfHeader.VALIDATE("Posting Date","Posting Date");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987312` — `LTrfHeader.INSERT(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987314` — `LTrfHeader.VALIDATE("Transfer-from Code",LocationCode);`
- **record_validation** — IF ("From Location Ownership" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987316` — `LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987317` — `LTrfHeader.VALIDATE("Transfer-to Code",InvtSetup."P2B Location Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987318` — `LTrfHeader.VALIDATE("In-Transit Code",'TRANSIT');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987319` — `LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987320` — `LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987323` — `LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987324` — `LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987325` — `LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987326` — `LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987327` — `LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987328` — `LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987329` — `LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987333` — `LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987336` — `LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987337` — `LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987341` — `LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987344` — `LTrfHeader.VALIDATE("Transfer to Item Journal",TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987345` — `LTrfHeader.VALIDATE("Journal Template Name",Rec."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987346` — `LTrfHeader.VALIDATE("Journal Batch Name",Rec."Journal Batch Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987347` — `LTrfHeader.VALIDATE("Gen. Bus. Posting Group",Rec."Gen. Bus. Posting Group");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987348` — `LTrfHeader.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987352` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987354` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987355` — `LP2BLine.SETFILTER("Document No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987360` — `LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987361` — `LTrfLine.VALIDATE("Line No.",LVi_LineNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987362` — `LTrfLine.VALIDATE("Item No.",LP2BLine."Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987365` — `LTrfLine.VALIDATE("Transfer-from Code",LocationCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987366` — `LTrfLine.VALIDATE("Transfer-to Code",InvtSetup."P2B Location Code");`
- **record_validation** — IF (LP2BLine.Owner <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987368` — `LTrfLine.VALIDATE(Owner,LP2BLine.Owner)`
- **record_validation** — IF (LP2BLine.Owner <> '') ELSE → IF (LTrfHeader."From Location Ownership" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987370` — `LTrfLine.VALIDATE(Owner,LTrfHeader."From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987371` — `LTrfLine.VALIDATE(Description,LP2BLine.Description);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987372` — `LTrfLine.VALIDATE(Quantity,LP2BLine.Quantity);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987373` — `LTrfLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987375` — `LTrfLine2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987376` — `LTrfLine2.SETFILTER("Document No.",LTrfHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987377` — `LTrfLine2.SETFILTER("Item No.",LP2BLine."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987378` — `LTrfLine2.SETFILTER("Line No.",FORMAT(LVi_LineNo));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987383` — `LTrfLine2.MODIFY;`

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
  - Evidence: `AllObjects.txt:2984480` — `InvtSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984489` — `WorkflowP2B.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984490` — `WorkflowP2B.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984491` — `WorkflowP2B.SETRANGE(Requester,Requester);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984492` — `WorkflowP2B.SETRANGE("Sub Dept. Requester",Variant);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984493` — `WorkflowP2B.SETRANGE(Owner,Owner);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984494` — `WorkflowP2B.SETRANGE("Sub Dept. Owner","Variant Owner");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984495` — `WorkflowP2B.SETRANGE(Confirmation, Confirmation);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984496` — `WorkflowP2B.SETRANGE("Warehouse Code","Warehouse Code");`
- **record_filter** — IF (WorkflowP2B.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984505` — `WorkflowP2BLine.RESET;`
- **record_filter** — IF (WorkflowP2B.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984506` — `WorkflowP2BLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- **error** — IF (WorkflowP2B.FINDFIRST) THEN → IF (WorkflowP2BLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984513` — `ERROR('Cannot find P2B Workflow Setup Line.');`
- **error** — IF (WorkflowP2B.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984597` — `ERROR('Workflow P2B does not exist');`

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
  - Evidence: `AllObjects.txt:2986831-2986835` — `WITH Rec DO
      BEGIN
         //IF NOT IsFirstStepMandatory("Current Step") THEN
         //   ERROR('The current step must be first step mandatory ... ');
         TESTFIELD("Document Type");`
- **error** — IF (Rec."Flag Fisik" = Rec."Flag System") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986854` — `ERROR('Pilih salah satu, Proses sistem atau Fisik..');`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986865` — `MESSAGE('Document P2B No : ' + "No." + ' released succesfully');`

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
| Table 50054 | READ | 3 |
| Table 50054 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986405` — `LP2BLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986406` — `LP2BLog.SETFILTER("P2B No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986407` — `LP2BLog.SETFILTER(Reason,'EMAIL');`
- **record_write** — IF (LP2BLog.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986409` — `LP2BLog.DELETEALL;`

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
  - Evidence: `AllObjects.txt:2985677` — `SMTPMailSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985678` — `InvtSetup.GET;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985765` — `LP2BHeader.RESET;`
- **record_lookup** — IF (PCurrentStatus = PCurrentStatus::Approve) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985766` — `LP2BHeader.GET(PDocNo);`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985783` — `LCommentLine.RESET;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985784` — `LCommentLine.SETFILTER("Table Name",'P2B');`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985785` — `LCommentLine.SETFILTER("No.",PDocNo);`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985786` — `LCommentLine.SETFILTER("User ID",PSender);`
- **record_lookup** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985787` — `LCommentLine.FINDLAST;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985806` — `LP2BLine.RESET;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985807` — `LP2BLine.SETFILTER("Document No.",PDocNo);`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE → IF (LP2BLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985809-2985810` — `REPEAT
            LItemVariant.RESET;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985811` — `LItemVariant.SETFILTER(Description,LP2BLine."Item Category Code");`
- **record_write** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE → IF (NOT LItemVariant.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985818` — `LItemVariant.INSERT;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE → IF (LItemVariant.COUNT >10) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985824` — `LItemVariant.RESET;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Approve) ELSE → IF (PCurrentStatus = PCurrentStatus::Cancel) ELSE → IF (LItemVariant.COUNT >10) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985833` — `LItemVariant.RESET;`
- **record_filter** — IF (PCurrentStatus <> PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985851` — `LP2BHeader.RESET;`
- **record_lookup** — IF (PCurrentStatus <> PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985852` — `LP2BHeader.GET(PDocNo);`
- **record_filter** — IF (PCurrentStatus <> PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985854` — `rDimVal.RESET;`
- **record_filter** — IF (PCurrentStatus <> PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985855` — `rDimVal.SETFILTER(Code,'%1', LP2BHeader."Department Code") ;`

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
  - Evidence: `AllObjects.txt:2985951` — `SMTPMailSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985969` — `LP2BHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985970` — `LP2BHeader.GET(PDocNo);`
- **record_lookup** — IF (LP2BHeader."Loan-to Customer No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985972` — `Customer.GET(LP2BHeader."Loan-to Customer No.");`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985982` — `LCommentLine.RESET;`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985983` — `LCommentLine.SETFILTER("Table Name",'P2B');`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985984` — `LCommentLine.SETFILTER("No.",PDocNo);`
- **record_filter** — IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985985` — `LCommentLine.SETFILTER("User ID",PSender);`
- **record_lookup** — IF (PCurrentStatus = PCurrentStatus::Cancel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2985986` — `LCommentLine.FINDLAST;`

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
  - Evidence: `AllObjects.txt:2984304-2984306` — `WITH Rec DO
      BEGIN
         WorkflowP2B.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984307` — `WorkflowP2B.SETFILTER(Requester,PRespCenterCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984308` — `WorkflowP2B.SETFILTER("Sub Dept. Requester",PUserVariant);`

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
  - Evidence: `AllObjects.txt:2986775` — `EXIT (st)`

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
| Table 50014 | READ | 2 |
| Table 50014 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984841` — `LP2BLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984842` — `LP2BLine.SETRANGE("Document No.","Doc No.");`
- **record_write** — IF (LP2BLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2984844` — `LP2BLine.MODIFYALL(Status,Opt_Status);`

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
  - Evidence: `AllObjects.txt:2796860` — `NoSeries.GET(DefaultNoSeriesCode);`
- **error** — IF (NewNo = '') THEN → IF (NOT NoSeries."Default Nos.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796862-2796865` — `ERROR(
            Text002 +
            Text003,
            NoSeries.FIELDCAPTION("Default Nos."),NoSeries.TABLECAPTION,NoSeries.Code);`
- **record_lookup** — IF (NewNo = '') THEN → IF (OldNoSeriesCode <> '') THEN → IF (NOT NoSeries.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796871` — `NoSeries.GET(DefaultNoSeriesCode);`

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
  - Evidence: `AllObjects.txt:2797123` — `EXIT(NoSeriesMgt.GetNextNo2);`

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
  - Evidence: `AllObjects.txt:2798321` — `SMTPMailSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798322` — `SMTPMailSetup.TESTFIELD("SMTP Server");`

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
  - Evidence: `AllObjects.txt:2798361` — `ERROR(Text003,SendResult+' : '+RecipientList);`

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
  - Evidence: `AllObjects.txt:2799666` — `DimVal.GET(DimVal."Dimension Code",ShortcutDimCode);`
- **error** — IF (ShortcutDimCode <> '') THEN → IF (NOT CheckDim(DimVal."Dimension Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799668` — `ERROR(GetDimErr);`
- **error** — IF (ShortcutDimCode <> '') THEN → IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799670` — `ERROR(GetDimErr);`
- **record_write** — IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) THEN → IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799675` — `TempDimSetEntry.DELETE;`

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
  - Evidence: `AllObjects.txt:3083967` — `EXIT(COUNT);`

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
  - Evidence: `AllObjects.txt:220582` — `OwnershipJnlBatch.GET("Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:220583` — `OwnershipTransfer.SETRANGE("Journal Batch Name", "Journal Batch Name");`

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
  - Evidence: `AllObjects.txt:36260` — `MfgSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:36261` — `ItemJnlTemplate.GET("Journal Template Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:36262` — `ItemJnlBatch.GET("Journal Template Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:36263` — `ItemJnlLine.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:36264` — `ItemJnlLine.SETRANGE("Journal Batch Name","Journal Batch Name");`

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
  - Evidence: `AllObjects.txt:2796941` — `NoSeries.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796958` — `NoSeriesTemp.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796964` — `UserSetup.SETRANGE(UserSetup."User ID",USERID);`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796967` — `SalesSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796968` — `PurchaseSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796969` — `ServiceSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796970` — `InvtSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796972` — `WhseSetup.GET;`
- **record_filter** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796974` — `NoSeriesRelationship.SETRANGE(Code,NoSeriesCode);`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = SalesSetup."Proforma Invoice Nos.",
         SalesSetup."Order Nos.",
         SalesSetup."Quote Nos.",
         SalesSetup."Invoice Nos.",
         SalesSetup."Return Order Nos.",
         SalesSetup."Nota Kredit Nos.",
         SalesSetup."Credit Memo Nos.",
         SalesSetup."Blanket Order Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796985` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."Sales Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = PurchaseSetup."Order Nos.",
         PurchaseSetup."Quote Nos.",
         PurchaseSetup."Invoice Nos.",
         PurchaseSetup."Blanket Order Nos.",
         PurchaseSetup."Return Order Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796992` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."Purchase Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = ServiceSetup."Service Order Nos.",
         ServiceSetup."Service Item Nos.",
         ServiceSetup."Loaner Nos.",
         ServiceSetup."Picking Register Nos.",
         ServiceSetup."Service Invoice Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796999` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."Service Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = InvtSetup."P2B Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797001` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."P2B Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = WhseSetup."Penerimaan Barang Nos."
          , WhseSetup."Packing List Nos."
          , WhseSetup."STBU Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797010` — `tWE.RESET;`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = WhseSetup."Penerimaan Barang Nos."
          , WhseSetup."Packing List Nos."
          , WhseSetup."STBU Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797011` — `tWE.SETRANGE("User ID", USERID);`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = WhseSetup."Penerimaan Barang Nos."
          , WhseSetup."Packing List Nos."
          , WhseSetup."STBU Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797018` — `NoSeriesRelationship.SETFILTER(NoSeriesRelationship."Location Code", txtLocationFilter);`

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
  - Evidence: `AllObjects.txt:2797038` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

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
  - Evidence: `AllObjects.txt:2797134` — `EXIT(TryNo);`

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
  - Evidence: `AllObjects.txt:2796848` — `NoSeries.GET(DefaultNoSeriesCode);`
- **error** — IF (DefaultNoSeriesCode <> '') THEN → IF (NOT NoSeries."Manual Nos.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796850-2796853` — `ERROR(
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
  - Evidence: `AllObjects.txt:2797654` — `EXIT(String.Replace(FORMAT(Char13) + FORMAT(Char10),'<br />'));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797657` — `EXIT('');`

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
  - Evidence: `AllObjects.txt:2798355` — `EXIT(SendResult = '');`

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
  - Evidence: `AllObjects.txt:2799948` — `EXIT(FALSE);`
- **exit** — IF (Dim.GET(DimCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799953` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799955` — `EXIT(TRUE);`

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

### Codeunit 408.GetDimensionSet

- Depth: 2
- Call path: Codeunit 50100.PostingItemJournal → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.GetDimensionSet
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

- Depth: 2
- Call path: Codeunit 50100.PostingItemJournal → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.GetDimensionSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798937` — `EXIT(DimSetEntry.GetDimensionSetID(DimSetEntry2));`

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
  - Evidence: `AllObjects.txt:2800011` — `EXIT(DimErr);`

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
  - Evidence: `AllObjects.txt:2881451` — `EXIT(AccLocation);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881453` — `EXIT(UserLocation);`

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
  - Evidence: `AllObjects.txt:2881327` — `EXIT(GetPurchasesFilter2(USERID));`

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
  - Evidence: `AllObjects.txt:2881322` — `EXIT(GetSalesFilter2(USERID));`

---

## 4. Condition-to-data lineage

### Codeunit 50100.Approved

IF condition: (IsOwner(USERID,Owner))
- Source: AllObjects.txt:2986797
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: USERID, Owner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExistCurrentApproval(USERID,"LP2B Header"."Current Approval"+"LP2B Header"."Current Approval2"+"LP2B Header"."Current Approval3"+            "LP2B Header"."Current Approval4") AND  //T24.13          (GetUserLevelP2B(USERID)<>'ADMINISTR…
- Source: AllObjects.txt:2986808
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((IsOwner(USERID,Owner))) = True
    - Unresolved incoming values: USERID, T24
  - Incoming path 2: IF ((IsOwner(USERID,Owner))) = False
    - Unresolved incoming values: USERID, T24
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.Canceled

IF condition: NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current Approval4")            AND (GetUserLevelP2B(USERID)<>'ADMINISTRATOR')
- Source: AllObjects.txt:2986880
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CancelTransaction

IF condition: FormCommentSheet.RUNMODAL = ACTION::OK
- Source: AllObjects.txt:2988093
- Table field references:
  - FormCommentSheet.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FormCommentSheet.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xJumlah = FormCommentSheet.GETRECORDCOUNT
- Source: AllObjects.txt:2988094
- Table field references:
  - FormCommentSheet.GETRECORDCOUNT: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FormCommentSheet.RUNMODAL = ACTION::OK) = True
    - Unresolved incoming values: xJumlah, FormCommentSheet.GETRECORDCOUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CekNotifikasiSendEmail

IF condition: NOT LADORec.EOF
- Source: AllObjects.txt:2986715
- Table field references:
  - LADORec.EOF: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LADORec.EOF
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: retVal = ''
- Source: AllObjects.txt:2986717
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LADORec.EOF) = True
    - Unresolved incoming values: retVal
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CheckDeptMAS

IF condition: (p2bh."Department Code" = '')
- Source: AllObjects.txt:2988463
- Table field references:
  - p2bh -> Table 50013 (P2B Header).Department Code [Field 29, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: p2bh."Department Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: p2b_header.COUNT > 0
- Source: AllObjects.txt:2988473
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((p2bh."Department Code" = '')) = True
    - Unresolved incoming values: p2b_header.COUNT
  - Incoming path 2: IF ((p2bh."Department Code" = '')) = False
    - Unresolved incoming values: p2b_header.COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CheckingHeader

IF condition: (LLocation.GET("From Location"))AND(LLocation.Ownership)
- Source: AllObjects.txt:2983779
- Table field references:
  - LLocation -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LLocation.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LLocation.GET("To Location"))AND(LLocation.Ownership)
- Source: AllObjects.txt:2983782
- Table field references:
  - LLocation -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True
    - Unresolved incoming values: LLocation.Ownership
  - Incoming path 2: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = False
    - Unresolved incoming values: LLocation.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LLocation.GET("From Location"))AND(LLocation.Ownership)
- Source: AllObjects.txt:2983789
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
- Source: AllObjects.txt:2983792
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
- Source: AllObjects.txt:2983799
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True
  - Incoming path 2: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = False -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True
  - Incoming path 3: IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = False -> IF ((LLocation.GET("From Location"))AND(LLocation.Ownership)) = True -> IF ((LLocation.GET("To Location"))AND(LLocation.Ownership)) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CheckingLine

IF condition: LP2BLine.FINDSET
- Source: AllObjects.txt:2987262
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CheckLocationType

IF condition: LP2BLine.FINDFIRST
- Source: AllObjects.txt:2986926
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LLocation.FINDFIRST
- Source: AllObjects.txt:2986930
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FINDFIRST) = True
    - Unresolved incoming values: LLocation.FINDFIRST
  - Incoming path 2: IF (LP2BLine.FINDFIRST) = False
    - Unresolved incoming values: LLocation.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LLocation."Require Pick"
- Source: AllObjects.txt:2986932
- Table field references:
  - LLocation -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FINDFIRST) = True -> IF (LLocation.FINDFIRST) = True
    - Unresolved incoming values: LLocation."Require Pick"
  - Incoming path 2: IF (LP2BLine.FINDFIRST) = False -> IF (LLocation.FINDFIRST) = True
    - Unresolved incoming values: LLocation."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode=''
- Source: AllObjects.txt:2986935
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FINDFIRST) = True -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True
    - LocationCode := '' (source line 2986921)
  - Incoming path 2: IF (LP2BLine.FINDFIRST) = False -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True
    - LocationCode := '' (source line 2986921)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> LP2BLine."Location Code"
- Source: AllObjects.txt:2986936
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Location Code [Field 7, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FINDFIRST) = True -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True -> IF (LocationCode='') = False
    - LocationCode := '' (source line 2986921)
    - Unresolved incoming values: LP2BLine."Location Code"
  - Incoming path 2: IF (LP2BLine.FINDFIRST) = False -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True -> IF (LocationCode='') = False
    - LocationCode := '' (source line 2986921)
    - Unresolved incoming values: LP2BLine."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WMS AND NonWMS
- Source: AllObjects.txt:2986940
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FINDFIRST) = True -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True -> IF (LocationCode='') = True
    - WMS := TRUE (source line 2986934)
    - NonWMS := FALSE (source line 2986920)
  - Incoming path 2: IF (LP2BLine.FINDFIRST) = False -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True -> IF (LocationCode='') = True
    - WMS := TRUE (source line 2986934)
    - NonWMS := FALSE (source line 2986920)
  - Incoming path 3: IF (LP2BLine.FINDFIRST) = True -> IF (LLocation.FINDFIRST) = True -> IF (LLocation."Require Pick") = True -> IF (LocationCode='') = False -> IF (LocationCode <> LP2BLine."Location Code") = True
    - Unresolved incoming values: WMS, NonWMS
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CopyCommentLines

CASE condition: ToDocumentType
- Source: AllObjects.txt:2988009
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CommentLine.FINDSET
- Source: AllObjects.txt:2988011
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ToDocumentType IN (1)
    - Unresolved incoming values: CommentLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CommentLine.FINDSET
- Source: AllObjects.txt:2988026
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ToDocumentType IN (2)
    - Unresolved incoming values: CommentLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CreateLog

IF condition: LP2BLog.FINDLAST
- Source: AllObjects.txt:2984053
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLog.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.CreateLogEmail

IF condition: LP2BLog.FINDLAST
- Source: AllObjects.txt:2986432
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLog.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PEmailNotif
- Source: AllObjects.txt:2986454
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLog.FINDLAST) = True
    - Unresolved incoming values: PEmailNotif
  - Incoming path 2: IF (LP2BLog.FINDLAST) = False
    - Unresolved incoming values: PEmailNotif
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.ExistLocationCode

IF condition: PVariant
- Source: AllObjects.txt:2983701
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCenter.GET(PRespCenter)
- Source: AllObjects.txt:2983711
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PVariant) = True
    - Unresolved incoming values: PRespCenter
  - Incoming path 2: IF (PVariant) = False
    - Unresolved incoming values: PRespCenter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.ExistOwnershipCode

IF condition: PVariant
- Source: AllObjects.txt:2983992
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCenter.GET(PRespCenter)
- Source: AllObjects.txt:2984002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PVariant) = True
    - Unresolved incoming values: PRespCenter
  - Incoming path 2: IF (PVariant) = False
    - Unresolved incoming values: PRespCenter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.ExistUserLevel

IF condition: STRPOS(PUserLevel,UserLevel[LVi_Counter]) > 0
- Source: AllObjects.txt:2986740
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PUserLevel, UserLevel, LVi_Counter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.Fn_CheckP2BNotifByProdGrp

IF condition: Rec_P2BSetup.FINDFIRST
- Source: AllObjects.txt:2988344
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_P2BSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BSetup."P2B Notification by Prod. Grp"
- Source: AllObjects.txt:2988345
- Table field references:
  - Rec_P2BSetup -> Table 50052 (P2B Setup).P2B Notification by Prod. Grp [Field 50052, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BSetup.FINDFIRST) = True
    - Unresolved incoming values: Rec_P2BSetup."P2B Notification by Prod. Grp"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.Fn_GetP2BMexApprovalFilter

IF condition: Rec_P2BMEXApprovalSetup.FINDSET
- Source: AllObjects.txt:2988362
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 2")<>0)
- Source: AllObjects.txt:2988373
- Table field references:
  - Rec_P2BMEXApprovalSetup -> Table 50057 (P2B MEX Approval Setup).Approval 2 [Field 6, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 2", Cod_P2BUserLvList
  - Incoming path 2: IF (Rec_P2BMEXApprovalSetup.FINDSET) = False
    - Cod_P2BUserLvList := Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup.Approval (source line 2988369)
      - Depends on Cod_P2BUserLvList assigned Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup.Approval at line 2988369
      - Upstream Rec_P2BMEXApprovalSetup.Approval has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 2"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cod_P2BUserLvList = ''
- Source: AllObjects.txt:2988374
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Unresolved incoming values: Cod_P2BUserLvList
  - Incoming path 2: IF (Rec_P2BMEXApprovalSetup.FINDSET) = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup.Approval (source line 2988369)
      - Depends on Cod_P2BUserLvList assigned Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup.Approval at line 2988369
      - Upstream Rec_P2BMEXApprovalSetup.Approval has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 3")<>0)
- Source: AllObjects.txt:2988381
- Table field references:
  - Rec_P2BMEXApprovalSetup -> Table 50057 (P2B MEX Approval Setup).Approval 3 [Field 7, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 2" (source line 2988375)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 2" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 3"
  - Incoming path 2: IF (Rec_P2BMEXApprovalSetup.FINDSET) = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 2" (source line 2988375)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 2" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 3"
  - Incoming path 3: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = False
    - Cod_P2BUserLvList := Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup."Approval 2" (source line 2988377)
      - Depends on Cod_P2BUserLvList assigned Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup."Approval 2" at line 2988377
      - Upstream Rec_P2BMEXApprovalSetup."Approval 2" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 3"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cod_P2BUserLvList = ''
- Source: AllObjects.txt:2988382
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 2" (source line 2988375)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 2" has no tracked assignment on this path
  - Incoming path 2: IF (Rec_P2BMEXApprovalSetup.FINDSET) = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 2" (source line 2988375)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 2" has no tracked assignment on this path
  - Incoming path 3: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup."Approval 2" (source line 2988377)
      - Depends on Cod_P2BUserLvList assigned Cod_P2BUserLvList + '|' + Rec_P2BMEXApprovalSetup."Approval 2" at line 2988377
      - Upstream Rec_P2BMEXApprovalSetup."Approval 2" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 4")<>0)
- Source: AllObjects.txt:2988389
- Table field references:
  - Rec_P2BMEXApprovalSetup -> Table 50057 (P2B MEX Approval Setup).Approval 4 [Field 8, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 3" (source line 2988383)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 3" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 4"
  - Incoming path 2: IF (Rec_P2BMEXApprovalSetup.FINDSET) = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 3" (source line 2988383)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 3" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 4"
  - Incoming path 3: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 3" (source line 2988383)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 3" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 4"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cod_P2BUserLvList = ''
- Source: AllObjects.txt:2988390
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 3" (source line 2988383)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 3" has no tracked assignment on this path
  - Incoming path 2: IF (Rec_P2BMEXApprovalSetup.FINDSET) = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 3" (source line 2988383)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 3" has no tracked assignment on this path
  - Incoming path 3: IF (Rec_P2BMEXApprovalSetup.FINDSET) = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 3" (source line 2988383)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 3" has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_P2BMEXApprovalSetup."Approval 5" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 5")<>0)
- Source: AllObjects.txt:2988397
- Table field references:
  - Rec_P2BMEXApprovalSetup -> Table 50057 (P2B MEX Approval Setup).Approval 5 [Field 9, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 4" (source line 2988391)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 4" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 5"
  - Incoming path 2: IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 4" (source line 2988391)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 4" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 5"
  - Incoming path 3: IF ((Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 4" (source line 2988391)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 4" has no tracked assignment on this path
    - Unresolved incoming values: Rec_P2BMEXApprovalSetup."Approval 5"
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cod_P2BUserLvList = ''
- Source: AllObjects.txt:2988398
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 5" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 4" (source line 2988391)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 4" has no tracked assignment on this path
  - Incoming path 2: IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 5" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 4" (source line 2988391)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 4" has no tracked assignment on this path
  - Incoming path 3: IF (Cod_P2BUserLvList = '') = False -> IF ((Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True -> IF (Cod_P2BUserLvList = '') = True -> IF ((Rec_P2BMEXApprovalSetup."Approval 5" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup…) = True
    - Cod_P2BUserLvList := Rec_P2BMEXApprovalSetup."Approval 4" (source line 2988391)
      - Upstream Rec_P2BMEXApprovalSetup."Approval 4" has no tracked assignment on this path
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.Fn_GetSvrName

IF condition: Int_Dot > 1
- Source: AllObjects.txt:2988154
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Int_Dot := STRPOS(MyServerName, '.') (source line 2988153)
      - Upstream MyServerName has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetAllUserEmailInWorkflow

IF condition: LVi_Counter = 1
- Source: AllObjects.txt:2984618
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LVi_Counter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_UserSetup."Not Send P2B Notifikasi"
- Source: AllObjects.txt:2984629
- Table field references:
  - Rec_UserSetup -> Table 91 (User Setup).Not Send P2B Notifikasi [Field 50018, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LVi_Counter = 1) = True
    - Unresolved incoming values: Rec_UserSetup."Not Send P2B Notifikasi"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LVi_Counter = 2
- Source: AllObjects.txt:2984637
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LVi_Counter = 1) = False
    - Unresolved incoming values: LVi_Counter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GTempStep[LVi_Counter] = GTempStep[GTempCounter]
- Source: AllObjects.txt:2984656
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
- Source: AllObjects.txt:2988169
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItem.GET(LP2BLine."Item No.")
- Source: AllObjects.txt:2988171
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Item No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FINDFIRST) = True
    - Unresolved incoming values: LP2BLine."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetDeptCodeByP2BNo

IF condition: LP2BHeader.FIND('-')
- Source: AllObjects.txt:2988309
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetDeptCodeByRespCenter

IF condition: PRespCenter='DIVISI IV'
- Source: AllObjects.txt:2983753
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PRespCenter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PRespCenter='DIVISI IX'
- Source: AllObjects.txt:2983754
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PRespCenter='DIVISI IV') = True
    - Unresolved incoming values: PRespCenter
  - Incoming path 2: IF (PRespCenter='DIVISI IV') = False
    - Unresolved incoming values: PRespCenter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCenter.FINDFIRST
- Source: AllObjects.txt:2983758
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
- Source: AllObjects.txt:2986558
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_UserSetup."P2B User Email" <> ''
- Source: AllObjects.txt:2986559
- Table field references:
  - Rec_UserSetup -> Table 91 (User Setup).P2B User Email [Field 50053, Text80]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_UserSetup.FINDFIRST) = True
    - Unresolved incoming values: Rec_UserSetup."P2B User Email"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_Salesperson.FINDFIRST
- Source: AllObjects.txt:2986566
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_UserSetup.FINDFIRST) = False
    - Unresolved incoming values: Rec_Salesperson.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_Salesperson."E-Mail" <> ''
- Source: AllObjects.txt:2986567
- Table field references:
  - Rec_Salesperson -> Table 13 (Salesperson/Purchaser).E-Mail [Field 5052, Text80]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_UserSetup.FINDFIRST) = False -> IF (Rec_Salesperson.FINDFIRST) = True
    - Unresolved incoming values: Rec_Salesperson."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetEmailUserP2BTransaction

IF condition: LP2BLog.FINDFIRST
- Source: AllObjects.txt:2986635
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLog.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetFlagBySystemFromDocNo

IF condition: LP2BHeader.FIND('-')
- Source: AllObjects.txt:2986650
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetHistoryRecordByUserID

IF condition: LP2BHeader.FINDSET
- Source: AllObjects.txt:2988420
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BHeader.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH','AQ','AD','SSN'])
- Source: AllObjects.txt:2988425
- Table field references:
  - LP2BHeader -> Table 50013 (P2B Header).Requester [Field 4, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader.FINDSET) = True
    - Unresolved incoming values: LP2BHeader.Requester, RespCenter, USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLog.FIND('-')
- Source: AllObjects.txt:2988433
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader.FINDSET) = True -> IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH'…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LP2BHeader."Salesperson Code"=USERID)
- Source: AllObjects.txt:2988437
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
- Source: AllObjects.txt:2988440
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader.FINDSET) = True -> IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH'…) = True -> IF ((LP2BHeader."Salesperson Code"=USERID)) = True
    - AppendData := TRUE (source line 2988438)
  - Incoming path 2: IF (LP2BHeader.FINDSET) = True -> IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH'…) = False -> IF (LP2BLog.FIND('-')) = True -> IF ((LP2BHeader."Salesperson Code"=USERID)) = True
    - AppendData := TRUE (source line 2988438)
  - Incoming path 3: IF (LP2BHeader.FINDSET) = True -> IF ((LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH'…) = False -> IF (LP2BLog.FIND('-')) = False -> IF ((LP2BHeader."Salesperson Code"=USERID)) = True
    - AppendData := TRUE (source line 2988438)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetNextStep

IF condition: CurrentStep = ''
- Source: AllObjects.txt:2984749
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine.FINDFIRST
- Source: AllObjects.txt:2984752
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine.FINDSET
- Source: AllObjects.txt:2984764
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = False
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine."User Level 2" <> ''
- Source: AllObjects.txt:2984771
- Table field references:
  - Rec_P2BWorkflowLine -> Table 50056 (P2B Workflow Setup Line).User Level 2 [Field 5, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = False -> IF (Rec_P2BWorkflowLine.FINDSET) = True
    - Unresolved incoming values: Rec_P2BWorkflowLine."User Level 2"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine."User Level 3" <> ''
- Source: AllObjects.txt:2984773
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
- Source: AllObjects.txt:2988185
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCenter."P2B Notification by Prod. Grp"
- Source: AllObjects.txt:2988186
- Table field references:
  - LRespCenter -> Table 5714 (Responsibility Center).P2B Notification by Prod. Grp [Field 50052, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LRespCenter.FIND('-')) = True
    - Unresolved incoming values: LRespCenter."P2B Notification by Prod. Grp"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetP2BSupervisorGlobal

IF condition: LRespCenter.FIND('-')
- Source: AllObjects.txt:2988321
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetPriorStep

IF condition: CurrentStep = ''
- Source: AllObjects.txt:2984680
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine.FINDFIRST
- Source: AllObjects.txt:2984686
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
  - Incoming path 2: IF (CurrentStep = '') = False
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine.FINDFIRST
- Source: AllObjects.txt:2984692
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
- Source: AllObjects.txt:2987053
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PLocationCode, PItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemLedgerEntry.FIND('-')
- Source: AllObjects.txt:2987068
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PLocationCode = '') OR (PItemNo = '')) = True
  - Incoming path 2: IF ((PLocationCode = '') OR (PItemNo = '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BHeader.FIND('-')
- Source: AllObjects.txt:2987078
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = True
  - Incoming path 2: IF ((PLocationCode = '') OR (PItemNo = '')) = False -> IF (LItemLedgerEntry.FIND('-')) = True
  - Incoming path 3: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: AllObjects.txt:2987085
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True
  - Incoming path 2: IF ((PLocationCode = '') OR (PItemNo = '')) = False -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True
  - Incoming path 3: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = False -> IF (LP2BHeader.FIND('-')) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BHeader.FIND('-')
- Source: AllObjects.txt:2987097
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
  - Incoming path 2: IF ((PLocationCode = '') OR (PItemNo = '')) = False -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
  - Incoming path 3: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = False -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: AllObjects.txt:2987103
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True
  - Incoming path 2: IF ((PLocationCode = '') OR (PItemNo = '')) = False -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True
  - Incoming path 3: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = False -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesLine.FIND('-')
- Source: AllObjects.txt:2987114
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
  - Incoming path 2: IF ((PLocationCode = '') OR (PItemNo = '')) = False -> IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
  - Incoming path 3: IF ((PLocationCode = '') OR (PItemNo = '')) = True -> IF (LItemLedgerEntry.FIND('-')) = False -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LPurchLine.FIND('-')
- Source: AllObjects.txt:2987124
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LSalesLine.FIND('-')) = True
  - Incoming path 2: IF (LItemLedgerEntry.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LSalesLine.FIND('-')) = True
  - Incoming path 3: IF (LItemLedgerEntry.FIND('-')) = False -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BHeader.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LSalesLine.FIND('-')) = True
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LServiceInvLine.FINDSET
- Source: AllObjects.txt:2987133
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
- Source: AllObjects.txt:2987142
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
- Source: AllObjects.txt:2987153
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LServiceInvLine.FINDSET) = True -> CASE  -> IF (LLoaner.FINDSET) = True -> CASE 
  - Incoming path 2: CASE  -> IF (LServiceInvLine.FINDSET) = True -> CASE  -> IF (LLoaner.FINDSET) = True -> CASE 
  - Incoming path 3: CASE  -> IF (LServiceInvLine.FINDSET) = True -> CASE  -> IF (LLoaner.FINDSET) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemJurnalLine.FIND('-')
- Source: AllObjects.txt:2987166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LServiceInvLine.FINDSET) = True -> CASE  -> IF (LLoaner.FINDSET) = True -> CASE  -> IF (LTransferLine.FIND('-')) = True -> CASE 
  - Incoming path 2: IF (LServiceInvLine.FINDSET) = True -> CASE  -> IF (LLoaner.FINDSET) = True -> CASE  -> IF (LTransferLine.FIND('-')) = True -> CASE 
  - Incoming path 3: IF (LServiceInvLine.FINDSET) = True -> CASE  -> IF (LLoaner.FINDSET) = True -> CASE  -> IF (LTransferLine.FIND('-')) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserApproval

IF condition: CurrentStep = ''
- Source: AllObjects.txt:2986144
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine.FINDFIRST
- Source: AllObjects.txt:2986160
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
  - Incoming path 2: IF (CurrentStep = '') = False
    - Unresolved incoming values: Rec_P2BWorkflowLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Rec_P2BWorkflowLine."P2B Responsibility Type"
- Source: AllObjects.txt:2986161
- Table field references:
  - Rec_P2BWorkflowLine -> Table 50056 (P2B Workflow Setup Line).P2B Responsibility Type [Field 4, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LVs_GroupLevel = ''
- Source: AllObjects.txt:2986199
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Re…
    - LVs_GroupLevel := Requester (source line 2986165)
      - Upstream Requester has no tracked assignment on this path
  - Incoming path 2: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Ow…
    - LVs_GroupLevel := Owner (source line 2986170)
      - Upstream Owner has no tracked assignment on this path
  - Incoming path 3: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE Rec_P2BWorkflowLine."P2B Responsibility Type" IN (Rec_P2BWorkflowLine."P2B Responsibility Type"::Co…
    - LVs_GroupLevel := Confirmation (source line 2986175)
      - Upstream Confirmation has no tracked assignment on this path
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowLine."User Level 2" <> ''
- Source: AllObjects.txt:2986208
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
- Source: AllObjects.txt:2986212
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
- Source: AllObjects.txt:2986225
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
- Source: AllObjects.txt:2986233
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
- Source: AllObjects.txt:2986236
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
- Source: AllObjects.txt:2986238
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
- Source: AllObjects.txt:2986242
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
- Source: AllObjects.txt:2986244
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
- Source: AllObjects.txt:2986248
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
- Source: AllObjects.txt:2986255
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (STRPOS(LVs_UserLevel,',') > 0) = True
    - LVi_CountUserLevel := GetCountSeparator(LVs_UserLevel+',',',') (source line 2986254)
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - Incoming path 2: IF (CurrentStep = '') = False -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (STRPOS(LVs_UserLevel,',') > 0) = True
    - LVi_CountUserLevel := GetCountSeparator(LVs_UserLevel+',',',') (source line 2986254)
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (STRPOS(LVs_UserLevel,',') > 0) = True
    - LVi_CountUserLevel := GetCountSeparator(LVs_UserLevel+',',',') (source line 2986254)
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cod_P2BUserLvFilter = ''
- Source: AllObjects.txt:2986258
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
- Source: AllObjects.txt:2986264
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Cod_P2BUserLvFilter = '') = True
    - LVb_Found := ExistUserLevel(SELECTSTR(LVi_Counter,LVs_UserLevel)) (source line 2986263)
      - Upstream LVi_Counter has no tracked assignment on this path
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (STRPOS(LVs_UserLevel,',') > 0) = True -> IF (LVi_CountUserLevel > 3) = True -> CASE  -> IF (Cod_P2BUserLvFilter = '') = True
    - LVb_Found := ExistUserLevel(SELECTSTR(LVi_Counter,LVs_UserLevel)) (source line 2986263)
      - Upstream LVi_Counter has no tracked assignment on this path
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (Cod_P2BUserLvFilter = '') = True
    - LVb_Found := ExistUserLevel(SELECTSTR(LVi_Counter,LVs_UserLevel)) (source line 2986263)
      - Upstream LVi_Counter has no tracked assignment on this path
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LVs_StepLevel[LVi_CountStepLevel]='MM') AND (LVs_GroupLevel='DIVISI IV')
- Source: AllObjects.txt:2986267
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
- Source: AllObjects.txt:2986298
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE 
    - LVb_Found := ExistUserLevel(LVs_UserLevel) (source line 2986293)
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - Incoming path 2: IF (CurrentStep = '') = True -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE 
    - LVb_Found := ExistUserLevel(LVs_UserLevel) (source line 2986293)
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - Incoming path 3: IF (CurrentStep = '') = False -> IF (Rec_P2BWorkflowLine.FINDFIRST) = True -> CASE 
    - LVb_Found := ExistUserLevel(LVs_UserLevel) (source line 2986293)
      - Upstream LVs_UserLevel has no tracked assignment on this path
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GVarStatus <> GVarStatus::Open
- Source: AllObjects.txt:2986302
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
- Source: AllObjects.txt:2986307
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
- Source: AllObjects.txt:2986309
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
- Source: AllObjects.txt:2986318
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
- Source: AllObjects.txt:2986319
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
- Source: AllObjects.txt:2986326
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
- Source: AllObjects.txt:2986378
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
- Source: AllObjects.txt:2986379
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
- Source: AllObjects.txt:2984873
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowSetupLine."User Level 2" <> ''
- Source: AllObjects.txt:2984881
- Table field references:
  - Rec_P2BWorkflowSetupLine -> Table 50056 (P2B Workflow Setup Line).User Level 2 [Field 5, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True
    - Unresolved incoming values: Rec_P2BWorkflowSetupLine."User Level 2"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_P2BWorkflowSetupLine."User Level 3" <> ''
- Source: AllObjects.txt:2984883
- Table field references:
  - Rec_P2BWorkflowSetupLine -> Table 50056 (P2B Workflow Setup Line).User Level 3 [Field 6, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True
    - Unresolved incoming values: Rec_P2BWorkflowSetupLine."User Level 3"
  - Incoming path 2: IF (CurrentStep <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = False
    - Unresolved incoming values: Rec_P2BWorkflowSetupLine."User Level 3"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PResult = 'EMAIL'
- Source: AllObjects.txt:2984899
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
- Source: AllObjects.txt:2984902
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
- Source: AllObjects.txt:2984904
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
- Source: AllObjects.txt:2984916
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
- Source: AllObjects.txt:2984923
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
- Source: AllObjects.txt:2984927
- Table field references:
  - LP2BLog -> Table 50054 (P2B Approval Log).Next Step [Field 5, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True
    - LStepWorkflowSubstitution := '' (source line 2984925)
    - Unresolved incoming values: LP2BLog."Next Step"
  - Incoming path 2: IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = False -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = True -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True
    - LStepWorkflowSubstitution := '' (source line 2984925)
    - Unresolved incoming values: LP2BLog."Next Step"
  - Incoming path 3: IF (Rec_P2BWorkflowSetupLine."User Level 2" <> '') = True -> IF (Rec_P2BWorkflowSetupLine."User Level 3" <> '') = False -> IF (PResult = 'EMAIL') = True -> IF (PCurrentOnly) = True -> IF (LP2BLog.FINDSET) = True -> IF (LP2BNotificationBySubGroup = 1) = True
    - LStepWorkflowSubstitution := '' (source line 2984925)
    - Unresolved incoming values: LP2BLog."Next Step"
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsMoreThanOneSubGroup(PDocNo)
- Source: AllObjects.txt:2984929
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
- Source: AllObjects.txt:2984934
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
- Source: AllObjects.txt:2984936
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
- Source: AllObjects.txt:2984941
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
- Source: AllObjects.txt:2984946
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
- Source: AllObjects.txt:2984951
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
- Source: AllObjects.txt:2984956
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
- Source: AllObjects.txt:2984961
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
- Source: AllObjects.txt:2984969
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
- Source: AllObjects.txt:2984974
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
- Source: AllObjects.txt:2984979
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
- Source: AllObjects.txt:2984984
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
- Source: AllObjects.txt:2984989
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
- Source: AllObjects.txt:2984994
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
- Source: AllObjects.txt:2984999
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
- Source: AllObjects.txt:2985004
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
- Source: AllObjects.txt:2985009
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
- Source: AllObjects.txt:2985029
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
- Source: AllObjects.txt:2985037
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
- Source: AllObjects.txt:2985039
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
- Source: AllObjects.txt:2985044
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
- Source: AllObjects.txt:2985053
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
- Source: AllObjects.txt:2985055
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
- Source: AllObjects.txt:2985057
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
- Source: AllObjects.txt:2985059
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
- Source: AllObjects.txt:2985061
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
- Source: AllObjects.txt:2985066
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
- Source: AllObjects.txt:2985072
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
- Source: AllObjects.txt:2985074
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
- Source: AllObjects.txt:2985076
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
- Source: AllObjects.txt:2985081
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
- Source: AllObjects.txt:2986065
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PUserID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_UserSetup.GET(PUserID)
- Source: AllObjects.txt:2986066
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PUserID <> '') = True
    - Unresolved incoming values: PUserID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_UserSetup."P2B User Email" <> ''
- Source: AllObjects.txt:2986067
- Table field references:
  - Rec_UserSetup -> Table 91 (User Setup).P2B User Email [Field 50053, Text80]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PUserID <> '') = True -> IF (Rec_UserSetup.GET(PUserID)) = True
    - Unresolved incoming values: Rec_UserSetup."P2B User Email"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserFlagBySystem

IF condition: LUserSetup.FIND('-')
- Source: AllObjects.txt:2986660
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserIDByLevelP2BRespCenter

IF condition: LUserSetup.FIND('-')
- Source: AllObjects.txt:2988200
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserLevelP2B

IF condition: LUserSetup.FINDFIRST
- Source: AllObjects.txt:2983982
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LUserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserName

IF condition: User.FINDFIRST
- Source: AllObjects.txt:2986116
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: User.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Salesperson.GET(PUserID)
- Source: AllObjects.txt:2986119
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (User.FINDFIRST) = False
    - Unresolved incoming values: PUserID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserNameRequesterP2B

IF condition: LP2BLog.FINDFIRST
- Source: AllObjects.txt:2986622
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLog.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserP2BRespCenter

IF condition: LUserSetup.FINDFIRST
- Source: AllObjects.txt:2983972
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LUserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.GetUserP2BSupervisor

IF condition: LUserSetup.FIND('-')
- Source: AllObjects.txt:2988299
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.HasStepSubstitution

IF condition: STRPOS(PStep,' ') > 0
- Source: AllObjects.txt:2988210
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PStep = LStepSubstitution
- Source: AllObjects.txt:2988218
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRPOS(PStep,' ') > 0) = True
    - LStepSubstitution := COPYSTR(LStepSubstitution,1,STRPOS(LStepSubstitution,'=')-1) (source line 2988217)
      - Depends on LStepSubstitution assigned COPYSTR(LStepSubstitution,1,STRPOS(LStepSubstitution,'=')-1) at line 2988217
    - Unresolved incoming values: PStep
  - Incoming path 2: IF (STRPOS(PStep,' ') > 0) = False
    - LStepSubstitution := COPYSTR(LStepSubstitution,1,STRPOS(LStepSubstitution,'=')-1) (source line 2988217)
      - Depends on LStepSubstitution assigned COPYSTR(LStepSubstitution,1,STRPOS(LStepSubstitution,'=')-1) at line 2988217
    - Unresolved incoming values: PStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.InitializeUserID

IF condition: PUserLevel = GlobalLevel[LVi_Counter]
- Source: AllObjects.txt:2984246
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PUserLevel, GlobalLevel, LVi_Counter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.FINDFIRST
- Source: AllObjects.txt:2984251
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PUserLevel = GlobalLevel[LVi_Counter]) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LVb_Found = FALSE
- Source: AllObjects.txt:2984268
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
- Source: AllObjects.txt:2984347
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec_P2BWorkflowSetupLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsBackOffice

IF condition: LRespCtr.GET(RespCtrCode)
- Source: AllObjects.txt:2983914
- Assignment provenance: path_specific; symbolic only, not evaluated
    - RespCtrCode := GetUserP2BRespCenter(PUserID) (source line 2983913)
      - Upstream PUserID has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::"Back Office"
- Source: AllObjects.txt:2983917
- Table field references:
  - LRespCtr -> Table 5714 (Responsibility Center).P2B Job Title [Field 50053, Option]
- Option member: P2B Job Title::Back Office - resolved; allowed values: Divisi, Back Office, KPC, HRO, Sales Dept.
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LRespCtr.GET(RespCtrCode)) = True
    - Unresolved incoming values: LRespCtr."P2B Job Title"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsCrossDivisi

IF condition: P2BHeader.Owner=''
- Source: AllObjects.txt:2983867
- Table field references:
  - P2BHeader -> Table 50013 (P2B Header).Owner [Field 5, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: P2BHeader.Owner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: P2BHeader.Owner= P2BHeader.Requester
- Source: AllObjects.txt:2983868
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
- Source: AllObjects.txt:2983871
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
- Source: AllObjects.txt:2983882
- Table field references:
  - LRespCtr -> Table 5714 (Responsibility Center).P2B Resp. Owner [Field 50006, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LRespCtr."P2B Resp. Owner"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsKPC

IF condition: LRespCtr.GET(RespCtrCode)
- Source: AllObjects.txt:2983936
- Assignment provenance: path_specific; symbolic only, not evaluated
    - RespCtrCode := GetUserP2BRespCenter(PUserID) (source line 2983935)
      - Upstream PUserID has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::KPC) AND (Rec_UserSetup."P2B Sub Dept. Filter" <> '')
- Source: AllObjects.txt:2983941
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
- Source: AllObjects.txt:2988264
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OneSubDept
- Source: AllObjects.txt:2988278
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FIND('-')) = True
    - OneSubDept := LJumlahSubDept = 1 (source line 2988277)
      - Upstream LJumlahSubDept has no tracked assignment on this path
  - Incoming path 2: IF (LP2BLine.FIND('-')) = False
    - OneSubDept := LJumlahSubDept = 1 (source line 2988277)
      - Upstream LJumlahSubDept has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsMoreThanOneSubGroup

IF condition: LP2BLine.FIND('-')
- Source: AllObjects.txt:2988240
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsOwner

IF condition: PRespCenterOwner = GetUserP2BRespCenter(PUserID)
- Source: AllObjects.txt:2983890
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PRespCenterOwner, PUserID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsRespCenterHasNoLocation

IF condition: (PRespCenter = LRespCode) AND (LVariantCode = PVariant)
- Source: AllObjects.txt:2983665
- Assignment provenance: path_specific; symbolic only, not evaluated
    - LVariantCode := SELECTSTR(2,RespCenterHasNoLocation[LVi_Counter]) (source line 2983664)
      - Upstream RespCenterHasNoLocation has no tracked assignment on this path
      - Upstream LVi_Counter has no tracked assignment on this path
    - Unresolved incoming values: PRespCenter, LRespCode, PVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PRangeLocationCode = ''
- Source: AllObjects.txt:2983674
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PRespCenter = LRespCode) AND (LVariantCode = PVariant)) = True
    - Unresolved incoming values: PRangeLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PRangeLocationCode<>''
- Source: AllObjects.txt:2983687
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PRespCenter = LRespCode) AND (LVariantCode = PVariant)) = True -> IF (PRangeLocationCode = '') = True
    - PRangeLocationCode := COPYSTR(RespCenterHasNoLocation[LVi_Counter],                   LVi_Index,STRLEN(RespCenterHasNoLocation[LVi_Counter])) (source line 2983675)
      - Upstream RespCenterHasNoLocation has no tracked assignment on this path
      - Upstream LVi_Counter has no tracked assignment on this path
  - Incoming path 2: IF ((PRespCenter = LRespCode) AND (LVariantCode = PVariant)) = True -> IF (PRangeLocationCode = '') = False
    - PRangeLocationCode := PRangeLocationCode +',' +COPYSTR(RespCenterHasNoLocation[LVi_Counter],                   LVi_Index,STRLEN(RespCenterHasNoLocation[LVi_Counter])) (source line 2983678)
      - Depends on PRangeLocationCode assigned PRangeLocationCode +',' +COPYSTR(RespCenterHasNoLocation[LVi_Counter],                   LVi_Index,STRLEN(RespCenterHasNoLocation[LVi_Counter])) at line 2983678
      - Upstream RespCenterHasNoLocation has no tracked assignment on this path
  - Incoming path 3: IF ((PRespCenter = LRespCode) AND (LVariantCode = PVariant)) = False
    - Unresolved incoming values: PRangeLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsRespCenterOwner

IF condition: LRespCenter.GET(PRespCenter)
- Source: AllObjects.txt:2983811
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PRespCenter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRespCenter."P2B Resp. Owner"
- Source: AllObjects.txt:2983812
- Table field references:
  - LRespCenter -> Table 5714 (Responsibility Center).P2B Resp. Owner [Field 50006, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LRespCenter.GET(PRespCenter)) = True
    - Unresolved incoming values: LRespCenter."P2B Resp. Owner"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsSalesAdmin

IF condition: (LevelUserID IN ['SALES ADMIN CIKARANG','SALES ADMIN PLG','SALES ADMIN 18BD','SALES ADMIN STR'])
- Source: AllObjects.txt:2983902
- Assignment provenance: path_specific; symbolic only, not evaluated
    - LevelUserID := GetUserLevelP2B(PUserID) (source line 2983900)
      - Upstream PUserID has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsSkipApproveLevel

IF condition: LUserSetup.FINDFIRST
- Source: AllObjects.txt:2987018
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LUserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsSpesialPerson

IF condition: (GetUserLevelP2B(PUserID) IN       ['MIS MANAGER',       'HRO MANAGER',       'FINANCE MANAGER',       'NON CANON DIREKTUR',       'SALES DIREKTUR',       'PRESIDEN DIREKTUR',       'DIV_DIR',       'CHAIRMAN'])
- Source: AllObjects.txt:2983952
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PUserID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.LocationWMS

IF condition: LLocation.FINDFIRST
- Source: AllObjects.txt:2987584
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LLocation.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LLocation.Ownership
- Source: AllObjects.txt:2987586
- Table field references:
  - LLocation -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LLocation.FINDFIRST) = True
    - Unresolved incoming values: LLocation.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.Posted

IF condition: NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current Approval4")            AND (GetUserLevelP2B(USERID)<>'ADMINISTRATOR')
- Source: AllObjects.txt:2987194
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting To" = "Posting To"::Loan
- Source: AllObjects.txt:2987198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = True
  - Incoming path 2: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Loan Type"="Loan Type"::Customer
- Source: AllObjects.txt:2987200
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = True -> IF ("Posting To" = "Posting To"::Loan) = True
  - Incoming path 2: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = False -> IF ("Posting To" = "Posting To"::Loan) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Loan Type"="Loan Type"::Department
- Source: AllObjects.txt:2987202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = True -> IF ("Posting To" = "Posting To"::Loan) = True -> IF ("Loan Type"="Loan Type"::Customer) = False
  - Incoming path 2: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = False -> IF ("Posting To" = "Posting To"::Loan) = True -> IF ("Loan Type"="Loan Type"::Customer) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Posting To"
- Source: AllObjects.txt:2987206
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WMS
- Source: AllObjects.txt:2987212
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = False -> IF ("Posting To" = "Posting To"::Loan) = False -> CASE "Posting To" IN ("Posting To"::"Item Journal")
    - WMS := FALSE (source line 2987211)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location")
- Source: AllObjects.txt:2987224
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current…) = False -> IF ("Posting To" = "Posting To"::Loan) = False -> CASE "Posting To" IN ("Posting To"::"Transfer Order")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.PostingItemJournal

IF condition: LOldItemJnlLine.COUNT<>0
- Source: AllObjects.txt:2987431
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LOldItemJnlLine.COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LOldItemJnlLine.FIND('-')
- Source: AllObjects.txt:2987441
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldItemJnlLine.COUNT<>0) = True
  - Incoming path 2: IF (LOldItemJnlLine.COUNT<>0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: AllObjects.txt:2987445
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldItemJnlLine.COUNT<>0) = True -> IF (LOldItemJnlLine.FIND('-')) = True
  - Incoming path 2: IF (LOldItemJnlLine.COUNT<>0) = False -> IF (LOldItemJnlLine.FIND('-')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Status = LP2BLine.Status::Close
- Source: AllObjects.txt:2987447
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
- Source: AllObjects.txt:2987449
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
- Source: AllObjects.txt:2987461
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
- Source: AllObjects.txt:2987465
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldItemJnlLine.COUNT<>0) = True -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = True -> IF (LOldItemJnlLine.FINDLAST) = True
  - Incoming path 2: IF (LOldItemJnlLine.COUNT<>0) = False -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = True -> IF (LOldItemJnlLine.FINDLAST) = True
  - Incoming path 3: IF (LOldItemJnlLine.COUNT<>0) = True -> IF (LOldItemJnlLine.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status = LP2BLine.Status::Close) = False -> IF (LP2BLine.Status=LP2BLine.Status::Release) = True -> IF (LOldItemJnlLine.FINDLAST) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemJnlLine."Document No." = ''
- Source: AllObjects.txt:2987472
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
- Source: AllObjects.txt:2987486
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
- Source: AllObjects.txt:2987526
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
- Source: AllObjects.txt:2987527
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
- Source: AllObjects.txt:2987541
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
- Source: AllObjects.txt:2987900
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Area Code"<>''
- Source: AllObjects.txt:2987903
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Loan-to Customer No."<> '') = True
  - Incoming path 2: IF ("Loan-to Customer No."<> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Purchaser Code"<>''
- Source: AllObjects.txt:2987906
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = True
  - Incoming path 2: IF ("Loan-to Customer No."<> '') = False -> IF ("Area Code"<>'') = True
  - Incoming path 3: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Ship-to Code" <> ''
- Source: AllObjects.txt:2987910
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True
  - Incoming path 2: IF ("Loan-to Customer No."<> '') = False -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True
  - Incoming path 3: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = False -> IF ("Purchaser Code"<>'') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: AllObjects.txt:2987944
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True
  - Incoming path 2: IF ("Loan-to Customer No."<> '') = False -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True
  - Incoming path 3: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = False -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Owner <> ''
- Source: AllObjects.txt:2987958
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
- Source: AllObjects.txt:2987969
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = True
  - Incoming path 2: IF ("Loan-to Customer No."<> '') = False -> IF ("Area Code"<>'') = True -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = True
  - Incoming path 3: IF ("Loan-to Customer No."<> '') = True -> IF ("Area Code"<>'') = False -> IF ("Purchaser Code"<>'') = True -> IF ("Ship-to Code" <> '') = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.PostingOwnerTransfer

IF condition: LOldOwnTransfer.COUNT<>0
- Source: AllObjects.txt:2987611
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LOldOwnTransfer.COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Warehouse Code"='CKG'
- Source: AllObjects.txt:2987615
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldOwnTransfer.COUNT<>0) = True
  - Incoming path 2: IF (LOldOwnTransfer.COUNT<>0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LOldOwnTransfer.FIND('-')
- Source: AllObjects.txt:2987620
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = True
  - Incoming path 2: IF (LOldOwnTransfer.COUNT<>0) = False -> IF ("Warehouse Code"='CKG') = True
  - Incoming path 3: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: AllObjects.txt:2987624
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True
  - Incoming path 2: IF (LOldOwnTransfer.COUNT<>0) = False -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True
  - Incoming path 3: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = False -> IF (LOldOwnTransfer.FIND('-')) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Status=LP2BLine.Status::Close
- Source: AllObjects.txt:2987626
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
- Source: AllObjects.txt:2987628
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
- Source: AllObjects.txt:2987639
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = True
  - Incoming path 2: IF (LOldOwnTransfer.COUNT<>0) = False -> IF ("Warehouse Code"='CKG') = True -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = True
  - Incoming path 3: IF (LOldOwnTransfer.COUNT<>0) = True -> IF ("Warehouse Code"='CKG') = False -> IF (LOldOwnTransfer.FIND('-')) = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Status=LP2BLine.Status::Close) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LOldOwnTransfer.FINDLAST
- Source: AllObjects.txt:2987643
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
- Source: AllObjects.txt:2987652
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
- Source: AllObjects.txt:2987658
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tOJB."No. Series" <> ''
- Source: AllObjects.txt:2987662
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
- Source: AllObjects.txt:2987674
- Table field references:
  - LOwnTransfer -> Table 50037 (Ownership Transfer).Document No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (tOT.FIND('-')) = True -> CASE 
    - LOwnTransfer."Document No." := LOwnTransfer."Document No." (source line 2987659)
      - Depends on LOwnTransfer."Document No." assigned LOwnTransfer."Document No." at line 2987659
  - Incoming path 2: CASE  -> IF (tOT.FIND('-')) = True -> CASE 
    - LOwnTransfer."Document No." := LOwnTransfer."Document No." (source line 2987659)
      - Depends on LOwnTransfer."Document No." assigned LOwnTransfer."Document No." at line 2987659
  - Incoming path 3: CASE  -> IF (tOT.FIND('-')) = True -> CASE 
    - LOwnTransfer."Document No." := LOwnTransfer."Document No." (source line 2987659)
      - Depends on LOwnTransfer."Document No." assigned LOwnTransfer."Document No." at line 2987659
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LOldOwnTransfer.FINDLAST
- Source: AllObjects.txt:2987691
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
- Source: AllObjects.txt:2987698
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
- Source: AllObjects.txt:2987804
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Owner <> ''
- Source: AllObjects.txt:2987818
- Table field references:
  - LP2BLine -> Table 50014 (P2B Line).Owner [Field 50035, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FIND('-')) = True
    - Unresolved incoming values: LP2BLine.Owner
  - Incoming path 2: IF (LP2BLine.FIND('-')) = False
    - Unresolved incoming values: LP2BLine.Owner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LTrfLine2.FINDSET (TRUE, TRUE)
- Source: AllObjects.txt:2987828
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = True
  - Incoming path 2: IF (LP2BLine.FIND('-')) = False -> IF (LP2BLine.Owner <> '') = True
  - Incoming path 3: IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.PostingTransferOrderWMS

IF condition: "From Location Ownership" <> ''
- Source: AllObjects.txt:2987315
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.FIND('-')
- Source: AllObjects.txt:2987356
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("From Location Ownership" <> '') = True
  - Incoming path 2: IF ("From Location Ownership" <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BLine.Owner <> ''
- Source: AllObjects.txt:2987367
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
- Source: AllObjects.txt:2987369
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
- Source: AllObjects.txt:2987379
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("From Location Ownership" <> '') = True -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = True
  - Incoming path 2: IF ("From Location Ownership" <> '') = False -> IF (LP2BLine.FIND('-')) = True -> IF (LP2BLine.Owner <> '') = True
  - Incoming path 3: IF ("From Location Ownership" <> '') = True -> IF (LP2BLine.FIND('-')) = False -> IF (LP2BLine.Owner <> '') = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.ProcessWorkflow

IF condition: WorkflowP2B.FINDFIRST
- Source: AllObjects.txt:2984497
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WorkflowP2B.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WorkflowP2BLine.FINDFIRST
- Source: AllObjects.txt:2984507
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True
    - Unresolved incoming values: WorkflowP2BLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GVarOldStep = WorkflowP2BLine."User Level"
- Source: AllObjects.txt:2984508
- Table field references:
  - WorkflowP2BLine -> Table 50056 (P2B Workflow Setup Line).User Level [Field 3, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True
    - GVarOldStep := "Current Step" (source line 2984501)
    - Unresolved incoming values: WorkflowP2BLine."User Level"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GVarStatus = GVarStatus::Open
- Source: AllObjects.txt:2984515
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True
    - GVarStatus := Status (source line 2984500)
      - Upstream Status has no tracked assignment on this path
  - Incoming path 2: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False
    - GVarStatus := Status (source line 2984500)
      - Upstream Status has no tracked assignment on this path
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False
    - Unresolved incoming values: GVarStatus
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GVarStatus = GVarStatus::Release
- Source: AllObjects.txt:2984529
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True -> IF (GVarStatus = GVarStatus::Open) = False
    - GVarStatus := Status (source line 2984500)
      - Upstream Status has no tracked assignment on this path
  - Incoming path 2: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False -> IF (GVarStatus = GVarStatus::Open) = False
    - GVarStatus := Status (source line 2984500)
      - Upstream Status has no tracked assignment on this path
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False -> IF (GVarStatus = GVarStatus::Open) = False
    - Unresolved incoming values: GVarStatus
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDefaultFirstStep)                AND("Posting To" = "Posting To"::Loan)
- Source: AllObjects.txt:2984531
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True
    - GVarOldStep := "Current Step" (source line 2984501)
    - Unresolved incoming values: USERID, Owner, TextDefaultFirstStep
  - Incoming path 2: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True
    - GVarOldStep := "Current Step" (source line 2984501)
    - Unresolved incoming values: USERID, Owner, TextDefaultFirstStep
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True
    - Unresolved incoming values: USERID, Owner, GVarOldStep, TextDefaultFirstStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Current Step" = '') OR ("Current Step" = 'FINISH')
- Source: AllObjects.txt:2984541
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True -> IF ((IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDe…) = True
  - Incoming path 2: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True -> IF ((IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDe…) = True
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True -> IF ((IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDe…) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetNextStep("Current Step") <> ''
- Source: AllObjects.txt:2984560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True -> IF ((IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDe…) = True -> IF (("Current Step" = '') OR ("Current Step" = 'FINISH')) = False
  - Incoming path 2: IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True -> IF ((IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDe…) = True -> IF (("Current Step" = '') OR ("Current Step" = 'FINISH')) = False
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = True -> IF ((IsOwner(USERID,Owner)) AND ("Purchaser Code"='') AND (GVarOldStep<>'ADMIN') //(GVarOldStep<>TextDe…) = True -> IF (("Current Step" = '') OR ("Current Step" = 'FINISH')) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GVarStatus = GVarStatus::Cancel
- Source: AllObjects.txt:2984581
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = False
    - GVarStatus := Status (source line 2984500)
      - Upstream Status has no tracked assignment on this path
  - Incoming path 2: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = False
    - GVarStatus := Status (source line 2984500)
      - Upstream Status has no tracked assignment on this path
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False -> IF (GVarStatus = GVarStatus::Open) = False -> IF (GVarStatus = GVarStatus::Release) = False
    - Unresolved incoming values: GVarStatus
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting To"="Posting To"::Loan)AND("Salesperson Code"<>'')
- Source: AllObjects.txt:2984593
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = True -> IF (GVarStatus = GVarStatus::Open) = True
  - Incoming path 2: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = True -> IF (GVarOldStep = WorkflowP2BLine."User Level") = False -> IF (GVarStatus = GVarStatus::Open) = True
  - Incoming path 3: IF (WorkflowP2B.FINDFIRST) = True -> IF (WorkflowP2BLine.FINDFIRST) = False -> IF (GVarStatus = GVarStatus::Open) = True
  - 24 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.Released

IF condition: "Flag Consumables/Inventaris" = "Flag Consumables/Inventaris"::"Consumables-Inventaris"
- Source: AllObjects.txt:2986840
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Posting To"
- Source: AllObjects.txt:2986843
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec."Flag Fisik" = Rec."Flag System"
- Source: AllObjects.txt:2986853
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
- Source: AllObjects.txt:2986408
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLog.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.SendEmail

IF condition: UserAdministrator <> ''
- Source: AllObjects.txt:2985702
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserAdministrator
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PCurrentStep = ''
- Source: AllObjects.txt:2985717
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserAdministrator <> '') = True
    - Unresolved incoming values: PCurrentStep
  - Incoming path 2: IF (UserAdministrator <> '') = False
    - Unresolved incoming values: PCurrentStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LRecipient <> ''
- Source: AllObjects.txt:2985726
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = True
    - LRecipient := GetUserApprovalFromList(PDocNo,TRUE,POldStep,'EMAIL',';',TextDomain) (source line 2985719)
      - Upstream PDocNo has no tracked assignment on this path
      - Upstream POldStep has no tracked assignment on this path
  - Incoming path 2: IF (UserAdministrator <> '') = False -> IF (PCurrentStep = '') = True
    - LRecipient := GetUserApprovalFromList(PDocNo,TRUE,POldStep,'EMAIL',';',TextDomain) (source line 2985719)
      - Upstream PDocNo has no tracked assignment on this path
      - Upstream POldStep has no tracked assignment on this path
  - Incoming path 3: IF (UserAdministrator <> '') = True -> IF (PCurrentStep = '') = False
    - LRecipient := GetUserApprovalFromList(PDocNo,TRUE,PCurrentStep,'EMAIL',';',TextDomain) (source line 2985722)
      - Upstream PDocNo has no tracked assignment on this path
      - Upstream PCurrentStep has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LUserNameHasBeenApproval <> ''
- Source: AllObjects.txt:2985728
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
- Source: AllObjects.txt:2985733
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
- Source: AllObjects.txt:2985758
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
- Source: AllObjects.txt:2985768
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
- Source: AllObjects.txt:2985775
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
- Source: AllObjects.txt:2985790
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
- Source: AllObjects.txt:2985800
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
- Source: AllObjects.txt:2985808
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PVariant = '') = True
  - Incoming path 2: IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PVariant = '') = True
  - Incoming path 3: IF (LRecipient <> '') = True -> IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PVariant = '') = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT LItemVariant.FIND('-')
- Source: AllObjects.txt:2985812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PVariant = '') = True -> IF (LP2BLine.FIND('-')) = True
  - Incoming path 2: IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PVariant = '') = True -> IF (LP2BLine.FIND('-')) = True
  - Incoming path 3: IF (LUserNameHasBeenApproval <> '') = True -> IF (STRPOS(PCurrentApproval,',') > 0) = True -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PVariant = '') = True -> IF (LP2BLine.FIND('-')) = True
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemVariant.COUNT >10
- Source: AllObjects.txt:2985821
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
- Source: AllObjects.txt:2985825
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LItemVariant.COUNT >10) = True
  - Incoming path 2: CASE  -> IF (LItemVariant.COUNT >10) = True
  - Incoming path 3: CASE  -> IF (LItemVariant.COUNT >10) = True
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemVariant.FIND('-')
- Source: AllObjects.txt:2985834
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LItemVariant.COUNT >10) = False
  - Incoming path 2: CASE  -> IF (LItemVariant.COUNT >10) = False
  - Incoming path 3: CASE  -> IF (LItemVariant.COUNT >10) = False
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus <> PCurrentStatus::Approve)
- Source: AllObjects.txt:2985842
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
- Source: AllObjects.txt:2985849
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
- Source: AllObjects.txt:2985856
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
- Source: AllObjects.txt:2985859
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
- Source: AllObjects.txt:2985929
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
- Source: AllObjects.txt:2985971
- Table field references:
  - LP2BHeader -> Table 50013 (P2B Header).Loan-to Customer No. [Field 14, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BHeader."Loan-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PCurrentStatus = PCurrentStatus::Cancel
- Source: AllObjects.txt:2985976
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True
    - Unresolved incoming values: PCurrentStatus
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False
    - Unresolved incoming values: PCurrentStatus
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PVariant = ''
- Source: AllObjects.txt:2985989
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True
    - Unresolved incoming values: PVariant
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = True
    - Unresolved incoming values: PVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PCurrentStatus = PCurrentStatus::Approve
- Source: AllObjects.txt:2985994
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False
    - Unresolved incoming values: PCurrentStatus
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False
    - Unresolved incoming values: PCurrentStatus
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PVariant = ''
- Source: AllObjects.txt:2986001
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PCurrentStatus = PCurrentStatus::Approve) = True
    - Unresolved incoming values: PVariant
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PCurrentStatus = PCurrentStatus::Approve) = True
    - Unresolved incoming values: PVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GVarOldStep=TextDefaultFirstStep
- Source: AllObjects.txt:2986006
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PCurrentStatus = PCurrentStatus::Approve) = False
    - Unresolved incoming values: GVarOldStep, TextDefaultFirstStep
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PCurrentStatus = PCurrentStatus::Approve) = False
    - Unresolved incoming values: GVarOldStep, TextDefaultFirstStep
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PVariant = ''
- Source: AllObjects.txt:2986012
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LP2BHeader."Loan-to Customer No." <> '') = True -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (GVarOldStep=TextDefaultFirstStep) = True
    - Unresolved incoming values: PVariant
  - Incoming path 2: IF (LP2BHeader."Loan-to Customer No." <> '') = False -> IF (PCurrentStatus = PCurrentStatus::Cancel) = False -> IF (PCurrentStatus = PCurrentStatus::Approve) = False -> IF (GVarOldStep=TextDefaultFirstStep) = True
    - Unresolved incoming values: PVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LP2BHeader."Loan-to Customer No." <> ''
- Source: AllObjects.txt:2986019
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
- Source: AllObjects.txt:2986035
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
- Source: AllObjects.txt:2984309
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WorkflowP2B.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LAppendData
- Source: AllObjects.txt:2984312
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WorkflowP2B.FINDSET) = True
    - Unresolved incoming values: LAppendData
  - Incoming path 2: IF (WorkflowP2B.FINDSET) = False
    - Unresolved incoming values: LAppendData
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.UpdateStatusP2BLine

IF condition: LP2BLine.FINDSET
- Source: AllObjects.txt:2984843
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LP2BLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.InitSeries

IF condition: NewNo = ''
- Source: AllObjects.txt:2796859
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries."Default Nos."
- Source: AllObjects.txt:2796861
- Table field references:
  - NoSeries -> Table 308 (No. Series).Default Nos. [Field 3, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True
    - Unresolved incoming values: NoSeries."Default Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldNoSeriesCode <> ''
- Source: AllObjects.txt:2796866
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = True
    - Unresolved incoming values: OldNoSeriesCode
  - Incoming path 2: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = False
    - Unresolved incoming values: OldNoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.FIND
- Source: AllObjects.txt:2796870
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = True -> IF (OldNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries.FIND
  - Incoming path 2: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = False -> IF (OldNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.TryGetNextNo

IF condition: NoSeriesMgt.RUN
- Source: AllObjects.txt:2797122
- Table field references:
  - NoSeriesMgt.RUN: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesMgt.RUN
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.CreateMessage

IF condition: Recipients <> ''
- Source: AllObjects.txt:2798318
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Recipients
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(Mail)
- Source: AllObjects.txt:2798323
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Recipients <> '') = True
    - Unresolved incoming values: Mail
  - Incoming path 2: IF (Recipients <> '') = False
    - Unresolved incoming values: Mail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HtmlFormatted
- Source: AllObjects.txt:2798333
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
- Source: AllObjects.txt:2798360
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrySend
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

### Table 50037.SetUpNewLine

IF condition: OwnershipTransfer.FINDFIRST
- Source: AllObjects.txt:220584
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OwnershipTransfer.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OwnershipJnlBatch."No. Series" <> ''
- Source: AllObjects.txt:220591
- Table field references:
  - OwnershipJnlBatch -> Table 50036 (Ownership Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OwnershipTransfer.FINDFIRST) = False
    - Unresolved incoming values: OwnershipJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 83.SetUpNewLine

IF condition: ItemJnlLine.FINDFIRST
- Source: AllObjects.txt:36265
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Output])
- Source: AllObjects.txt:36268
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
- Source: AllObjects.txt:36271
- Table field references:
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Doc. No. Is Prod. Order No. [Field 9, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True
    - Unresolved incoming values: MfgSetup."Doc. No. Is Prod. Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlBatch."No. Series" <> ''
- Source: AllObjects.txt:36278
- Table field references:
  - ItemJnlBatch -> Table 233 (Item Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = False
    - Unresolved incoming values: ItemJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Output]) AND            NOT MfgSetup."Doc. No. Is Prod. Order No."
- Source: AllObjects.txt:36282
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
- Source: AllObjects.txt:36286
- Table field references:
  - ItemJnlBatch -> Table 233 (Item Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = False -> IF (ItemJnlBatch."No. Series" <> '') = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True
    - Unresolved incoming values: ItemJnlBatch."No. Series"
  - Incoming path 2: IF (ItemJnlLine.FINDFIRST) = False -> IF (ItemJnlBatch."No. Series" <> '') = False -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True
    - Unresolved incoming values: ItemJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation
- Source: AllObjects.txt:36296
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
- Source: AllObjects.txt:36301
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.GET("Location Code")
- Source: AllObjects.txt:36310
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Purchase)
  - Incoming path 2: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Sale)
  - Incoming path 3: IF (ItemJnlLine.FINDFIRST) = True -> IF ((ItemJnlTemplate.Type IN             [ItemJnlTemplate.Type::Consumption,ItemJnlTemplate.Type::Outpu…) = True -> IF (NOT MfgSetup."Doc. No. Is Prod. Order No.") = True -> IF (ItemJnlTemplate.Type = ItemJnlTemplate.Type::Revaluation) = True -> CASE "Entry Type" IN ("Entry Type"::Output)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:36311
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
- Source: AllObjects.txt:2796955
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries.Code = NoSeriesCode
- Source: AllObjects.txt:2796959
- Table field references:
  - NoSeries -> Table 308 (No. Series).Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True
    - Unresolved incoming values: NoSeries.Code, NoSeriesCode
  - Incoming path 2: IF (NoSeries.FIND('-')) = False
    - Unresolved incoming values: NoSeries.Code, NoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.FIND('-')
- Source: AllObjects.txt:2796966
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True
  - Incoming path 2: IF (NoSeries.FIND('-')) = False -> IF (NoSeries.Code = NoSeriesCode) = True
  - Incoming path 3: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: NoSeriesCode
- Source: AllObjects.txt:2796976
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tWE.FIND('-')
- Source: AllObjects.txt:2797012
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = False -> IF (NoSeries.Code = NoSeriesCode) = False -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (WhseSetup."Penerimaan Barang Nos."           , WhseSetup."Packing List Nos."      …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesRelationship.FIND('-')
- Source: AllObjects.txt:2797022
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (SalesSetup."Proforma Invoice Nos.",          SalesSetup."Order Nos.",          Sal…
  - Incoming path 2: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (PurchaseSetup."Order Nos.",          PurchaseSetup."Quote Nos.",          Purchase…
  - Incoming path 3: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (ServiceSetup."Service Order Nos.",          ServiceSetup."Service Item Nos.",     …
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesTemp.GET(NoSeriesRelationship."Series Code")
- Source: AllObjects.txt:2797025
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
- Source: AllObjects.txt:2796847
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultNoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries."Manual Nos."
- Source: AllObjects.txt:2796849
- Table field references:
  - NoSeries -> Table 308 (No. Series).Manual Nos. [Field 4, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries."Manual Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 397.FormatTextForHtml

IF condition: Text <> ''
- Source: AllObjects.txt:2797650
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text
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

### Codeunit 408.GetDimensionSet

IF condition: FINDSET
- Source: AllObjects.txt:2798947
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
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

### Codeunit 5700.GetLocation

CASE condition: DocType
- Source: AllObjects.txt:2881437
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserRespCenter <> ''
- Source: AllObjects.txt:2881445
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales)
    - UserRespCenter := GetSalesFilter (source line 2881439)
      - Upstream GetSalesFilter has no tracked assignment on this path
  - Incoming path 2: CASE DocType IN (DocType::Purchase)
    - UserRespCenter := GetPurchasesFilter (source line 2881441)
      - Upstream GetPurchasesFilter has no tracked assignment on this path
  - Incoming path 3: CASE DocType IN (DocType::Service)
    - UserRespCenter := GetServiceFilter (source line 2881443)
      - Upstream GetServiceFilter has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter.GET(RespCenterCode)
- Source: AllObjects.txt:2881447
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 2881446)
      - Depends on UserRespCenter assigned GetSalesFilter at line 2881439
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 2881446)
      - Depends on UserRespCenter assigned GetPurchasesFilter at line 2881441
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 2881446)
      - Depends on UserRespCenter assigned GetServiceFilter at line 2881443
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter."Location Code" <> ''
- Source: AllObjects.txt:2881448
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
- Source: AllObjects.txt:2881450
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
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
| Table 349 — Dimension Value | READ | 6 | 1 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 26 | 1 |
| Table 37 — Sales Line | READ | 6 | 1 |
| Table 39 — Purchase Line | READ | 6 | 1 |
| Table 409 — SMTP Mail Setup | READ | 5 | 1 |
| Table 480 — Dimension Set Entry | READ | 44 | 1 |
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
| Table 348 — Dimension | RELATION | 8 | 1 |
| Table 349 — Dimension Value | RELATION | 8 | 1 |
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
| Table 349 — Dimension Value | VAR | 2 | 1 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 2 | 1 |
| Table 37 — Sales Line | VAR | 1 | 1 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 1 |
| Table 409 — SMTP Mail Setup | VAR | 6 | 1 |
| Table 480 — Dimension Set Entry | VAR | 4 | 0 |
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
| Table 97 — Comment Line | VAR | 6 | 1 |
| Table 98 — General Ledger Setup | VAR | 2 | 1 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 337 — Reservation Entry | WRITE | 4 | 1 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 3 | 0 |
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

- `Codeunit 396.TryGetNextNo` → `Codeunit 396`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 396.InitSeries | MODIFIED_STANDARD | Codeunit 396.FilterSeries | CHANGED |
| Codeunit 396.InitSeries | MODIFIED_STANDARD | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 400.CreateMessage | CHANGED | Codeunit 397.FormatTextForHtml | STANDARD_UNCHANGED |
| Codeunit 400.CreateMessage | CHANGED | Codeunit 400.CheckValidEmailAddresses | MODIFIED_STANDARD |
| Codeunit 400.Send | CHANGED | Codeunit 400.TrySend | MODIFIED_STANDARD |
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
